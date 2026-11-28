# MNE: estruturas de dados

!!! abstract "Resumo"
    O MNE organiza o EEG em objetos com **dados + metadados (`info`)**: `Raw` (contínuo, canais × tempo), `Epochs` (recortes, épocas × canais × tempo), `Evoked` (média, canais × tempo), `Spectrum`/`EpochsSpectrum` (canais × frequência), `AverageTFR`/`EpochsTFR` (canais × frequência × tempo), `SourceEstimate` (fontes × tempo). `Annotations` e `events` marcam acontecimentos. **Unidades internas: SI** (EEG em **volts**, tempo em **segundos**). Quase todos os métodos **modificam o objeto no lugar** e o retornam. Use `.copy()` quando quiser preservar o original.

## Hierarquia

```mermaid
classDiagram
    class Info {
      ch_names, chs (tipo, posição, unidade)
      sfreq, highpass, lowpass, line_freq
      bads, meas_date, subject_info, dig, projs
    }
    class Raw {
      get_data() → (n_ch, n_times)
      filter() notch_filter() resample()
      set_eeg_reference() set_montage()
      crop() pick() annotations
      compute_psd() plot()
    }
    class Epochs {
      get_data() → (n_epochs, n_ch, n_times)
      events, event_id, metadata, drop_log
      average() compute_tfr() equalize_event_counts()
    }
    class Evoked {
      data (n_ch, n_times), nave, comment
      plot_joint() get_peak() plot_topomap()
    }
    class Spectrum {
      get_data() → (n_ch, n_freqs)
      plot() plot_topomap()
    }
    class AverageTFR {
      data (n_ch, n_freqs, n_times)
      apply_baseline() plot()
    }
    class SourceEstimate {
      data (n_vertices, n_times)
      plot()
    }
    Raw --> Epochs : mne.Epochs(raw, events)
    Epochs --> Evoked : .average()
    Raw --> Spectrum : .compute_psd()
    Epochs --> AverageTFR : .compute_tfr(average=True)
    Evoked --> SourceEstimate : apply_inverse()
    Info <-- Raw
    Info <-- Epochs
    Info <-- Evoked
```

## `Info`: os metadados

```python
info = raw.info
info["sfreq"]          # taxa de amostragem (Hz)
info["ch_names"]       # nomes dos canais
info["bads"]           # canais marcados como ruins (lista editável)
info["highpass"], info["lowpass"]   # filtros já aplicados (Hz)
info["line_freq"]      # 50/60 Hz
info["meas_date"]      # data/hora de início (datetime, UTC) ou None
info["subject_info"]   # dicionário com dados do sujeito (anonimize!)
info.get_channel_types()            # ['eeg', 'eeg', ..., 'eog', 'stim']
info.get_montage()                  # posições
mne.pick_types(info, eeg=True, eog=False)   # índices por tipo
mne.pick_channels(info["ch_names"], include=["Cz", "Pz"])
```

!!! warning "Campos protegidos"
    `info` não é um `dict` comum: muitos campos não podem ser alterados diretamente (`info["sfreq"] = 250` gera erro). Use os métodos apropriados (`raw.resample(250)`). Os editáveis incluem `bads`, `description`, `line_freq`, `subject_info`, `experimenter` e `temp`.

## Tipos de canal

| Tipo MNE | Uso |
|---|---|
| `eeg` | Eletrodos de EEG |
| `eog` | Eletro-oculograma |
| `ecg` | Eletrocardiograma |
| `emg` | Eletromiograma |
| `stim` | Canal de trigger |
| `misc` | Outros (ex.: fotodiodo) |
| `resp` | Respiração |
| `bio` | Biossinais genéricos |
| `gsr` | Resposta galvânica da pele |
| `temperature` | Temperatura |
| `seeg`, `ecog`, `dbs` | Intracranianos |
| `fnirs_*`, `mag`, `grad` | fNIRS, MEG |

```python
raw.set_channel_types({"VEOG": "eog", "HEOG": "eog", "EKG": "ecg"})
```

## Unidades

| Grandeza | Unidade interna | Conversão comum |
|---|---|---|
| EEG | **V** | `raw.get_data(units="uV")` ou `× 1e6` |
| Tempo | s | `raw.times` |
| Frequência | Hz | — |
| PSD | V²/Hz | `× 1e12` → µV²/Hz; `10·log10(...)` → dB |
| Parâmetros de rejeição | V | `reject=dict(eeg=150e-6)` = 150 µV |
| Posições | m | montagens em metros |

## Convenções de API

- **Encadeamento**: métodos retornam o próprio objeto: `raw.copy().filter(1, 40).resample(250)`.
- **`picks`**: aceita nomes (`["Cz"]`), tipos (`"eeg"`), índices ou `"data"`.
- **`preload`**: operações que alteram dados exigem dados na memória (`preload=True` ou `raw.load_data()`).
- **`verbose`**: controle de mensagens: `mne.set_log_level("WARNING")`.
- **Salvar**: `.save("arquivo-raw.fif")`, `epochs.save("x-epo.fif")`, `mne.write_evokeds("x-ave.fif", evokeds)`, `spectrum.save("x-psd.h5")`, `tfr.save("x-tfr.h5")`. Sufixos convencionais: `-raw.fif`, `-epo.fif`, `-ave.fif`, `-ica.fif`, `-fwd.fif`, `-inv.fif`, `-cov.fif`, `-trans.fif`.

## Criando objetos a partir de arrays (NumPy)

```python
import numpy as np, mne
sfreq = 250
info = mne.create_info(ch_names=["Fz", "Cz", "Pz"], sfreq=sfreq, ch_types="eeg")
dados = np.random.randn(3, 10 * sfreq) * 10e-6          # 10 s, em volts
raw = mne.io.RawArray(dados, info)
raw.set_montage("standard_1020")

ep = mne.EpochsArray(np.random.randn(20, 3, 250) * 10e-6, info, tmin=-0.2)
evk = mne.EvokedArray(ep.get_data().mean(0), info, tmin=-0.2, nave=20)
```

## Exportando para pandas e NumPy

```python
df = raw.to_data_frame(picks=["Cz", "Pz"], time_format=None)  # colunas: time, Cz, Pz (µV)
df_ep = epochs.to_data_frame(long_format=True)                  # formato longo: epoch, condition, channel, value
X = epochs.get_data(units="uV")                                 # (n_epochs, n_ch, n_times)
```

## Referências

1. MNE-Python. *The Info data structure*. [mne.tools/stable/auto_tutorials/intro/30_info.html](https://mne.tools/stable/auto_tutorials/intro/30_info.html)
2. MNE-Python. *API reference*. [mne.tools/stable/api/python_reference.html](https://mne.tools/stable/api/python_reference.html)
3. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
