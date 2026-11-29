# Pipelines padronizados

!!! abstract "Resumo"
    Pipelines padronizados aumentam a **reprodutibilidade** e permitem processar **grandes bases** de forma consistente. Os mais usados: **PREP** (detecção robusta de canais ruins, referência robusta, remoção de linha; EEGLAB/MATLAB e **PyPREP**), **HAPPE** e **MADE** (dados pediátricos com muitos artefatos), **Makoto's pipeline** (recomendações do SCCN), **Automagic**, **clean_rawdata/ASR** (EEGLAB, e **EEGPrep** no Braindecode) e o **MNE-BIDS-Pipeline** (Python, completo, configurável e baseado em BIDS). Escolha conforme a população, o tamanho da base e a análise final, e **relate todos os parâmetros**.

## Comparação

| Pipeline | Plataforma | Foco | Etapas principais | Referência |
|---|---|---|---|---|
| **PREP** / **PyPREP** | MATLAB / Python | Padronização de bases grandes | Remoção de linha (CleanLine), **referência robusta iterativa**, detecção de canais ruins (desvio, correlação, HF, RANSAC), interpolação | Bigdely-Shamlo et al., 2015 |
| **HAPPE** (2.0, +ER) | MATLAB | Bebês/crianças, alta contaminação | Filtro, CleanLine, canais ruins, **W-ICA** (wavelet + ICA), MARA, rejeição, métricas de qualidade | Gabard-Durnam et al., 2018 |
| **MADE** | MATLAB | Desenvolvimento (bebês, crianças) | FASTER, ICA em cópia de 1 Hz, adjust, interpolação | Debnath et al., 2020 |
| **Automagic** | MATLAB (GUI) | Grandes bases, QC | PREP/clean_rawdata, MARA/ICLabel, métricas de qualidade e classificação | Pedroni et al., 2019 |
| **Makoto's pipeline** | EEGLAB | Guia prático do SCCN | Recomendações passo a passo | Miyakoshi (wiki do SCCN) |
| **clean_rawdata (ASR)** | EEGLAB; **EEGPrep** (Braindecode) | Dados móveis, automático | Remoção de flatline, drift, canais ruins, **ASR**, janelas ruins | Kothe & Makeig; Mullen et al., 2015 |
| **APP**, **FASTER**, **ADJUST**, **MARA** | MATLAB | Detecção automática de artefatos/ICs | Critérios estatísticos | Nolan et al., 2010; Mognon et al., 2011; Winkler et al., 2011 |
| **MNE-BIDS-Pipeline** | Python | Pipeline completo M/EEG | Filtro, reamostragem, quebras, ICA (+ICLabel/EOG/ECG), epochs, autoreject, ERPs, decodificação, TFR, fontes, relatórios | mne.tools/mne-bids-pipeline |
| **EEG-DL pipelines no Braindecode/EEGDash** | Python | Preparar dados para DL | Pick, filtro, reamostragem, escala, janelas | — |

## MNE-BIDS-Pipeline: exemplo de configuração

Arquivo `config_flanker.py`:

```python
# nao-executar (arquivo de configuração; execute com: mne_bids_pipeline --config=config_flanker.py)
bids_root = "~/dados/erpcore_flanker_bids"
deriv_root = "~/dados/erpcore_flanker_bids/derivatives/mne-bids-pipeline"
subjects = "all"
task = "Flankers"
data_type = "eeg"
ch_types = ["eeg"]
eeg_template_montage = "standard_1005"
eog_channels = ["HEOG_left", "HEOG_right", "VEOG_lower"]

raw_resample_sfreq = 256
l_freq = 0.1
h_freq = 40.0
notch_freq = None                 # 60 Hz não interfere com h_freq = 40
find_breaks = True                # anota pausas entre blocos

eeg_reference = "average"
spatial_filter = "ica"
ica_algorithm = "picard-extended_infomax"
ica_l_freq = 1.0
ica_use_eog_detection = True
ica_use_icalabel = True           # requer mne-icalabel

epochs_tmin, epochs_tmax = -0.2, 0.8
baseline = (None, 0)
conditions = ["stimulus/compatible", "stimulus/incompatible"]
contrasts = [("stimulus/incompatible", "stimulus/compatible")]
reject = "autoreject_local"
decode = True
run_source_estimation = False
```

