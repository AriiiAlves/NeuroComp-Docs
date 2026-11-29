# 12 · Deep learning com Braindecode

!!! abstract "Objetivo"
    Treinar redes neurais para EEG com **Braindecode**: carregar um dataset via **MOABB** (BCI Competition IV 2a: 22 canais, 4 classes de imagética motora: mão esquerda, mão direita, pés, língua), pré-processar, criar **janelas**, dividir **por sessão** (treino na sessão 1, teste na sessão 2), treinar **ShallowFBCSPNet** e **EEGNet**, aplicar **data augmentation**, avaliar (acurácia balanceada, kappa, matriz de confusão), **salvar/carregar** e interpretar com **saliência**. Visão geral em [Braindecode](../braindecode.md).

!!! tip "CPU × GPU"
    O código roda em CPU com poucas épocas de treino (`N_EPOCAS = 4`, para o teste automático). Para resultados reais, use **GPU** e `N_EPOCAS = 100–200`. O ShallowFBCSPNet atinge ~70–80 % de acurácia média neste dataset na literatura ([Schirrmeister et al., 2017](https://doi.org/10.1002/hbm.23730)).

## 1. Dados e pré-processamento

```python
import numpy as np
import torch
from braindecode.datasets import MOABBDataset
from braindecode.preprocessing import (Preprocessor, Pick, Filter, preprocess,
                                       exponential_moving_standardize, create_windows_from_events)
from braindecode.util import set_random_seeds

N_EPOCAS = 4                                   # aumente para 100+ com GPU
device = "cuda" if torch.cuda.is_available() else "cpu"
set_random_seeds(seed=20200220, cuda=(device == "cuda"))

dataset = MOABBDataset(dataset_name="BNCI2014_001", subject_ids=[3])
print(dataset.description)                     # sujeito, sessão, run

preprocess(dataset, [
    Pick(picks="eeg"),                         # 22 canais de EEG
    Preprocessor(lambda x: x * 1e6),           # V → µV
    Filter(l_freq=4.0, h_freq=38.0),           # remove deriva e alta frequência
    Preprocessor(exponential_moving_standardize, factor_new=1e-3, init_block_size=1000),
], n_jobs=1)
```

## 2. Janelas e divisão

```python
sfreq = dataset.datasets[0].raw.info["sfreq"]                 # 250 Hz
windows = create_windows_from_events(
    dataset,
    trial_start_offset_samples=int(-0.5 * sfreq),             # começa 0,5 s antes da instrução
    trial_stop_offset_samples=0,
    preload=True,
)
splits = windows.split("session")
train_set, test_set = splits["0train"], splits["1test"]
n_chans, n_times = train_set[0][0].shape
classes = sorted(set(windows.get_metadata()["target"]))
print(f"Treino: {len(train_set)} janelas | Teste: {len(test_set)} | forma {n_chans}×{n_times} | classes {classes}")
```

## 3. Modelo e treino (ShallowFBCSPNet)

```python
from braindecode.models import ShallowFBCSPNet
from braindecode import EEGClassifier
from skorch.callbacks import LRScheduler
from skorch.helper import predefined_split

model = ShallowFBCSPNet(n_chans=n_chans, n_outputs=len(classes), n_times=n_times, final_conv_length="auto")
print(model)

clf = EEGClassifier(
    model,
    criterion=torch.nn.CrossEntropyLoss,
    optimizer=torch.optim.AdamW,
    optimizer__lr=0.0625 * 0.01, optimizer__weight_decay=0,
    train_split=predefined_split(test_set),     # apenas para acompanhar; em estudos use validação separada
    batch_size=64, max_epochs=N_EPOCAS,
    callbacks=["accuracy", ("lr_scheduler", LRScheduler("CosineAnnealingLR", T_max=max(N_EPOCAS - 1, 1)))],
    classes=classes, device=device,
)
clf.fit(train_set, y=None)
```

!!! warning "Validação × teste"
    Aqui o conjunto de teste aparece como `train_split` apenas para **monitorar** o treino. Em um estudo, separe **validação** (para escolher hiperparâmetros e parada antecipada) e **teste** (usado uma única vez no final), sempre **por sessão ou por sujeito**.

## 4. Avaliação

```python
from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score, confusion_matrix

y_true = np.array([y for _, y, _ in test_set])
y_pred = clf.predict(test_set)
print("Acurácia balanceada:", round(balanced_accuracy_score(y_true, y_pred), 3))
print("Kappa de Cohen:", round(cohen_kappa_score(y_true, y_pred), 3))
print("Matriz de confusão (linhas = verdadeiro):")
print(confusion_matrix(y_true, y_pred))

import matplotlib.pyplot as plt
hist = clf.history
plt.plot(hist[:, "train_loss"], label="treino"); plt.plot(hist[:, "valid_loss"], label="validação")
plt.xlabel("época"); plt.ylabel("perda"); plt.legend()
```

??? example "Resultados obtidos (sujeito 3, treino na sessão 1, teste na sessão 2, CPU)"
    | Configuração | Acurácia balanceada | Kappa |
    |---|---:|---:|
    | ShallowFBCSPNet, `N_EPOCAS = 4` (teste automático) | 0,25 (acaso) | 0,01 |
    | **ShallowFBCSPNet, `N_EPOCAS = 80`** | **0,72** | **0,63** |
    | EEGNet + augmentation, `N_EPOCAS = 80` | 0,65 | — |

    Com 4 classes, o acaso é 25 %. Com treino suficiente, o resultado fica na faixa da literatura para este dataset. O ganho da augmentation depende de hiperparâmetros e do tamanho do treino ([Rommel et al., 2022](https://doi.org/10.1088/1741-2552/aca220)).

## 5. EEGNet com data augmentation

```python
from braindecode.models import EEGNet
from braindecode.augmentation import AugmentedDataLoader, FrequencyShift, SmoothTimeMask, ChannelsDropout

transforms = [
    FrequencyShift(probability=0.5, sfreq=sfreq, max_delta_freq=2.0),
    SmoothTimeMask(probability=0.5, mask_len_samples=int(0.2 * sfreq)),
    ChannelsDropout(probability=0.5, p_drop=0.2),
]
eegnet = EEGNet(n_chans=n_chans, n_outputs=len(classes), n_times=n_times)
clf_aug = EEGClassifier(
    eegnet, criterion=torch.nn.CrossEntropyLoss, optimizer=torch.optim.AdamW, optimizer__lr=1e-3,
    iterator_train=AugmentedDataLoader, iterator_train__transforms=transforms,
    train_split=predefined_split(test_set), batch_size=64, max_epochs=N_EPOCAS,
    callbacks=["balanced_accuracy"], classes=classes, device=device,
)
clf_aug.fit(train_set, y=None)
print("EEGNet + augmentation, acurácia balanceada:", round(clf_aug.history[-1, "valid_balanced_accuracy"], 3))
```

## 6. Salvar e recarregar

```python
clf.save_params(f_params="shallow_params.pt", f_optimizer="shallow_opt.pt", f_history="shallow_hist.json")

novo = EEGClassifier(ShallowFBCSPNet(n_chans=n_chans, n_outputs=len(classes), n_times=n_times),
                     classes=classes, device=device)
novo.initialize()
novo.load_params(f_params="shallow_params.pt")
print("Predições idênticas após recarregar:", np.array_equal(novo.predict(test_set), y_pred))
```

## 7. Interpretação: saliência por gradiente

```python
X_test = torch.as_tensor(np.stack([x for x, _, _ in test_set]), dtype=torch.float32)
modelo = clf.module_.eval()
X_test.requires_grad_(True)
saida = modelo(X_test)
saida.gather(1, torch.as_tensor(y_true)[:, None]).sum().backward()      # gradiente da classe verdadeira
saliencia = X_test.grad.abs().mean(dim=(0, 2)).numpy()                   # importância média por canal

import mne
info = dataset.datasets[0].raw.info
info_eeg = mne.pick_info(info, mne.pick_types(info, eeg=True))
fig, ax = plt.subplots()
mne.viz.plot_topomap(saliencia, info_eeg, axes=ax, show=False, cmap="Reds")
ax.set_title("Saliência média por canal")
```

Espera-se maior importância nos canais **centrais (C3, Cz, C4)**, sobre o córtex sensório-motor. Saliência é uma explicação **local e ruidosa**: combine-a com testes de sanidade (`braindecode.visualization`) e com o conhecimento fisiológico.

## 8. Além deste exemplo

```python
# nao-executar (exemplos de referência)
# a) Treino recortado (cropped decoding): várias janelas menores por ensaio
from braindecode.training import CroppedLoss
model.to_dense_prediction_model()
clf_c = EEGClassifier(model, cropped=True, criterion=CroppedLoss, criterion__loss_function=torch.nn.functional.cross_entropy, ...)

# b) Entre sujeitos: treinar em vários sujeitos, testar em um sujeito novo
ds_all = MOABBDataset("BNCI2014_001", subject_ids=list(range(1, 10)))
splits = windows_all.split("subject")      # use os sujeitos 1–8 para treino e 9 para teste

# c) Fine-tuning de foundation model (pesos no Hugging Face)
from braindecode.models import Labram
modelo = Labram.from_pretrained("<repositorio>"); modelo.reset_head(n_outputs=4)
```

## Exercícios

1. Treine o ShallowFBCSPNet com `N_EPOCAS = 100` (GPU) e compare com CSP+LDA da [Trilha 11](11-ml-classico.md).
2. Compare EEGNet com e sem augmentation (mesmas sementes).
3. Avalie o modelo **entre sujeitos** (treino 1–8, teste 9).

## Referências

1. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
2. Lawhern VJ, Solon AJ, Waytowich NR, et al. EEGNet: a compact convolutional neural network for EEG-based brain–computer interfaces. *J Neural Eng*. 2018;15(5):056013. [doi:10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c)
3. Tangermann M, Müller KR, Aertsen A, et al. Review of the BCI Competition IV. *Front Neurosci*. 2012;6:55. [doi:10.3389/fnins.2012.00055](https://doi.org/10.3389/fnins.2012.00055)
4. Rommel C, Paillard J, Moreau T, Gramfort A. Data augmentation for learning predictive models on EEG: a systematic comparison. *J Neural Eng*. 2022;19(6):066020. [doi:10.1088/1741-2552/aca220](https://doi.org/10.1088/1741-2552/aca220)
5. Simonyan K, Vedaldi A, Zisserman A. Deep inside convolutional networks: visualising image classification models and saliency maps. *arXiv*. 2013. [arXiv:1312.6034](https://arxiv.org/abs/1312.6034)
6. Adebayo J, Gilmer J, Muelly M, et al. Sanity checks for saliency maps. *NeurIPS*. 2018. [arXiv:1810.03292](https://arxiv.org/abs/1810.03292)
7. Jayaram V, Barachant A. MOABB: trustworthy algorithm benchmarking for BCIs. *J Neural Eng*. 2018;15(6):066011. [doi:10.1088/1741-2552/aadea0](https://doi.org/10.1088/1741-2552/aadea0)
