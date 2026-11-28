# OpenNeuro, NEMAR e DataLad

!!! abstract "Resumo"
    **OpenNeuro** é o maior repositório aberto de dados BIDS (MRI, EEG, MEG, iEEG, PET), com licença **CC0**, versões imutáveis com **DOI** e distribuição por **HTTPS/S3** e **DataLad**. O **NEMAR** espelha os datasets de M/EEG/iEEG do OpenNeuro (e publica datasets próprios, prefixo `nm`), acrescenta metadados, visualizações e **computação gratuita em HPC** (SDSC). Formas de baixar: **site** (navegador), **openneuro-py** (Python), **openneuro-cli** (Node), **DataLad** (git-annex, download parcial e versionado), **AWS CLI** (bucket S3 público) e **EEGDash** (busca por metadados e download por registro).

## Identificadores

| Prefixo | Origem | Exemplo |
|---|---|---|
| `ds00xxxx` | OpenNeuro | `ds002718` (Face processing EEG, Wakeman & Henson) |
| `on00xxxx` | Espelho NEMAR de um dataset do OpenNeuro | `on002718` |
| `nm00xxxx` | Dataset publicado diretamente no NEMAR | `nm000189` (BNCI 2015-003) |

DOI de versão: `10.18112/openneuro.ds002718.v1.1.0`. DOI NEMAR: `10.82901/nemar.nm000189`.

## Baixar com openneuro-py

```python
# nao-executar (download real; escolha arquivos com include para baixar pouco)
import openneuro
openneuro.download(dataset="ds002718", target_dir="ds002718",
                   include=["sub-002/*", "participants.tsv", "dataset_description.json", "task-*_events.json"])
# Fonte alternativa (espelho NEMAR): source="nemar"
```

## DataLad: download parcial e versionado

```bash
pip install datalad            # requer git e git-annex
datalad clone https://github.com/OpenNeuroDatasets/ds002718.git
cd ds002718
datalad get sub-002/eeg/       # baixa só o que precisar (arquivos grandes ficam como "ponteiros")
datalad drop sub-002/eeg/      # libera espaço mantendo a capacidade de baixar de novo
git log --oneline              # histórico de versões (tags = versões publicadas)
```

## S3 público (AWS CLI)

```bash
aws s3 ls --no-sign-request s3://openneuro.org/ds002718/
aws s3 sync --no-sign-request s3://openneuro.org/ds002718/sub-002 ./ds002718/sub-002
```

## API GraphQL do OpenNeuro

Útil para buscar datasets por modalidade e obter metadados programaticamente (endpoint `https://openneuro.org/crn/graphql`):

```python
# nao-executar (consulta à API pública)
import requests
consulta = """
query { dataset(id: "ds002718") {
          id
          latestSnapshot { tag description { Name Authors License } summary { modalities subjects tasks size } }
        } }"""
r = requests.post("https://openneuro.org/crn/graphql", json={"query": consulta}, timeout=30)
print(r.json())
```

Para **buscas por metadados entre muitos datasets de EEG**, o [EEGDash](eegdash.md) é mais prático: os metadados de cada registro já estão indexados.

## NEMAR

- Portal: [nemar.org](https://nemar.org). Lista datasets M/EEG/iEEG com visualizações (espectros, topografias, ERPs precomputados) e metadados.
- **NSG (Neuroscience Gateway)**: execução gratuita de pipelines EEGLAB/MNE em supercomputadores com acesso direto aos dados do NEMAR.
- Integração com HED (eventos anotados) e com o EEGDash.

## Publicando no OpenNeuro

1. Converta para BIDS e **valide** (sem erros).
2. Crie uma conta (ORCID/Google) e faça upload pelo site ou `openneuro-cli`/DataLad.
3. Revise README, licença (CC0), autores e financiamento.
4. Crie um **snapshot** (versão com DOI). Os dados podem ficar privados por um período antes da publicação.

## Referências

1. Markiewicz CJ, Gorgolewski KJ, Feingold F, et al. The OpenNeuro resource for sharing of neuroscience data. *eLife*. 2021;10:e71774. [doi:10.7554/eLife.71774](https://doi.org/10.7554/eLife.71774)
2. Delorme A, Truong D, Youn C, et al. NEMAR: an open access data, tools and compute resource operating on neuroelectromagnetic data. *Database*. 2022;2022:baac096. [doi:10.1093/database/baac096](https://doi.org/10.1093/database/baac096)
3. Halchenko YO, Meyer K, Poldrack B, et al. DataLad: distributed system for joint management of code, data, and their relationship. *J Open Source Softw*. 2021;6(63):3262. [doi:10.21105/joss.03262](https://doi.org/10.21105/joss.03262)
4. Wakeman DG, Henson RN. A multi-subject, multi-modal human neuroimaging dataset. *Sci Data*. 2015;2:150001. [doi:10.1038/sdata.2015.1](https://doi.org/10.1038/sdata.2015.1)
5. openneuro-py. [github.com/hoechenberger/openneuro-py](https://github.com/hoechenberger/openneuro-py)
6. Neuroscience Gateway (NSG). [nsgportal.org](https://www.nsgportal.org)
