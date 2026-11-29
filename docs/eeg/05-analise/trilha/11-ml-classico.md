# 11 · Machine learning clássico

!!! abstract "Objetivo"
    Construir e **avaliar corretamente** classificadores de EEG com scikit-learn, MNE e pyRiemann: **(1)** features de potência de banda + regressão logística; **(2)** **CSP + LDA** (padrão para imagética motora); **(3)** **geometria Riemanniana** (covariâncias → espaço tangente); **(4)** validação **intra** e **entre sujeitos** (leave-one-subject-out); **(5)** **decodificação temporal** de ERPs com `SlidingEstimator` e interpretação por **padrões** ([Haufe et al., 2014](https://doi.org/10.1016/j.neuroimage.2013.10.067)).

## 1. Dados: imagética das mãos esquerda × direita (5 sujeitos)

```python
import mne
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, cross_val_score, LeaveOneGroupOut
from mne.decoding import CSP

def dados_sujeito(s):
    fs = mne.datasets.eegbci.load_data(subjects=s, runs=[4, 8, 12], update_path=True)
    raw = mne.concatenate_raws([mne.io.read_raw_edf(f, preload=True) for f in fs])
    mne.datasets.eegbci.standardize(raw)
    raw.set_montage("standard_1005")
    raw.filter(7.0, 30.0, fir_design="firwin", skip_by_annotation="edge")     # μ + β
    ev, _ = mne.events_from_annotations(raw, event_id={"T1": 0, "T2": 1})
    ep = mne.Epochs(raw, ev, {"esquerda": 0, "direita": 1}, tmin=0.5, tmax=2.5, baseline=None,
                    picks="eeg", preload=True)
    return ep.get_data(), ep.events[:, 2], ep.info

dados = {s: dados_sujeito(s) for s in [1, 2, 3, 4, 5]}
X1, y1, info = dados[1]
print(X1.shape, np.bincount(y1))
```

A janela de 0,5–2,5 s após a instrução exclui a resposta visual inicial e cobre o ERD.

## 2. Features de potência de banda + regressão logística

```python
from mne.decoding import PSDEstimator, Vectorizer
from sklearn.base import BaseEstimator, TransformerMixin

class LogBandPower(BaseEstimator, TransformerMixin):
    """Potência log por canal em bandas definidas (μ e β)."""
    def __init__(self, sfreq, bandas=((8, 13), (13, 30))):
        self.sfreq, self.bandas = sfreq, bandas
    def fit(self, X, y=None):
        return self
    def transform(self, X):
        psd, f = mne.time_frequency.psd_array_welch(X, self.sfreq, fmin=4, fmax=35, n_fft=128, verbose=False)
        return np.concatenate([np.log(psd[..., (f >= a) & (f < b)].mean(-1)) for a, b in self.bandas], axis=1)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
pipe_bp = make_pipeline(LogBandPower(info["sfreq"]), StandardScaler(), LogisticRegression(C=0.1, max_iter=1000))
print("Potência de banda + LogReg (sujeito 1):", cross_val_score(pipe_bp, X1, y1, cv=cv).mean().round(3))
```

## 3. CSP + LDA

```python
pipe_csp = make_pipeline(CSP(n_components=6, reg="ledoit_wolf", log=True), LinearDiscriminantAnalysis())
res = {}
for s, (X, y, _) in dados.items():
    res[s] = cross_val_score(pipe_csp, X, y, cv=cv, scoring="accuracy").mean()
print("CSP+LDA intra-sujeito:", {k: round(v, 2) for k, v in res.items()}, "| média:", round(np.mean(list(res.values())), 3))

csp = CSP(n_components=6, reg="ledoit_wolf", log=True).fit(X1, y1)
csp.plot_patterns(info, ch_type="eeg", units="Padrões (u.a.)", size=1.2)   # padrões ≈ fontes de ERD
```

O **CSP** encontra filtros espaciais \(w\) que maximizam a razão de variâncias entre classes:

\[
w^* = \arg\max_w \frac{w^\top C_1 w}{w^\top C_2 w}
\]

(problema de autovalores generalizado). Os **padrões** (`plot_patterns`), e não os filtros, devem ser interpretados fisiologicamente ([Blankertz et al., 2008](https://doi.org/10.1109/MSP.2008.4408441); [Haufe et al., 2014](https://doi.org/10.1016/j.neuroimage.2013.10.067)).

## 4. Geometria Riemanniana

```python
from pyriemann.estimation import Covariances
from pyriemann.tangentspace import TangentSpace
from pyriemann.classification import MDM

pipe_ts = make_pipeline(Covariances(estimator="oas"), TangentSpace(metric="riemann"),
                        LogisticRegression(C=1.0, max_iter=1000))
pipe_mdm = make_pipeline(Covariances(estimator="oas"), MDM(metric="riemann"))
for nome, p in [("Espaço tangente + LogReg", pipe_ts), ("MDM", pipe_mdm)]:
    acc = np.mean([cross_val_score(p, X, y, cv=cv).mean() for X, y, _ in dados.values()])
    print(f"{nome}: {acc:.3f}")
```

Matrizes de covariância vivem numa variedade de matrizes simétricas positivas definidas. Métodos Riemannianos respeitam essa geometria e estão entre os mais robustos para BCI ([Barachant et al., 2012](https://doi.org/10.1109/TBME.2011.2172210); [Congedo et al., 2017](https://doi.org/10.1080/2326263X.2017.1297192)).

## 5. Entre sujeitos (leave-one-subject-out)

```python
X_all = np.concatenate([d[0] for d in dados.values()])
y_all = np.concatenate([d[1] for d in dados.values()])
grupos = np.concatenate([[s] * len(d[1]) for s, d in dados.items()])
logo = LeaveOneGroupOut()
acc_inter = cross_val_score(pipe_ts, X_all, y_all, groups=grupos, cv=logo)
print("Entre sujeitos (LOSO), espaço tangente:", np.round(acc_inter, 2), "| média:", acc_inter.mean().round(3))
```

!!! danger "Variabilidade entre sujeitos e vazamento"
    O desempenho **entre sujeitos** costuma ser bem menor que o intra-sujeito. Nunca relate acurácia intra-sujeito como se fosse generalização para novos pacientes. Toda etapa ajustada aos dados (filtros espaciais, normalização, seleção de features) deve ficar **dentro** do pipeline de validação cruzada.

## 6. Nível de acaso e significância

```python
from sklearn.model_selection import permutation_test_score
score, perm_scores, pvalor = permutation_test_score(pipe_csp, X1, y1, cv=cv, n_permutations=100, random_state=0)
print(f"Acurácia = {score:.3f}; acaso (média das permutações) = {perm_scores.mean():.3f}; p = {pvalor:.3f}")
```

Com poucos ensaios, o acaso empírico pode ficar bem acima de 50 % ([Combrisson & Jerbi, 2015](https://doi.org/10.1016/j.jneumeth.2015.01.010)). Teste por permutação.

## 7. Decodificação temporal de ERPs (ERN)

```python
from mne.decoding import SlidingEstimator, cross_val_multiscore, LinearModel, get_coef

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.resample(128).filter(0.1, 20.0).set_eeg_reference(["P9", "P10"])
raw.set_montage("standard_1005", match_case=False, on_missing="warn")
events, event_id = mne.events_from_annotations(raw)
inv = {v: k for k, v in event_id.items()}
stim = [v for k, v in event_id.items() if k.startswith("stimulus")]
linhas = []
for i, (amostra, _, cod) in enumerate(events):
    if inv[cod].startswith("response"):
        ant = events[:i][np.isin(events[:i, 2], stim)]
        if len(ant):
            linhas.append([amostra, 0, 1 if inv[cod].endswith(inv[ant[-1, 2]].split("_")[-1]) else 0])
ep = mne.Epochs(raw, np.array(linhas), {"erro": 0, "correta": 1}, tmin=-0.2, tmax=0.6, baseline=(-0.2, 0),
                picks="eeg", reject=dict(eeg=150e-6), preload=True)
X, y = ep.get_data(), ep.events[:, 2]

clf = make_pipeline(StandardScaler(), LinearModel(LogisticRegression(class_weight="balanced", max_iter=1000)))
sliding = SlidingEstimator(clf, scoring="roc_auc", n_jobs=None)
scores = cross_val_multiscore(sliding, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0)).mean(0)
t_max = ep.times[np.argmax(scores)]
print(f"AUC máxima {scores.max():.2f} em {t_max * 1000:.0f} ms após a resposta")

sliding.fit(X, y)
padroes = get_coef(sliding, "patterns_", inverse_transform=True)      # (canais, tempos)
evk_padroes = mne.EvokedArray(padroes, ep.info, tmin=ep.times[0])
evk_padroes.plot_joint(times=[t_max], title="Padrões do decodificador (Haufe)")
```

## Resultados obtidos na execução de teste

| Abordagem | Resultado |
|---|---|
| Potência de banda + LogReg (sujeito 1) | 0,58 |
| CSP+LDA intra-sujeito (sujeitos 1–5) | 0,69 · 0,84 · 0,49 · 0,49 · 0,49 (média 0,60) |
| Espaço tangente + LogReg (média intra) | 0,64 |
| MDM (média intra) | 0,55 |
| **Entre sujeitos (LOSO)** | **0,51 (acaso)** |
| CSP+LDA sujeito 1: permutação | 0,69 vs acaso empírico 0,49, p = 0,01 |
| ERN: decodificação temporal | AUC máx. 0,86 a ~330 ms após a resposta |

**Lições:** (1) a variabilidade entre sujeitos é enorme: 3 dos 5 ficam no nível do acaso com 45 ensaios (*BCI inefficiency*, dados curtos); (2) **generalizar para um sujeito novo é muito mais difícil** que treinar e testar no mesmo sujeito; (3) o teste por permutação confirma o desempenho do sujeito 1; (4) erros são decodificáveis do EEG com alta AUC, com máximo depois da ERN, na janela da Pe.

## Resumo: que método usar

| Problema | Primeiro método a tentar |
|---|---|
| Imagética motora (2–4 classes) | CSP+LDA, Riemann (espaço tangente) |
| ERP (P300, ERN) | xDAWN + Riemann, ou LDA com *shrinkage* sobre amplitudes médias em janelas |
| Estado/condição em repouso (patológico × normal) | Potência de banda (log) + LogReg ou Random Forest; Riemann |
| Muitos dados e sinais longos | Deep learning ([Trilha 12](12-deep-learning.md)) |

## Exercícios

1. Inclua a etapa `mne.decoding.Scaler(info)` antes do CSP e compare.
2. Aplique `GeneralizingEstimator` aos dados da ERN e plote a matriz de generalização temporal.
3. Use MOABB ([página](../../07-datasets/moabb.md)) para comparar CSP+LDA e espaço tangente em 3 datasets.

## Referências

1. Blankertz B, Tomioka R, Lemm S, Kawanabe M, Müller KR. Optimizing spatial filters for robust EEG single-trial analysis. *IEEE Signal Process Mag*. 2008;25(1):41–56. [doi:10.1109/MSP.2008.4408441](https://doi.org/10.1109/MSP.2008.4408441)
2. Barachant A, Bonnet S, Congedo M, Jutten C. Multiclass brain–computer interface classification by Riemannian geometry. *IEEE Trans Biomed Eng*. 2012;59(4):920–928. [doi:10.1109/TBME.2011.2172210](https://doi.org/10.1109/TBME.2011.2172210)
3. Congedo M, Barachant A, Bhatia R. Riemannian geometry for EEG-based brain-computer interfaces; a primer and a review. *Brain-Comput Interfaces*. 2017;4(3):155–174. [doi:10.1080/2326263X.2017.1297192](https://doi.org/10.1080/2326263X.2017.1297192)
4. Haufe S, Meinecke F, Görgen K, et al. On the interpretation of weight vectors of linear models in multivariate neuroimaging. *NeuroImage*. 2014;87:96–110. [doi:10.1016/j.neuroimage.2013.10.067](https://doi.org/10.1016/j.neuroimage.2013.10.067)
5. King JR, Dehaene S. Characterizing the dynamics of mental representations: the temporal generalization method. *Trends Cogn Sci*. 2014;18(4):203–210. [doi:10.1016/j.tics.2014.01.002](https://doi.org/10.1016/j.tics.2014.01.002)
6. Combrisson E, Jerbi K. Exceeding chance level by chance: the caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy. *J Neurosci Methods*. 2015;250:126–136. [doi:10.1016/j.jneumeth.2015.01.010](https://doi.org/10.1016/j.jneumeth.2015.01.010)
7. Varoquaux G, Raamana PR, Engemann DA, et al. Assessing and tuning brain decoders: cross-validation, caveats, and guidelines. *NeuroImage*. 2017;145:166–179. [doi:10.1016/j.neuroimage.2016.10.038](https://doi.org/10.1016/j.neuroimage.2016.10.038)
8. Pedregosa F, Varoquaux G, Gramfort A, et al. Scikit-learn: machine learning in Python. *J Mach Learn Res*. 2011;12:2825–2830. [jmlr.org](https://jmlr.org/papers/v12/pedregosa11a.html)
9. Lotte F, Bougrain L, Cichocki A, et al. A review of classification algorithms for EEG-based brain–computer interfaces: a 10 year update. *J Neural Eng*. 2018;15(3):031005. [doi:10.1088/1741-2552/aab2f2](https://doi.org/10.1088/1741-2552/aab2f2)
