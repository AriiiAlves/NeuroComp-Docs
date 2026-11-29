# 09 · Localização de fontes com o template fsaverage

!!! abstract "Objetivo"
    Estimar **onde no córtex** está a origem de um ERP usando um **modelo de cabeça padrão (fsaverage)** quando não há ressonância individual. Vamos usar a **ERN** da [Trilha 05](05-erp.md) (resposta ao erro na tarefa Flanker), construir o **modelo direto** (BEM de 3 camadas + espaço de fontes + posições de eletrodos), estimar a **covariância do ruído**, calcular soluções **dSPM** e **eLORETA** e identificar as **regiões** (atlas Desikan-Killiany) com maior atividade. A literatura prevê fonte no **córtex cingulado anterior / frontal medial** ([Dehaene et al., 1994](https://doi.org/10.1111/j.1467-9280.1994.tb00630.x); [van Veen & Carter, 2002](https://doi.org/10.1162/08989290260045837)).

!!! warning "Limites do template"
    Sem MRI e digitalização individuais, a localização tem erro típico de **1–2 cm** ou mais. Use para hipóteses de grande escala (lobo, região), não para planejamento cirúrgico. Teoria em [A origem do sinal](../../01-neurociencia/origem-do-sinal.md#problema-direto-e-problema-inverso).

## 1. Dados do ERP (resumo da Trilha 05)

```python
import mne
import numpy as np
import pandas as pd

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.resample(256).filter(0.1, 30.0)
raw.set_montage("standard_1005", match_case=False, on_missing="warn")   # FP1 -> Fp1 no template
raw.set_eeg_reference("average", projection=True)                       # obrigatório para fontes

events, event_id = mne.events_from_annotations(raw)
resp_id = {k: v for k, v in event_id.items() if k.startswith("response")}
stim_codes = [v for k, v in event_id.items() if k.startswith("stimulus")]
inv_id = {v: k for k, v in event_id.items()}

# Classificar cada resposta como correta/erro pelo estímulo anterior
rotulos = []
for i, (amostra, _, cod) in enumerate(events):
    if cod in resp_id.values():
        anteriores = events[:i][np.isin(events[:i, 2], stim_codes)]
        if len(anteriores):
            alvo = inv_id[anteriores[-1, 2]].split("_")[-1]          # 'left' / 'right'
            resp = inv_id[cod].split("/")[-1]
            rotulos.append((amostra, 1 if resp == alvo else 2))
ev_resp = np.array([[a, 0, c] for a, c in rotulos])
epochs = mne.Epochs(raw, ev_resp, {"correta": 1, "erro": 2}, tmin=-0.4, tmax=0.6, baseline=(-0.4, -0.2),
                    picks="eeg", reject=dict(eeg=150e-6), preload=True)
evk_dif = mne.combine_evoked([epochs["erro"].average(), epochs["correta"].average()], weights=[1, -1])
print(epochs)
```

## 2. Template fsaverage e modelo direto

```python
fs_dir = mne.datasets.fetch_fsaverage(verbose=False)       # ~760 MB na primeira vez
subjects_dir = fs_dir.parent
src = fs_dir / "bem" / "fsaverage-ico-5-src.fif"            # ~20 mil fontes corticais
bem = fs_dir / "bem" / "fsaverage-5120-5120-5120-bem-sol.fif"
trans = "fsaverage"                                        # transformação embutida (montagem padrão ↔ fsaverage)

fwd = mne.make_forward_solution(epochs.info, trans=trans, src=src, bem=bem, eeg=True, meg=False,
                                mindist=5.0, n_jobs=None)
print(fwd)
leadfield = fwd["sol"]["data"]
print("Leadfield:", leadfield.shape, "(canais × fontes·3 orientações)")
```

??? note "Verificar o corregistro (3D, requer PyVista)"
    ```python
    # nao-executar (requer janela 3D: pip install pyvista pyvistaqt)
    mne.viz.plot_alignment(epochs.info, trans=trans, subject="fsaverage", subjects_dir=subjects_dir,
                           surfaces=["head-dense", "brain"], eeg=["original", "projected"], show_axes=True)
    ```

## 3. Covariância do ruído e operador inverso

```python
noise_cov = mne.compute_covariance(epochs, tmax=-0.2, method="shrunk", rank=None)
inv = mne.minimum_norm.make_inverse_operator(epochs.info, fwd, noise_cov, loose=0.2, depth=0.8)

snr = 3.0
lambda2 = 1.0 / snr ** 2
stc_dspm = mne.minimum_norm.apply_inverse(evk_dif, inv, lambda2, method="dSPM")
stc_elor = mne.minimum_norm.apply_inverse(evk_dif, inv, lambda2, method="eLORETA")
print(stc_dspm)
```

## 4. Onde está o máximo da ERN?

```python
janela = stc_dspm.copy().crop(0.0, 0.1)                    # janela da ERN
vertice, t_pico = janela.get_peak(hemi=None, mode="abs")          # número do vértice e tempo do pico
hemi = "esquerdo" if vertice in janela.vertices[0] else "direito"
print(f"Pico dSPM: vértice {vertice} (hemisfério {hemi}), t = {t_pico * 1000:.0f} ms")

labels = mne.read_labels_from_annot("fsaverage", parc="aparc", subjects_dir=subjects_dir)
labels = [lb for lb in labels if "unknown" not in lb.name]
src_obj = inv["src"]
tc = mne.extract_label_time_course(stc_dspm, labels, src_obj, mode="mean_flip")   # (n_regiões, n_tempos)
mask = (stc_dspm.times >= 0) & (stc_dspm.times <= 0.1)
ranking = pd.Series(np.abs(tc[:, mask]).mean(axis=1), index=[lb.name for lb in labels]).sort_values(ascending=False)
print("Regiões com maior |dSPM| entre 0 e 100 ms:")
print(ranking.head(8).round(2))
```

??? example "Resultado obtido (execução de teste)"
    | Região (Desikan-Killiany) | \|dSPM\| médio 0–100 ms |
    |---|---:|
    | **caudalanteriorcingulate-lh** | **6,41** |
    | **caudalanteriorcingulate-rh** | **4,41** |
    | posteriorcingulate-rh | 3,33 |
    | posteriorcingulate-lh | 2,94 |
    | insula-rh | 2,33 |
    | paracentral-lh | 2,18 |

    Pico em ~51 ms após a resposta errada. O **cingulado anterior caudal** lidera o ranking, **em concordância** com a literatura sobre a origem da ERN ([Dehaene et al., 1994](https://doi.org/10.1111/j.1467-9280.1994.tb00630.x); [van Veen & Carter, 2002](https://doi.org/10.1162/08989290260045837)), mesmo com um único sujeito, 30 eletrodos e template. Ainda assim, trate a localização como **aproximada**.

## 5. Visualização

```python
import matplotlib.pyplot as plt
top = ranking.index[:4]
for nome in top:
    i = [lb.name for lb in labels].index(nome)
    plt.plot(stc_dspm.times * 1000, tc[i], label=nome)
plt.axvline(0, color="k", lw=0.8); plt.xlabel("ms (0 = resposta)"); plt.ylabel("dSPM")
plt.legend(fontsize=7); plt.title("Séries temporais por região (erro − correta)")
```

```python
# nao-executar (visualização 3D interativa: requer pyvista/pyvistaqt)
brain = stc_dspm.plot(subject="fsaverage", subjects_dir=subjects_dir, hemi="split", views=["medial", "lateral"],
                      initial_time=0.05, clim=dict(kind="percent", lims=[90, 95, 99]))
```

## 6. Comparando métodos

| Método | Uso típico | Observação |
|---|---|---|
| **dSPM** | Mapas estatísticos (normalizados pelo ruído) | Valores ~ estatística F; bom para comparar regiões |
| **sLORETA / eLORETA** | Localização com menor viés de profundidade | eLORETA: localização exata teórica (fonte única, sem ruído) |
| **MNE** | Amplitude de corrente (A·m) | Viés para fontes superficiais |
| **LCMV/DICS** | Fontes de oscilações | Requer covariância de dados; problemas com fontes correlacionadas |

## Exercícios

1. Repita com `method="sLORETA"` e compare o ranking de regiões.
2. Use `parc="aparc.a2009s"` (Destrieux) para uma parcelação mais fina.
3. Estime a fonte do **N2** (estímulo incongruente − congruente) e compare com a da ERN.

## Referências

1. Gramfort A, Luessi M, Larson E, et al. MNE software for processing MEG and EEG data. *NeuroImage*. 2014;86:446–460. [doi:10.1016/j.neuroimage.2013.10.027](https://doi.org/10.1016/j.neuroimage.2013.10.027)
2. Fischl B. FreeSurfer. *NeuroImage*. 2012;62(2):774–781. [doi:10.1016/j.neuroimage.2012.01.021](https://doi.org/10.1016/j.neuroimage.2012.01.021)
3. Dale AM, Liu AK, Fischl BR, et al. Dynamic statistical parametric mapping: combining fMRI and MEG for high-resolution imaging of cortical activity. *Neuron*. 2000;26(1):55–67. [doi:10.1016/S0896-6273(00)81138-1](https://doi.org/10.1016/S0896-6273(00)81138-1)
4. Pascual-Marqui RD. Discrete, 3D distributed, linear imaging methods of electric neuronal activity. Part 1: exact, zero error localization. *arXiv*. 2007. [arXiv:0710.3341](https://arxiv.org/abs/0710.3341)
5. Desikan RS, Ségonne F, Fischl B, et al. An automated labeling system for subdividing the human cerebral cortex on MRI scans into gyral based regions of interest. *NeuroImage*. 2006;31(3):968–980. [doi:10.1016/j.neuroimage.2006.01.021](https://doi.org/10.1016/j.neuroimage.2006.01.021)
6. Dehaene S, Posner MI, Tucker DM. Localization of a neural system for error detection and compensation. *Psychol Sci*. 1994;5(5):303–305. [doi:10.1111/j.1467-9280.1994.tb00630.x](https://doi.org/10.1111/j.1467-9280.1994.tb00630.x)
7. van Veen V, Carter CS. The timing of action-monitoring processes in the anterior cingulate cortex. *J Cogn Neurosci*. 2002;14(4):593–602. [doi:10.1162/08989290260045837](https://doi.org/10.1162/08989290260045837)
8. Michel CM, Brunet D. EEG source imaging: a practical review of the analysis steps. *Front Neurol*. 2019;10:325. [doi:10.3389/fneur.2019.00325](https://doi.org/10.3389/fneur.2019.00325)
