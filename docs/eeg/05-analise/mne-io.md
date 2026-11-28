# MNE: leitura e escrita

!!! abstract "Resumo"
    `mne.io.read_raw(arquivo)` detecta o formato pela extensão e devolve um `Raw`. Há leitores específicos (`read_raw_edf`, `read_raw_brainvision`, `read_raw_eeglab`…) com parâmetros próprios (tipos de canal, codificação, canal de *status*). Epochs e médias têm leitores próprios (`read_epochs`, `read_evokeds`, `read_epochs_eeglab`). Para salvar: `.save()` (FIF), `.export()` (EDF, BrainVision, EEGLAB) e, para datasets, `mne_bids.write_raw_bids`.

## Leitores de dados contínuos

| Função | Formato | Parâmetros importantes |
|---|---|---|
| `mne.io.read_raw(fname, preload=False)` | **Genérica** (pela extensão) | Repassa `**kwargs` ao leitor específico |
| `read_raw_edf(fname, eog=None, misc=None, stim_channel="auto", exclude=(), infer_types=False, include=None, preload=False, units=None, encoding="utf8")` | EDF/EDF+ | `infer_types=True` usa prefixos `EEG `, `EOG ` para tipos; `units` corrige rótulos de unidade errados |
| `read_raw_bdf(...)` | BDF (BioSemi) | Canal `Status` vira `stim` (24 bits; máscara com `find_events(mask=...)`) |
| `read_raw_gdf(...)` | GDF | BCI Competition |
| `read_raw_brainvision(vhdr_fname, eog=("HEOGL","HEOGR","VEOGb"), misc="auto", scale=1.0)` | BrainVision | Passe o **`.vhdr`**; marcadores do `.vmrk` viram anotações |
| `read_raw_eeglab(input_fname, eog=(), preload=False, uint16_codec=None, montage_units="auto")` | EEGLAB `.set` | Eventos de `EEG.event` viram anotações; posições do `.set` são lidas |
| `read_raw_fif(fname, allow_maxshield=False, preload=False)` | FIF | Nativo do MNE |
| `read_raw_cnt(input_fname, eog=(), misc=(), ecg=(), emg=(), data_format="auto", date_format="mm/dd/yy")` | Neuroscan CNT | Verifique `data_format` (int16/int32) |
| `read_raw_ant(fname, eog=None, misc=..., bipolars=None, impedance_annotation="impedance")` | ANT Neuro CNT | Lê medições de impedância como anotações |
| `read_raw_egi(input_fname, eog=None, misc=None, include=None, exclude=None, channel_naming="E%d")` | EGI MFF / RAW | `.mff` (pasta) |
| `read_raw_curry(fname)` | Curry | — |
| `read_raw_nihon(fname)` | Nihon Kohden | — |
| `read_raw_persyst(fname)` | Persyst `.lay` | — |
| `read_raw_nicolet(input_fname, ch_type, eog=(), ecg=(), emg=(), misc=())` | Nicolet `.data` | Exige `ch_type` |
| `read_raw_mef(fname)` | MEF3 | Intracraniano de longa duração |
| `read_raw_bci2k(fname)` | BCI2000 `.dat` | — |
| `read_raw_eximia(fname)` | Nexstim | TMS-EEG |
| `read_raw_fieldtrip(fname, info, data_name="data")` | FieldTrip `.mat` | Requer `info` |
| `read_raw_neuralynx`, `read_raw_nsx` | Neuralynx, Blackrock | Intracraniano |
| `read_raw_snirf`, `read_raw_nirx` | fNIRS | — |
| `read_raw_eyelink` | Eye tracker EyeLink | Integração EEG + olhar |

## Outros leitores

| Função | Lê |
|---|---|
| `mne.read_epochs(fname)` | Epochs FIF (`-epo.fif`) |
| `mne.read_epochs_eeglab(input_fname)` | Epochs EEGLAB |
| `mne.read_evokeds(fname, condition=None)` | Médias (`-ave.fif`) |
| `mne.read_annotations(fname)` | Anotações (FIF, CSV, TXT, EDF, BrainVision `.vmrk`, EEGLAB) |
| `mne.read_events(fname)` | Eventos (`-eve.fif` ou texto) |
| `mne.channels.read_custom_montage(fname)` | Posições: `.loc`, `.locs`, `.eloc`, `.sfp`, `.csd`, `.elc`, `.txt`, `.elp`, `.hpts`, `.bvef`, `.csv`, `.tsv`, `.xyz` |
| `mne.channels.read_dig_captrak(fname)` | Digitalização CapTrak (`.bvct`) |
| `mne.channels.read_dig_fif`, `read_dig_polhemus_isotrak`, `read_dig_localite`, `read_dig_egi` | Digitalizações |
| `mne.preprocessing.read_ica(fname)` / `read_ica_eeglab(fname)` | ICA |
| `mne.time_frequency.read_spectrum`, `read_tfrs` | Espectros e TFR (HDF5) |
| `mne_bids.read_raw_bids(bids_path)` | Dataset BIDS (com eventos, canais ruins, montagem) |
| `mne_bids.read_epochs_bids(...)` | Epochs em derivados BIDS |

## Escrita

```python
raw.save("sub-01_raw.fif", overwrite=True)                   # FIF (completo e sem perdas)
raw.save("grande_raw.fif", split_size="2GB")                  # divide arquivos > 2 GB
raw.export("sub-01.edf", fmt="edf", physical_range="auto")   # EDF (edfio)
raw.export("sub-01.vhdr", fmt="brainvision")                 # BrainVision (pybv)
raw.export("sub-01.set", fmt="eeglab")                       # EEGLAB (eeglabio)
epochs.save("sub-01-epo.fif"); epochs.export("sub-01-epo.set")
mne.write_evokeds("sub-01-ave.fif", [evk_a, evk_b])
raw.annotations.save("anot.csv")
```

## Exemplo: EDF clínico com rótulos "sujos"

```python
raw = mne.io.read_raw_edf("exame_clinico.edf", preload=True, infer_types=True)
print(raw.ch_names[:6])   # ex.: ['Fp1-REF', 'Fp2-REF', 'F3-REF', ...] (prefixo "EEG " removido por infer_types)

# 1) limpar nomes e mapear nomenclatura antiga
mapa_antigo = {"T3": "T7", "T4": "T8", "T5": "P7", "T6": "P8"}
def limpar(nome):
    n = nome.replace("-REF", "").replace("-LE", "").strip()
    return mapa_antigo.get(n, n)
raw.rename_channels(limpar)

# 2) tipos e montagem
raw.set_channel_types({c: "ecg" for c in raw.ch_names if "ECG" in c.upper() or "EKG" in c.upper()})
raw.set_montage("standard_1020", on_missing="warn", match_case=False)

# 3) frequência da rede
raw.info["line_freq"] = 60
```

## Leitura eficiente de arquivos grandes

- `preload=False` + `raw.crop(tmin, tmax)` antes de `load_data()`.
- `raw.get_data(start=..., stop=...)` lê apenas o trecho pedido.
- `picks` na leitura (`include=[...]` no EDF) reduz memória.
- Para muitos sujeitos, processe em laço e salve derivados intermediários em FIF.

## Referências

1. MNE-Python. *Importing data from EEG devices*. [mne.tools/stable/auto_tutorials/io/20_reading_eeg_data.html](https://mne.tools/stable/auto_tutorials/io/20_reading_eeg_data.html)
2. MNE-Python. *mne.io* (API). [mne.tools/stable/api/reading_raw_data.html](https://mne.tools/stable/api/reading_raw_data.html)
3. Appelhoff S, et al. MNE-BIDS. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
