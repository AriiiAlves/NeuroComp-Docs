# MNE: o objeto `Raw`

!!! abstract "Resumo"
    `Raw` guarda o EEG **contínuo** (`n_canais × n_amostras`) e seus metadados. Métodos principais: **inspeção** (`describe`, `plot`, `compute_psd`), **seleção** (`pick`, `drop_channels`, `crop`), **metadados** (`set_channel_types`, `rename_channels`, `set_montage`, `set_annotations`, `info["bads"]`), **processamento de sinal** (`filter`, `notch_filter`, `resample`, `set_eeg_reference`, `interpolate_bads`, `apply_function`, `apply_hilbert`), **extração** (`get_data`, `to_data_frame`) e **saída** (`save`, `export`).

## Referência rápida de métodos

### Inspeção e propriedades

| Método / atributo | Descrição |
|---|---|
| `raw.describe()` | Tabela por canal: tipo, unidade, mínimo, quartis, máximo |
| `raw.info` | Metadados |
| `raw.ch_names`, `raw.times`, `raw.n_times`, `raw.duration` | Nomes, vetor de tempo, nº de amostras, duração (s) |
| `raw.first_samp`, `raw.first_time` | Primeira amostra/tempo absoluto (relevante em FIF) |
| `raw.get_channel_types()` | Lista de tipos |
| `raw.annotations` | Anotações |
| `raw.get_montage()` | Montagem atual |
| `raw.plot()`, `raw.plot_sensors()` | Visualização ([detalhes](../04-visualizacao/mne-browser.md)) |
| `raw.compute_psd()` | Espectro → `Spectrum` |

### Seleção e organização

| Método | Exemplo | Nota |
|---|---|---|
| `pick(picks, exclude=())` | `raw.pick("eeg")`, `raw.pick(["Fz", "Cz"])` | Mantém apenas os canais selecionados |
| `drop_channels(ch_names)` | `raw.drop_channels(["ECG"])` | — |
| `reorder_channels(ch_names)` | — | — |
| `rename_channels(mapping)` | `raw.rename_channels({"T3": "T7"})` ou função | — |
| `set_channel_types(mapping)` | `{"VEOG": "eog"}` | — |
| `crop(tmin, tmax)` | `raw.crop(60, 360)` | No lugar; use `.copy()` |
| `crop_by_annotations(annotations)` | Lista de Raws, um por anotação | — |
| `append(raws)` / `mne.concatenate_raws(raws)` | Junta registros | Insere anotações `BAD boundary`/`EDGE boundary` |
| `add_channels([raw2])` | Junta canais de mesmo comprimento | — |
| `add_reference_channels("Cz")` | Recria o canal de referência (zerado) | Antes de re-referenciar, quando a referência original deve aparecer |

### Metadados espaciais e marcações

| Método | Descrição |
|---|---|
| `set_montage(montage, match_case=True, on_missing="raise")` | Atribui posições (nome de montagem embutida ou objeto) |
| `info["bads"] = [...]` | Marca canais ruins |
| `interpolate_bads(reset_bads=True, mode="accurate", method=None)` | Interpola canais ruins (*spherical spline*, padrão para EEG) |
| `set_annotations(annotations)` | Substitui as anotações |
| `set_meas_date(datetime)` / `anonymize(daysback=..., keep_his=False)` | Data de medição / anonimização |

### Processamento de sinal

| Método | Assinatura essencial | Notas |
|---|---|---|
| `filter` | `filter(l_freq, h_freq, picks=None, method="fir", phase="zero", fir_design="firwin", l_trans_bandwidth="auto", h_trans_bandwidth="auto", iir_params=None, skip_by_annotation=("edge","bad_acq_skip"))` | Passa-alta (`l_freq`), passa-baixa (`h_freq`), passa-banda (ambos), rejeita-banda (`l_freq > h_freq`). [Teoria](../06-preprocessamento/filtragem.md) |
| `notch_filter` | `notch_filter(freqs, notch_widths=None, method="fir"/"spectrum_fit", ...)` | Ex.: `np.arange(60, 241, 60)` |
| `resample` | `resample(sfreq, npad="auto", events=None, method="fft"/"polyphase")` | Inclui anti-aliasing |
| `set_eeg_reference` | `set_eeg_reference(ref_channels="average", projection=False, ch_type="auto", forward=None)` | `"average"`, lista de canais, `"REST"`, `[]` (marca como já referenciado) |
| `apply_function` | `apply_function(fun, picks=None, channel_wise=True)` | Função NumPy arbitrária |
| `apply_hilbert` | `apply_hilbert(envelope=False)` | Sinal analítico / envelope |
| `savgol_filter` | `savgol_filter(h_freq)` | Suavização Savitzky-Golay |
| `apply_proj` / `add_proj` / `del_proj` | — | Projetores SSP |
| `rescale(scalings)` | — | Corrige unidades |

