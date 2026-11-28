# Outros repositórios de EEG

!!! abstract "Resumo"
    Além do OpenNeuro/NEMAR: **PhysioNet** (aberto ou credenciado; Sleep-EDF, EEGBCI, CHB-MIT, Siena, CAP, I-CARE), **TUH EEG Corpus** (maior corpus clínico; requer cadastro), **NSRR** (sono; requer DUA), **BNCI Horizon** (BCI), **Zenodo/OSF/Figshare** (genéricos), **EBRAINS**, **NDA** (NIH; controlado) e **Kaggle** (competições). Muitos têm leitores prontos no MNE, Braindecode ou MOABB.

## Tabela de repositórios

| Repositório | Conteúdo | Acesso | Formato | Leitura em Python |
|---|---|---|---|---|
| **PhysioNet** | EEGBCI (109 sujeitos, MI), Sleep-EDF (197 PSG), CHB-MIT (crises pediátricas), Siena Scalp EEG, CAP Sleep, I-CARE (pós-parada), Auditory evoked potentials… | Aberto (ODC-By) ou credenciado (CITI + DUA) | EDF, WFDB | `mne.datasets.eegbci`, `mne.datasets.sleep_physionet`, `braindecode.datasets.CHBMIT/SIENA`, `wfdb` |
| **TUH EEG Corpus** (Temple University) | > 25.000 sessões clínicas; subconjuntos **TUAB** (normal/anormal), **TUSZ** (crises), **TUAR** (artefatos), **TUEV** (eventos), **TUEP** (epilepsia), **TUSL** (lentificação) | Formulário de solicitação | EDF + anotações | `braindecode.datasets.TUH`, `TUHAbnormal`, `TUHEvents` |
| **NSRR** (National Sleep Research Resource) | SHHS, MESA, CHAT, MrOS…: dezenas de milhares de PSGs | DUA | EDF + XML | `nsrr` (gem), MNE |
| **BNCI Horizon 2020** | Dezenas de datasets de BCI | Aberto | GDF/MAT | MOABB |
| **Zenodo / OSF / Figshare** | Datasets de artigos (ex.: ERP CORE no OSF) | Aberto | Variado | — |
| **EBRAINS** | Dados europeus (HBP) | Aberto/controlado | Variado | — |
| **NDA** (NIMH Data Archive) | Autismo (ABC-CT), saúde mental | Controlado (institucional) | Variado | — |
| **HBN** (Child Mind Institute) | EEG 128 canais de milhares de crianças | Aberto (OpenNeuro/EEGDash) com termos | BIDS | `eegdash` |
| **LEMON / MPI** | Repouso + cognição (227 adultos) | Aberto | BrainVision | MNE |
| **Kaggle** | Competições (HMS Harmful Brain Activity, BCI, sono) | Conta Kaggle | Parquet/EDF | — |
| **CHB-MIT** (via PhysioNet) | 23 pacientes pediátricos, 198 crises, 256 Hz | Aberto | EDF | `braindecode.datasets.CHBMIT` |

## Exemplos de leitura direta

```python
# nao-executar (exemplos; downloads de dezenas a milhares de MB)
import mne
# PhysioNet EEGBCI
arquivos = mne.datasets.eegbci.load_data(subjects=[1, 2], runs=[4, 8, 12])
# Sleep-EDF (Sleep Cassette)
from mne.datasets.sleep_physionet.age import fetch_data
psg_hyp = fetch_data(subjects=range(5), recording=[1])
# TUH Abnormal (após download autorizado)
from braindecode.datasets import TUHAbnormal
tuab = TUHAbnormal(path="/dados/tuh_eeg_abnormal/v3.0.1/edf/", recording_ids=range(100))
# CHB-MIT via PhysioNet (wfdb)
import wfdb
wfdb.dl_database("chbmit", dl_dir="chbmit", records=["chb01/chb01_03.edf"])
```

## Referências

1. Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet. *Circulation*. 2000;101(23):e215–e220. [doi:10.1161/01.CIR.101.23.e215](https://doi.org/10.1161/01.CIR.101.23.e215)
2. Obeid I, Picone J. The Temple University Hospital EEG Data Corpus. *Front Neurosci*. 2016;10:196. [doi:10.3389/fnins.2016.00196](https://doi.org/10.3389/fnins.2016.00196)
3. Shah V, von Weltin E, Lopez S, et al. The Temple University Hospital Seizure Detection Corpus. *Front Neuroinform*. 2018;12:83. [doi:10.3389/fninf.2018.00083](https://doi.org/10.3389/fninf.2018.00083)
4. Zhang GQ, Cui L, Mueller R, et al. The National Sleep Research Resource: towards a sleep data commons. *J Am Med Inform Assoc*. 2018;25(10):1351–1358. [doi:10.1093/jamia/ocy064](https://doi.org/10.1093/jamia/ocy064)
5. Babayan A, Erbey M, Kumral D, et al. A mind-brain-body dataset of MRI, EEG, cognition, emotion, and peripheral physiology in young and old adults. *Sci Data*. 2019;6:180308. [doi:10.1038/sdata.2018.308](https://doi.org/10.1038/sdata.2018.308)
6. Alexander LM, Escalera J, Ai L, et al. An open resource for transdiagnostic research in pediatric mental health and learning disorders. *Sci Data*. 2017;4:170181. [doi:10.1038/sdata.2017.181](https://doi.org/10.1038/sdata.2017.181)
7. Detti P, Vatti G, Zabalo Manrique de Lara G. EEG synchronization analysis for seizure prediction: a study on data of noninvasive recordings. *Processes*. 2020;8(7):846. [doi:10.3390/pr8070846](https://doi.org/10.3390/pr8070846)
8. Amorim E, et al. The International Cardiac Arrest Research Consortium Electroencephalography Database (I-CARE). PhysioNet. [physionet.org/content/i-care](https://physionet.org/content/i-care/)
