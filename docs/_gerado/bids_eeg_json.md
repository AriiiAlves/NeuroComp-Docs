<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*


#### Campos obrigatórios específicos de EEG

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `EEGReference` | <span class="badge req">OBRIGATÓRIO</span> | string | General description of the reference scheme used and (when applicable) of location of the reference electrode in the raw recordings (for example, `"left mastoid"`, `"Cz"`, `"CMS"`). If different channels have a different reference, this field should have a general description and the channel specific reference should be defined in the `channels.tsv` file. |
| `SamplingFrequency` | <span class="badge req">OBRIGATÓRIO</span> | number | Sampling frequency (in Hz) of all the data in the recording, regardless of their type (for example, `2400`). |
| `PowerLineFrequency` | <span class="badge req">OBRIGATÓRIO</span> | number ou string | Frequency (in Hz) of the power grid at the geographical location of the instrument (for example, `50` or `60`). |
| `SoftwareFilters` | <span class="badge req">OBRIGATÓRIO</span> | object ou string | [Object](https://www.json.org/json-en.html) of temporal software filters applied, or `"n/a"` if the data is not available. Each key-value pair in the JSON object is a name of the filter and an object in which its parameters are defined as key-value pairs (for example, `{"Anti-aliasing filter": {"half-amplitude cutoff (Hz)": 500, "Roll-off": "6dB/Octave"}}`). |

#### Campos recomendados específicos de EEG

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `CapManufacturer` | <span class="badge rec">RECOMENDADO</span> | string | Name of the cap manufacturer (for example, `"EasyCap"`). |
| `CapManufacturersModelName` | <span class="badge rec">RECOMENDADO</span> | string | Manufacturer's designation of the cap model (for example, `"actiCAP 64 Ch Standard-2"`). |
| `EEGChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of EEG channels recorded simultaneously (for example, `21`). |
| `ECGChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of ECG channels. |
| `EMGChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of EMG channels. |
| `EOGChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of EOG channels. |
| `MiscChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of miscellaneous analog channels for auxiliary signals. |
| `MISCChannelCount` | <span class="badge opt">OBSOLETO</span> | integer | Number of miscellaneous channels not covered otherwise. Deprecated alias of `MiscChannelCount`. New datasets SHOULD use `MiscChannelCount`. |
| `TriggerChannelCount` | <span class="badge rec">RECOMENDADO</span> | integer | Number of channels for digital (binary TTL) triggers or analog equivalents (TTL in volt). Corresponds to the `TRIG` channel type. |
| `RecordingDuration` | <span class="badge rec">RECOMENDADO</span> | number | Length of the recording in seconds (for example, `3600`). |
| `RecordingType` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `continuous`, `epoched`, `discontinuous` | Defines whether the recording is `"continuous"`, `"discontinuous"`, or `"epoched"`, where `"epoched"` is limited to time windows about events of interest (for example, stimulus presentations or subject responses). |
| `EpochLength` | <span class="badge opt">OPCIONAL</span> | number | **(recommended if RecordingType is "epoched")** Duration of individual epochs in seconds (for example, `1`) in case of epoched data. If recording was continuous or discontinuous, leave out the field. |
| `EEGGround` | <span class="badge rec">RECOMENDADO</span> | string | Description of the location of the ground electrode (for example, `"placed on right mastoid (M2)"`). |
| `HeadCircumference` | <span class="badge rec">RECOMENDADO</span> | number | Circumference of the participant's head, expressed in cm (for example, `58`). |
| `EEGPlacementScheme` | <span class="badge rec">RECOMENDADO</span> | string | Placement scheme of EEG electrodes. Either the name of a standardized placement system (for example, `"10-20"`) or a list of standardized electrode names (for example, `["Cz", "Pz"]`). |
| `HardwareFilters` | <span class="badge rec">RECOMENDADO</span> | object ou string | Object of temporal hardware filters applied, or `"n/a"` if the data is not available. Each key-value pair in the JSON object is a name of the filter and an object in which its parameters are defined as key-value pairs. For example, `{"Highpass RC filter": {"Half amplitude cutoff (Hz)": 0.0159, "Roll-off": "6dB/Octave"}}`. |
| `SubjectArtefactDescription` | <span class="badge rec">RECOMENDADO</span> | string | Freeform description of the observed subject artifact and its possible cause (for example, `"Vagus Nerve Stimulator"`, `"non-removable implant"`). If this field is set to `"n/a"`, it will be interpreted as absence of major source of artifacts except cardiac and blinks. |

#### Campos opcionais específicos de EEG

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `ElectricalStimulation` | <span class="badge opt">OPCIONAL</span> | boolean | Boolean field to specify if electrical stimulation was done during the recording (options are `true` or `false`). Parameters for event-like stimulation should be specified in the `events.tsv` file. |
| `ElectricalStimulationParameters` | <span class="badge opt">OPCIONAL</span> | string | Free form description of stimulation parameters, such as frequency or shape. Specific onsets can be specified in the `events.tsv` file. Specific shapes can be described here in freeform text. |

#### Hardware

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `Manufacturer` | <span class="badge rec">RECOMENDADO</span> | string | Manufacturer of the equipment that produced the measurements. |
| `ManufacturersModelName` | <span class="badge rec">RECOMENDADO</span> | string | Manufacturer's model name of the equipment that produced the measurements. |
| `SoftwareVersions` | <span class="badge rec">RECOMENDADO</span> | string | Manufacturer's designation of software version of the equipment that produced the measurements. |
| `DeviceSerialNumber` | <span class="badge rec">RECOMENDADO</span> | string | The serial number of the equipment that produced the measurements. A pseudonym can also be used to prevent the equipment from being identifiable, so long as each pseudonym is unique within the dataset. |

#### Tarefa

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `TaskName` | <span class="badge req">OBRIGATÓRIO</span> | string | Name of the task. No two tasks should have the same name. The task label included in the filename MAY be derived from this `"TaskName"` field by removing all non-alphanumeric or `+` characters (that is, all except those matching `[0-9a-zA-Z+]`), and potentially replacing spaces with `+` to ease readability. For example `"TaskName"` `"faces n-back"` or `"head nodding"` could correspond to task labels `faces+n+back` or `facesnback` and `head+nodding` or `headnodding`, respectively. |
| `TaskDescription` | <span class="badge rec">RECOMENDADO</span> | string | Longer description of the task. |
| `Instructions` | <span class="badge rec">RECOMENDADO</span> | string | Text of the instructions given to participants before the recording. |
| `CogAtlasID` | <span class="badge rec">RECOMENDADO</span> | string | [URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#uniform-resource-indicator) of the corresponding [Cognitive Atlas](https://www.cognitiveatlas.org/) Task term. |
| `CogPOID` | <span class="badge rec">RECOMENDADO</span> | string | [URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#uniform-resource-indicator) of the corresponding [CogPO](http://www.cogpo.org/) term. |

#### Instituição

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `InstitutionName` | <span class="badge rec">RECOMENDADO</span> | string | The name of the institution in charge of the equipment that produced the measurements. |
| `InstitutionAddress` | <span class="badge rec">RECOMENDADO</span> | string | The address of the institution in charge of the equipment that produced the measurements. |
| `InstitutionalDepartmentName` | <span class="badge rec">RECOMENDADO</span> | string | The department in the institution in charge of the equipment that produced the measurements. |
