<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->


*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*


| Tipo | Descrição |
|---|---|
| `ACCEL` | Accelerometer channel, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y, or z). |
| `ADC` | Analog to Digital input. |
| `ANGACCEL` | Angular acceleration channel, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y, or z). |
| `AUDIO` | Audio signal. |
| `DAC` | Digital to Analog output. |
| `DBS` | Electrode channel. |
| `ECG` | Electrocardiogram (heart). |
| `ECOG` | Electrode channel. |
| `EEG` | Electroencephalogram channel. |
| `EMG` | Electromyogram (muscle). |
| `EOG` | Generic electrooculogram (eye), different from HEOG and VEOG. |
| `EYEGAZE` | Eye tracker gaze. |
| `FITERR` | Fit error signal from each head localization coil. |
| `GSR` | Galvanic skin response. |
| `GYRO` | Gyrometer channel, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y, or z). |
| `HEOG` | Horizontal EOG (eye). |
| `HLU` | Measured position of head and head coils. |
| `JNTANG` | Joint angle channel between two fixed axis belonging to two bodyparts. Angle SHOULD be defined between proximal and distal bodypart in `deg`. |
| `LATENCY` | Latency of samples in seconds from recording onset. MUST be in form of `ss[.000000]`, where `[.000000]` is an optional subsecond resolution between 1 and 6 decimal points. Note that `LATENCY` channels typically contain timestamps from an _external_ clock source, often with the intent of synchronizing data across multiple devices. |
| `MAGN` | Magnetic field strength, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y or z). |
| `MEGGRADAXIAL` | MEG axial gradiometer. |
| `MEGGRADPLANAR` | MEG planargradiometer. |
| `MEGMAG` | MEG magnetometer. |
| `MEGOTHER` | Any other type of MEG sensor. |
| `MEGREFGRADAXIAL` | MEG reference axial gradiometer. |
| `MEGREFGRADPLANAR` | MEG reference planar gradiometer. |
| `MEGREFMAG` | MEG reference magnetometer. |
| `MISC` | Miscellaneous channels. |
| `NIRSCWAMPLITUDE` | Continuous wave amplitude measurements. Equivalent to dataType 001 in SNIRF. |
| `NIRSCWFLUORESCENSEAMPLITUDE` | Continuous wave fluorescence amplitude measurements. Equivalent to dataType 051 in SNIRF. |
| `NIRSCWHBO` | Continuous wave oxygenated hemoglobin (oxyhemoglobin) concentration measurements. Equivalent to dataTypeLabel HbO in SNIRF. |
| `NIRSCWHBR` | Continuous wave deoxygenated hemoglobin (deoxyhemoglobin) concentration measurements. Equivalent to dataTypeLabel HbR in SNIRF. |
| `NIRSCWMUA` | Continuous wave optical absorption measurements. Equivalent to dataTypeLabel mua in SNIRF. |
| `NIRSCWOPTICALDENSITY` | Continuous wave change in optical density measurements. Equivalent to dataTypeLabel dOD in SNIRF. |
| `ORNT` | Orientation channel, one channel for each spatial axis or quaternion component. Column `component` for the axis or quaternion label MUST be added to the `*_channels.tsv` file (x, y, z, quat_x, quat_y, quat_z, or quat_w). |
| `OTHER` | Any other type of channel. |
| `PD` | Photodiode. |
| `POS` | Position in space, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y or z). |
| `PPG` | Photoplethysmography. |
| `PUPIL` | Eye tracker pupil diameter. |
| `REF` | Reference channel. |
| `RESP` | Respiration. |
| `SEEG` | Electrode channel. |
| `SYSCLOCK` | Elapsed time since trial/recording start, as provided by the recording device. For device-external timestamp signals, use `LATENCY`. For TTL-based synchronization signals, use `TRIG`. |
| `TEMP` | Temperature. |
| `TRIG` | Analog (TTL in Volt) or digital (binary TTL) trigger channel. |
| `VEL` | Velocity, one channel for each spatial axis. Column `component` for the axis MUST be added to the `*_channels.tsv` file (x, y or z). |
| `VEOG` | Vertical EOG (eye). |
