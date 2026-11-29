# EEGDash: referência da API e tutorial

!!! abstract "Resumo"
    **Classes principais**: `EEGDash` (cliente de metadados: `find`, `find_one`, `count`, `exists`, `find_datasets`, `search_datasets`, `get_dataset`), `EEGDashDataset` (registros selecionados → `BaseConcatDataset` do Braindecode, com download sob demanda) e `EEGChallengeDataset` (releases do desafio EEG 2025/HBN). Módulos auxiliares: `eegdash.features` (extração de features em janelas), `eegdash.hbn` (utilitários HBN) e `eegdash.dataset` (classes prontas por dataset, ex.: `DS002718`). O **tutorial** abaixo é executável e foi testado: busca → metadados → download de um dataset P300 → ERP no MNE → janelas no Braindecode → classificação entre sujeitos → features.

## Referência

### `EEGDash`: busca de metadados

```python
# nao-executar (referência de assinaturas)
from eegdash import EEGDash
cliente = EEGDash(database="eegdash", api_url=None, auth_token=None)

cliente.find(query=None, /, **filtros)        # lista de registros (dicts); filtros viram consulta MongoDB
cliente.find_one(query=None, /, **filtros)    # primeiro registro ou None
cliente.count(query=None, /, **filtros)       # nº de registros
cliente.exists(query=None, /, **filtros)      # bool
cliente.find_datasets(query=None, limit=1000) # documentos de datasets
cliente.search_datasets(modality=None, task=None, clinical_group=None, source=None,
                        n_subjects_min=None, license=None, limit=100)   # DataFrame resumido
cliente.get_dataset("ds002718")               # metadados completos de um dataset
```

| Forma do filtro | Exemplo | Consulta gerada |
|---|---|---|
| Escalar | `find(dataset="ds002718", subject="012")` | igualdade |
| Lista | `find(dataset="ds002718", subject=["012", "013"])` | `$in` |
| Consulta completa | `find({"dataset": "ds002718", "nchans": {"$gte": 64}})` | MongoDB |
| Combinação | `find({"sampling_frequency": {"$gte": 250}}, task="rest")` | AND |
| Paginação | `find(dataset="...", limit=100, skip=200)` | — |

### `EEGDashDataset`: dados prontos para MNE/Braindecode

```python
# nao-executar (referência)
from eegdash import EEGDashDataset
ds = EEGDashDataset(
    cache_dir="./dados_eegdash",       # onde os arquivos BIDS são guardados
    dataset="ds002718",                # obrigatório (aqui ou em query)
    subject=["012", "013"], task="FaceRecognition", session=None, run=None,
    query=None,                        # consulta MongoDB adicional (AND)
    description_fields=["subject", "session", "run", "task", "age", "sex"],
    target_name=None,                  # campo de description usado como alvo (ex.: "age", "p_factor")
    remove_nan_targets=False,
    download=True,                     # False: só usa arquivos locais em cache_dir/dataset
    n_jobs=-1, on_error="raise",       # "warn"/"skip" para registros corrompidos
)
len(ds); ds.description                 # DataFrame (um registro por linha)
raw = ds.datasets[0].raw                # mne.io.Raw (carregado sob demanda)
```

`EEGDashDataset` **é** um `braindecode.datasets.BaseConcatDataset`: funciona com `preprocess`, `create_windows_from_events`, `create_fixed_length_windows`, `split` e `EEGClassifier`.

### `EEGChallengeDataset` (HBN, desafio EEG 2025)

```python
# nao-executar (dados grandes)
from eegdash import EEGChallengeDataset
ds = EEGChallengeDataset(release="R5", mini=True, cache_dir="./hbn",
                         task="contrastChangeDetection", description_fields=["subject", "age", "sex", "p_factor"])
```

Releases `R1`–`R11` mapeiam para `ds005505`–`ds005516` (OpenNeuro). `mini=True` usa o subconjunto oficial reduzido.

### `eegdash.features`

| Item | Descrição |
|---|---|
| `extract_features(concat_dataset, features, batch_size=512, n_jobs=1)` | Aplica funções de features a cada janela → `FeaturesConcatDataset` (`.to_dataframe()`) |
| `FeatureExtractor(dict_de_funcoes, preprocessor=None)` | Composição com pré-processamento compartilhado (ex.: espectro) |
| `fit_feature_extractors(...)` | Para features treináveis (ex.: CSP) |
| Sinal | `signal_mean`, `signal_variance`, `signal_std`, `signal_skewness`, `signal_kurtosis`, `signal_root_mean_square`, `signal_peak_to_peak`, `signal_line_length`, `signal_zero_crossings`, `signal_hjorth_activity/mobility/complexity`, `signal_decorrelation_time`, `signal_quantile` |
| Espectro | `spectral_bands_power`, `spectral_entropy`, `spectral_edge`, `spectral_hjorth_*`, `spectral_slope`… (com `spectral_preprocessor`) |
| Complexidade | `complexity_sample_entropy`, `complexity_approx_entropy`, `complexity_svd_entropy`, `complexity_lempel_ziv`, `complexity_hurst_exp`, `complexity_detrended_fluctuation_analysis`, `complexity_multiscale_entropy` |
| Dimensão fractal | `dimensionality_higuchi_fractal_dim`, `dimensionality_katz_fractal_dim`, `dimensionality_petrosian_fractal_dim` |
| Conectividade | `connectivity_magnitude_square_coherence`, `connectivity_imaginary_coherence`, `connectivity_phase_locking_value`, `connectivity_phase_lag_index`, `connectivity_weighted_phase_lag_index`, `connectivity_lagged_coherence`… |
| Multivariado | `CommonSpatialPattern` |

