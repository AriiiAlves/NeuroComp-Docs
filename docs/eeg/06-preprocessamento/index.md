# 6. Pré-processamento de EEG

!!! abstract "Resumo da seção"
    Pré-processar é transformar o registro bruto em dados **adequados à pergunta**, removendo ou atenuando o que não é cerebral **sem distorcer** o que é. Etapas típicas: **(1)** importar e organizar (BIDS, montagem, tipos de canal); **(2)** **filtrar** (passa-alta para deriva, passa-baixa e ruído de linha); **(3)** detectar e marcar **canais ruins**; **(4)** **re-referenciar**; **(5)** **ICA** para artefatos oculares, cardíacos e musculares; **(6)** **interpolar** canais ruins; **(7)** **epocar** e **rejeitar/reparar** epochs; **(8)** controle de qualidade e documentação. A biblioteca principal é o **MNE-Python**, complementado por **PyPREP** (canais ruins, PREP), **MNE-ICALabel** (classificação de componentes), **autoreject** (rejeição/reparo de epochs), **meegkit** (ZapLine) e o **MNE-BIDS-Pipeline** (pipeline completo configurável).

!!! tip "Princípio geral"
    *"EEG is better left alone"* ([Delorme, 2023](https://doi.org/10.1038/s41598-023-27528-0)): em grandes bases de ERP, pipelines **mínimos** (filtro passa-alta + referência + rejeição grosseira) frequentemente igualam ou superam pipelines agressivos. Cada etapa deve ter **justificativa** e ser **verificada visualmente**. Pré-processamento excessivo remove sinal e pode criar efeitos espúrios.

## Pipeline recomendado

```mermaid
flowchart TD
    A["Raw (BIDS)<br/>tipos de canal, montagem, line_freq"] --> B["Inspeção visual e QC<br/>(Trilha 02)"]
    B --> C["Filtro passa-alta 0,1–1 Hz<br/>(+ passa-baixa conforme objetivo)"]
    C --> D["Ruído de linha<br/>(notch / ZapLine), se necessário"]
    D --> E["Canais ruins<br/>(PyPREP / visual) → info['bads']"]
    E --> F["Referência média<br/>(excluindo ruins)"]
    F --> G["ICA<br/>(cópia filtrada em 1 Hz; ICLabel / EOG / ECG)"]
    G --> H["Aplicar ICA ao dado (0,1 Hz)"]
    H --> I["Interpolar canais ruins<br/>(spherical spline)"]
    I --> J["Epocar + baseline"]
    J --> K["Rejeição / reparo<br/>(autoreject local)"]
    K --> L["QC final + relatório<br/>(mne.Report)"]
    L --> M["Derivados BIDS"]
```

A ordem de algumas etapas é debatida (por exemplo, interpolar antes ou depois da ICA, e o momento da referência média). O essencial é **ser consistente, documentar e relatar** ([Pernet et al., 2020](https://doi.org/10.1038/s41593-020-00709-0)).

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [Filtragem digital](filtragem.md) | FIR × IIR, fase zero × causal, banda de transição, ordem, distorções, escolhas por objetivo |
| [Ruído de linha](ruido-de-linha.md) | Notch, *spectrum fit* (CleanLine), ZapLine/ZapLine-plus, prevenção |
| [Re-referenciamento](referenciamento.md) | Média, mastoides, REST, CSD, bipolar; posto (*rank*) |
| [Canais ruins e interpolação](canais-ruins.md) | Critérios PREP, RANSAC, LOF, interpolação por *spherical splines* |
| [ICA](ica.md) | Teoria (Infomax, FastICA, Picard), prática, ICLabel, EOG/ECG, armadilhas |
| [Rejeição de artefatos](rejeicao.md) | Limiares, autoreject, ASR, anotações automáticas, SSP, regressão |
| [Reamostragem](reamostragem.md) | Anti-aliasing, `resample` × `decimate`, eventos, jitter |
| [Pipelines padronizados](pipelines.md) | PREP, HAPPE, MADE, Makoto, Automagic, APP, EEGPrep, MNE-BIDS-Pipeline |
| [Pipeline completo comentado](pipeline-completo.md) | Código executável do início ao fim com QC |

## Referências

1. Delorme A. EEG is better left alone. *Sci Rep*. 2023;13:2372. [doi:10.1038/s41598-023-27528-0](https://doi.org/10.1038/s41598-023-27528-0)
2. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
3. Robbins KA, Touryan J, Mullen T, Kothe C, Bigdely-Shamlo N. How sensitive are EEG results to preprocessing methods: a benchmarking study. *IEEE Trans Neural Syst Rehabil Eng*. 2020;28(5):1081–1090. [doi:10.1109/TNSRE.2020.2980223](https://doi.org/10.1109/TNSRE.2020.2980223)
4. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
5. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
