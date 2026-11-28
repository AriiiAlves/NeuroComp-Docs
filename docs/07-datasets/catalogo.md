# Catálogo de datasets de referência

!!! abstract "Resumo"
    Seleção de datasets públicos **amplamente usados** como referência, organizados por aplicação, com tamanho aproximado, acesso e como carregar. Para descobrir outros, use o [EEGDash](eegdash-referencia.md) (consulta a ~950 datasets) ou o MOABB (161 datasets de BCI).

## Clínicos

| Dataset | Aplicação | Tamanho | Acesso | Carregar |
|---|---|---|---|---|
| **TUH Abnormal (TUAB)** | EEG normal × anormal (≈ 3.000 registros) | ~60 GB | Cadastro | `braindecode.datasets.TUHAbnormal` |
| **TUH Seizure (TUSZ)** | Detecção de crises (anotação por canal) | ~80 GB | Cadastro | `braindecode.datasets.TUH` |
| **CHB-MIT** | Crises em crianças (23 pacientes, 198 crises) | ~40 GB | Aberto (PhysioNet) | `braindecode.datasets.CHBMIT` |
| **Siena Scalp EEG** | Crises em adultos (14 pacientes) | ~20 GB | Aberto (PhysioNet) | `braindecode.datasets.SIENA` |
| **NMT** | Normal/anormal (Paquistão, 2.417 registros) | ~25 GB | Aberto | `braindecode.datasets.NMT` |
| **I-CARE** | Prognóstico pós-parada cardíaca (EEG de UTI) | grande | PhysioNet | `wfdb` |
| **Bonn (Andrzejak 2001)** | Segmentos intracranianos/escalpo (clássico didático) | 5 MB | Aberto | EEGDash `nm000353` |
| **HMS Harmful Brain Activity** | Classificação de padrões de UTI (LPD, GPD, LRDA, GRDA, crise) | ~20 GB | Kaggle | — |

## Sono

| Dataset | Conteúdo | Acesso | Carregar |
|---|---|---|---|
| **Sleep-EDF Expanded** | 197 PSGs (Fpz-Cz, Pz-Oz, EOG, EMG) com hipnogramas | Aberto | `mne.datasets.sleep_physionet`, `braindecode.datasets.SleepPhysionet` |
| **SHHS, MESA, MrOS, CHAT** | Milhares de PSGs | NSRR (DUA) | `nsrr` |
| **PhysioNet Challenge 2018** | 1.983 PSGs, despertares | Aberto | `braindecode.datasets.SleepPhysionetChallenge2018` |
| **DOD-H / DOD-O** | PSGs com consenso de 5 especialistas | Aberto | — |

## Cognição e ERPs

| Dataset | Conteúdo | Acesso | Carregar |
|---|---|---|---|
| **ERP CORE** | 40 sujeitos; P3, N170, MMN, N400, N2pc, LRP, ERN | Aberto (OSF / OpenNeuro) | `mne.datasets.erp_core` (1 sujeito), MOABB `ErpCore2021_*` |
| **Wakeman & Henson (ds002718)** | Faces famosas/desconhecidas/embaralhadas (EEG+MEG) | OpenNeuro | EEGDash / openneuro-py |
| **LEMON (MPI)** | Repouso e cognição em 227 adultos jovens e idosos | Aberto | MNE |
| **HBN-EEG** | EEG de alta densidade de milhares de crianças/adolescentes com fenotipagem psiquiátrica | OpenNeuro / EEGDash | `EEGChallengeDataset`, `EEGDashDataset` |
| **THINGS-EEG** | Reconhecimento de objetos (dezenas de milhares de imagens) | OSF / OpenNeuro | — |
| **EEGEyeNet** | EEG + rastreamento ocular | OSF / NEMAR | EEGDash |

## BCI