```bash
pip install mne-bids-pipeline
mne_bids_pipeline --config=config_flanker.py                  # todas as etapas
mne_bids_pipeline --config=config_flanker.py --steps=preprocessing
mne_bids_pipeline --config=config_flanker.py --subject=001 --steps=init,preprocessing/_01_data_quality
```

O resultado fica em `derivatives/mne-bids-pipeline/` (BIDS-derivado), com **relatórios HTML por sujeito** e médias de grupo.

## Recomendações gerais

1. **Pré-registre** o pipeline e os critérios de exclusão.
2. **Versione** o código e o ambiente (`pip freeze`, `environment.yml`, contêiner).
3. Guarde **métricas de qualidade** por sujeito: canais interpolados, ICs removidos, % de dados retidos, SNR de ERPs.
4. Para **multiverso/robustez**, rode variações razoáveis (por exemplo, passa-alta de 0,1 × 0,5 Hz; com e sem ICA) e verifique se a conclusão se mantém ([Clayson et al., 2021](https://doi.org/10.1016/j.neuroimage.2021.118712)).
5. Reporte conforme **COBIDAS MEEG** ([Pernet et al., 2020](https://doi.org/10.1038/s41593-020-00709-0)).

## Referências

1. Bigdely-Shamlo N, Mullen T, Kothe C, Su KM, Robbins KA. The PREP pipeline: standardized preprocessing for large-scale EEG analysis. *Front Neuroinform*. 2015;9:16. [doi:10.3389/fninf.2015.00016](https://doi.org/10.3389/fninf.2015.00016)
2. Gabard-Durnam LJ, Mendez Leal AS, Wilkinson CL, Levin AR. The Harvard Automated Processing Pipeline for Electroencephalography (HAPPE). *Front Neurosci*. 2018;12:97. [doi:10.3389/fnins.2018.00097](https://doi.org/10.3389/fnins.2018.00097)
3. Debnath R, Buzzell GA, Morales S, et al. The Maryland analysis of developmental EEG (MADE) pipeline. *Psychophysiology*. 2020;57(6):e13580. [doi:10.1111/psyp.13580](https://doi.org/10.1111/psyp.13580)
4. Pedroni A, Bahreini A, Langer N. Automagic: standardized preprocessing of big EEG data. *NeuroImage*. 2019;200:460–473. [doi:10.1016/j.neuroimage.2019.06.046](https://doi.org/10.1016/j.neuroimage.2019.06.046)
5. Mullen TR, Kothe CAE, Chi YM, et al. Real-time neuroimaging and cognitive monitoring using wearable dry EEG. *IEEE Trans Biomed Eng*. 2015;62(11):2553–2567. [doi:10.1109/TBME.2015.2481482](https://doi.org/10.1109/TBME.2015.2481482)
6. Nolan H, Whelan R, Reilly RB. FASTER: Fully Automated Statistical Thresholding for EEG artifact Rejection. *J Neurosci Methods*. 2010;192(1):152–162. [doi:10.1016/j.jneumeth.2010.07.015](https://doi.org/10.1016/j.jneumeth.2010.07.015)
7. Mognon A, Jovicich J, Bruzzone L, Buiatti M. ADJUST: an automatic EEG artifact detector based on the joint use of spatial and temporal features. *Psychophysiology*. 2011;48(2):229–240. [doi:10.1111/j.1469-8986.2010.01061.x](https://doi.org/10.1111/j.1469-8986.2010.01061.x)
8. Winkler I, Haufe S, Tangermann M. Automatic classification of artifactual ICA-components for artifact removal in EEG signals. *Behav Brain Funct*. 2011;7:30. [doi:10.1186/1744-9081-7-30](https://doi.org/10.1186/1744-9081-7-30)
9. Clayson PE, Baldwin SA, Rocha HA, Larson MJ. The data-processing multiverse of event-related potentials (ERPs): a roadmap for the optimization and standardization of ERP processing and reduction pipelines. *NeuroImage*. 2021;245:118712. [doi:10.1016/j.neuroimage.2021.118712](https://doi.org/10.1016/j.neuroimage.2021.118712)
10. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
11. MNE-BIDS-Pipeline. [mne.tools/mne-bids-pipeline](https://mne.tools/mne-bids-pipeline/)
12. Miyakoshi M. *Makoto's preprocessing pipeline*. SCCN wiki. [sccn.ucsd.edu/wiki/Makoto's_preprocessing_pipeline](https://sccn.ucsd.edu/wiki/Makoto's_preprocessing_pipeline)
