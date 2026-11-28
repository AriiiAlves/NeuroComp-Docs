# BIDS: hierarquia de pastas e nomes de arquivos

!!! abstract "Resumo"
    Um dataset BIDS de EEG tem **arquivos de nível raiz** (descrição, participantes, README) e uma pasta por **sujeito** (`sub-<label>`), opcionalmente subdividida em **sessões** (`ses-<label>`), contendo a pasta do **tipo de dado** (`eeg/`). Os nomes de arquivo são sequências de **entidades** `chave-valor` separadas por `_`, numa **ordem fixa**, terminando com um **sufixo** (`_eeg`, `_channels`, `_events`…) e uma **extensão**. Rótulos (*labels*) são alfanuméricos, sem `_`, `-` ou espaços.

## Árvore completa de exemplo

```text
meu_estudo/                                   ← raiz do dataset
├── dataset_description.json                  ← OBRIGATÓRIO
├── README.md                                 ← RECOMENDADO (README, README.md ou README.rst)
├── CHANGES                                   ← RECOMENDADO (histórico de versões)
├── LICENSE                                   ← RECOMENDADO
├── participants.tsv                          ← RECOMENDADO
├── participants.json                         ← RECOMENDADO (dicionário de colunas)
├── task-oddball_events.json                  ← opcional (herdado por todos)
├── .bidsignore                               ← opcional
├── code/                                     ← scripts de conversão/análise
├── sourcedata/                               ← dados originais do fabricante
├── stimuli/                                  ← estímulos
├── phenotype/                                ← questionários
├── derivatives/
│   └── mne-preproc/                          ← um dataset derivado por pipeline
│       ├── dataset_description.json
│       └── sub-01/ses-01/eeg/
│           └── sub-01_ses-01_task-oddball_desc-clean_eeg.fif
├── sub-01/
│   ├── sub-01_sessions.tsv                   ← opcional (info por sessão)
│   ├── ses-01/
│   │   ├── sub-01_ses-01_scans.tsv           ← opcional (data/hora de cada arquivo)
│   │   ├── anat/
│   │   │   └── sub-01_ses-01_T1w.nii.gz      ← MRI (para fontes)
│   │   └── eeg/
│   │       ├── sub-01_ses-01_task-oddball_run-1_eeg.vhdr
│   │       ├── sub-01_ses-01_task-oddball_run-1_eeg.vmrk
│   │       ├── sub-01_ses-01_task-oddball_run-1_eeg.eeg
│   │       ├── sub-01_ses-01_task-oddball_run-1_eeg.json
│   │       ├── sub-01_ses-01_task-oddball_run-1_channels.tsv
│   │       ├── sub-01_ses-01_task-oddball_run-1_events.tsv
│   │       ├── sub-01_ses-01_task-oddball_run-1_events.json
│   │       ├── sub-01_ses-01_task-rest_acq-eyesclosed_eeg.vhdr
│   │       ├── …
│   │       ├── sub-01_ses-01_space-CapTrak_electrodes.tsv
│   │       └── sub-01_ses-01_space-CapTrak_coordsystem.json
│   └── ses-02/ …
└── sub-02/ …
```

## Entidades

Formato: `<chave>-<rótulo>`. A **ordem** é definida pela especificação e deve ser respeitada.

| Ordem | Entidade | Chave | Formato do valor | Uso em EEG |
|---:|---|---|---|---|
| 1 | Subject | `sub` | label | **Obrigatória** em todos os arquivos de sujeito |
| 2 | Session | `ses` | label | Sessões longitudinais (pré/pós, visitas) |
| 3 | Task | `task` | label | **Obrigatória** para `_eeg`, `_channels`, `_events`. Ex.: `rest`, `oddball`, `sleep`, `MI` |
| 4 | Acquisition | `acq` | label | Variações de aquisição da mesma tarefa (ex.: `eyesclosed`, `highdensity`) |
| 5 | Run | `run` | **índice** (inteiro) | Repetições idênticas na mesma sessão |
| 6 | Processing | `proc` | label | Processamento feito pelo equipamento (raro em EEG) |
| 7 | Space | `space` | label | Sistema de coordenadas (`_electrodes`, `_coordsystem`): `CapTrak`, `EEGLAB`, `fsaverage`… |
| 8 | Split | `split` | índice | Arquivo grande dividido em partes |
| 9 | Recording | `recording` | label | Fluxos fisiológicos contínuos diferentes |
| 10 | Description | `desc` | label | **Derivados**: `desc-clean`, `desc-preproc`, `desc-epo` |