| Dataset | Paradigma | Sujeitos | Carregar |
|---|---|---|---|
| **BCI Competition IV 2a** (`BNCI2014_001`) | MI, 4 classes | 9 | MOABB / Braindecode |
| **High-Gamma Dataset** (`Schirrmeister2017`) | MI/execução, 4 classes, 128 canais | 14 | MOABB / Braindecode `HGD` |
| **PhysioNet EEGBCI** (`PhysionetMI`) | MI/execução | 109 | `mne.datasets.eegbci` |
| **Lee2019** (OpenBMI) | MI, ERP, SSVEP | 54 | MOABB |
| **Cho2017** | MI | 52 | MOABB |
| **Dreyer2023** | MI | 87 | MOABB |
| **Wang2016 (SSVEP benchmark)** | SSVEP, 40 alvos | 35 | MOABB |
| **BNCI2015_003 (AMUSE)** | P300 auditivo | 10 | MOABB / EEGDash `nm000189` |

## Desenvolvimento

| Dataset | Conteúdo | Acesso |
|---|---|---|
| **HBN** | 5–21 anos, transdiagnóstico | OpenNeuro / EEGDash |
| **BabySibs / ABC-CT** | Autismo (bebês e crianças) | NDA |
| **Infant EEG (vários OpenNeuro)** | Bebês | OpenNeuro |

## Como escolher

1. **Tarefa e população** compatíveis com a pergunta.
2. **Número de sujeitos** (generalização) × **duração por sujeito** (SNR).
3. **Montagem/canais** e **taxa de amostragem** compatíveis com o método.
4. **Qualidade dos rótulos** (consenso de especialistas? acordo interavaliadores?).
5. **Licença** e restrições de uso.
6. **Divisões oficiais** de treino/teste (para comparar com a literatura).

## Referências

1. Obeid I, Picone J. The Temple University Hospital EEG Data Corpus. *Front Neurosci*. 2016;10:196. [doi:10.3389/fnins.2016.00196](https://doi.org/10.3389/fnins.2016.00196)
2. Kemp B, Zwinderman AH, Tuk B, Kamphuisen HAC, Oberyé JJL. Analysis of a sleep-dependent neuronal feedback loop. *IEEE Trans Biomed Eng*. 2000;47(9):1185–1194. [doi:10.1109/10.867928](https://doi.org/10.1109/10.867928)
3. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
4. Wakeman DG, Henson RN. A multi-subject, multi-modal human neuroimaging dataset. *Sci Data*. 2015;2:150001. [doi:10.1038/sdata.2015.1](https://doi.org/10.1038/sdata.2015.1)
5. Babayan A, Erbey M, Kumral D, et al. A mind-brain-body dataset of MRI, EEG, cognition, emotion, and peripheral physiology in young and old adults. *Sci Data*. 2019;6:180308. [doi:10.1038/sdata.2018.308](https://doi.org/10.1038/sdata.2018.308)
6. Alexander LM, Escalera J, Ai L, et al. An open resource for transdiagnostic research in pediatric mental health and learning disorders. *Sci Data*. 2017;4:170181. [doi:10.1038/sdata.2017.181](https://doi.org/10.1038/sdata.2017.181)
7. Andrzejak RG, Lehnertz K, Mormann F, et al. Indications of nonlinear deterministic and finite-dimensional structures in time series of brain electrical activity: dependence on recording region and brain state. *Phys Rev E*. 2001;64(6):061907. [doi:10.1103/PhysRevE.64.061907](https://doi.org/10.1103/PhysRevE.64.061907)
8. Schirrmeister RT, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
9. Lee MH, Kwon OY, Kim YJ, et al. EEG dataset and OpenBMI toolbox for three BCI paradigms: an investigation into BCI illiteracy. *GigaScience*. 2019;8(5):giz002. [doi:10.1093/gigascience/giz002](https://doi.org/10.1093/gigascience/giz002)
10. Wang Y, Chen X, Gao X, Gao S. A benchmark dataset for SSVEP-based brain–computer interfaces. *IEEE Trans Neural Syst Rehabil Eng*. 2017;25(10):1746–1752. [doi:10.1109/TNSRE.2016.2627556](https://doi.org/10.1109/TNSRE.2016.2627556)
11. Ghassemi MM, Moody BE, Lehman LWH, et al. You snooze, you win: the PhysioNet/Computing in Cardiology Challenge 2018. *Comput Cardiol*. 2018;45. [physionet.org/content/challenge-2018](https://physionet.org/content/challenge-2018/)
