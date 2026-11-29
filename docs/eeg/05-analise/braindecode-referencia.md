# Braindecode: referência das principais funções

!!! abstract "Resumo"
    Referência organizada por módulo, conferida contra o **Braindecode 2.1**: `braindecode.datasets` (fontes de dados e conversores), `braindecode.preprocessing` (pré-processadores e janelamento), `braindecode.models` (arquiteturas, com tabela **gerada automaticamente**), `braindecode` (`EEGClassifier`, `EEGRegressor`), `braindecode.training` (perdas, *scoring*, predição por ensaio), `braindecode.augmentation`, `braindecode.samplers` (auto-supervisionado e sequências) e `braindecode.visualization` (interpretabilidade).

## `braindecode.datasets`

### Fontes de dados

| Classe | Assinatura essencial | Descrição |
|---|---|---|
| `MOABBDataset` | `(dataset_name, subject_ids=None, dataset_kwargs=None, dataset_load_kwargs=None)` | Qualquer dataset do MOABB (ex.: `"BNCI2014_001"`, `"Schirrmeister2017"`, `"Lee2019_MI"`) |
| `BNCI2014_001`, `HGD` | atalhos | BCI Competition IV 2a; High-Gamma Dataset |
| `BCICompetitionIVDataset4` | — | ECoG de movimentos de dedos (regressão) |
| `SleepPhysionet` | `(subject_ids=None, recording_ids=None, preload=False, load_eeg_only=True, crop_wake_mins=30, crop=None)` | Sleep-EDF (sono, com hipnogramas) |
| `SleepPhysionetChallenge2018` | — | PhysioNet Challenge 2018 (sono) |
| `TUH` / `TUHAbnormal` / `TUHEvents` | `TUHAbnormal(path, recording_ids=None, target_name="pathological", preload=False, add_physician_reports=False, version="v3.0.1")` | Corpus clínico da Temple University (requer download autorizado) |
| `CHBMIT`, `SIENA` | — | Crises epilépticas (PhysioNet) |
| `NMT` | — | NMT Scalp EEG (normal/anormal) |
| `BIDSDataset` | `(root, subjects=None, sessions=None, tasks=None, ..., preload=False)` | Qualquer dataset BIDS local |
| `BIDSEpochsDataset` | — | Epochs em derivados BIDS |
| `eegdash.EEGDashDataset` | (pacote EEGDash) | Centenas de datasets do OpenNeuro/NEMAR, já como `BaseConcatDataset`. Ver [EEGDash](../07-datasets/eegdash.md) |

### Conversores

| Função | Descrição |
|---|---|
| `create_from_X_y(X, y, drop_last_window, sfreq, ch_names=None, window_size_samples=None, window_stride_samples=None)` | De arrays NumPy `(n_ensaios, n_canais, n_tempos)` |
| `create_from_mne_raw(raws, trial_start_offset_samples, trial_stop_offset_samples, window_size_samples, window_stride_samples, drop_last_window, descriptions=None, mapping=None)` | De lista de `mne.io.Raw` com anotações |
| `create_from_mne_epochs(list_of_epochs, window_size_samples, window_stride_samples, drop_last_window)` | De `mne.Epochs` |

### `BaseConcatDataset`

| Membro | Descrição |
|---|---|
| `ds.datasets` | Lista de registros (`RawDataset`/`WindowsDataset`) |
| `ds.description` | `DataFrame` de metadados |
| `ds.split(by="subject"/"session"/lista/dict)` | Divide em dicionário de subconjuntos |
| `ds.set_description(df_ou_dict, overwrite=False)` | Acrescenta metadados (ex.: idade, diagnóstico) |
| `ds.set_target(...)` / `target_transform` | Define o alvo |
| `ds.get_metadata()` | Metadados por janela (após janelamento) |
| `ds.save(path, overwrite=False)` / `braindecode.datautil.load_concat_dataset(path, preload)` | Persistência |
| `ds.push_to_hub` / `pull_from_hub` | Hugging Face Hub |
| `ds[i]` | `(X, y, inds)` para janelas; `(X, y)` para dados contínuos |

## `braindecode.preprocessing`

### Função `preprocess`

```python
preprocess(concat_ds, preprocessors, save_dir=None, overwrite=False, n_jobs=None)
```

