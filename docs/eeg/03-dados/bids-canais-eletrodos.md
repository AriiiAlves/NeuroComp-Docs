# BIDS: canais, eletrodos e sistemas de coordenadas

!!! abstract "Resumo"
    - **`_channels.tsv`** lista **todos os canais do arquivo de dados**, na mesma ordem, com `name`, `type` (EEG, EOG, ECG, EMG, TRIG, MISC…), `units` e, opcionalmente, filtros, referência e **`status`** (`good`/`bad`) com `status_description`.
    - **`_electrodes.tsv`** dá as **posições 3D** (x, y, z) de cada eletrodo físico.
    - **`_coordsystem.json`** diz **em que sistema** estão essas coordenadas (CapTrak, EEGLAB, templates MNI/fsaverage…), as **unidades** e os **fiduciais** (Nz, LPA, RPA).

## `_channels.tsv`

```text
name	type	units	low_cutoff	high_cutoff	reference	status	status_description
Fp1	EEG	µV	0.0	260.0	FCz	good	n/a
Fp2	EEG	µV	0.0	260.0	FCz	good	n/a
T7	EEG	µV	0.0	260.0	FCz	bad	ruído de linha intermitente
...
VEOG	EOG	µV	0.0	260.0	n/a	good	abaixo do olho esquerdo, bipolar com Fp1
ECG	ECG	µV	0.0	260.0	n/a	good	derivação II
STI	TRIG	n/a	n/a	n/a	n/a	good	canal de trigger
```

!!! tip "Regras importantes"
    - **Todos** os canais do arquivo de dados devem estar listados, **na mesma ordem**.
    - `units`: use `V`, `mV`, `µV` (ou `uV`) e `n/a` para canais sem unidade física.
    - `status = bad` é como o BIDS comunica **canais ruins**. O MNE-BIDS lê isso e preenche `raw.info["bads"]`; para marcar, use `mne_bids.mark_channels(bp, ch_names=[...], status="bad", descriptions=[...])`.
    - `low_cutoff`/`high_cutoff`: frequências de corte dos filtros **de hardware/registro** daquele canal.

Colunas (schema oficial):

--8<-- "eeg/_gerado/bids_channels.md"

### Tipos de canal aceitos (`type`)

??? example "Ver todos os tipos de canal do schema"
    --8<-- "eeg/_gerado/bids_tipos_canal.md"

Mapeamento usual com o MNE: `EEG→eeg`, `EOG/HEOG/VEOG→eog`, `ECG→ecg`, `EMG→emg`, `TRIG→stim`, `MISC→misc`, `RESP→resp`, `GSR→gsr`, `TEMP→temp`.

## `_electrodes.tsv`

```text
name	x	y	z	type	material	impedance
Fp1	-0.0294	0.0839	-0.0070	cup	Ag/AgCl	4.2
Fp2	0.0299	0.0848	-0.0071	cup	Ag/AgCl	3.8
Cz	0.0004	-0.0092	0.1005	cup	Ag/AgCl	2.9
...
```

- Coordenadas na unidade definida em `_coordsystem.json` (`m`, `mm` ou `cm`).
- `impedance` em **kΩ**.
- Pode haver vários `_electrodes.tsv` com `space-` diferentes (ex.: `space-CapTrak` digitalizado, `space-fsaverage` em template).
- **Template × medido**: se as posições vierem de um template (por exemplo, `standard_1020` do MNE) e não de digitalização, **diga isso** em `EEGCoordinateSystemDescription`.

Colunas (schema oficial):

--8<-- "eeg/_gerado/bids_electrodes.md"

## `_coordsystem.json`

```json
{
  "EEGCoordinateSystem": "CapTrak",
  "EEGCoordinateUnits": "m",
  "EEGCoordinateSystemDescription": "RAS, origem entre LPA e RPA; posições digitalizadas com Polhemus Fastrak.",
  "FiducialsDescription": "Nz, LPA e RPA marcados por palpação",
  "FiducialsCoordinates": {"NAS": [0.0, 0.0950, 0.0], "LPA": [-0.0750, 0.0, 0.0], "RPA": [0.0750, 0.0, 0.0]},
  "FiducialsCoordinateSystem": "CapTrak",
  "FiducialsCoordinateUnits": "m",
  "IntendedFor": "bids::sub-01/ses-01/anat/sub-01_ses-01_T1w.nii.gz"
}
```

### Sistemas de coordenadas aceitos para EEG

--8<-- "eeg/_gerado/bids_coord_sistemas.md"

**CapTrak** (o mais comum para EEG digitalizado): eixos **RAS**, com **x** de LPA para RPA, **y** em direção ao násio (perpendicular a x) e **z** para cima; origem aproximadamente entre LPA e RPA. É equivalente ao sistema *head* do MNE (Neuromag).

### Campos do `_coordsystem.json` (schema oficial)

--8<-- "eeg/_gerado/bids_coordsystem.md"

## Com o MNE-BIDS

```python
import mne
from mne_bids import BIDSPath, write_raw_bids

raw = mne.io.read_raw_brainvision("orig/sub01.vhdr")
raw.set_channel_types({"VEOG": "eog", "ECG": "ecg"})
montage = mne.channels.read_custom_montage("orig/sub01_digitalizado.elc")  # posições reais
raw.set_montage(montage)
raw.info["bads"] = ["T7"]

bp = BIDSPath(subject="01", session="01", task="oddball", run=1,
              datatype="eeg", root="meu_estudo")
write_raw_bids(raw, bp, overwrite=True)   # escreve _channels.tsv, _electrodes.tsv, _coordsystem.json
```

Para posições de **template** (sem digitalização), passe a montagem pelo argumento `montage=` de `write_raw_bids`, que grava o espaço correspondente (ex.: `space-fsaverage`).

## Referências

1. BIDS Specification. *Electroencephalography: channels, electrodes, coordinate system*. [bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html)
2. BIDS Specification. *Appendix VIII: preferred names of coordinate systems*. [bids-specification.readthedocs.io/en/stable/appendices/coordinate-systems.html](https://bids-specification.readthedocs.io/en/stable/appendices/coordinate-systems.html)
3. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
4. MNE-Python. *Source alignment and coordinate frames* (tutorial). [mne.tools](https://mne.tools/stable/auto_tutorials/forward/20_source_alignment.html)
