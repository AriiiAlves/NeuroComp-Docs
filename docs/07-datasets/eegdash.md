# EEGDash: visão geral

!!! abstract "Resumo"
    **EEGDash** é uma biblioteca Python (projeto da UCSD/SCCN e colaboradores, integrada ao **NEMAR** e ao **OpenNeuro**) que oferece **busca por metadados** e **acesso sob demanda** a centenas de datasets de EEG (e MEG/iEEG) em formato BIDS. Em vez de baixar datasets inteiros para descobrir o que contêm, você **consulta um banco de metadados** (por dataset, sujeito, tarefa, sessão, taxa de amostragem, número de canais…) e baixa **apenas os registros necessários**, recebendo-os como objetos do **Braindecode/MNE** prontos para janelamento e treino. Também traz um módulo de **extração de features** e utilitários do **desafio EEG 2025 (NeurIPS)** sobre o Healthy Brain Network.

## Números (consulta ao vivo à API em nov/2026)

| Item | Valor |
|---|---:|
| Datasets indexados | **954** (857 com EEG) |
| Registros (arquivos de dados) | **307.925** |
| Volume total de EEG | **~63 TB** |
| Fontes | NEMAR (920), OpenNeuro (34) |

Os números mudam com o tempo. Obtenha os atuais com `EEGDash().count({})` e `EEGDash().find_datasets({}, limit=1000)`.

## Arquitetura

```mermaid
flowchart LR
    subgraph Fontes["Repositórios BIDS"]
      ON["OpenNeuro<br/>(S3: openneuro.org)"]
      NE["NEMAR<br/>(data.nemar.org / S3)"]
    end
    ING["Ingestão<br/>lê sidecars BIDS, participants.tsv,<br/>calcula metadados"] --> DB["Banco de metadados<br/>(API REST: data.eegdash.org)"]
    ON --> ING
    NE --> ING
    U["Usuário: EEGDash().find(...)"] --> DB
    DB --> REC["Registros (dicts)<br/>dataset, subject, task, sfreq,<br/>nchans, ntimes, bids_relpath, storage..."]
    REC --> DS["EEGDashDataset<br/>(braindecode.BaseConcatDataset)"]
    DS -- "download sob demanda (cache_dir)" --> ON
    DS -- "" --> NE
    DS --> BD["Braindecode: preprocess,<br/>create_windows_*, modelos"]
    DS --> MNE["MNE: raw = ds.datasets[i].raw"]
```

## Metadados disponíveis por registro

Cada registro (um arquivo de EEG) traz campos extraídos do BIDS, por exemplo:

| Campo | Exemplo | Uso em consultas |
|---|---|---|
| `dataset` | `"ds002718"` / `"nm000189"` | ✓ |
| `subject`, `session`, `run`, `task` | `"012"`, `"1"`, `"1"`, `"RestingState"` | ✓ |
| `modality` / `datatype` | `"eeg"` | ✓ |
| `sampling_frequency` | `250.0` | ✓ |
| `nchans`, `ntimes` | `64`, `743250` | ✓ |
| `data_name` | `"ds002718_sub-012_task-FaceRecognition_eeg.set"` | ✓ |
| `bids_relpath`, `storage` | caminho e backend (S3) | — |
| `ch_names`, `eeg_reference`, `eeg_placement_scheme`, `power_line_frequency`, `cap_manufacturer`, `recording_duration`, `software_filters` | do `_eeg.json` | via filtragem no cliente |
| Campos de `participants.tsv` (idade, sexo, diagnóstico…) | — | via `description_fields`/`target_name` |

Campos aceitos como filtro na construção de `EEGDashDataset` (`ALLOWED_QUERY_FIELDS`): `dataset`, `subject`, `task`, `session`, `run`, `modality`, `sampling_frequency`, `nchans`, `ntimes`, `data_name`. Consultas MongoDB completas (`$in`, `$gte`, `$regex`…) são aceitas no `query`.

## Metadados por dataset

`EEGDash().get_dataset("nm000189")` devolve: nome, autores, DOI do dataset e do artigo associado, licença, tarefas, número de arquivos, tamanho, duração total, contagens de canais e taxas de amostragem, demografia (quando disponível) e **etiquetas** de patologia, modalidade de estímulo e tipo de tarefa.

## Desafio EEG 2025 (NeurIPS) e HBN

O **EEG Foundation Challenge 2025** usou o EEG de alta densidade (128 canais) do **Healthy Brain Network** (milhares de crianças e adolescentes, com várias tarefas e avaliações psiquiátricas), distribuído em **releases** R1–R11 no OpenNeuro (ds005505–ds005516). Desafios: **(1)** transferência entre tarefas (prever tempo de reação a partir do EEG) e **(2)** predição de **fatores psicopatológicos** (p-factor, internalizante, externalizante, atenção). O EEGDash traz `EEGChallengeDataset(release="R1", mini=True, cache_dir=...)` e utilitários em `eegdash.hbn`.

## Quando usar o EEGDash

- **Descoberta**: encontrar datasets com uma tarefa, população, montagem ou taxa específica.
- **Treino em larga escala** e *foundation models*: combinar muitos datasets BIDS com pipeline único.
- **Reprodutibilidade**: o mesmo código baixa exatamente os mesmos registros (`dataset` + filtros).
- **Ensino**: acesso a dados reais sem passar por downloads manuais.

!!! warning "Atenção às licenças"
    Cada dataset tem sua licença (CC0, CC-BY, CC-BY-NC-ND…). Verifique `get_dataset(...)["license"]` antes de redistribuir ou usar comercialmente, e **cite** o dataset (DOI) e o artigo original.

## Referências

1. EEGDash. *Documentação e código-fonte*. [github.com/eegdash/EEGDash](https://github.com/eegdash/EEGDash) · [eegdash.org](https://eegdash.org)
2. Delorme A, Truong D, Youn C, et al. NEMAR: an open access data, tools and compute resource operating on neuroelectromagnetic data. *Database*. 2022;2022:baac096. [doi:10.1093/database/baac096](https://doi.org/10.1093/database/baac096)
3. Markiewicz CJ, Gorgolewski KJ, Feingold F, et al. The OpenNeuro resource for sharing of neuroscience data. *eLife*. 2021;10:e71774. [doi:10.7554/eLife.71774](https://doi.org/10.7554/eLife.71774)
4. Alexander LM, Escalera J, Ai L, et al. An open resource for transdiagnostic research in pediatric mental health and learning disorders. *Sci Data*. 2017;4:170181. [doi:10.1038/sdata.2017.181](https://doi.org/10.1038/sdata.2017.181)
5. EEG 2025 Foundation Challenge (NeurIPS 2025 Competition Track). [eeg2025.github.io](https://eeg2025.github.io/)
6. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