### Extração e saída

| Método | Descrição |
|---|---|
| `get_data(picks=None, start=0, stop=None, reject_by_annotation=None, return_times=False, units=None, tmin=None, tmax=None)` | Array NumPy. `units="uV"` converte; `reject_by_annotation="omit"` remove trechos `BAD` |
| `to_data_frame(picks=None, index=None, scalings=None, long_format=False, time_format=None)` | `DataFrame` pandas (µV por padrão para EEG) |
| `time_as_index(times)` | Converte segundos em índices de amostra |
| `save(fname)`, `export(fname, fmt)` | Saída |

### Funções do módulo relacionadas a Raw

| Função | Descrição |
|---|---|
| `mne.set_bipolar_reference(inst, anode, cathode, ch_name=None, drop_refs=True)` | Cria derivações bipolares |
| `mne.add_reference_channels(inst, ref_channels)` | Igual ao método |
| `mne.preprocessing.compute_current_source_density(inst, ...)` | Laplaciano (CSD) |
| `mne.find_events`, `mne.events_from_annotations`, `mne.make_fixed_length_events` | Eventos |
| `mne.preprocessing.annotate_muscle_zscore`, `annotate_amplitude`, `annotate_break`, `annotate_nan` | Anotação automática |
| `mne.preprocessing.compute_bridged_electrodes`, `interpolate_bridged_electrodes` | Pontes de gel |
| `mne.preprocessing.find_bad_channels_lof` | Canais ruins por *Local Outlier Factor* |
| `mne.preprocessing.regress_artifact`, `EOGRegression` | Regressão de artefatos (EOG) |

## Exemplo encadeado

```python
import mne, numpy as np
raw = mne.io.read_raw("sub-01_task-rest_eeg.edf", preload=True)
raw_proc = (raw.copy()
            .pick(["eeg", "eog"])
            .set_montage("standard_1020", on_missing="warn")
            .filter(l_freq=1.0, h_freq=40.0)
            .notch_filter(np.arange(60, 181, 60), picks="eeg")
            .resample(250)
            .set_eeg_reference("average"))
dados_uv = raw_proc.get_data(picks="eeg", units="uV")
```

!!! danger "Ordem importa"
    - **Filtre antes de reamostrar** (o `resample` já tem anti-aliasing, mas um passa-baixa explícito dá controle).
    - Marque **canais ruins antes** de re-referenciar pela média (eles são excluídos da média) e **interpole depois** da ICA, ou antes da referência média, conforme o pipeline (ver [Pipeline completo](../06-preprocessamento/pipeline-completo.md)).
    - `crop` e `filter` operam **no lugar**: use `.copy()` para manter o original.

## Referências

1. MNE-Python. *mne.io.Raw* (API). [mne.tools/stable/generated/mne.io.Raw.html](https://mne.tools/stable/generated/mne.io.Raw.html)
2. MNE-Python. *The Raw data structure: continuous data* (tutorial). [mne.tools/stable/auto_tutorials/raw/10_raw_overview.html](https://mne.tools/stable/auto_tutorials/raw/10_raw_overview.html)
3. Gramfort A, Luessi M, Larson E, et al. MNE software for processing MEG and EEG data. *NeuroImage*. 2014;86:446–460. [doi:10.1016/j.neuroimage.2013.10.027](https://doi.org/10.1016/j.neuroimage.2013.10.027)
