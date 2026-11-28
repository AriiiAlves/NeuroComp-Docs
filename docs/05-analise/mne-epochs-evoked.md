# MNE: `Epochs` e `Evoked`

!!! abstract "Resumo"
    `Epochs` contém recortes do sinal alinhados a eventos (`n_epochs × n_canais × n_tempos`), com `events`, `event_id`, `metadata` (tabela por ensaio) e `drop_log`. `Evoked` é a **média** (ou outra agregação) das epochs de uma condição, com `nave` (número de ensaios). Conceitos e decisões de epocagem estão em [Eventos, anotações e epochs](../03-dados/eventos-anotacoes-epochs.md). Aqui está a **referência de métodos** e operações comuns.

## Criação

| Função | Uso |
|---|---|
| `mne.Epochs(raw, events, event_id, tmin=-0.2, tmax=0.5, baseline=(None, 0), picks=None, preload=False, reject=None, flat=None, decim=1, reject_tmin=None, reject_tmax=None, detrend=None, reject_by_annotation=True, metadata=None, event_repeated="error")` | A partir de eventos |
| `mne.make_fixed_length_epochs(raw, duration=1.0, overlap=0.0, reject_by_annotation=True, preload=False)` | Janelas fixas (repouso) |
| `mne.EpochsArray(data, info, events=None, tmin=0, event_id=None, metadata=None)` | A partir de NumPy |
| `mne.read_epochs(fname)` | De arquivo FIF |
| `mne.concatenate_epochs([ep1, ep2])` | Junta conjuntos compatíveis |

## Métodos de `Epochs`

| Categoria | Métodos |
|---|---|
| Seleção | `epochs["cond"]`, `epochs[["a","b"]]`, `epochs["a/esq"]` (hierárquico com `/`), `epochs["rt < 0.5"]` (com `metadata`), `pick`, `crop`, `drop(indices)` |
| Rejeição | `drop_bad(reject=..., flat=...)`, `plot_drop_log()`, `drop_log_stats()`, `equalize_event_counts(event_ids, method="mintime")` |
| Linha de base e tempo | `apply_baseline((a, b))`, `shift_time(tshift)`, `decimate(n)`, `resample(sfreq)` |
| Processamento | `filter`, `set_eeg_reference`, `interpolate_bads`, `apply_function`, `apply_hilbert`, `savgol_filter`, `subtract_evoked()` (remove a média: atividade **induzida**) |
| Agregação | `average(picks=None, method="mean", by_event_type=False)`, `standard_error()`, `iter_evoked()` |
| Espectro/TFR | `compute_psd(...)` → `EpochsSpectrum`; `compute_tfr(method, freqs, ...)` → `EpochsTFR`/`AverageTFR` |
| Dados | `get_data(picks=None, units=None, tmin=None, tmax=None)`, `to_data_frame(long_format=...)`, `metadata`, `events`, `event_id`, `times` |
| Visualização | `plot()`, `plot_image()`, `plot_topo_image()`, `plot_psd()`, `plot_sensors()` |
| Anotações | `get_annotations_per_epoch()`, `add_annotations_to_metadata()` |
| Saída | `save("x-epo.fif")`, `export("x.set")` |

### Condições hierárquicas com `/`

```python
event_id = {"visual/esquerda": 1, "visual/direita": 2, "auditivo/esquerda": 3, "auditivo/direita": 4}
epochs = mne.Epochs(raw, events, event_id, tmin=-0.2, tmax=0.8)
epochs["visual"]        # 1 e 2
epochs["esquerda"]      # 1 e 3
```

### Metadata (tabela por ensaio)

```python
import pandas as pd
md = pd.DataFrame({"condicao": ..., "rt": ..., "acerto": ...})   # uma linha por epoch
epochs.metadata = md
rapidos_corretos = epochs["acerto == 1 and rt < 0.6"]
```

Também existe `mne.epochs.make_metadata(events, event_id, tmin, tmax, sfreq, row_events=..., keep_first=...)`, que monta a tabela automaticamente a partir da sequência de eventos (por exemplo, estímulo seguido de resposta).

## `Evoked`

| Atributo/método | Descrição |
|---|---|
| `evoked.data` | Array `(n_canais, n_tempos)` em volts |
| `evoked.nave` | Nº de ensaios na média (importante para SNR e pesos) |
| `evoked.comment` | Nome da condição |
| `plot(spatial_colors=True, gfp=True)` | *Butterfly* com GFP |
| `plot_joint(times="peaks")` | *Butterfly* + topografias |
| `plot_topomap(times=[...], average=0.05)` | Topografias (média em janelas) |
| `plot_topo()` | Layout por sensor |
| `plot_image()` | Canais × tempo |
| `animate_topomap()` | Animação |
| `get_peak(ch_type="eeg", tmin, tmax, mode="pos"/"neg"/"abs", return_amplitude=True)` | Canal, latência e amplitude do pico |
| `crop`, `apply_baseline`, `filter`, `resample`, `detrend`, `decimate` | Processamento |
| `compute_psd`, `compute_tfr` | Espectro/TFR do evocado |
| `to_data_frame()` | Tabela |

### Funções de combinação

```python
diff = mne.combine_evoked([evk_alvo, evk_padrao], weights=[1, -1])   # onda de diferença (ex.: MMN)
media_grupo = mne.grand_average([evk_s1, evk_s2, evk_s3])            # grand average entre sujeitos
mne.viz.plot_compare_evokeds({"alvo": lista_alvo, "padrão": lista_padrao}, picks="Pz", ci=0.95)
```

### Medidas de ERP

```python
# Amplitude média numa janela (mais robusta que pico)
amp = evoked.copy().pick("Pz").crop(0.3, 0.5).data.mean() * 1e6     # µV

# Pico e latência
ch, lat, amp_pico = evoked.get_peak(ch_type="eeg", tmin=0.25, tmax=0.6, mode="pos", return_amplitude=True)

# Latência por área fracionária (50 %)
import numpy as np
x = evoked.copy().pick("Pz").crop(0.25, 0.6)
sinal = np.clip(x.data[0], 0, None)                      # área positiva
cum = np.cumsum(sinal) / sinal.sum()
lat50 = x.times[np.searchsorted(cum, 0.5)]

# GFP (global field power) = desvio padrão espacial em cada instante
gfp = evoked.data.std(axis=0)
```

## Referências

1. MNE-Python. *mne.Epochs* (API). [mne.tools/stable/generated/mne.Epochs.html](https://mne.tools/stable/generated/mne.Epochs.html)
2. MNE-Python. *mne.Evoked* (API). [mne.tools/stable/generated/mne.Evoked.html](https://mne.tools/stable/generated/mne.Evoked.html)
3. Luck SJ. *An Introduction to the Event-Related Potential Technique*. 2nd ed. MIT Press; 2014. ISBN 978-0-262-52585-5.
4. Lehmann D, Skrandies W. Reference-free identification of components of checkerboard-evoked multichannel potential fields. *Electroencephalogr Clin Neurophysiol*. 1980;48(6):609–621. [doi:10.1016/0013-4694(80)90419-8](https://doi.org/10.1016/0013-4694(80)90419-8)
5. Kiesel A, Miller J, Jolicœur P, Brisson B. Measurement of ERP latency differences: a comparison of single-participant and jackknife-based scoring methods. *Psychophysiology*. 2008;45(2):250–274. [doi:10.1111/j.1469-8986.2007.00618.x](https://doi.org/10.1111/j.1469-8986.2007.00618.x)
