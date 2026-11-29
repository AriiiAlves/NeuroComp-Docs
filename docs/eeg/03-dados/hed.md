# HED: Hierarchical Event Descriptors

!!! abstract "Resumo"
    **HED** é um vocabulário controlado e hierárquico para descrever **o que aconteceu** em cada evento ("apresentação visual de uma face na tela", "participante pressionou botão com a mão direita"), de forma **legível por máquina** e **comparável entre estudos**. Códigos como "1", "2" ou "S 12" não têm significado fora do laboratório. HED dá significado a eles. No BIDS, HED fica na coluna `HED` do `_events.tsv` ou, de forma mais prática, no dicionário `_events.json` associado a cada nível de uma coluna. A versão do schema é declarada em `HEDVersion` no `dataset_description.json`.

## Estrutura do vocabulário (HED 8.x)

```mermaid
flowchart LR
    R(("HED-8<br/>standard"))
    R --> EV[Event] --> EV1["Sensory-event · Agent-action · Data-feature<br/>Experiment-control · Experiment-structure<br/>Measurement-event"]
    R --> AG[Agent] --> AG1["Human-agent · Experiment-participant"]
    R --> AC[Action] --> AC1["Move / Blink / Press<br/>Imagine / Attend-to"]
    R --> IT[Item] --> IT1["Object / Face / Tone / Image"]
    R --> PR[Property] --> PR1["Sensory-property: Visual-presentation, Auditory-presentation<br/>Data-property / Task-property: Expected, Unexpected, Target<br/>Spatial: Left, Center-of<br/>Informational: Description, Label, Def"]
```

- **Tags curtas**: escreve-se apenas o nó final (`Face`); a ferramenta expande para o caminho completo (`Item/Biological-item/Anatomical-item/Body-part/Head/Face`).
- **Grupos** entre parênteses associam propriedades a objetos: `(Image, Face)`, `(Press, Mouse-button)`.
- **Valores**: `Frequency/1000 Hz`, `Duration/30 s`, `Description/texto livre`.
- **Definições** (`Definition/` + `Def/`) criam condições reutilizáveis.
- **Bibliotecas** de schema: `score` (anotação clínica de EEG baseada no SCORE), `lang` (linguagem), `testlib`.

## Exemplos validados (HED 8.3.0)

| Evento | Anotação HED |
|---|---|
| Tom padrão de 1000 Hz | `Sensory-event, Auditory-presentation, (Tone, Frequency/1000 Hz), Expected` |
| Tom desviante (alvo) | `Sensory-event, Auditory-presentation, (Tone, Frequency/1200 Hz), Unexpected, Target` |
| Resposta com botão | `Agent-action, Participant-response, (Press, Mouse-button)` |
| Pausa | `Experiment-structure, Pause` |
| Cruz de fixação central | `Sensory-event, Visual-presentation, (Cross, Center-of)` |
| Imagem de face | `Sensory-event, Visual-presentation, (Image, Face)` |
| Imagética motora da mão esquerda | `Agent-action, (Experiment-participant, (Imagine, (Move, Left, Hand)))` |
| Repouso de olhos fechados | `Experiment-structure, (Rest, (Close, Eye))` |
| Piscada (anotação) | `Agent-action, (Experiment-participant, Blink)` |
| Crise marcada por especialista | `Data-feature, Description/Focal seizure marked by expert` |

Todas as strings acima foram verificadas com `hedtools` (`HedString(...).validate()`).

## Onde colocar HED no BIDS

=== "No _events.json (recomendado)"

    ```json
    {
      "trial_type": {
        "Levels": {"face": "Imagem de face", "house": "Imagem de casa"},
        "HED": {
          "face": "Sensory-event, Visual-presentation, (Image, Face)",
          "house": "Sensory-event, Visual-presentation, (Image, Building)"
        }
      },
      "response_time": {
        "Description": "Tempo de reação",
        "Units": "s",
        "HED": "(Delay/# s, (Agent-action, Participant-response, (Press, Mouse-button)))"
      }
    }
    ```
    O `#` em colunas de valor é substituído pelo valor da linha. `Delay` é uma *tag temporal* do HED 8.3 e exige um grupo com o evento atrasado (aqui, a resposta ocorre `#` segundos após o onset).

=== "Na coluna HED do _events.tsv"

    ```text
    onset	duration	HED
    2.0	0.2	Sensory-event, Visual-presentation, (Image, Face)
    ```

E em `dataset_description.json`:

```json
{"HEDVersion": "8.3.0"}
```

ou, com bibliotecas: `"HEDVersion": ["8.3.0", "sc:score_2.0.0"]` (prefixo `sc:` para as tags da biblioteca SCORE).

## Validação e uso

```python
from hed import HedString, load_schema_version
schema = load_schema_version("8.3.0")
issues = HedString("Sensory-event, Visual-presentation, (Image, Face)", schema).validate()
print(issues or "válido")
```

- O **bids-validator** valida HED automaticamente quando `HEDVersion` está presente.
- O **HED online tools** (hedtools.org) ajuda a montar e validar anotações e a extrair *sidecars* de `_events.tsv`.
- Com HED, ferramentas como EEGLAB e o NEMAR conseguem **épocar por significado** ("todos os eventos `Sensory-event` com `Face`") em vários datasets ao mesmo tempo.

## Referências

1. Robbins K, Truong D, Appelhoff S, Delorme A, Makeig S. Capturing the nature of events and event context using hierarchical event descriptors (HED). *NeuroImage*. 2021;245:118766. [doi:10.1016/j.neuroimage.2021.118766](https://doi.org/10.1016/j.neuroimage.2021.118766)
2. Bigdely-Shamlo N, Cockfield J, Makeig S, et al. Hierarchical event descriptors (HED): semi-structured tagging for real-world events in large-scale EEG. *Front Neuroinform*. 2016;10:42. [doi:10.3389/fninf.2016.00042](https://doi.org/10.3389/fninf.2016.00042)
3. HED Working Group. *HED specification and resources*. [hedtags.org](https://www.hedtags.org) · [hed-specification.readthedocs.io](https://hed-specification.readthedocs.io)
4. BIDS Specification. *Appendix: Hierarchical Event Descriptors*. [bids-specification.readthedocs.io/en/stable/appendices/hed.html](https://bids-specification.readthedocs.io/en/stable/appendices/hed.html)
5. Hermes D, Cockfield J, Robbins K, et al. *HED-SCORE library schema* (anotação clínica de EEG). [github.com/hed-standard/hed-schemas](https://github.com/hed-standard/hed-schemas)
