# 4. Visualização de EEG

!!! abstract "Resumo da seção"
    Visualizar é a primeira e a última etapa de qualquer análise: **inspecionar o sinal bruto** (qualidade, artefatos, canais ruins), **anotar** eventos e segmentos, **verificar cada etapa** do pré-processamento e **comunicar resultados** (espectros, topografias, ERPs, mapas tempo-frequência, fontes). A biblioteca principal em Python é o **MNE-Python**, que oferece um **navegador interativo de sinais** (`raw.plot()`, com backend Qt via `mne-qt-browser`) e uma galeria de gráficos científicos. Para uso clínico e rápido há ferramentas gráficas (**MNELAB**, **EDFbrowser**, EEGLAB) e, neste site, um **visualizador de EDF que roda no navegador** sem instalar nada.

## Qual ferramenta usar

```mermaid
flowchart TD
    A{"O que você quer?"} -->|"Abrir um EDF rapidamente,<br/>sem programar"| B["Visualizador deste site<br/>ou EDFbrowser"]
    A -->|"Interface gráfica completa<br/>(filtrar, ICA, exportar)"| C["MNELAB (Python, GUI)<br/>ou EEGLAB (MATLAB)"]
    A -->|"Inspeção, anotação e<br/>marcação de canais ruins<br/>dentro de um pipeline"| D["MNE: raw.plot()<br/>(mne-qt-browser)"]
    A -->|"Figuras para artigo/laudo"| E["MNE: plot_topomap, plot_joint,<br/>compute_psd().plot, TFR, Brain"]
    A -->|"Relatório HTML automático"| F["mne.Report"]
    A -->|"Leitura clínica formal"| G["Software clínico certificado<br/>(Persyst, NeuroWorks…)"]
```

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [Navegador de sinais do MNE](mne-browser.md) | `raw.plot()` em detalhe: navegação, atalhos, canais ruins, anotações, filtros de exibição, projeções |
| [Galeria de gráficos MNE](graficos-mne.md) | PSD, topomapas, sensores, ERPs (`plot_joint`, `compare_evokeds`), `plot_image`, TFR, ICA, 3D, `mne.Report`, com figuras de dados reais |
| [Leitura visual clínica](leitura-clinica.md) | Como ler EEG: sensibilidade, velocidade, filtros, montagens, roteiro sistemático |
| [Visualizador no navegador](../../ferramentas/visualizador-de-eeg.md) | Ferramenta interativa: abra seu `.edf` localmente, troque montagens, filtre e veja o espectro |
| [Outras ferramentas](outras-ferramentas.md) | MNELAB, EDFbrowser, EEGLAB, Brainstorm, FieldTrip, BrainVision Analyzer, Persyst |

## Princípios de boa visualização de EEG

1. **Escala adequada**: sensibilidade fixa (µV/mm ou µV por divisão) para comparar canais. Evite autoescala por canal na leitura clínica.
2. **Filtros de exibição ≠ filtros de análise**: filtros de exibição ajudam a ler, mas **deformam** a morfologia. Sempre saiba quais estão ativos.
3. **Várias montagens**: um achado deve ser confirmado em mais de uma montagem.
4. **Mapas de cor perceptualmente uniformes** e divergentes centrados em zero para dados com sinal (RdBu_r). Evite *jet/rainbow* ([Crameri et al., 2020](https://doi.org/10.1038/s41467-020-19160-7)).
5. **Polaridade declarada**: positivo para cima ou negativo para cima.
6. **Mostre a incerteza**: intervalos de confiança em ERPs, número de ensaios, número de sujeitos.

## Referências

1. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
2. Crameri F, Shephard GE, Heron PJ. The misuse of colour in science communication. *Nat Commun*. 2020;11:5444. [doi:10.1038/s41467-020-19160-7](https://doi.org/10.1038/s41467-020-19160-7)
3. Allen M, Poggiali D, Whitaker K, Marshall TR, Kievit RA. Raincloud plots: a multi-platform tool for robust data visualization. *Wellcome Open Res*. 2019;4:63. [doi:10.12688/wellcomeopenres.15191.1](https://doi.org/10.12688/wellcomeopenres.15191.1)
