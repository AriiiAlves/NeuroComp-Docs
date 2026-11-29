# Pipeline completo comentado

!!! abstract "O que este pipeline faz"
    Script **executável e testado** que leva um registro bruto (ERP CORE, tarefa Flanker) até ERPs limpos, com **controle de qualidade** e **registro de proveniência**: importação → tipos de canal e montagem → filtragem → detecção de canais ruins (PyPREP) → referência média → **ICA** (Picard estendido em cópia de 1 Hz; ICLabel + EOG) → interpolação → epochs → **autoreject** local → médias por condição → **relatório HTML** → derivados com **JSON de parâmetros e métricas**. Adapte o bloco `PARAMS` para o seu estudo.

```mermaid
flowchart TB
    subgraph L1["Contínuo"]
      direction LR
      A[Importar] --> B[Montagem e tipos] --> C[Filtro 0,1–40 Hz] --> D[Canais ruins<br/>PyPREP] --> E[Referência média]
    end
    subgraph L2["Artefatos"]
      direction LR
      F[ICA em cópia 1 Hz<br/>ICLabel + EOG] --> G[Aplicar ICA] --> H[Interpolar]
    end
    subgraph L3["Epochs e saída"]
      direction LR
      I[Epochs] --> J[autoreject local] --> K[ERPs] --> L[Relatório + JSON]
    end
    L1 --> L2 --> L3
```

## Código

```python
"""pipeline_flanker.py — pré-processamento completo e reprodutível de um registro de EEG."""
import json
from pathlib import Path

import mne
import numpy as np
from autoreject import AutoReject
from mne.preprocessing import ICA
from mne_icalabel import label_components
from pyprep.find_noisy_channels import NoisyChannels

PARAMS = dict(
    sfreq=256.0,                    # taxa final (Hz)
    l_freq=0.1, h_freq=40.0,        # filtro para análise (ERP)
    ica_l_freq=1.0,                 # passa-alta da cópia usada para treinar a ICA
    ica_method="picard", ica_seed=97,
    iclabel_limiar_olho=0.5, iclabel_limiar_coracao=0.8,
    tmin=-0.2, tmax=0.8, baseline=(-0.2, 0.0),
    autoreject_n_interpolate=[1, 4, 8], autoreject_cv=5,
)
SAIDA = Path("derivatives/meu-pipeline/sub-001/eeg")
SAIDA.mkdir(parents=True, exist_ok=True)
qc = {"parametros": PARAMS, "versoes": {"mne": mne.__version__}}

# 1) Importar ------------------------------------------------------------------------------
caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
qc["arquivo"] = caminho.name
qc["duracao_s"] = round(raw.times[-1], 1)

# 2) Tipos de canal, montagem, reamostragem ----------------------------------------------------
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.set_montage("standard_1005", match_case=False, on_missing="warn")
raw.info["line_freq"] = 60.0
events, event_id = mne.events_from_annotations(raw)
raw, events = raw.resample(PARAMS["sfreq"], events=events)

# 3) Filtragem (dado de análise) -------------------------------------------------------------
raw_f = raw.copy().filter(PARAMS["l_freq"], PARAMS["h_freq"], picks=["eeg", "eog"])

# 4) Canais ruins (PyPREP numa cópia de 1 Hz) ----------------------------------------------------
nc = NoisyChannels(raw.copy().pick("eeg").filter(1.0, None), random_state=42)
nc.find_all_bads(ransac=True)
bads = sorted(set(nc.bad_by_deviation + nc.bad_by_correlation + nc.bad_by_hf_noise
                  + nc.bad_by_nan + nc.bad_by_flat + nc.bad_by_ransac))   # critérios conservadores (sem PSD)
raw_f.info["bads"] = bads
qc["canais_ruins"] = bads

# 5) Referência média (exclui os ruins) ------------------------------------------------------
raw_f.set_eeg_reference("average")

# 6) ICA numa cópia com passa-alta de 1 Hz ---------------------------------------------------
raw_ica = raw.copy().filter(PARAMS["ica_l_freq"], 100.0 if PARAMS["sfreq"] > 200 else None)
raw_ica.info["bads"] = bads
raw_ica.set_eeg_reference("average")
ica = ICA(n_components=0.999999, method=PARAMS["ica_method"],
          fit_params=dict(ortho=False, extended=True), random_state=PARAMS["ica_seed"])
ica.fit(raw_ica, picks="eeg")
rot = label_components(raw_ica, ica, method="iclabel")
eog_inds, _ = ica.find_bads_eog(raw_ica, ch_name=["VEOG_lower", "HEOG_left", "HEOG_right"])
excluir = {int(i) for i in eog_inds}
excluir |= {i for i, (l, p) in enumerate(zip(rot["labels"], rot["y_pred_proba"]))
            if (l == "eye blink" and p > PARAMS["iclabel_limiar_olho"])
            or (l == "heart beat" and p > PARAMS["iclabel_limiar_coracao"])}
ica.exclude = sorted(excluir)
qc["ica"] = {"n_componentes": int(ica.n_components_), "excluidos": ica.exclude,
             "rotulos_excluidos": [rot["labels"][i] for i in ica.exclude]}
raw_limpo = ica.apply(raw_f.copy())

# 7) Interpolar canais ruins -------------------------------------------------------------------
raw_limpo.interpolate_bads(reset_bads=True)

# 8) Epochs ------------------------------------------------------------------------------------
stim = {k: v for k, v in event_id.items() if k.startswith("stimulus")}
epochs = mne.Epochs(raw_limpo, events, stim, tmin=PARAMS["tmin"], tmax=PARAMS["tmax"],
                    baseline=PARAMS["baseline"], picks="eeg", preload=True, reject_by_annotation=True)

# 9) autoreject local ------------------------------------------------------------------------
ar = AutoReject(n_interpolate=PARAMS["autoreject_n_interpolate"], cv=PARAMS["autoreject_cv"],
                random_state=42, n_jobs=1, verbose=False)
epochs_ok, log = ar.fit_transform(epochs, return_log=True)
qc["epochs"] = {"total": len(epochs), "mantidas": len(epochs_ok),
                "pct_mantidas": round(100 * len(epochs_ok) / len(epochs), 1),
                "por_condicao": {c: len(epochs_ok[c]) for c in ["compatible", "incompatible"]}}

# 10) ERPs ------------------------------------------------------------------------------------
evokeds = {c: epochs_ok[c].average() for c in ["compatible", "incompatible"]}
dif = mne.combine_evoked([evokeds["incompatible"], evokeds["compatible"]], weights=[1, -1])
dif.comment = "incompatível − compatível"
n2 = dif.copy().pick("FCz").crop(0.25, 0.35).data.mean() * 1e6
qc["resultado"] = {"N2_diferenca_FCz_uV_250_350ms": round(float(n2), 2)}

# 11) Relatório e derivados ------------------------------------------------------------------
report = mne.Report(title="Flanker sub-001: pré-processamento")
report.add_raw(raw_limpo, title="Raw limpo", psd=True)
report.add_ica(ica, title="ICA", inst=raw_ica)
report.add_epochs(epochs_ok, title="Epochs (autoreject)")
report.add_evokeds(list(evokeds.values()) + [dif])
report.save(SAIDA / "sub-001_task-Flankers_report.html", overwrite=True, open_browser=False)

epochs_ok.save(SAIDA / "sub-001_task-Flankers_desc-clean_epo.fif", overwrite=True)
ica.save(SAIDA / "sub-001_task-Flankers_ica.fif", overwrite=True)
mne.write_evokeds(SAIDA / "sub-001_task-Flankers_ave.fif", list(evokeds.values()), overwrite=True)
(SAIDA / "sub-001_task-Flankers_qc.json").write_text(json.dumps(qc, indent=2, ensure_ascii=False))
print(json.dumps(qc, indent=2, ensure_ascii=False))
```

