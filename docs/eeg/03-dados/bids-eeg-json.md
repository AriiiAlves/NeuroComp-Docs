# BIDS: o arquivo `_eeg.json`

!!! abstract "Resumo"
    O sidecar `*_eeg.json` descreve **como o registro foi feito**. **Obrigatórios**: `EEGReference`, `SamplingFrequency`, `PowerLineFrequency`, `SoftwareFilters` e `TaskName` (este último pela regra geral de tarefas). **Recomendados**: fabricante, modelo, touca, contagem de canais por tipo, terra, posicionamento (10-20…), filtros de hardware, duração, tipo de registro (contínuo/epocado), descrição da tarefa e instruções. Preencher bem esse arquivo é o que permite a terceiros **refazer a análise** sem perguntar nada a você.

## Exemplo completo e comentado

```json
{
  "TaskName": "oddball",
  "TaskDescription": "Oddball auditivo passivo: tons padrão 1000 Hz (p=0,85) e desviantes 1200 Hz (p=0,15), 50 ms, SOA 600 ms.",
  "Instructions": "Assista ao vídeo sem som e ignore os tons.",
  "CogAtlasID": "https://www.cognitiveatlas.org/task/id/trm_4f2453ce33f16/",
  "InstitutionName": "Hospital Universitário X",
  "InstitutionAddress": "Rua Y, 100, São Paulo, Brasil",
  "InstitutionalDepartmentName": "Laboratório de Neurofisiologia",

  "Manufacturer": "Brain Products",
  "ManufacturersModelName": "actiCHamp Plus",
  "SoftwareVersions": "BrainVision Recorder 1.25",
  "DeviceSerialNumber": "n/a",
  "CapManufacturer": "EasyCap",
  "CapManufacturersModelName": "actiCAP snap 64, tamanho 56",

  "EEGReference": "FCz",
  "EEGGround": "Fpz",
  "EEGPlacementScheme": "10-10 (64 canais)",
  "EEGChannelCount": 63,
  "EOGChannelCount": 2,
  "ECGChannelCount": 1,
  "EMGChannelCount": 0,
  "MiscChannelCount": 1,
  "TriggerChannelCount": 0,

  "SamplingFrequency": 1000,
  "PowerLineFrequency": 60,
  "HardwareFilters": {
    "Anti-aliasing (sinc5, decimação)": {"half-amplitude cutoff (Hz)": 260},
    "DC": "n/a"
  },
  "SoftwareFilters": "n/a",

  "RecordingDuration": 1205.4,
  "RecordingType": "continuous",
  "HeadCircumference": 56.0,
  "SubjectArtefactDescription": "Piscadas frequentes no bloco 3; tosse em ~620 s."
}
```

### Notas por campo

| Campo | Dica prática |
|---|---|
| `EEGReference` | Descreva a referência **do registro** (ex.: `"FCz"`, `"linked mastoids"`, `"CMS/DRL (BioSemi)"`, `"Cz"`). Se cada canal tiver referência diferente, descreva em geral aqui e use a coluna `reference` em `_channels.tsv` |
| `PowerLineFrequency` | **60** no Brasil e nas Américas (exceto alguns países), **50** na Europa, Ásia e África. É obrigatória porque orienta filtros notch e ZapLine |
| `SoftwareFilters` | Filtros aplicados **em software durante a aquisição** (não os da sua análise). `"n/a"` se nenhum |
| `HardwareFilters` | Filtros analógicos ou digitais do amplificador (anti-aliasing, passa-alta AC) |
| `RecordingType` | `continuous`, `epoched` (só janelas ao redor de eventos; exige `EpochLength`) ou `discontinuous` (com lacunas, por exemplo EDF+D) |
| `*ChannelCount` | Devem bater com `_channels.tsv` (contagem por tipo) |
| `EEGPlacementScheme` | `"10-20"`, `"10-10"`, `"10-5"`, `"GSN-HydroCel-129"`, `"custom"` etc. |
| `TaskName` | Deve corresponder (sem diferenciar maiúsculas) ao rótulo `task-` do nome do arquivo |
| `CogAtlasID` / `CogPOID` | Links para ontologias de tarefas (Cognitive Atlas / CogPO) |

## Tabela completa de campos (schema oficial)

--8<-- "eeg/_gerado/bids_eeg_json.md"

## Atualizando sidecars com código

```python
from mne_bids import BIDSPath, update_sidecar_json

bp = BIDSPath(subject="01", task="oddball", datatype="eeg", suffix="eeg",
              extension=".json", root="meu_estudo")
update_sidecar_json(bp, {"PowerLineFrequency": 60,
                         "CapManufacturer": "EasyCap",
                         "EEGGround": "Fpz"})
```

O MNE-BIDS também preenche muitos campos automaticamente a partir de `raw.info` em `write_raw_bids`. Ainda assim, confira e complete `PowerLineFrequency` (`raw.info["line_freq"] = 60`), `EEGReference`, `Manufacturer` e a descrição da tarefa.

## Referências

1. BIDS Specification. *Electroencephalography: sidecar JSON*. [bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/electroencephalography.html#sidecar-json-_eegjson)
2. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
3. Poldrack RA, Kittur A, Kalar D, et al. The Cognitive Atlas: toward a knowledge foundation for cognitive neuroscience. *Front Neuroinform*. 2011;5:17. [doi:10.3389/fninf.2011.00017](https://doi.org/10.3389/fninf.2011.00017)
