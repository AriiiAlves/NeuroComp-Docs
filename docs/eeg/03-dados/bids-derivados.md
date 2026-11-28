# BIDS: derivados (*derivatives*)

!!! abstract "Resumo"
    Tudo que resulta de processamento (dados filtrados, re-referenciados ou limpos por ICA, **epochs**, ERPs médios, espectros, decomposições ICA, anotações de artefatos, features, modelos, relatórios) vai para **`derivatives/<nome-do-pipeline>/`**. Cada pasta de pipeline é ela mesma um **dataset BIDS derivado**, com seu `dataset_description.json` (`"DatasetType": "derivative"` e `GeneratedBy` obrigatório) e a mesma estrutura `sub-*/ses-*/eeg/`. Os arquivos usam a entidade **`desc-<rótulo>`** para diferenciar versões (`desc-preproc`, `desc-clean`, `desc-epo`). A extensão específica para derivados de eletrofisiologia é a **BEP021** (em desenvolvimento).

## Estrutura

```text
meu_estudo/
├── dataset_description.json            (raw)
├── sub-01/eeg/sub-01_task-oddball_eeg.vhdr
└── derivatives/
    ├── mne-bids-pipeline/
    │   ├── dataset_description.json     ← DatasetType: derivative; GeneratedBy
    │   └── sub-01/eeg/
    │       ├── sub-01_task-oddball_proc-filt_raw.fif
    │       ├── sub-01_task-oddball_proc-ica_epo.fif
    │       ├── sub-01_task-oddball_ica.fif
    │       ├── sub-01_task-oddball_ave.fif
    │       └── sub-01_task-oddball_report.html
    └── annotations-expert/
        ├── dataset_description.json
        └── sub-01/eeg/
            ├── sub-01_task-oddball_desc-artifacts_events.tsv
            └── sub-01_task-oddball_desc-artifacts_events.json
```

### `dataset_description.json` de um derivado

```json
{
  "Name": "Pré-processamento MNE do estudo Oddball",
  "BIDSVersion": "1.11.0",
  "DatasetType": "derivative",
  "GeneratedBy": [
    {
      "Name": "mne-bids-pipeline",
      "Version": "1.9.0",
      "CodeURL": "https://github.com/mne-tools/mne-bids-pipeline",
      "Description": "Filtro 0,1–40 Hz, referência média, ICA (picard) + ICLabel, autoreject local"
    }
  ],
  "SourceDatasets": [{"DOI": "doi:10.18112/openneuro.ds00xxxx.v1.0.0", "Version": "1.0.0"}]
}
```

## Entidade `desc` e boas práticas

- `desc-<rótulo>` identifica a **variante** do arquivo: `desc-preproc_eeg`, `desc-clean_eeg`, `desc-ica_components`.
- Sidecar JSON do derivado: inclua `Sources` (arquivo(s) de origem como BIDS URI, ex.: `bids:raw:sub-01/eeg/sub-01_task-oddball_eeg.vhdr`) e descreva os parâmetros (`SoftwareFilters` atualizados, referência nova, canais interpolados).
- Formatos: o BIDS não restringe o formato dos derivados de EEG. FIF, `.set`, `.edf` e `.tsv` são comuns. HDF5/NetCDF servem para arrays (TFR, features).

## BEP021: derivados de eletrofisiologia (proposta)

Propõe padronizar:

| Item | Proposta |
|---|---|
| Dados pré-processados | Mesmo formato do bruto + sidecar com histórico de processamento |
| **Epochs** | Arquivos `_epo` com eventos por epoch, janelas (`tmin`, `tmax`), *baseline*, critérios de rejeição |
| **Anotações** | `_annotations.tsv`/`.json` para marcar segmentos (artefato, sono, crise), com *annotator* e confiança |
| Médias (ERP) | Arquivos de média por condição com número de ensaios |
| Decomposições | Matrizes ICA (mistura/desmistura), rótulos dos componentes, componentes removidos |
| Canais | `_channels.tsv` atualizado com `status` e motivo da interpolação |

Acompanhe em [bids.neuroimaging.io/bep021](https://bids.neuroimaging.io/bep021). Enquanto não for aprovada, documente tudo no README e nos JSONs do derivado.

## Gerando derivados com MNE-BIDS

```python
from mne_bids import BIDSPath, make_dataset_description

deriv_root = "meu_estudo/derivatives/meu-pipeline"
make_dataset_description(path=deriv_root, name="Meu pipeline", dataset_type="derivative",
                         generated_by=[{"Name": "meu-pipeline", "Version": "0.1"}],
                         overwrite=True)

bp_out = BIDSPath(subject="01", task="oddball", datatype="eeg", root=deriv_root,
                  description="clean", suffix="eeg", extension=".fif", check=False)
bp_out.mkdir()
raw_limpo.save(bp_out.fpath, overwrite=True)

bp_epo = bp_out.copy().update(description=None, suffix="epo")
epochs.save(bp_epo.fpath, overwrite=True)
```

O **MNE-BIDS-Pipeline** cria a estrutura de derivados automaticamente, com relatório HTML por sujeito. Veja [Pipelines padronizados](../06-preprocessamento/pipelines.md).

## Referências

1. BIDS Specification. *Derivatives: common data types and metadata*. [bids-specification.readthedocs.io/en/stable/derivatives/introduction.html](https://bids-specification.readthedocs.io/en/stable/derivatives/introduction.html)
2. BIDS Extension Proposal 021 (BEP021): *Electrophysiology derivatives*. [bids.neuroimaging.io/extensions/beps/bep_021.html](https://bids.neuroimaging.io/extensions/beps/bep_021.html)
3. Appelhoff S, Sanderson M, Brooks TL, et al. MNE-BIDS. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
4. MNE-BIDS-Pipeline. [mne.tools/mne-bids-pipeline](https://mne.tools/mne-bids-pipeline/)