## Saída esperada

O JSON de QC documenta **o que foi feito e com que resultado**: canais ruins, componentes ICA removidos (e seus rótulos), número e porcentagem de epochs mantidas por condição, e a medida final. Use-o para montar tabelas de qualidade do estudo e para decidir exclusões **com critérios definidos a priori**.

??? example "QC obtido na execução de teste"
    ```json
    --8<-- "eeg/_gerado/qc_pipeline_exemplo.json"
    ```

**Leitura do QC acima:** 5 canais ruins (incluindo P9/P10, próximos às mastoides e frequentemente ruidosos), 3 componentes oculares removidos e todas as epochs mantidas após o reparo do autoreject. A diferença N2 em FCz é quase nula aqui porque o pipeline usa **todos os ensaios** (inclusive erros) e **referência média**. Na [Trilha 05](../05-analise/trilha/05-erp.md), com ensaios corretos e referência P9/P10, o efeito aparece. Escolhas de pré-processamento mudam resultados: documente-as.

## Adaptando para muitos sujeitos

- Transforme o bloco em uma função `processar(caminho_bids)` e itere com `mne_bids.find_matching_paths`.
- Paralelize por sujeito (`joblib.Parallel`).
- Salve tudo em `derivatives/<pipeline>/` com `dataset_description.json` (ver [Derivados](../03-dados/bids-derivados.md)).
- Para um pipeline pronto com essas etapas, veja o **MNE-BIDS-Pipeline** ([Pipelines padronizados](pipelines.md)).

## Referências

1. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE: An open resource for human event-related potential research. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
2. Bigdely-Shamlo N, Mullen T, Kothe C, Su KM, Robbins KA. The PREP pipeline. *Front Neuroinform*. 2015;9:16. [doi:10.3389/fninf.2015.00016](https://doi.org/10.3389/fninf.2015.00016)
3. Pion-Tonachini L, Kreutz-Delgado K, Makeig S. ICLabel. *NeuroImage*. 2019;198:181–197. [doi:10.1016/j.neuroimage.2019.05.026](https://doi.org/10.1016/j.neuroimage.2019.05.026)
4. Jas M, Engemann DA, Bekhti Y, Raimondo F, Gramfort A. Autoreject. *NeuroImage*. 2017;159:417–429. [doi:10.1016/j.neuroimage.2017.06.030](https://doi.org/10.1016/j.neuroimage.2017.06.030)
5. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
