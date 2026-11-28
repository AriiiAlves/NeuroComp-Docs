# 04 · Eventos e epochs

!!! abstract "Objetivo"
    Extrair **eventos** das anotações, criar **epochs** com linha de base e rejeição, inspecionar o **drop log**, equilibrar condições, usar **metadata** para seleções complexas e criar epochs de duração fixa. Conceitos em [Eventos, anotações e epochs](../../03-dados/eventos-anotacoes-epochs.md).

## 1. Dados de movimento real (punho esquerdo × direito)

Runs 3, 7 e 11 do EEGBCI: o sujeito abre e fecha o punho esquerdo (`T1`) ou direito (`T2`) conforme um alvo na tela; `T0` = repouso.

```python
import mne
import numpy as np
import pandas as pd

arquivos = mne.datasets.eegbci.load_data(subjects=1, runs=[3, 7, 11], update_path=True)
raw = mne.concatenate_raws([mne.io.read_raw_edf(f, preload=True) for f in arquivos])
mne.datasets.eegbci.standardize(raw)
raw.set_montage("standard_1005")
raw.filter(0.5, 40.0)
raw.set_eeg_reference("average")
print(raw.annotations)
print(sorted(set(raw.annotations.description)))   # inclui 'BAD boundary' e 'EDGE boundary' da concatenação
```

## 2. De anotações para eventos

```python
events, event_id = mne.events_from_annotations(raw, event_id={"T0": 1, "T1": 2, "T2": 3})
print(event_id)
print(events[:5])          # [amostra, valor anterior, código]
print("Contagem:", {k: int((events[:, 2] == v).sum()) for k, v in event_id.items()})
mne.viz.plot_events(events, sfreq=raw.info["sfreq"], first_samp=raw.first_samp,
                    event_id={"repouso": 1, "esquerda": 2, "direita": 3})
```

## 3. Criar epochs

```python
event_id_legivel = {"repouso": 1, "movimento/esquerda": 2, "movimento/direita": 3}
epochs_todas = mne.Epochs(
    raw, events, event_id=event_id_legivel,
    tmin=-1.0, tmax=3.0,               # 1 s antes até 3 s depois do início do alvo
    baseline=(-1.0, -0.1),
    picks="eeg",
    reject=None,                       # primeiro, sem rejeição: vamos olhar as amplitudes
    reject_by_annotation=True,
    preload=True,
)
print(epochs_todas)

# Amplitude pico a pico por canal e por epoch (µV)
ptp = np.ptp(epochs_todas.get_data(), axis=2) * 1e6
piores = np.array(epochs_todas.ch_names)[np.argsort(-np.median(ptp, axis=0))[:6]]
print("Canais com maior amplitude mediana:", piores)                 # Fp1, Fp2, AF7, AF8...: piscadas
print("Fração de epochs com algum canal > 150 µV:", (ptp.max(axis=1) > 150).mean().round(2))
```

Neste sujeito quase todas as epochs têm algum canal acima de 150 µV, sempre nos **frontopolares**: são **piscadas**. Um limiar fixo e baixo descartaria quase tudo. Há três saídas: **corrigir as piscadas com ICA** antes (recomendado; ver [ICA](../../06-preprocessamento/ica.md)), usar um **limiar estimado dos dados** ou rejeitar por canal com **autoreject**.

```python
from autoreject import get_rejection_threshold

reject = get_rejection_threshold(epochs_todas, random_state=0)      # limiar global por validação cruzada
print("Limiar sugerido (µV):", {k: round(v * 1e6) for k, v in reject.items()})

epochs = epochs_todas.copy().drop_bad(reject=reject)
print(epochs)
print(round(epochs.drop_log_stats(), 1), "% descartadas")
epochs.plot_drop_log()
```

!!! tip "Como escolher o limiar de rejeição"
    Valores comuns: 100–150 µV (ERP após correção ocular), 200–300 µV (sem correção ocular). Em vez de um valor fixo, prefira **autoreject** (limiar ótimo por canal, com interpolação local; ver [Rejeição de artefatos](../../06-preprocessamento/rejeicao.md)) e **corrija piscadas com ICA** antes de rejeitar.

## 4. Seleção hierárquica e equilíbrio entre condições

```python
mov = epochs["movimento"]                   # esquerda + direita (graças ao "/")
esq, dir_ = epochs["esquerda"], epochs["direita"]
print(len(mov), len(esq), len(dir_))

epochs_eq = epochs.copy()
epochs_eq.equalize_event_counts(["movimento/esquerda", "movimento/direita"])
print("Após equalizar:", len(epochs_eq["esquerda"]), len(epochs_eq["direita"]))
```

## 5. Metadata: uma linha por ensaio

```python
md = pd.DataFrame({
    "condicao": [ {v: k for k, v in epochs.event_id.items()}[c] for c in epochs.events[:, 2] ],
    "run": np.searchsorted(np.cumsum([r.n_times for r in [mne.io.read_raw_edf(f) for f in arquivos]]),
                           epochs.events[:, 0] - raw.first_samp, side="right") + 1,
    "ordem": np.arange(len(epochs)),
})
epochs.metadata = md
print(epochs.metadata.head())
print("Primeira metade da sessão, mão esquerda:", len(epochs["condicao == 'movimento/esquerda' and ordem < 40"]))
```

## 6. Dados em NumPy e exportação

```python
X = epochs.get_data(picks="eeg", units="uV")      # (n_epochs, n_canais, n_tempos)
y = epochs.events[:, 2]
print(X.shape, np.bincount(y))
df = epochs.to_data_frame(picks=["C3", "C4"], long_format=True)
print(df.head())
epochs.save("sub-01_task-motor-epo.fif", overwrite=True)
```

## 7. Epochs de duração fixa (repouso)

```python
f_rest = mne.datasets.eegbci.load_data(subjects=1, runs=[2], update_path=True)[0]
raw_rest = mne.io.read_raw_edf(f_rest, preload=True)
mne.datasets.eegbci.standardize(raw_rest)
ep_rest = mne.make_fixed_length_epochs(raw_rest, duration=2.0, overlap=1.0, preload=True)
print(ep_rest)                                       # janelas de 2 s com 50 % de sobreposição
```

## 8. Visualizar

```python
epochs["movimento"].plot_image(picks=["C3"], sigma=1.0)   # ensaios × tempo
epochs.plot(n_epochs=5, events=True)
```

## Exercícios

1. Repita com os runs de **imagética** (4, 8, 12) e compare o número de epochs rejeitadas.
2. Use `tmin=-0.5, tmax=0.5` com eventos de **resposta** de um experimento seu e compare baseline `(-0.5, -0.1)` × `None`.
3. Crie a coluna `metadata["lado"]` (esquerda/direita) e selecione com `epochs["lado == 'esquerda'"]`.

## Referências

1. MNE-Python. *The Epochs data structure: discontinuous data*. [mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html](https://mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html)
2. MNE-Python. *Auto-generating Epochs metadata*. [mne.tools/stable/auto_tutorials/epochs/40_autogenerate_metadata.html](https://mne.tools/stable/auto_tutorials/epochs/40_autogenerate_metadata.html)
3. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
4. Jas M, Engemann DA, Bekhti Y, Raimondo F, Gramfort A. Autoreject: automated artifact rejection for MEG and EEG data. *NeuroImage*. 2017;159:417–429. [doi:10.1016/j.neuroimage.2017.06.030](https://doi.org/10.1016/j.neuroimage.2017.06.030)
