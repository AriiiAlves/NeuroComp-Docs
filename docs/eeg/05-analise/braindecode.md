# Braindecode: visão geral

!!! abstract "Resumo"
    **Braindecode** é a principal biblioteca de **deep learning para EEG** (e MEG, ECoG, fNIRS, EMG) em Python. Ela se apoia no **MNE** (dados e pré-processamento), no **PyTorch** (modelos) e no **skorch** (interface tipo scikit-learn para treinar). Oferece: **datasets** prontos (MOABB, TUH, Sleep Physionet, CHB-MIT, Siena, BIDS, e integração com **EEGDash**); **pré-processamento** em lote; **janelamento** (*windowing*) a partir de eventos ou em janelas fixas; **mais de 100 arquiteturas** (ShallowFBCSPNet, Deep4Net, EEGNet, EEG Conformer, ATCNet, modelos de sono como USleep e Chambon, e *foundation models* como LaBraM, BIOT, BENDR, CBraMod, EEGPT, REVE, SignalJEPA); **data augmentation**; **treino** com `EEGClassifier`/`EEGRegressor`; e **interpretabilidade**.

## Quando usar deep learning em EEG

| Situação | Recomendação |
|---|---|
| Poucos sujeitos/ensaios (< algumas centenas de exemplos) | Comece com **ML clássico** (bandas + regressão logística, CSP+LDA, Riemann). Modelos compactos (EEGNet, ShallowFBCSPNet) podem empatar |
| Muitos dados (milhares de registros: TUH, HBN, sono) | **Deep learning** tende a superar features manuais |
| Tarefa com marcadores espectrais conhecidos | Modelos "rasos" inspirados em FBCSP (ShallowFBCSPNet) são interpretáveis e fortes |
| Classificação de séries longas (sono, crises) | Modelos sequenciais (USleep, AttnSleep, DeepSleepNet, SeizureTransformer) |
| Transferência entre sujeitos, datasets e tarefas | **Foundation models** pré-treinados + *fine-tuning* |
| Interpretabilidade clínica é crítica | Modelos simples + mapas de saliência / padrões espaciais; valide com especialistas |

