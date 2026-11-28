# BIDS: referência completa gerada do schema oficial

!!! abstract "Sobre esta página"
    Todas as tabelas abaixo foram **geradas automaticamente** a partir do **schema oficial do BIDS** (pacote `bidsschematools`, mantido pelo projeto BIDS) pelo script `scripts/gerar_tabelas.py`. As descrições estão **no original em inglês** para preservar a precisão normativa. Para atualizar para uma nova versão do BIDS: `pip install -U bidsschematools && python scripts/gerar_tabelas.py`.

## Entidades válidas por arquivo de EEG

--8<-- "eeg/_gerado/bids_entidades_eeg.md"

## `dataset_description.json`

--8<-- "eeg/_gerado/bids_dataset_description.md"

## `*_eeg.json`

--8<-- "eeg/_gerado/bids_eeg_json.md"

## `*_channels.tsv`

--8<-- "eeg/_gerado/bids_channels.md"

### Tipos de canal

--8<-- "eeg/_gerado/bids_tipos_canal.md"

## `*_electrodes.tsv`

--8<-- "eeg/_gerado/bids_electrodes.md"

## `*_coordsystem.json`

--8<-- "eeg/_gerado/bids_coordsystem.md"

### Sistemas de coordenadas

--8<-- "eeg/_gerado/bids_coord_sistemas.md"

## `*_events.tsv`

--8<-- "eeg/_gerado/bids_events.md"

## `participants.tsv`

--8<-- "eeg/_gerado/bids_participants.md"

## `sessions.tsv`

--8<-- "eeg/_gerado/bids_sessions.md"

## `scans.tsv`

--8<-- "eeg/_gerado/bids_scans.md"

## Referências

1. BIDS Specification (schema e especificação). [github.com/bids-standard/bids-specification](https://github.com/bids-standard/bids-specification)
2. `bidsschematools`: Python tools for working with the BIDS schema. [pypi.org/project/bidsschematools](https://pypi.org/project/bidsschematools/)
3. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
