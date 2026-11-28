# 5. Análise de dados de EEG

!!! abstract "Resumo da seção"
    A análise em Python se apoia em duas bibliotecas complementares:

    - **MNE-Python**: a biblioteca **central** para EEG/MEG. Leitura de dezenas de formatos, estruturas de dados (`Raw`, `Epochs`, `Evoked`, `Spectrum`, `TFR`, `SourceEstimate`), pré-processamento, visualização, análise espectral e tempo-frequência, localização de fontes, conectividade (com `mne-connectivity`), estatística e decodificação (com scikit-learn).
    - **Braindecode**: **deep learning** para EEG em PyTorch. Datasets prontos (MOABB, TUH, Sleep, BIDS, EEGDash), pré-processamento e janelamento, dezenas de **modelos de referência** (ShallowFBCSPNet, Deep4Net, EEGNet, EEG Conformer, ATCNet, modelos de sono e *foundation models*), *data augmentation* e treinamento com `EEGClassifier`/`EEGRegressor` (skorch).

    A **trilha de aprendizado** leva do primeiro contato com um arquivo até deep learning e casos clínicos, em 13 etapas com código executável e testado.

## Arquitetura do ecossistema

```mermaid
flowchart TB
    subgraph Dados
      F["Arquivos (EDF, BDF, BrainVision, FIF...)"]
      B["Datasets BIDS (OpenNeuro, NEMAR)"]
      ED["EEGDash / MOABB"]
    end
    subgraph Núcleo["MNE-Python"]
      R["Raw"] --> E["Epochs"] --> V["Evoked"]
      R --> S["Spectrum / TFR"]
      E --> S
      V --> SRC["SourceEstimate"]
    end
    subgraph Extensões
      MB["MNE-BIDS"]; MC["mne-connectivity"]; AR["autoreject"]; PP["PyPREP"]; IL["mne-icalabel"]; SP["specparam (FOOOF)"]; YASA["YASA (sono)"]
    end
    subgraph ML
      SK["scikit-learn / pyRiemann"]
      BD["Braindecode (PyTorch)"]
    end
    F --> R
    B --> MB --> R
    ED --> BD
    E --> SK
    E --> BD
    MC --- E
    AR --- E
    PP --- R
    IL --- R
```

## Páginas desta seção

### Referência das bibliotecas

| Página | Conteúdo |
|---|---|
| [Instalação e ambiente](instalacao.md) | Ambientes, versões testadas, GPU, dados de exemplo |
| [MNE: estruturas de dados](mne-estruturas.md) | `Info`, `Raw`, `Epochs`, `Evoked`, `Spectrum`, `TFR`, `Annotations`, unidades e convenções |
| [MNE: leitura e escrita](mne-io.md) | Todas as funções `read_raw_*`, exportação, BIDS |
| [MNE: Raw](mne-raw.md) | Métodos de `Raw`: seleção, recorte, filtragem, referência, montagem, anotações, conversões |
| [MNE: Epochs e Evoked](mne-epochs-evoked.md) | Criação, seleção, rejeição, médias, picos, contrastes |
| [MNE: espectro e tempo-frequência](mne-tempo-frequencia.md) | `compute_psd`, `compute_tfr`, Welch, multitaper, Morlet, Stockwell, Hilbert |
| [MNE: fontes, conectividade e estatística](mne-fontes-estatistica.md) | Modelo direto, inverso (MNE/dSPM/sLORETA/eLORETA), `mne-connectivity`, testes de cluster |
| [Braindecode: visão geral](braindecode.md) | Conceitos, fluxo, modelos, quando usar deep learning |
| [Braindecode: referência](braindecode-referencia.md) | Datasets, pré-processamento, janelamento, modelos, treino, augmentation |

### Trilha de aprendizado (do básico ao avançado)

| Etapa | Tema | Nível |
|---|---|---|
| [01](trilha/01-primeiro-contato.md) | Primeiro contato: abrir, inspecionar, entender `info` | Básico |
| [02](trilha/02-analise-exploratoria.md) | Análise exploratória: qualidade, estatísticas, espectro, canais ruins | Básico |
| [03](trilha/03-filtragem-referencia.md) | Filtragem e referência | Básico |
| [04](trilha/04-eventos-epochs.md) | Eventos e epochs | Intermediário |
| [05](trilha/05-erp.md) | Potenciais evocados (ERP): N2 e ERN (Flanker) | Intermediário |
| [06](trilha/06-espectral.md) | Análise espectral e bandas: potência absoluta/relativa, IAF, specparam | Intermediário |
| [07](trilha/07-tempo-frequencia.md) | Tempo-frequência: ERD/ERS, ITC | Intermediário |
| [08](trilha/08-conectividade.md) | Conectividade: coerência, PLV, wPLI | Avançado |
| [09](trilha/09-fontes.md) | Localização de fontes com template (fsaverage) | Avançado |
| [10](trilha/10-estatistica.md) | Estatística: permutação com clusters | Avançado |
| [11](trilha/11-ml-classico.md) | Machine learning clássico: features, CSP, Riemann | Avançado |
| [12](trilha/12-deep-learning.md) | Deep learning com Braindecode | Avançado |
| [13](trilha/13-casos-clinicos.md) | Casos clínicos: estagiamento do sono, EEG anormal, crises | Avançado |

## Referências

1. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
2. Gramfort A, Luessi M, Larson E, et al. MNE software for processing MEG and EEG data. *NeuroImage*. 2014;86:446–460. [doi:10.1016/j.neuroimage.2013.10.027](https://doi.org/10.1016/j.neuroimage.2013.10.027)
3. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
4. Braindecode. [braindecode.org](https://braindecode.org)
5. Cohen MX. *Analyzing Neural Time Series Data: Theory and Practice*. MIT Press; 2014. ISBN 978-0-262-01987-3.
