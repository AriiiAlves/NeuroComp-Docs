# BIDS: visão geral

!!! abstract "Resumo"
    O **BIDS** (*Brain Imaging Data Structure*) é um padrão comunitário que especifica **como organizar e descrever dados de neuroimagem e eletrofisiologia**: uma árvore de pastas previsível (`sub-<id>/ses-<id>/eeg/`), nomes de arquivo formados por **entidades chave-valor** (`sub-01_ses-1_task-rest_run-1_eeg.edf`) e **metadados legíveis** em JSON (dicionários) e TSV (tabelas). Criado para MRI ([Gorgolewski et al., 2016](https://doi.org/10.1038/sdata.2016.44)), foi estendido para **EEG** ([Pernet et al., 2019](https://doi.org/10.1038/s41597-019-0104-8)), MEG, iEEG, PET, NIRS, movimento e outros. Datasets BIDS podem ser validados automaticamente, lidos por qualquer ferramenta compatível (MNE-BIDS, EEGLAB, FieldTrip, Brainstorm) e compartilhados em repositórios como **OpenNeuro** e **NEMAR**.

## Por que usar BIDS

- **Interoperabilidade**: o mesmo dataset funciona em MNE-Python, EEGLAB, FieldTrip, Brainstorm, pipelines automatizados (MNE-BIDS-Pipeline) e APIs de busca ([EEGDash](../07-datasets/eegdash.md)).
- **Reprodutibilidade**: metadados completos (referência, filtros, equipamento, linha elétrica) ficam junto aos dados.
- **Validação automática**: o `bids-validator` detecta erros de nomenclatura e metadados ausentes.
- **FAIR**: *Findable, Accessible, Interoperable, Reusable* ([Wilkinson et al., 2016](https://doi.org/10.1038/sdata.2016.18)).
- **Exigência de repositórios** (OpenNeuro, NEMAR) e cada vez mais de agências de fomento e periódicos.

## Princípios fundamentais

### 1. Níveis de exigência (RFC 2119)

| Nível | Termo na especificação | Significado prático |
|---|---|---|
| <span class="badge req">OBRIGATÓRIO</span> | **MUST / REQUIRED** | O validador gera **erro** se faltar |
| <span class="badge rec">RECOMENDADO</span> | **SHOULD / RECOMMENDED** | O validador gera **aviso**; inclua sempre que puder |
| <span class="badge opt">OPCIONAL</span> | **MAY / OPTIONAL** | Inclua se for útil |

### 2. Arquivos de dados + *sidecars*

Cada arquivo de dados (ex.: `_eeg.edf`) é acompanhado de arquivos com o **mesmo nome-base** e sufixos/extensões diferentes:

```text
sub-01_task-rest_eeg.edf          ← dados
sub-01_task-rest_eeg.json         ← metadados do registro (sidecar)
sub-01_task-rest_channels.tsv     ← descrição dos canais
sub-01_task-rest_events.tsv       ← eventos
sub-01_electrodes.tsv             ← posições dos eletrodos
sub-01_coordsystem.json           ← sistema de coordenadas
```

### 3. Princípio de herança (*inheritance principle*)

Metadados podem ser definidos **em níveis superiores** e valem para todos os arquivos abaixo que correspondam ao nome. Um arquivo mais específico (mais profundo) **sobrescreve** chaves do mais geral.

```text
task-rest_eeg.json                         ← vale para todos os sujeitos (ex.: PowerLineFrequency: 60)
sub-01/
  sub-01_task-rest_eeg.json                ← vale para todas as sessões de sub-01
  ses-1/eeg/
    sub-01_ses-1_task-rest_eeg.json        ← mais específico: sobrescreve chaves acima
    sub-01_ses-1_task-rest_eeg.edf
```

Regras (BIDS ≥ 1.10): para cada arquivo de dados, os metadados aplicáveis são os arquivos com as **mesmas entidades ou um subconjunto delas**, em pastas no caminho até a raiz. No máximo um arquivo aplicável por nível de diretório. JSONs se **combinam** (as chaves do nível mais baixo prevalecem); TSVs **não** se combinam (vale o mais próximo).

![Princípio de herança do BIDS](../assets/figuras/heranca_bids.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Três sidecars JSON aplicáveis ao mesmo arquivo de dados, do mais geral (raiz) ao mais específico (sessão). As chaves se combinam e, quando se repetem, vale a do nível mais baixo: aqui, `SamplingFrequency` definido em `sub-01` sobrescreve o valor da raiz.
///

!!! tip "Use com moderação"
    A herança economiza duplicação, mas dificulta a leitura humana e algumas ferramentas. O MNE-BIDS grava um sidecar **por arquivo** (sem herança), o que é mais simples e seguro.

### 4. Dados brutos × derivados × fonte

| Pasta | Conteúdo | Regras |
|---|---|---|
| Raiz (`sub-*/`) | Dados **brutos** convertidos para BIDS | Devem ser fiéis à aquisição (sem filtragem/limpeza) |
| `sourcedata/` | Arquivos **originais** do fabricante (antes da conversão) | Ignorada pelo validador; livre |
| `derivatives/<pipeline>/` | **Resultados** de processamento (dados limpos, epochs, ICA, figuras, features) | Cada pipeline é um dataset BIDS-derivado com seu próprio `dataset_description.json` (`DatasetType: "derivative"`) |
| `code/` | Scripts usados para converter/processar | Recomendado |
| `stimuli/` | Estímulos apresentados | Opcional |
| `phenotype/` | Questionários e medidas fenotípicas | TSV + JSON |

### 5. Formatos de metadados

- **JSON**: chaves em *UpperCamelCase* (`SamplingFrequency`), valores tipados (número, string, objeto, lista).
- **TSV**: texto separado por **tabulação**, primeira linha com cabeçalho, colunas em *snake_case* (`participant_id`). Valores ausentes = **`n/a`**. Codificação UTF-8.
- **Unidades**: SI; tempo em **segundos**, frequência em **Hz**; para valores de canal, `units` em `_channels.tsv` (ex.: `µV`, `V`).

## Versões e evolução

- **BIDS 1.0** (2016): MRI.
- **BEP006 → BIDS 1.2.0** (2019): **EEG** ([Pernet et al., 2019](https://doi.org/10.1038/s41597-019-0104-8)); iEEG ([Holdgraf et al., 2019](https://doi.org/10.1038/s41597-019-0105-7)).
- **1.4–1.9**: HED integrado, BIDS URIs, NIRS, movimento, microscopia, PET.
- **1.10–1.11** (2024–2025): herança reformulada, EMG, fisiologia e *eye tracking*.
- **BEPs em andamento** relevantes a EEG: **BEP021** (derivados de eletrofisiologia: dados pré-processados, epochs, anotações), BEP032 (microeletrodos), modelos de análise.

As tabelas desta seção são geradas a partir do **schema oficial** (`bidsschematools`), na versão indicada no topo de cada tabela.

## Ecossistema de ferramentas

| Ferramenta | Função |
|---|---|
| **MNE-BIDS** (Python) | Ler e escrever BIDS a partir de objetos MNE; anonimização; consultas (`BIDSPath`, `find_matching_paths`) |
| **bids-validator** (Deno/Node, web) | Validação |
| **EEGLAB bids-matlab-tools** | Importar e exportar BIDS no EEGLAB |
| **FieldTrip `data2bids`** | Conversão no MATLAB |
| **PyBIDS** | Consultas a datasets BIDS (layout, entidades) |
| **MNE-BIDS-Pipeline** | Pipeline completo de M/EEG configurável sobre BIDS |
| **HED tools** | Validação e análise de anotações HED |
| **DataLad** | Versionamento e distribuição (OpenNeuro usa DataLad/git-annex) |
| **EEGDash / NEMAR** | Busca e acesso a centenas de datasets BIDS de EEG |

## Referências

1. Gorgolewski KJ, Auer T, Calhoun VD, et al. The brain imaging data structure, a format for organizing and describing outputs of neuroimaging experiments. *Sci Data*. 2016;3:160044. [doi:10.1038/sdata.2016.44](https://doi.org/10.1038/sdata.2016.44)
2. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
3. Holdgraf C, Appelhoff S, Bickel S, et al. iEEG-BIDS, extending the Brain Imaging Data Structure specification to human intracranial electrophysiology. *Sci Data*. 2019;6:102. [doi:10.1038/s41597-019-0105-7](https://doi.org/10.1038/s41597-019-0105-7)
4. Niso G, Gorgolewski KJ, Bock E, et al. MEG-BIDS, the brain imaging data structure extended to magnetoencephalography. *Sci Data*. 2018;5:180110. [doi:10.1038/sdata.2018.110](https://doi.org/10.1038/sdata.2018.110)
5. Appelhoff S, Sanderson M, Brooks TL, et al. MNE-BIDS: organizing electrophysiological data into the BIDS format and facilitating their analysis. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
6. Poldrack RA, Markiewicz CJ, Appelhoff S, et al. The past, present, and future of the brain imaging data structure (BIDS). *Imaging Neurosci*. 2024;2:1–19. [doi:10.1162/imag_a_00103](https://doi.org/10.1162/imag_a_00103)
7. Wilkinson MD, Dumontier M, Aalbersberg IJ, et al. The FAIR Guiding Principles for scientific data management and stewardship. *Sci Data*. 2016;3:160018. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
8. BIDS Specification. *Common principles*. [bids-specification.readthedocs.io/en/stable/common-principles.html](https://bids-specification.readthedocs.io/en/stable/common-principles.html)
9. Bradner S. *Key words for use in RFCs to Indicate Requirement Levels* (RFC 2119). IETF; 1997. [rfc-editor.org/rfc/rfc2119](https://www.rfc-editor.org/rfc/rfc2119)