Aplica a lista de pré-processadores, em ordem, a cada registro (no lugar). Com `save_dir`, salva e recarrega os dados, o que é útil para datasets grandes.

### Pré-processadores

Há dois estilos equivalentes:

```python
from braindecode.preprocessing import Preprocessor, Pick, Filter, Resample, SetEEGReference

# 1) Classes dedicadas (Braindecode ≥ 1.x): autocompletar e documentação
prep = [Pick(picks="eeg"), Filter(l_freq=0.5, h_freq=40), Resample(sfreq=100), SetEEGReference("average")]

# 2) Genérico: nome de um método do mne.io.Raw ou uma função
prep = [Preprocessor("pick", picks="eeg"),
        Preprocessor("filter", l_freq=0.5, h_freq=40),
        Preprocessor(lambda data: data * 1e6),                    # função aplicada ao array (V → µV)
        Preprocessor(exponential_moving_standardize, factor_new=1e-3, init_block_size=1000)]
```

| Classe | Equivale a | Uso |
|---|---|---|
| `Pick`, `PickChannels`, `PickTypes`, `DropChannels`, `ReorderChannels`, `RenameChannels`, `SetChannelTypes` | métodos `raw.pick` etc. | Seleção de canais |
| `Filter`, `NotchFilter`, `SavgolFilter`, `FilterData` | `raw.filter`, `raw.notch_filter` | Filtragem |
| `Resample` | `raw.resample` | Reamostragem |
| `Crop`, `CropByAnnotations` | `raw.crop` | Recorte |
| `SetEEGReference`, `SetBipolarReference`, `AddReferenceChannels` | — | Referência |
| `SetMontage`, `InterpolateBads`, `InterpolateTo`, `EqualizeChannels`, `EqualizeBads` | — | Espaço de sensores (harmonizar datasets diferentes) |
| `ComputeCurrentSourceDensity` | CSD | Laplaciano |
| `AnnotateAmplitude`, `AnnotateMuscleZscore`, `AnnotateBreak`, `AnnotateNan`, `SetAnnotations` | — | Anotação automática de artefatos |
| `RegressArtifact`, `FixStimArtifact`, `ComputeBridgedElectrodes`, `InterpolateBridgedElectrodes`, `FindBadChannelsLof` | — | Artefatos e canais ruins |
| `Rescale`, `Anonymize`, `SetMeasDate`, `ApplyHilbert` | — | Diversos |
| **`EEGPrep`** e etapas (`RemoveFlatChannels`, `RemoveDrifts`, `RemoveBadChannels`, `RemoveBursts` (ASR), `RemoveBadWindows`, `RemoveCommonAverageReference`, `ReinterpolateRemovedChannels`…) | `clean_rawdata` do EEGLAB | Limpeza automática estilo EEGLAB (ASR) |

**Normalização para DL**: `exponential_moving_standardize(data, factor_new=0.001, init_block_size=None)` padroniza cada canal com média e variância móveis exponenciais (sem olhar o futuro). `exponential_moving_demean` só remove a média. `filterbank(raw, frequency_bands, drop_original_signals=True)` cria cópias filtradas por banda.

### Janelamento

```python
create_windows_from_events(
    concat_ds,
    trial_start_offset_samples=0,       # deslocamento do início (pode ser negativo)
    trial_stop_offset_samples=0,        # deslocamento do fim
    window_size_samples=None,           # None = janela do tamanho do ensaio
    window_stride_samples=None,         # passo entre janelas (treino recortado)
    drop_last_window=False,
    mapping=None,                       # {"left_hand": 0, ...}
    preload=False,
    drop_bad_windows=None,
    picks=None, reject=None, flat=None, # rejeição como no mne.Epochs
    on_missing="error",
    accepted_bads_ratio=0.0,
    n_jobs=1,
)
create_fixed_length_windows(
    concat_ds, start_offset_samples=0, stop_offset_samples=None,
    window_size_samples=..., window_stride_samples=..., drop_last_window=...,
    mapping=None, preload=False, targets_from="metadata", last_target_only=True,
)
```