## Tutorial executável: P300 (BNCI 2015-003) do início ao fim

Dataset **nm000189** (BNCI 2015-003): soletrador **auditivo** baseado em P300 com pistas espaciais (paradigma **AMUSE**; [Schreuder et al., 2010](https://doi.org/10.1371/journal.pone.0009813), [2011](https://doi.org/10.3389/fnins.2011.00112)). O participante conta mentalmente os sons vindos de uma das seis direções. Tem 10 sujeitos saudáveis, 8 canais (Fz, Cz, P3, Pz, P4, PO7, Oz, PO8), 256 Hz, referência no nariz e eventos `Target`/`NonTarget`. É pequeno (~23 MB), ideal para aprender.

### 1. Descobrir datasets

```python
import logging
logging.getLogger("httpx").setLevel(logging.WARNING)        # silencia o log de cada requisição HTTP

import numpy as np
import pandas as pd
from eegdash import EEGDash

cliente = EEGDash()
print("Registros no banco:", cliente.count({}))

catalogo = pd.DataFrame(cliente.find_datasets({}, limit=1000))
catalogo["tamanho_MB"] = pd.to_numeric(catalogo["size_bytes"], errors="coerce") / 1e6
eeg = catalogo[catalogo["recording_modality"].astype(str).str.contains("eeg")]
print("Datasets com EEG:", len(eeg))

# Exemplo: datasets pequenos cujo nome menciona P300
p300 = eeg[eeg["name"].str.contains("P300", case=False, na=False)].sort_values("tamanho_MB")
print(p300[["dataset_id", "name", "tamanho_MB", "total_files"]].head(8).to_string(index=False))
```

### 2. Inspecionar um dataset e seus registros

```python
info = cliente.get_dataset("nm000189")
print(info["name"], "| licença:", info["license"], "| DOI:", info["dataset_doi"])

registros = cliente.find(dataset="nm000189")
tabela = pd.DataFrame(registros)[["subject", "session", "run", "task", "sampling_frequency", "nchans", "ntimes"]]
print(tabela.sort_values(["subject", "run"]).head())
print("Sujeitos:", sorted(tabela["subject"].unique(), key=int))
```

### 3. Baixar e abrir no MNE

```python
from eegdash import EEGDashDataset
import mne

ds = EEGDashDataset(cache_dir="dados_eegdash", dataset="nm000189")       # 20 registros (10 sujeitos × 2 runs)
print(ds.description[["subject", "session", "run", "task"]].head())

# Os dois registros (runs de calibração e de teste) do sujeito 1, concatenados
idx = ds.description.index[ds.description["subject"] == "1"]
raw = mne.concatenate_raws([ds.datasets[i].raw.copy().load_data() for i in idx])
print(raw)
print("Eventos:", sorted(set(raw.annotations.description)))
```

### 4. ERP P300 de um sujeito (MNE)

```python
raw_f = raw.copy().filter(0.5, 20.0)
events, event_id = mne.events_from_annotations(raw_f, event_id={"Target": 1, "NonTarget": 2})
ep = mne.Epochs(raw_f, events, event_id, tmin=-0.2, tmax=0.8, baseline=(-0.2, 0), preload=True)
alvo, nao = ep["Target"].average(), ep["NonTarget"].average()
print("Ensaios: alvo", alvo.nave, "| não alvo", nao.nave)
mne.viz.plot_compare_evokeds({"alvo": alvo, "não alvo": nao}, picks="Cz")
p3 = lambda e, ch: e.copy().pick(ch).crop(0.25, 0.6).data.mean() * 1e6
for ch in ["Fz", "Cz", "Pz"]:
    print(f"{ch} (250–600 ms): alvo {p3(alvo, ch):+.2f} µV × não alvo {p3(nao, ch):+.2f} µV")
```

### 5. Janelas com Braindecode e classificação entre sujeitos

```python
from braindecode.preprocessing import preprocess, Preprocessor, Filter, Pick, create_windows_from_events

preprocess(ds, [Pick(picks="eeg"), Filter(l_freq=0.5, h_freq=20.0),
                Preprocessor(lambda x: x * 1e6)], n_jobs=1)            # V → µV
sfreq = ds.datasets[0].raw.info["sfreq"]
janelas = create_windows_from_events(ds, trial_start_offset_samples=0,
                                     trial_stop_offset_samples=int(0.8 * sfreq),   # janela = 0 a 0,8 s após o som
                                     mapping={"NonTarget": 0, "Target": 1}, preload=True)
meta = janelas.get_metadata()
X = np.stack([janelas[i][0] for i in range(len(janelas))])            # (janelas, canais, tempos)
y = meta["target"].to_numpy()
grupos = meta["subject"].to_numpy()
print(X.shape, "| alvos:", np.bincount(y))

from sklearn.pipeline import make_pipeline
from sklearn.model_selection import LeaveOneGroupOut, cross_val_score
from pyriemann.estimation import XdawnCovariances
from pyriemann.tangentspace import TangentSpace
from sklearn.linear_model import LogisticRegression

clf = make_pipeline(XdawnCovariances(nfilter=4, estimator="oas"), TangentSpace(),
                    LogisticRegression(class_weight="balanced", max_iter=1000))
auc = cross_val_score(clf, X, y, groups=grupos, cv=LeaveOneGroupOut(), scoring="roc_auc")
print("AUC por sujeito deixado de fora:", np.round(auc, 2), "| média:", auc.mean().round(3))
```

O pipeline **xDAWN + covariâncias + espaço tangente** é um dos mais robustos para P300 ([Barachant & Congedo, 2014](https://arxiv.org/abs/1409.0107)). A avaliação **deixa um sujeito de fora** (generalização para pessoas novas).

??? example "Resultados obtidos (execução de teste)"
    - Sujeito 1, 150 alvos × 5250 não alvos: amplitude média 250–600 ms **Cz +1,8 µV × −0,1 µV**; **Pz +2,1 µV × −0,2 µV**. O P300 **auditivo** é menor que o visual e tem distribuição centroparietal.
    - 25.200 janelas (2.700 alvos), 8 canais × 204 amostras.
    - **AUC entre sujeitos (LOSO): 0,60** em média (0,45–0,70), **por ensaio único**. Soletradores reais acumulam várias repetições (iterações) antes de decidir, o que eleva muito a acurácia. Treinar por sujeito (calibração) também ajuda.

### 6. Extração de features com `eegdash.features`

```python
from eegdash.features import extract_features, signal_variance, signal_line_length, signal_hjorth_mobility

feats = extract_features(janelas, {"variancia": signal_variance, "line_length": signal_line_length,
                                   "hjorth_mob": signal_hjorth_mobility}, batch_size=256)
df = feats.to_dataframe()
print(df.shape)
print(df.iloc[:3, :6])
```

### 7. Uma consulta mais complexa (somente metadados)

```python
# Registros de EEG com ≥ 64 canais e taxa ≥ 500 Hz em dois datasets de exemplo
q = {"dataset": {"$in": ["ds002718", "ds003061"]}, "nchans": {"$gte": 64}, "sampling_frequency": {"$gte": 500}}
print("Registros encontrados:", cliente.count(q))
```

!!! tip "Boas práticas"
    - Use um `cache_dir` persistente e compartilhado: os arquivos não são baixados de novo.
    - Filtre por metadados **antes** de baixar.
    - Para treinar com **muitos datasets**, harmonize canais (`Pick`, `InterpolateTo`, `EqualizeChannels`) e taxa (`Resample`) com os pré-processadores do Braindecode.
    - Registre os **IDs, versões e filtros** usados (reprodutibilidade) e cite cada dataset.

## Referências

1. EEGDash. *Documentação*. [eegdash.org](https://eegdash.org) · [github.com/eegdash/EEGDash](https://github.com/eegdash/EEGDash)
2. Schreuder M, Blankertz B, Tangermann M. A new auditory multi-class brain-computer interface paradigm: spatial hearing as an informative cue. *PLoS One*. 2010;5(4):e9813. [doi:10.1371/journal.pone.0009813](https://doi.org/10.1371/journal.pone.0009813)
3. Schreuder M, Rost T, Tangermann M. Listen, you are writing! Speeding up online spelling with a dynamic auditory BCI. *Front Neurosci*. 2011;5:112. [doi:10.3389/fnins.2011.00112](https://doi.org/10.3389/fnins.2011.00112)
4. Rivet B, Souloumiac A, Attina V, Gibert G. xDAWN algorithm to enhance evoked potentials: application to brain–computer interface. *IEEE Trans Biomed Eng*. 2009;56(8):2035–2043. [doi:10.1109/TBME.2009.2012869](https://doi.org/10.1109/TBME.2009.2012869)
5. Barachant A, Congedo M. A plug&play P300 BCI using information geometry. *arXiv*. 2014. [arXiv:1409.0107](https://arxiv.org/abs/1409.0107)
6. Delorme A, Truong D, Youn C, et al. NEMAR. *Database*. 2022;2022:baac096. [doi:10.1093/database/baac096](https://doi.org/10.1093/database/baac096)
7. Schirrmeister RT, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
