# 7. Busca e acesso a datasets de EEG

!!! abstract "Resumo da seção"
    Há hoje **milhares de datasets públicos de EEG**: OpenNeuro/NEMAR (BIDS), PhysioNet, TUH, BNCI Horizon, Zenodo/OSF e outros. Encontrar, baixar e harmonizar esses dados manualmente é trabalhoso. Ferramentas que ajudam:

    - **EEGDash**: API de busca sobre os **metadados de ~950 datasets** (OpenNeuro + NEMAR; ~300 mil registros; ~63 TB de EEG), com download sob demanda e integração direta com **Braindecode** (`EEGDashDataset` é um `BaseConcatDataset`).
    - **MOABB**: datasets de **BCI** (imagética motora, P300, SSVEP, c-VEP) com paradigmas e avaliação padronizados.
    - **openneuro-py** / **DataLad**: download de datasets específicos do OpenNeuro.
    - Leitores do **MNE** e do **Braindecode** para PhysioNet (EEGBCI, Sleep-EDF), TUH, CHB-MIT e outros.

## Qual ferramenta usar

```mermaid
flowchart TD
    A{"O que você procura?"} -->|"Descobrir datasets por tarefa,<br/>população, nº de sujeitos, canais"| B["EEGDash<br/>(search_datasets / find)"]
    A -->|"BCI: MI, P300, SSVEP<br/>com benchmark"| C["MOABB"]
    A -->|"Um dataset específico do OpenNeuro"| D["openneuro-py / DataLad / EEGDash"]
    A -->|"Corpus clínico grande<br/>(normal/anormal, crises)"| E["TUH (cadastro) / CHB-MIT / Siena (PhysioNet)"]
    A -->|"Sono"| F["Sleep-EDF (MNE/Braindecode), NSRR (cadastro)"]
    B --> G["EEGDashDataset → Braindecode<br/>(janelas, modelos)"]
    C --> G
```

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [EEGDash: visão geral](eegdash.md) | O que é, arquitetura, campos de metadados, desafio EEG 2025 |
| [EEGDash: referência e tutorial](eegdash-referencia.md) | API completa (`EEGDash`, `EEGDashDataset`, `EEGChallengeDataset`, features) e tutorial executável |
| [MOABB](moabb.md) | Datasets, paradigmas e avaliação de BCI |
| [OpenNeuro, NEMAR e DataLad](openneuro.md) | Download, versões, API GraphQL, S3 |
| [Outros repositórios](outros-repositorios.md) | PhysioNet, TUH, NSRR, BNCI Horizon, Zenodo, OSF |
| [Catálogo de datasets](catalogo.md) | Datasets de referência por aplicação (clínica, cognição, BCI, sono, desenvolvimento) |

## Referências

1. Markiewicz CJ, Gorgolewski KJ, Feingold F, et al. The OpenNeuro resource for sharing of neuroscience data. *eLife*. 2021;10:e71774. [doi:10.7554/eLife.71774](https://doi.org/10.7554/eLife.71774)
2. Delorme A, Truong D, Youn C, et al. NEMAR: an open access data, tools and compute resource operating on neuroelectromagnetic data. *Database*. 2022;2022:baac096. [doi:10.1093/database/baac096](https://doi.org/10.1093/database/baac096)
3. Jayaram V, Barachant A. MOABB: trustworthy algorithm benchmarking for BCIs. *J Neural Eng*. 2018;15(6):066011. [doi:10.1088/1741-2552/aadea0](https://doi.org/10.1088/1741-2552/aadea0)
4. EEGDash. [github.com/eegdash/EEGDash](https://github.com/eegdash/EEGDash)
