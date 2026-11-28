# BIDS: eventos (`_events.tsv` e `_events.json`)

!!! abstract "Resumo"
    O `_events.tsv` lista **o que aconteceu e quando**: cada linha é um evento com **`onset`** (s, desde o início do arquivo) e **`duration`** (s; 0 para instantâneos), mais colunas descritivas como `trial_type`, `value`, `sample`, `response_time`, `stim_file`, `HED` e colunas próprias do estudo. O `_events.json` é o **dicionário** que explica cada coluna e cada nível (código), e pode conter anotações **HED** que tornam o significado dos eventos legível por máquina.

## Exemplo

`sub-01_task-oddball_run-1_events.tsv`:

```text
onset	duration	sample	trial_type	value	stim_file	response_time	accuracy
2.000	0.05	2000	standard	1	tones/1000Hz.wav	n/a	n/a
2.600	0.05	2600	standard	1	tones/1000Hz.wav	n/a	n/a
3.200	0.05	3200	deviant	2	tones/1200Hz.wav	0.412	correct
3.612	0	3612	response	99	n/a	n/a	n/a
...
120.000	30.0	120000	break	254	n/a	n/a	n/a
```

`task-oddball_events.json` (na raiz: herdado por todos os sujeitos):

```json
{
  "trial_type": {
    "LongName": "Tipo de evento",
    "Description": "Categoria primária do evento",
    "Levels": {
      "standard": "Tom padrão de 1000 Hz (p = 0,85)",
      "deviant": "Tom desviante de 1200 Hz (p = 0,15)",
      "response": "Pressionamento de botão",
      "break": "Pausa entre blocos"
    },
    "HED": {
      "standard": "Sensory-event, Auditory-presentation, (Tone, Frequency/1000 Hz), Expected",
      "deviant": "Sensory-event, Auditory-presentation, (Tone, Frequency/1200 Hz), Unexpected, Target",
      "response": "Agent-action, Participant-response, (Press, Mouse-button)",
      "break": "Experiment-structure, Pause"
    }
  },
  "value": {"Description": "Código TTL enviado ao amplificador"},
  "sample": {"Description": "Índice da amostra do onset (0-based)"},
  "response_time": {"Description": "Tempo de reação ao desviante", "Units": "s"},
  "accuracy": {"Description": "Acerto da resposta", "Levels": {"correct": "acerto", "miss": "omissão"}},
  "StimulusPresentation": {
    "OperatingSystem": "Linux 6.8",
    "SoftwareName": "PsychoPy",
    "SoftwareVersion": "2025.1.0",
    "Code": "https://github.com/lab/oddball-task"
  }
}
```

## Colunas

--8<-- "eeg/_gerado/bids_events.md"

Colunas adicionais **comuns e aceitas** (definidas no JSON): `value` (código numérico ou texto do marcador), `sample` (índice da amostra), `trial` (número do ensaio), `accuracy`, condições experimentais (`congruency`, `load`, `block`).

!!! warning "Armadilhas de tempo"
    - `onset` é relativo ao **início do arquivo de dados** (primeira amostra), em **segundos**, e não ao relógio do computador de estímulos.
    - Corrija **latências medidas** (fotodiodo) antes de gravar o `onset`, ou documente a correção.
    - Eventos sem duração: `duration = 0`. Desconhecida: `n/a`.
    - O MNE representa eventos internamente em **amostras**: `onset_s = amostra / sfreq` (considerando `first_samp` em arquivos FIF cortados).

## Eventos de longa duração e estados

O `_events.tsv` também representa **intervalos**: blocos de tarefa, olhos abertos/fechados, estágios de sono (épocas de 30 s), períodos de artefato, crises anotadas por especialista. Exemplo de sono:

```text
onset	duration	trial_type	scorer
0	30	Sleep stage W	expert1
30	30	Sleep stage N1	expert1
60	30	Sleep stage N2	expert1
```

E de clínica (crise):

```text
onset	duration	trial_type	channel	HED
1834.5	62.0	seizure	T7,P7	Data-feature, Description/Focal seizure marked by expert
```

## Do arquivo ao MNE

```python
from mne_bids import BIDSPath, read_raw_bids

bp = BIDSPath(subject="01", task="oddball", run=1, datatype="eeg", root="meu_estudo")
raw = read_raw_bids(bp)                 # eventos de _events.tsv viram raw.annotations
print(raw.annotations)                  # description = trial_type (ou value)

events, event_id = mne.events_from_annotations(raw)   # matriz (n, 3) + dicionário
print(event_id)                         # {'deviant': 1, 'response': 2, 'standard': 3, ...}
```

Ao **escrever** com `write_raw_bids(raw, bp, events=events, event_id=event_id)`, o MNE-BIDS cria `_events.tsv` com `onset`, `duration`, `trial_type`, `value` e `sample`. Use `event_metadata` para colunas extras (por exemplo, acurácia e tempo de reação).

## Referências

1. BIDS Specification. *Task events*. [bids-specification.readthedocs.io/en/stable/modality-agnostic-files/events.html](https://bids-specification.readthedocs.io/en/stable/modality-agnostic-files/events.html)
2. Robbins K, Truong D, Appelhoff S, Delorme A, Makeig S. Capturing the nature of events and event context using hierarchical event descriptors (HED). *NeuroImage*. 2021;245:118766. [doi:10.1016/j.neuroimage.2021.118766](https://doi.org/10.1016/j.neuroimage.2021.118766)
3. Appelhoff S, Sanderson M, Brooks TL, et al. MNE-BIDS: organizing electrophysiological data into the BIDS format and facilitating their analysis. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
