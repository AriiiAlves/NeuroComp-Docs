# Outras ferramentas de visualização

!!! abstract "Resumo"
    Além do MNE-Python, há ferramentas com **interface gráfica**: **MNELAB** (Python/Qt, sobre o MNE), **EDFbrowser** (C++, leve, ideal para EDF/BDF grandes e uso clínico), **EEGLAB** (MATLAB, ecossistema de plugins), **Brainstorm** e **FieldTrip** (MATLAB), **BrainVision Analyzer** e softwares clínicos (Persyst, NeuroWorks, Nihon Kohden). A escolha depende de licença, sistema operacional, formato e objetivo.

| Ferramenta | Linguagem / licença | Pontos fortes | Limitações | Formatos |
|---|---|---|---|---|
| **MNELAB** | Python, BSD | GUI sobre o MNE: abrir, filtrar, re-referenciar, ICA, epochs, exportar; mostra o **código MNE equivalente** (histórico) | Menos recursos que o MNE em código | Todos os do MNE + XDF |
| **EDFbrowser** | C++, GPL | Muito rápido com arquivos enormes; montagens, filtros, anotações, espectro, detecção de QRS, exportação/conversão (EDF+, BDF+), **anonimização de cabeçalho** | Análise avançada limitada | EDF, BDF, e conversão de vários |
| **EEGLAB** | MATLAB (gratuito), BSD | ICA (Infomax, AMICA), ICLabel, ASR (clean_rawdata), plugins (BIDS, LIMO, SIFT), `pop_eegplot` | Requer MATLAB (ou versão compilada/Octave parcial) | Muitos (via BIOSIG) |
| **Brainstorm** | MATLAB / standalone | GUI completa para fontes e conectividade, ótimo para ensino | Curva de aprendizado | Muitos |
| **FieldTrip** | MATLAB, GPL | Estatística (cluster), fontes, `ft_databrowser` | Programação MATLAB | Muitos |
| **BrainVision Analyzer** | Comercial (Windows) | Fluxo visual de processamento, ERPs | Licença paga | BrainVision e outros |
| **Persyst / NeuroWorks / Nihon Kohden / Natus** | Comerciais | Leitura clínica, trends de qEEG, detecção de crises/espículas | Licença; formatos proprietários | Proprietários + EDF |
| **Sigviewer** | C++, GPL | Visualizador simples (BioSig) | Desenvolvimento lento | GDF, EDF, BDF… |
| **OpenBCI GUI / BrainFlow** | Java/Python | Tempo real com dispositivos OpenBCI e outros | Foco em hardware aberto | CSV, BDF |
| **Visualizador deste site** | JavaScript | Sem instalação, privado (local), montagens e espectro | Educacional | EDF, BDF |

## MNELAB: início rápido

```bash
pip install mnelab        # ou: pipx install mnelab
mnelab                    # abre a interface
```

Arquivo → Open → escolha o `.edf`/`.vhdr`/`.set`/`.xdf`. Menus **Plot → Data** (navegador MNE), **Tools → Filter**, **Tools → ICA**, **Tools → Epochs**. Em **View → History**, MNELAB mostra o código Python equivalente: uma boa ponte entre GUI e scripts.

## EDFbrowser: dicas clínicas

- **Montage → New/Load** cria montagens bipolares; salve-as para reuso.
- **Tools → Header editor / Anonymize**: remove nome e data do paciente antes de compartilhar.
- **Tools → Convert** entre formatos (ex.: ASCII, BDF → EDF).
- **Window → Power spectrum** e **Heart rate detection** (ECG).

## Referências

1. Billinger C. *MNELAB: a graphical user interface for MNE-Python*. [github.com/cbrnr/mnelab](https://github.com/cbrnr/mnelab)
2. van Beelen T. *EDFbrowser*. [teuniz.net/edfbrowser](https://www.teuniz.net/edfbrowser/)
3. Delorme A, Makeig S. EEGLAB: an open source toolbox for analysis of single-trial EEG dynamics including independent component analysis. *J Neurosci Methods*. 2004;134(1):9–21. [doi:10.1016/j.jneumeth.2003.10.009](https://doi.org/10.1016/j.jneumeth.2003.10.009)
4. Tadel F, Baillet S, Mosher JC, Pantazis D, Leahy RM. Brainstorm: a user-friendly application for MEG/EEG analysis. *Comput Intell Neurosci*. 2011;2011:879716. [doi:10.1155/2011/879716](https://doi.org/10.1155/2011/879716)
5. Oostenveld R, Fries P, Maris E, Schoffelen JM. FieldTrip: open source software for advanced analysis of MEG, EEG, and invasive electrophysiological data. *Comput Intell Neurosci*. 2011;2011:156869. [doi:10.1155/2011/156869](https://doi.org/10.1155/2011/156869)
6. BrainFlow. [brainflow.org](https://brainflow.org)