Revisões: [Roy et al. (2019)](https://doi.org/10.1088/1741-2552/ab260c) mostram ganhos médios modestos do DL sobre métodos tradicionais e muitos problemas metodológicos (vazamento de dados, falta de baselines). Avalie sempre com **divisão por sujeito**.

## Fluxo de trabalho

```mermaid
flowchart TB
    subgraph DADOS["Dados"]
      direction LR
      A["Dataset<br/>MOABBDataset / TUH / SleepPhysionet /<br/>BIDSDataset / EEGDashDataset / create_from_X_y"] --> B["preprocess(ds, [Preprocessor...])<br/>Pick, Filter, Resample, escala,<br/>exponential_moving_standardize"]
      B --> C["Janelamento<br/>create_windows_from_events /<br/>create_fixed_length_windows"]
      C --> D["Divisão<br/>ds.split('subject' / 'session' / ids)"]
    end
    subgraph MODELO["Modelo"]
      direction LR
      E["Modelo<br/>braindecode.models.*"] --> F["Treino<br/>EEGClassifier / EEGRegressor (skorch)<br/>+ augmentation, callbacks"]
      F --> G["Avaliação<br/>acurácia balanceada, kappa, AUC;<br/>por sujeito; IC"]
      G --> H["Interpretação<br/>saliência, Grad-CAM, padrões"]
    end
    DADOS --> MODELO
```

## Exemplo mínimo (imagética motora, BCI IV 2a)

```python
import torch
from braindecode.datasets import MOABBDataset
from braindecode.preprocessing import (Preprocessor, Pick, Filter, preprocess,
                                       exponential_moving_standardize, create_windows_from_events)
from braindecode.models import ShallowFBCSPNet
from braindecode import EEGClassifier
from braindecode.util import set_random_seeds
from skorch.helper import predefined_split

ds = MOABBDataset(dataset_name="BNCI2014_001", subject_ids=[3])          # 1. dados
preprocess(ds, [Pick(picks="eeg"),                                         # 2. pré-processamento
                Preprocessor(lambda x: x * 1e6),                           #    V → µV
                Filter(l_freq=4.0, h_freq=38.0),
                Preprocessor(exponential_moving_standardize, factor_new=1e-3, init_block_size=1000)])
sfreq = ds.datasets[0].raw.info["sfreq"]
windows = create_windows_from_events(ds, trial_start_offset_samples=int(-0.5 * sfreq),
                                     trial_stop_offset_samples=0, preload=True)   # 3. janelas
splits = windows.split("session")                                          # 4. divisão
train, valid = splits["0train"], splits["1test"]

set_random_seeds(seed=20200220, cuda=torch.cuda.is_available())
n_chans, n_times = train[0][0].shape
model = ShallowFBCSPNet(n_chans=n_chans, n_outputs=4, n_times=n_times)   # 5. modelo
clf = EEGClassifier(model, criterion=torch.nn.CrossEntropyLoss, optimizer=torch.optim.AdamW,
                    optimizer__lr=6.25e-4, batch_size=64, max_epochs=30,
                    train_split=predefined_split(valid), callbacks=["accuracy"],
                    classes=list(range(4)),
                    device="cuda" if torch.cuda.is_available() else "cpu")
clf.fit(train, y=None)                                                     # 6. treino
print(clf.history[-1, "valid_accuracy"])
```

## Conceitos-chave

| Conceito | Descrição |
|---|---|
| `BaseConcatDataset` | Coleção de registros (cada um um `RawDataset` com `raw` e `description`). Suporta `split`, `set_description`, `save` e indexação como um `torch.utils.data.Dataset` |
| `description` | `DataFrame` com metadados por registro (sujeito, sessão, run, idade, patologia…). Base para dividir e para alvos |
| **Janela** | Recorte de tamanho fixo (amostras) que vira um exemplo `(X, y, inds)` |
| `trial_start_offset_samples` / `trial_stop_offset_samples` | Deslocamentos relativos ao início/fim do ensaio anotado |
| `window_size_samples` / `window_stride_samples` | Para **treino recortado** (*cropped decoding*: várias janelas menores por ensaio) |
| `EEGModuleMixin` | Base de todos os modelos: parâmetros padronizados `n_chans`, `n_outputs`, `n_times`, `sfreq`, `input_window_seconds`, `chs_info`; métodos `get_output_shape`, `reset_head`, `from_pretrained`, `push_to_hub` |
| `EEGClassifier` | `skorch.NeuralNetClassifier` adaptado: suporta treino recortado, agregação de predições por ensaio, `classes` |

## Modelos em destaque

| Modelo | Tipo | Aplicação | Referência |
|---|---|---|---|
| **ShallowFBCSPNet** | CNN rasa (filtro temporal → espacial → quadrado → média → log) | Imagética motora, oscilações | Schirrmeister et al., 2017 |
| **Deep4Net** | CNN profunda (4 blocos) | Geral | Schirrmeister et al., 2017 |
| **EEGNet** | CNN compacta com convoluções *depthwise/separable* | ERP, MI, SSVEP; poucos dados | Lawhern et al., 2018 |
| **EEGInceptionERP / MI** | Inception | ERP, MI | Santamaría-Vázquez et al., 2020 |
| **EEGConformer** | CNN + Transformer | MI, emoções | Song et al., 2023 |
| **ATCNet** | Atenção + TCN | MI | Altaheri et al., 2023 |
| **TCN**, **EEGTCNet** | Convoluções temporais | Geral | — |
| **SleepStagerChambon2018** | CNN | Estagiamento do sono | Chambon et al., 2018 |
| **USleep** | U-Net temporal | Sono (multi-dataset) | Perslev et al., 2021 |
| **DeepSleepNet**, **AttnSleep** | CNN + RNN / atenção | Sono | Supratak et al., 2017; Eldele et al., 2021 |
| **BIOT**, **LaBraM**, **BENDR**, **CBraMod**, **EEGPT**, **REVE**, **SignalJEPA** | *Foundation models* (Transformers auto-supervisionados) | Transferência, várias tarefas | Yang et al., 2023; Jiang et al., 2024; Kostas et al., 2021 |
| **SeizureTransformer**, **DeepSOZ** | — | Crises epilépticas | — |

Lista completa e parâmetros: [Braindecode: referência](braindecode-referencia.md#modelos).

## Boas práticas de avaliação

!!! danger "Vazamento de dados (*data leakage*)"
    - **Nunca** misture janelas do **mesmo sujeito** (ou do mesmo registro) entre treino e teste, a menos que a tarefa seja explicitamente intra-sujeito.
    - Normalização, seleção de canais/features e escolha de hiperparâmetros devem usar **somente o treino** (validação aninhada).
    - Janelas sobrepostas do mesmo trecho em treino e teste inflacionam o desempenho.
    - Relate **acurácia balanceada** ou **kappa** (classes desbalanceadas), com **intervalo de confiança** e comparação com **baselines** simples.

    [Brookshire et al. (2024)](https://doi.org/10.3389/fnins.2024.1373515) mostram que a divisão por segmento em vez de por sujeito infla métricas de forma dramática em EEG translacional.

![Vazamento de dados na validação cruzada](../assets/figuras/vazamento_validacao.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Simulação de 40 sujeitos (metade de cada grupo), 50 janelas cada, com uma "impressão digital" própria de cada sujeito e um efeito de grupo pequeno. À esquerda, dividir por **janela** põe janelas do mesmo sujeito no treino e no teste (vermelho); dividir por **sujeito** deixa sujeitos inteiros de fora. À direita, o mesmo classificador (regressão logística) acerta 77 % com a divisão por janela, porque reconhece o sujeito e não o grupo, e 49 % com a divisão por sujeito, no nível do acaso: o efeito de grupo é pequeno demais para ser detectado.
///

## Referências

1. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
2. Lawhern VJ, Solon AJ, Waytowich NR, et al. EEGNet: a compact convolutional neural network for EEG-based brain–computer interfaces. *J Neural Eng*. 2018;15(5):056013. [doi:10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c)
3. Song Y, Zheng Q, Liu B, Gao X. EEG Conformer: convolutional transformer for EEG decoding and visualization. *IEEE Trans Neural Syst Rehabil Eng*. 2023;31:710–719. [doi:10.1109/TNSRE.2022.3230250](https://doi.org/10.1109/TNSRE.2022.3230250)
4. Altaheri H, Muhammad G, Alsulaiman M. Physics-informed attention temporal convolutional network for EEG-based motor imagery classification. *IEEE Trans Ind Inform*. 2023;19(2):2249–2258. [doi:10.1109/TII.2022.3197419](https://doi.org/10.1109/TII.2022.3197419)
5. Chambon S, Galtier MN, Arnal PJ, Wainrib G, Gramfort A. A deep learning architecture for temporal sleep stage classification using multivariate and multimodal time series. *IEEE Trans Neural Syst Rehabil Eng*. 2018;26(4):758–769. [doi:10.1109/TNSRE.2018.2813138](https://doi.org/10.1109/TNSRE.2018.2813138)
6. Perslev M, Darkner S, Kempfner L, et al. U-Sleep: resilient high-frequency sleep staging. *npj Digit Med*. 2021;4:72. [doi:10.1038/s41746-021-00440-5](https://doi.org/10.1038/s41746-021-00440-5)
7. Jiang WB, Zhao LM, Lu BL. Large brain model for learning generic representations with tremendous EEG data in BCI. *ICLR*. 2024. [arXiv:2405.18765](https://arxiv.org/abs/2405.18765)
8. Kostas D, Aroca-Ouellette S, Rudzicz F. BENDR: using transformers and a contrastive self-supervised learning task to learn from massive amounts of EEG data. *Front Hum Neurosci*. 2021;15:653659. [doi:10.3389/fnhum.2021.653659](https://doi.org/10.3389/fnhum.2021.653659)
9. Yang C, Westover MB, Sun J. BIOT: biosignal transformer for cross-data learning in the wild. *NeurIPS*. 2023. [arXiv:2305.10351](https://arxiv.org/abs/2305.10351)
10. Roy Y, Banville H, Albuquerque I, et al. Deep learning-based electroencephalography analysis: a systematic review. *J Neural Eng*. 2019;16(5):051001. [doi:10.1088/1741-2552/ab260c](https://doi.org/10.1088/1741-2552/ab260c)
11. Brookshire G, Kasper J, Blauch NM, et al. Data leakage in deep learning studies of translational EEG. *Front Neurosci*. 2024;18:1373515. [doi:10.3389/fnins.2024.1373515](https://doi.org/10.3389/fnins.2024.1373515)
12. Supratak A, Dong H, Wu C, Guo Y. DeepSleepNet: a model for automatic sleep stage scoring based on raw single-channel EEG. *IEEE Trans Neural Syst Rehabil Eng*. 2017;25(11):1998–2008. [doi:10.1109/TNSRE.2017.2721116](https://doi.org/10.1109/TNSRE.2017.2721116)
13. Braindecode. *Documentation and model zoo*. [braindecode.org](https://braindecode.org)