- **Por eventos**: ensaios de tarefa (MI, ERP). Os alvos vêm das anotações.
- **Fixas**: EEG contínuo (repouso, TUH, EEGDash). O alvo vem da `description` (ex.: `"pathological"`, idade) via `target_name`/`targets_from="metadata"`.
- `create_windows_from_target_channels`: alvos contínuos em canais (regressão).

## `braindecode.models` {#modelos}

Todos os modelos herdam de `EEGModuleMixin` e aceitam a interface padronizada:

| Parâmetro | Significado |
|---|---|
| `n_chans` | Nº de canais |
| `n_outputs` | Nº de classes (ou saídas de regressão) |
| `n_times` | Nº de amostras por janela |
| `sfreq`, `input_window_seconds` | Alternativas a `n_times` |
| `chs_info` | Lista de `info["chs"]` (para modelos que usam posições, ex.: foundation models) |

```python
from braindecode.models import EEGNet
model = EEGNet(n_chans=22, n_outputs=4, n_times=1125)
print(model)                                   # arquitetura
print(model.get_output_shape())                # forma da saída
model.get_torchinfo_statistics()               # resumo (torchinfo)
model.reset_head(n_outputs=2)                  # trocar a cabeça (fine-tuning)

# Pesos pré-treinados (Hugging Face Hub), quando disponíveis
# Pesos publicados no Hugging Face Hub (repositório indicado na documentação de cada modelo)
from braindecode.models import Labram
m = Labram.from_pretrained("<usuario>/<repositorio-labram>")   # depois: m.reset_head(n_outputs=2)
```

### Tabela de modelos (gerada automaticamente)

--8<-- "eeg/_gerado/braindecode_modelos.md"

## Treinamento: `EEGClassifier` e `EEGRegressor`

```python
from braindecode import EEGClassifier
from skorch.callbacks import LRScheduler, EarlyStopping, Checkpoint
from skorch.helper import predefined_split

clf = EEGClassifier(
    model,                                  # módulo PyTorch (instância ou classe)
    criterion=torch.nn.CrossEntropyLoss,
    optimizer=torch.optim.AdamW,
    optimizer__lr=6.25e-4, optimizer__weight_decay=0,
    batch_size=64, max_epochs=40,
    train_split=predefined_split(valid_set),   # ou ValidSplit(0.2) / None
    callbacks=["accuracy", "balanced_accuracy",
               ("lr_scheduler", LRScheduler("CosineAnnealingLR", T_max=39)),
               ("early", EarlyStopping(patience=10))],
    iterator_train__shuffle=True,
    classes=[0, 1, 2, 3],
    device="cuda",
    cropped=False,                          # True = treino recortado (CroppedLoss)
)
clf.fit(train_set, y=None)
y_pred = clf.predict(test_set); proba = clf.predict_proba(test_set)
clf.history[:, ["epoch", "train_loss", "valid_loss", "valid_accuracy"]]
clf.save_params(f_params="modelo.pt")
```

O `EEGClassifier` é um `skorch.NeuralNetClassifier`: funciona com `GridSearchCV`, `cross_val_score` e `Pipeline` do scikit-learn (passando arrays `X, y` ou datasets).

### `braindecode.training`

| Item | Uso |
|---|---|
| `CroppedLoss(loss_function)` | Perda para treino recortado (média sobre predições densas) |
| `TimeSeriesLoss` | Perda para alvos ao longo do tempo |
| `CroppedTrialEpochScoring`, `CroppedTimeSeriesEpochScoring`, `PostEpochTrainScoring` | *Callbacks* de métricas por ensaio |
| `trial_preds_from_window_preds(preds, i_window_in_trials, i_stop_in_trials)` | Agrega janelas → ensaio |
| `predict_trials(module, dataset)` | Predição por ensaio |
| `mixup_criterion` | Perda para Mixup |
| `szcore_event_scores`, `f1_event` | Métricas de eventos (crises) |

## `braindecode.augmentation`

```python
from braindecode.augmentation import AugmentedDataLoader, FrequencyShift, SmoothTimeMask, ChannelsDropout, SignFlip
sfreq = 250
transforms = [FrequencyShift(probability=0.5, sfreq=sfreq, max_delta_freq=2),
              SmoothTimeMask(probability=0.5, mask_len_samples=int(0.2 * sfreq)),
              ChannelsDropout(probability=0.5, p_drop=0.2)]
clf = EEGClassifier(model, iterator_train=AugmentedDataLoader,
                    iterator_train__transforms=transforms, ...)
```

