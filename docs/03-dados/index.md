# 3. Dados de EEG

!!! abstract "Resumo da seção"
    Dados de EEG = **séries temporais multicanal** + **metadados** (taxa de amostragem, nomes, tipos e posições de canais, referência, filtros, equipamento) + **eventos/anotações** (estímulos, respostas, artefatos, estados) + **informações do participante e da sessão**. Formatos de arquivo (EDF, BDF, BrainVision, EEGLAB, FIF…) armazenam parte disso. O padrão internacional **BIDS** (*Brain Imaging Data Structure*) define **como organizar pastas, nomear arquivos e descrever tudo em JSON/TSV**, para que qualquer pessoa ou programa entenda e reutilize os dados. Nesta seção cobrimos formatos, **BIDS completo**, eventos × anotações × **epochs**, conversão, validação e compartilhamento.

## O ciclo de vida dos dados

```mermaid
flowchart LR
    A["Aquisição<br/>formato do fabricante"] --> B["sourcedata/<br/>(cópia original intocada)"]
    B --> C["Conversão para BIDS<br/>(MNE-BIDS, EEGLAB bids-matlab-tools)"]
    C --> D["Dataset BIDS bruto<br/>sub-*/eeg/*_eeg.edf + JSON/TSV"]
    D --> E["Validação<br/>(bids-validator)"]
    E --> F["Pré-processamento<br/>→ derivatives/pipeline/"]
    F --> G["Análise<br/>epochs, features, modelos"]
    D --> H["Compartilhamento<br/>OpenNeuro / NEMAR"]
    H --> I["Descoberta e reuso<br/>(EEGDash, DataLad)"]
```

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [Formatos de arquivo](formatos.md) | EDF/EDF+, BDF, BrainVision, EEGLAB, FIF, GDF, CNT, MFF, XDF, NWB, MEF3; leitura no MNE |
| [BIDS: visão geral](bids-visao-geral.md) | Princípios, níveis de exigência, princípio de herança, versões |
| [BIDS: hierarquia e nomes](bids-hierarquia.md) | Árvore de pastas, entidades (`sub`, `ses`, `task`, `acq`, `run`…), sufixos e extensões |
| [BIDS: arquivos de nível raiz](bids-arquivos-raiz.md) | `dataset_description.json`, `participants.tsv/json`, `README`, `CHANGES`, `LICENSE`, `.bidsignore`, `sessions.tsv`, `scans.tsv` |
| [BIDS: _eeg.json](bids-eeg-json.md) | Todos os campos do sidecar de EEG, com exemplos |
| [BIDS: canais, eletrodos e coordenadas](bids-canais-eletrodos.md) | `_channels.tsv`, `_electrodes.tsv`, `_coordsystem.json` |
| [BIDS: eventos](bids-eventos.md) | `_events.tsv` e `_events.json`: colunas, níveis, exemplos |
| [BIDS: HED](hed.md) | *Hierarchical Event Descriptors*: anotar o significado dos eventos |
| [BIDS: derivados](bids-derivados.md) | `derivatives/`, `desc-`, dados pré-processados, epochs, anotações de artefatos |
| [BIDS: referência completa (schema)](bids-referencia-schema.md) | Tabelas **geradas do schema oficial** do BIDS |
| [Eventos, anotações e epochs](eventos-anotacoes-epochs.md) | Conceitos e implementação no MNE |
| [Conversão e validação](conversao-validacao.md) | Passo a passo com MNE-BIDS e bids-validator |
| [Compartilhamento e ética](compartilhamento.md) | Anonimização, LGPD/GDPR, licenças, repositórios, FAIR |

## Referências

1. Gorgolewski KJ, Auer T, Calhoun VD, et al. The brain imaging data structure, a format for organizing and describing outputs of neuroimaging experiments. *Sci Data*. 2016;3:160044. [doi:10.1038/sdata.2016.44](https://doi.org/10.1038/sdata.2016.44)
2. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
3. Wilkinson MD, Dumontier M, Aalbersberg IJ, et al. The FAIR Guiding Principles for scientific data management and stewardship. *Sci Data*. 2016;3:160018. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
4. BIDS Specification. *Brain Imaging Data Structure v1.11*. [bids-specification.readthedocs.io](https://bids-specification.readthedocs.io/en/stable/)
