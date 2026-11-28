# MOABB: benchmark de interfaces cérebro-computador

!!! abstract "Resumo"
    **MOABB** (*Mother of All BCI Benchmarks*) padroniza **datasets** (161 na versão 1.7), **paradigmas** (imagética motora, P300/ERP, SSVEP, c-VEP, repouso) e **avaliações** (intra-sessão, entre sessões, entre sujeitos) para comparar algoritmos de BCI de forma justa e reprodutível. Baixa os dados automaticamente, devolve `X, y, metadata` (ou epochs do MNE) e roda pipelines scikit-learn com validação cruzada adequada. O Braindecode lê qualquer dataset do MOABB com `MOABBDataset`.

## Conceitos

| Conceito | Classes | Função |
|---|---|---|
| **Dataset** | `BNCI2014_001`, `Cho2017`, `Lee2019_MI`, `Schirrmeister2017`, `ErpCore2021_P3`, `Kalunga2016` (SSVEP)… | Download e leitura em MNE |
| **Paradigma** | `MotorImagery`, `LeftRightImagery`, `FilterBankMotorImagery`, `P300`, `SSVEP`, `FilterBankSSVEP`, `CVEP`, `RestingStateToP300Adapter` | Define eventos, filtro, janela e reamostragem; produz `X, y, metadata` |
| **Avaliação** | `WithinSessionEvaluation`, `CrossSessionEvaluation`, `CrossSubjectEvaluation` | Esquema de validação |
| **Pipelines** | Dicionário `{nome: sklearn.Pipeline}` | Algoritmos comparados |

## Exemplo executável

```python
import warnings
warnings.filterwarnings("ignore")
import moabb
from moabb.datasets import BNCI2014_001
from moabb.paradigms import LeftRightImagery
from moabb.evaluations import WithinSessionEvaluation
from sklearn.pipeline import make_pipeline
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from mne.decoding import CSP
from pyriemann.estimation import Covariances
from pyriemann.tangentspace import TangentSpace

moabb.set_log_level("warning")
dataset = BNCI2014_001()
dataset.subject_list = [3]                                  # um sujeito, para ser rápido
paradigma = LeftRightImagery(fmin=8, fmax=32, resample=128)

X, y, meta = paradigma.get_data(dataset=dataset, subjects=[3])
print(X.shape, set(y), meta[["subject", "session", "run"]].drop_duplicates().shape[0], "runs")

pipelines = {
    "CSP+LDA": make_pipeline(CSP(n_components=8), LinearDiscriminantAnalysis()),
    "TS+LR": make_pipeline(Covariances("oas"), TangentSpace(metric="riemann"), LogisticRegression(max_iter=1000)),
}
avaliacao = WithinSessionEvaluation(paradigm=paradigma, datasets=[dataset], overwrite=True, hdf5_path=None)
resultados = avaliacao.process(pipelines)
print(resultados.groupby(["pipeline", "session"])["score"].mean().round(3))
```

O `score` padrão para duas classes é a **ROC AUC**. Para comparar pipelines em muitos datasets e sujeitos, use `moabb.analysis.plotting.score_plot` e `moabb.analysis.meta_analysis` (testes estatísticos pareados entre pipelines).

## Datasets por paradigma (seleção)

| Paradigma | Datasets (exemplos) |
|---|---|
| Imagética motora | `BNCI2014_001` (IV-2a, 9 sujeitos, 4 classes), `BNCI2014_004` (IV-2b), `Cho2017` (52), `Lee2019_MI` (54), `Schirrmeister2017` (HGD, 14), `PhysionetMI` (109), `Shin2017A`, `Weibo2014`, `Zhou2016`, `Dreyer2023` (87) |
| P300 / ERP | `BNCI2014_008` (ALS), `BNCI2014_009`, `BNCI2015_003` (AMUSE), `EPFLP300`, `BI2012`–`BI2015b` (Brain Invaders), `Lee2019_ERP`, `ErpCore2021_*` (P3, N170, MMN, N400, N2pc, LRP, ERN) |
| SSVEP | `Kalunga2016`, `Nakanishi2015`, `Wang2016` (benchmark 40 alvos), `MAMEM1–3`, `Lee2019_SSVEP` |
| c-VEP | `Thielen2015`, `Thielen2021`, `CastillosCVEP*` |
| Repouso | `Cattan2019_PHMD`, `Hinss2021`, `Rodrigues2017` |

Lista completa: `moabb.datasets.utils.dataset_list` ou a [documentação do MOABB](https://moabb.neurotechx.com/docs/dataset_summary.html).

## Integração com Braindecode

```python
# nao-executar (ver Trilha 12)
from braindecode.datasets import MOABBDataset
ds = MOABBDataset(dataset_name="Lee2019_MI", subject_ids=[1, 2, 3])
```

## Referências

1. Jayaram V, Barachant A. MOABB: trustworthy algorithm benchmarking for BCIs. *J Neural Eng*. 2018;15(6):066011. [doi:10.1088/1741-2552/aadea0](https://doi.org/10.1088/1741-2552/aadea0)
2. Chevallier S, Carrara I, Aristimunha B, et al. The largest EEG-based BCI reproducibility study for open science: the MOABB benchmark. *arXiv*. 2024. [arXiv:2404.15319](https://arxiv.org/abs/2404.15319)
3. Aristimunha B, Carrara I, Guetschel P, et al. *Mother of all BCI Benchmarks (MOABB)*. Zenodo. [doi:10.5281/zenodo.10034223](https://doi.org/10.5281/zenodo.10034223)
4. Tangermann M, Müller KR, Aertsen A, et al. Review of the BCI Competition IV. *Front Neurosci*. 2012;6:55. [doi:10.3389/fnins.2012.00055](https://doi.org/10.3389/fnins.2012.00055)
5. MOABB documentation. [moabb.neurotechx.com](https://moabb.neurotechx.com/)