| Transformação | Ideia |
|---|---|
| `TimeReverse`, `SignFlip` | Inverte tempo / polaridade |
| `FTSurrogate` | Aleatoriza fases mantendo o espectro |
| `ChannelsShuffle`, `ChannelsDropout`, `ChannelsSymmetry`, `ChannelsReref` | Perturbações espaciais |
| `SensorsRotation`, `SensorsXRotation`/`Y`/`Z` | Rotação das posições (interpolação) |
| `SmoothTimeMask`, `MaskEncoding` | Mascaramento temporal |
| `BandstopFilter`, `FrequencyShift`, `BandRotation` | Perturbações espectrais |
| `GaussianNoise`, `AmplitudeScale` | Ruído e escala |
| `Mixup`, `CutMix`, `SegmentationReconstruction`, `LabelSmoothing` | Mistura de exemplos / regularização |
| `Compose`, `IdentityTransform`, `TrivialAugment` | Composição e políticas |

Comparação sistemática das transformações: [Rommel et al. (2022)](https://doi.org/10.1088/1741-2552/aca220).

## `braindecode.samplers`

| Sampler | Uso |
|---|---|
| `RelativePositioningSampler` | Pares de janelas para auto-supervisionado (posicionamento relativo) ([Banville et al., 2021](https://doi.org/10.1088/1741-2552/abca18)) |
| `SequenceSampler`, `BalancedSequenceSampler` | Sequências de janelas consecutivas (sono, modelos seq2seq) |
| `RecordingSampler` | Base: amostragem por registro |
| `Distributed*` | Versões para treino distribuído |

## `braindecode.visualization`

Interpretabilidade: `saliency`, `integrated_gradients`, `deep_lift`, `guided_backprop`, `layer_grad_cam`, `lrp`, `amplitude_gradients`, `project_to_topomap`, `plot_confusion_matrix`, testes de sanidade (`cascading_layer_reset`, `random_target`) e métricas de qualidade de atribuição.

## Utilidades

| Função | Uso |
|---|---|
| `braindecode.util.set_random_seeds(seed, cuda)` | Reprodutibilidade |
| `braindecode.models.util.models_mandatory_parameters` | Parâmetros obrigatórios de cada modelo |
| `braindecode.datautil.load_concat_dataset(path, preload)` | Carregar dataset salvo |

## Referências

1. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
2. Rommel C, Paillard J, Moreau T, Gramfort A. Data augmentation for learning predictive models on EEG: a systematic comparison. *J Neural Eng*. 2022;19(6):066020. [doi:10.1088/1741-2552/aca220](https://doi.org/10.1088/1741-2552/aca220)
3. Banville H, Chehab O, Hyvärinen A, Engemann DA, Gramfort A. Uncovering the structure of clinical EEG signals with self-supervised learning. *J Neural Eng*. 2021;18(4):046020. [doi:10.1088/1741-2552/abca18](https://doi.org/10.1088/1741-2552/abca18)
4. Jayaram V, Barachant A. MOABB: trustworthy algorithm benchmarking for BCIs. *J Neural Eng*. 2018;15(6):066011. [doi:10.1088/1741-2552/aadea0](https://doi.org/10.1088/1741-2552/aadea0)
5. Obeid I, Picone J. The Temple University Hospital EEG Data Corpus. *Front Neurosci*. 2016;10:196. [doi:10.3389/fnins.2016.00196](https://doi.org/10.3389/fnins.2016.00196)
6. Kemp B, Zwinderman AH, Tuk B, Kamphuisen HAC, Oberyé JJL. Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE Trans Biomed Eng*. 2000;47(9):1185–1194. [doi:10.1109/10.867928](https://doi.org/10.1109/10.867928)
7. Viehmann M, et al. *skorch: a scikit-learn compatible neural network library that wraps PyTorch*. [github.com/skorch-dev/skorch](https://github.com/skorch-dev/skorch)
8. Braindecode. *API reference*. [braindecode.org/stable/api.html](https://braindecode.org/stable/api.html)