Tabela gerada do schema oficial com as entidades permitidas para cada arquivo de EEG:

--8<-- "eeg/_gerado/bids_entidades_eeg.md"

!!! warning "Erros de nomenclatura frequentes"
    - `sub-01_rest_eeg.edf`: falta `task-`. Correto: `sub-01_task-rest_eeg.edf`.
    - `sub_01`, `task-resting_state`: `_` e `-` são proibidos dentro de rótulos. Use `sub-01`, `task-restingstate`.
    - Ordem trocada: `sub-01_task-rest_ses-1_eeg.edf`. Correto: `sub-01_ses-1_task-rest_eeg.edf`.
    - `ses-` no nome do arquivo sem a pasta `ses-*/` (ou o contrário).
    - `run-a`: `run` deve ser inteiro (`run-1`, `run-01`).
    - Espaços, acentos ou letras maiúsculas inconsistentes: prefira ASCII alfanumérico.

## Sufixos e extensões de EEG

| Sufixo | Extensões | Conteúdo | Nível |
|---|---|---|---|
| `_eeg` | `.edf`, `.bdf`, `.vhdr`+`.vmrk`+`.eeg`, `.set`(+`.fdt`) | Dados | <span class="badge req">OBRIGATÓRIO</span> |
| `_eeg` | `.json` | Sidecar do registro | <span class="badge req">OBRIGATÓRIO</span> |
| `_channels` | `.tsv` (+ `.json` opcional) | Canais | <span class="badge rec">RECOMENDADO</span> |
| `_events` | `.tsv` (+ `.json`) | Eventos | <span class="badge rec">RECOMENDADO</span> (obrigatório se houver tarefa com eventos) |
| `_electrodes` | `.tsv` (+ `.json`) | Posições | <span class="badge opt">OPCIONAL</span> (obrigatório se houver `_coordsystem`) |
| `_coordsystem` | `.json` | Sistema de coordenadas | Obrigatório se houver `_electrodes` |
| `_photo` | `.jpg`, `.png`, `.tif` | Foto da touca/eletrodos | Opcional |
| `_physio` / `_stim` | `.tsv.gz` + `.json` | Fisiologia contínua / estímulos contínuos | Opcional |
| `_scans` | `.tsv` | Lista de arquivos com data/hora de aquisição | Opcional |
| `_sessions` | `.tsv` | Lista de sessões do sujeito | Opcional |

## Navegando programaticamente

```python
from mne_bids import BIDSPath, find_matching_paths, get_entity_vals, print_dir_tree

root = "meu_estudo"
print_dir_tree(root, max_depth=4)

print(get_entity_vals(root, "subject"))     # ['01', '02', ...]
print(get_entity_vals(root, "task"))        # ['oddball', 'rest']

# Todos os arquivos de EEG bruto da tarefa oddball
paths = find_matching_paths(root, tasks="oddball", datatypes="eeg",
                            suffixes="eeg", extensions=".vhdr")

# Construir um caminho específico
bp = BIDSPath(subject="01", session="01", task="oddball", run=1,
              datatype="eeg", suffix="eeg", extension=".vhdr", root=root)
print(bp.fpath)      # caminho completo
print(bp.basename)   # sub-01_ses-01_task-oddball_run-1_eeg.vhdr
```

## Referências

1. BIDS Specification. *Common principles: entities, file name structure*. [bids-specification.readthedocs.io](https://bids-specification.readthedocs.io/en/stable/common-principles.html#entities)
2. BIDS Specification. *Appendix: Entity table*. [bids-specification.readthedocs.io/en/stable/appendices/entity-table.html](https://bids-specification.readthedocs.io/en/stable/appendices/entity-table.html)
3. BIDS Specification. *Electroencephalography*. [bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html)
4. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
5. Appelhoff S, Sanderson M, Brooks TL, et al. MNE-BIDS: organizing electrophysiological data into the BIDS format and facilitating their analysis. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
