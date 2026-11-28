# BIDS: arquivos de nível raiz e de sujeito/sessão

!!! abstract "Resumo"
    Na raiz do dataset ficam: **`dataset_description.json`** (obrigatório: nome, versão BIDS, autores, licença…), **`README`** (descrição livre do estudo), **`CHANGES`** (histórico de versões), **`LICENSE`**, **`participants.tsv`** (uma linha por sujeito, com idade, sexo, grupo, lateralidade…) e **`participants.json`** (dicionário que define cada coluna). Por sujeito e sessão, `sessions.tsv` e `scans.tsv` registram datas e informações por visita e por arquivo.

## `dataset_description.json`

```json
{
  "Name": "Oddball auditivo em adultos saudáveis e pacientes com esquizofrenia",
  "BIDSVersion": "1.11.0",
  "DatasetType": "raw",
  "License": "CC0",
  "Authors": ["Silva, Ana", "Souza, Bruno"],
  "Acknowledgements": "Agradecemos aos participantes e à equipe técnica.",
  "HowToAcknowledge": "Cite Silva et al. (2026), doi:10.xxxx/xxxxx",
  "Funding": ["FAPESP 2024/00000-0", "CNPq 000000/2024-0"],
  "EthicsApprovals": ["CEP/Instituição, CAAE 00000000.0.0000.0000"],
  "ReferencesAndLinks": ["https://doi.org/10.xxxx/artigo"],
  "DatasetDOI": "doi:10.18112/openneuro.ds00xxxx.v1.0.0",
  "HEDVersion": "8.3.0",
  "Keywords": ["EEG", "oddball", "MMN", "P300", "schizophrenia"],
  "GeneratedBy": [{"Name": "MNE-BIDS", "Version": "0.20"}],
  "SourceDatasets": [{"URL": "file://sourcedata"}]
}
```

Tabela completa (gerada do schema oficial):

--8<-- "eeg/_gerado/bids_dataset_description.md"

!!! tip "Licença"
    Para dados abertos, **CC0** é a mais comum (exigida pelo OpenNeuro) e maximiza reuso. Alternativas: CC-BY-4.0 (exige atribuição), PDDL, ODbL. Verifique compatibilidade com o consentimento dos participantes e com a LGPD (ver [Compartilhamento](compartilhamento.md)).

## `README`

Texto livre (Markdown recomendado: `README.md`) com: objetivo do estudo, população e critérios de inclusão, paradigma (com imagens/estímulos), equipamento e touca, protocolo de coleta, problemas conhecidos (sujeitos/sessões com dados ruins), como citar, contato. Datasets sem README são difíceis de reutilizar.

## `CHANGES`

Histórico de versões no formato CPAN Changelog:

```text
1.0.1 2026-11-20
  - Corrigida a frequência de linha (PowerLineFrequency) de 50 para 60 Hz.
  - Adicionado HED em task-oddball_events.json.

1.0.0 2026-10-01
  - Versão inicial.
```

## `participants.tsv` e `participants.json`

```text
participant_id	age	sex	handedness	group	medication
sub-01	34	F	R	control	n/a
sub-02	29	M	R	patient	risperidone
sub-03	41	F	L	patient	clozapine
```

```json
{
  "age": {"Description": "Idade na data da primeira sessão", "Units": "year"},
  "sex": {"Description": "Sexo biológico", "Levels": {"F": "feminino", "M": "masculino", "O": "outro"}},
  "handedness": {"Description": "Lateralidade (Edinburgh)", "Levels": {"R": "destro", "L": "canhoto", "A": "ambidestro"}},
  "group": {"Description": "Grupo experimental", "Levels": {"control": "controle saudável", "patient": "paciente"}},
  "medication": {"Description": "Antipsicótico em uso no dia do registro"}
}
```

Colunas definidas pelo schema:

--8<-- "eeg/_gerado/bids_participants.md"

!!! danger "Privacidade"
    `participant_id` deve ser um **pseudônimo** (nunca nome, iniciais, prontuário ou CPF). Datas de nascimento e de exame são identificáveis: prefira **idade** (em anos, com casas decimais se necessário) e desloque datas (*date shifting*). Idades > 89 anos são agrupadas em algumas legislações (HIPAA).

## `sessions.tsv` (por sujeito)

Arquivo `sub-<label>/sub-<label>_sessions.tsv`:

```text
session_id	acq_time	age	condition
ses-pre	2026-03-01T09:30:00	34.2	baseline
ses-post	2026-06-01T09:45:00	34.5	after_treatment
```

--8<-- "eeg/_gerado/bids_sessions.md"

## `scans.tsv` (por sujeito/sessão)

Arquivo `sub-<label>[/ses-<label>]/sub-<label>[_ses-<label>]_scans.tsv`, uma linha por arquivo de dados:

```text
filename	acq_time
eeg/sub-01_ses-01_task-oddball_run-1_eeg.vhdr	2026-03-01T09:42:13
eeg/sub-01_ses-01_task-rest_acq-eyesclosed_eeg.vhdr	2026-03-01T10:15:02
```

--8<-- "eeg/_gerado/bids_scans.md"

## `.bidsignore`

Lista de padrões (sintaxe .gitignore) de arquivos que o validador deve ignorar, por exemplo `extra_data/` e `*_notes.txt`.

## Referências

1. BIDS Specification. *Modality agnostic files*. [bids-specification.readthedocs.io/en/stable/modality-agnostic-files.html](https://bids-specification.readthedocs.io/en/stable/modality-agnostic-files.html)
2. Gorgolewski KJ, Auer T, Calhoun VD, et al. The brain imaging data structure. *Sci Data*. 2016;3:160044. [doi:10.1038/sdata.2016.44](https://doi.org/10.1038/sdata.2016.44)
3. Creative Commons. *CC0 1.0 Universal*. [creativecommons.org/publicdomain/zero/1.0](https://creativecommons.org/publicdomain/zero/1.0/)
4. CPAN::Changes::Spec. [metacpan.org/pod/CPAN::Changes::Spec](https://metacpan.org/pod/CPAN::Changes::Spec)
