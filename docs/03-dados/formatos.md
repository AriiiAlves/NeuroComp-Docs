# Formatos de arquivo

!!! abstract "Resumo"
    O BIDS aceita **quatro formatos** para EEG bruto: **EDF/EDF+** (`.edf`), **BDF/BDF+** (`.bdf`), **BrainVision** (`.vhdr` + `.vmrk` + `.eeg`) e **EEGLAB** (`.set` + `.fdt` opcional). O MNE-Python lê esses e dezenas de outros (FIF, GDF, CNT, MFF, Curry, Nihon Kohden, Persyst, Nicolet, MEF…). Para arquivamento e compartilhamento, prefira **BrainVision** ou **EDF/BDF**. O EDF tem **16 bits** por amostra (cuidado com a escala física); o BDF e o BrainVision em float preservam resolução.

## Formatos aceitos pelo BIDS (EEG)

| Formato | Arquivos | Resolução | Anotações/eventos | Vantagens | Limitações |
|---|---|---|---|---|---|
| **EDF** (European Data Format) | `.edf` | **16 bits** inteiros + escala física por canal | EDF+: canal "EDF Annotations" (TAL) | Ubíquo em clínica e sono; aberto e simples | 16 bits: a **faixa física** declarada define a resolução; cabeçalho ASCII limitado (16 caracteres por rótulo de canal); taxa por *data record* |
| **BDF** (BioSemi) | `.bdf` | **24 bits** | BDF+ ou canal de *Status* (triggers, 24 bits) | Resolução alta; nativo BioSemi | Arquivos maiores |
| **BrainVision** (Brain Products) | `.vhdr` (cabeçalho texto), `.vmrk` (marcadores texto), `.eeg` (binário int16/float32) | int16 com resolução por canal, ou **float32** | `.vmrk` legível | **Recomendado** pelo BIDS para novos dados; texto legível | 3 arquivos que referenciam um ao outro pelo nome (cuidado ao renomear: use `mne_bids.copyfiles.copyfile_brainvision`) |
| **EEGLAB** | `.set` (MATLAB) + `.fdt` (dados, opcional) | float32 | `EEG.event`, `EEG.urevent` | Integração com EEGLAB | Baseado em `.mat` (v7 ou v7.3/HDF5) |

### Estrutura do EDF

```text
Cabeçalho fixo (256 bytes, ASCII):
  versão | ID do paciente (80) | ID do registro (80) | data dd.mm.yy | hora hh.mm.ss
  nº de bytes do cabeçalho | reservado ("EDF+C"/"EDF+D") | nº de data records | duração do record (s) | nº de sinais (ns)
Cabeçalho por sinal (ns × 256 bytes):
  rótulo (16) | tipo de transdutor (80) | dimensão física, ex. "uV" (8)
  mínimo físico (8) | máximo físico (8) | mínimo digital (8) | máximo digital (8)
  pré-filtragem, ex. "HP:0.1Hz LP:75Hz" (80) | nº de amostras por record (8) | reservado (32)
Data records: blocos de int16 little-endian, canal por canal
```

Conversão digital → física:

\[
x_{fís} = \frac{x_{dig} - d_{min}}{d_{max} - d_{min}}\,(p_{max} - p_{min}) + p_{min}
\]

!!! warning "Perda de resolução ao exportar para EDF"
    Com 16 bits (65.536 níveis), se a faixa física for ±3200 µV, a resolução é de ~0,1 µV (ótimo). Se for ±32.000 µV (por exemplo, por um único pico de artefato ou offset DC), a resolução cai para ~1 µV. O MNE ajusta `physical_range="auto"` para a faixa dos dados. Considere `"channelwise"` ou valores fixos, e prefira **BDF/BrainVision** para dados DC-acoplados com offsets grandes.

### EDF+ e anotações (TAL)

O EDF+ adiciona um sinal especial **"EDF Annotations"** com *Time-stamped Annotations Lists*: `+onset\x15duration\x14texto\x14\x00`. EDF+C = contínuo; EDF+D = descontínuo (com lacunas). O MNE converte essas anotações em `raw.annotations`.

## Outros formatos importantes

