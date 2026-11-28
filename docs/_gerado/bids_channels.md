<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*

| Coluna | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `name` | <span class="badge req">OBRIGATÓRIO</span> | string | Label of the channel. |
| `type` | <span class="badge req">OBRIGATÓRIO</span> | string<br>valores: `ACCEL`, `ADC`, `ANGACCEL`, `AUDIO`, `DAC`, `DBS`, `ECG`, `ECOG`, `EEG`, `EMG`, `EOG`, `EYEGAZE` | Type of channel; MUST use the channel types listed below. Note that the type MUST be in upper-case. |
| `units` | <span class="badge req">OBRIGATÓRIO</span> | string | Physical unit of the value represented in this channel, for example, `V` for Volt, or `fT/cm` for femto Tesla per centimeter (see [Units](https://bids-specification.readthedocs.io/en/stable/common-principles/#units)). |
| `description` | <span class="badge opt">OPCIONAL</span> | string | Brief free-text description of the channel, or other information of interest. |
| `sampling_frequency` | <span class="badge opt">OPCIONAL</span> | number | Sampling rate of the channel in Hz. |
| `reference` | <span class="badge opt">OPCIONAL</span> | string | Name of the reference electrode(s). This column is not needed when it is common to all channels. In that case the reference electrode(s) can be specified in `*_eeg.json` as `EEGReference`). |
| `low_cutoff` | <span class="badge opt">OPCIONAL</span> | number | Frequencies used for the high-pass filter applied to the channel in Hz. If no high-pass filter applied, use `n/a`. |
| `high_cutoff` | <span class="badge opt">OPCIONAL</span> | number | Frequencies used for the low-pass filter applied to the channel in Hz. If no low-pass filter applied, use `n/a`. Note that hardware anti-aliasing in A/D conversion of all MEG/EEG/EMG electronics applies a low-pass filter; specify its frequency here if applicable. |
| `notch` | <span class="badge opt">OPCIONAL</span> | string | Frequencies used for the notch filter applied to the channel, in Hz. If notch filters are applied at multiple frequencies, these frequencies MAY be specified as a list, for example, `[60, 120, 180]`. If no notch filter was applied, use `n/a`. |
| `status` | <span class="badge opt">OPCIONAL</span> | string<br>valores: `good`, `bad` | Data quality observed on the channel. A channel is considered `bad` if its data quality is compromised by excessive noise. If quality is unknown, then a value of `n/a` may be used. Description of noise type SHOULD be provided in `[status_description]`. |
| `status_description` | <span class="badge opt">OPCIONAL</span> | string | Freeform text description of noise or artifact affecting data quality on the channel. It is meant to explain why the channel was declared bad in the `status` column. |