| Formato | Extensão | Origem | Leitura no MNE |
|---|---|---|---|
| **FIF** | `.fif` | MNE/Elekta-MEGIN | `mne.io.read_raw_fif` (formato nativo do MNE; guarda Raw, Epochs, Evoked, ICA, forward etc.) |
| GDF | `.gdf` | BioSig (BCI Competition) | `read_raw_gdf` |
| CNT (Neuroscan) | `.cnt` | Compumedics Neuroscan | `read_raw_cnt` |
| CNT (ANT) | `.cnt` | ANT Neuro | `read_raw_ant` |
| MFF | `.mff` (pasta) | EGI/Magstim | `read_raw_egi` |
| Curry | `.dat/.dap/.rs3`, `.cdt` | Compumedics | `read_raw_curry` |
| Nihon Kohden | `.EEG/.PNT/.LOG` | Nihon Kohden | `read_raw_nihon` |
| Persyst | `.lay` + `.dat` | Persyst | `read_raw_persyst` |
| Nicolet | `.data` | Nicolet | `read_raw_nicolet` |
| Natus/Xltek | `.e` | Natus | via exportação para EDF |
| Micromed | `.TRC` | Micromed | `neo` (biblioteca) ou exportação |
| **MEF3** | `.mefd` | Mayo (intracraniano, grandes volumes) | `read_raw_mef` (versões recentes do MNE) / `pymef` |
| BCI2000 | `.dat` | BCI2000 | `read_raw_bci2k` |
| eXimia | `.nxe` | Nexstim (TMS-EEG) | `read_raw_eximia` |
| FieldTrip | `.mat` | FieldTrip | `read_raw_fieldtrip` |
| **XDF** | `.xdf` | LSL / LabRecorder | `pyxdf` (fora do núcleo do MNE) |
| **NWB** | `.nwb` (HDF5) | Neurodata Without Borders | `pynwb` (comum em intracraniano/animal) |
| EEGLAB epocado | `.set` | EEGLAB | `mne.read_epochs_eeglab` |
| SNIRF | `.snirf` | fNIRS | `read_raw_snirf` |

### Leitura genérica

```python
import mne

raw = mne.io.read_raw("sub-01_task-rest_eeg.vhdr", preload=False)  # detecta o formato pela extensão
print(raw)               # resumo: canais, duração, sfreq
print(raw.info)          # metadados
print(raw.annotations)   # anotações (EDF+, .vmrk, eventos EEGLAB)
```

`preload=False` (padrão) mantém os dados no disco (*memory-mapped*) até que você chame `raw.load_data()` ou uma operação que exija os dados.

### Escrita / exportação

```python
raw.save("arquivo_raw.fif", overwrite=True)                 # FIF (nativo MNE)
raw.export("arquivo.vhdr", fmt="brainvision")              # BrainVision (pybv)
raw.export("arquivo.edf", fmt="edf", physical_range="auto")  # EDF (edfio)
raw.export("arquivo.set", fmt="eeglab")                    # EEGLAB (eeglabio)
```

Para dados em **BIDS**, não exporte manualmente: use `mne_bids.write_raw_bids`. Veja [Conversão e validação](conversao-validacao.md).

## Qual formato escolher

```mermaid
flowchart TD
    A{"Para que?"} -->|"Arquivar/compartilhar (BIDS)"| B{"Dados DC / offsets grandes<br/>ou alta resolução?"}
    B -->|Sim| C["BrainVision (float32) ou BDF"]
    B -->|Não| D["BrainVision ou EDF"]
    A -->|"Trabalho intermediário no MNE"| E["FIF (Raw/Epochs/ICA)"]
    A -->|"Clínico / sono / interoperar com software clínico"| F["EDF+"]
    A -->|"Multimodal sincronizado (LSL)"| G["XDF → converter para BIDS"]
```

## Referências

1. Kemp B, Värri A, Rosa AC, Nielsen KD, Gade J. A simple format for exchange of digitized polygraphic recordings. *Electroencephalogr Clin Neurophysiol*. 1992;82(5):391–393. [doi:10.1016/0013-4694(92)90009-7](https://doi.org/10.1016/0013-4694(92)90009-7)
2. Kemp B, Olivan J. European data format 'plus' (EDF+), an EDF alike standard format for the exchange of physiological data. *Clin Neurophysiol*. 2003;114(9):1755–1761. [doi:10.1016/S1388-2457(03)00123-8](https://doi.org/10.1016/S1388-2457(03)00123-8)
3. EDF+ specification. [edfplus.info](https://www.edfplus.info/specs/edfplus.html)
4. Brain Products. *BrainVision Core Data Format 1.0*. [brainproducts.com](https://www.brainproducts.com/support-resources/brainvision-core-data-format-1-0/)
5. Delorme A, Makeig S. EEGLAB: an open source toolbox for analysis of single-trial EEG dynamics including independent component analysis. *J Neurosci Methods*. 2004;134(1):9–21. [doi:10.1016/j.jneumeth.2003.10.009](https://doi.org/10.1016/j.jneumeth.2003.10.009)
6. Schlögl A. GDF — A general dataformat for biosignals. *arXiv*. 2006. [arXiv:cs/0608052](https://arxiv.org/abs/cs/0608052)
7. Rübel O, Tritt A, Ly R, et al. The Neurodata Without Borders ecosystem for neurophysiological data science. *eLife*. 2022;11:e78362. [doi:10.7554/eLife.78362](https://doi.org/10.7554/eLife.78362)
8. MNE-Python. *Supported data formats*. [mne.tools/stable/documentation/implementation.html](https://mne.tools/stable/documentation/implementation.html#supported-data-formats)
9. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
