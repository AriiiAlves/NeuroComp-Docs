# Conversão e validação

!!! abstract "Resumo"
    Para converter dados brutos em BIDS no Python: **(1)** leia com `mne.io.read_raw_*`; **(2)** ajuste tipos de canal, montagem, `line_freq` e eventos; **(3)** grave com `mne_bids.write_raw_bids(raw, BIDSPath(...))`; **(4)** gere `dataset_description.json`, `participants.json` e README; **(5)** **valide** com o `bids-validator`. Guarde os originais em `sourcedata/` e o script em `code/`.

## Script completo de conversão

```python
"""code/converter_para_bids.py — converte BrainVision de vários sujeitos para BIDS."""
from pathlib import Path
import mne
from mne_bids import (BIDSPath, write_raw_bids, make_dataset_description,
                      update_sidecar_json, print_dir_tree)

ORIGEM = Path("sourcedata")              # arquivos do fabricante
RAIZ = Path("meu_estudo")                # dataset BIDS de saída
SUJEITOS = {"P001": "01", "P002": "02"}  # código interno -> pseudônimo BIDS
EVENT_ID = {"standard": 1, "deviant": 2, "response": 99}
MAPA_TRIGGERS = {"Stimulus/S  1": 1, "Stimulus/S  2": 2, "Response/R  1": 99}

for codigo, sub in SUJEITOS.items():
    raw = mne.io.read_raw_brainvision(ORIGEM / f"{codigo}_oddball.vhdr")

    # 1. Tipos de canal e montagem
    raw.set_channel_types({"VEOG": "eog", "HEOG": "eog", "ECG": "ecg"})
    raw.set_montage("standard_1020", on_missing="warn")
    raw.info["line_freq"] = 60                      # Brasil: 60 Hz

    # 2. Eventos a partir das anotações do .vmrk
    events, _ = mne.events_from_annotations(raw, event_id=MAPA_TRIGGERS)

    # 3. Gravar em BIDS
    bp = BIDSPath(subject=sub, session="01", task="oddball", run=1,
                  datatype="eeg", root=RAIZ)
    write_raw_bids(raw, bp, events=events, event_id=EVENT_ID,
                   format="BrainVision", overwrite=True)

    # 4. Completar o sidecar
    update_sidecar_json(bp.copy().update(suffix="eeg", extension=".json"), {
        "EEGReference": "FCz", "EEGGround": "AFz",
        "CapManufacturer": "EasyCap", "Manufacturer": "Brain Products",
        "TaskDescription": "Oddball auditivo passivo (85% padrão / 15% desviante).",
    })

make_dataset_description(path=RAIZ, name="Oddball auditivo", data_license="CC0",
                         authors=["Silva, Ana", "Souza, Bruno"], hed_version="8.3.0",
                         overwrite=True)
print_dir_tree(RAIZ, max_depth=4)
```

!!! tip "Opções úteis de `write_raw_bids`"
    - `format="BrainVision"` / `"EDF"` / `"EEGLAB"`: converte o formato se o original não for aceito pelo BIDS (por exemplo, `.cnt`, `.mff`, `.fif`).
    - `anonymize=dict(daysback=..., keep_his=False)`: desloca datas e remove dados pessoais do cabeçalho.
    - `montage=`: posições de template quando não há digitalização.
    - `event_metadata=` + `extra_columns_descriptions=`: colunas extras em `_events.tsv`.
    - `allow_preload=True`: grava dados já modificados em memória (requer `format`).

## Conversão em outras ferramentas

| Ferramenta | Como |
|---|---|
| **EEGLAB** | Plugin *bids-matlab-tools*: `pop_exportbids` / `bids_export` (com HED) |
| **FieldTrip** | `data2bids(cfg)` |
| **Brainstorm** | Exportação BIDS integrada |
| **BIDScoin / ezBIDS** | Conversão assistida (ezBIDS: web, com interface gráfica) |

## Validação

=== "Navegador (sem instalar nada)"

    Acesse **[bids-standard.github.io/bids-validator](https://bids-standard.github.io/bids-validator/)** e selecione a pasta. A validação roda **localmente** no navegador, sem enviar os dados.

=== "Linha de comando (Deno)"

    ```bash
    # Requer Deno (https://deno.com)
    deno run -ERWN jsr:@bids/validator meu_estudo/
    # ou, com Node/npm (versões antigas):  npx bids-validator meu_estudo/
    ```

=== "Python"

    ```python
    # Verificação leve do MNE-BIDS (não substitui o validador oficial)
    from mne_bids import make_report
    print(make_report("meu_estudo"))   # resumo textual do dataset (útil para o README)
    ```

### Erros e avisos mais comuns

| Mensagem (resumo) | Causa | Solução |
|---|---|---|
| `NOT_INCLUDED` / arquivo não reconhecido | Nome fora do padrão | Corrigir entidades/sufixo/extensão |
| `SIDECAR_KEY_REQUIRED` (ex.: `PowerLineFrequency`) | Campo obrigatório ausente | `update_sidecar_json` |
| `EVENTS_TSV_MISSING` | Tarefa sem `_events.tsv` | Gerar eventos (mesmo que só início/fim) |
| `CHANNELS_COLUMN_*` / contagem divergente | `_channels.tsv` não corresponde ao arquivo | Regravar com MNE-BIDS |
| `PARTICIPANT_ID_MISMATCH` | `participants.tsv` sem algum sujeito | Atualizar o TSV |
| `README_FILE_MISSING` (aviso) | Sem README | Escrever o README |
| `TOO_FEW_AUTHORS` (aviso) | `Authors` vazio | Preencher |
| HED inválido | Tag inexistente | Validar com hedtools |

## Leitura de volta (teste de ida e volta)

```python
from mne_bids import BIDSPath, read_raw_bids
bp = BIDSPath(subject="01", session="01", task="oddball", run=1, datatype="eeg", root="meu_estudo")
raw = read_raw_bids(bp)
print(raw.info["bads"], raw.annotations, raw.get_montage())
```

## Referências

1. Appelhoff S, Sanderson M, Brooks TL, et al. MNE-BIDS: organizing electrophysiological data into the BIDS format and facilitating their analysis. *J Open Source Softw*. 2019;4(44):1896. [doi:10.21105/joss.01896](https://doi.org/10.21105/joss.01896)
2. MNE-BIDS. *Convert EEG data to BIDS* (tutorial). [mne.tools/mne-bids/stable/auto_examples/convert_eeg_to_bids.html](https://mne.tools/mne-bids/stable/auto_examples/convert_eeg_to_bids.html)
3. BIDS Validator. [github.com/bids-standard/bids-validator](https://github.com/bids-standard/bids-validator)
4. brainlife.io. *ezBIDS: web-based BIDS conversion*. [brainlife.io/ezbids](https://brainlife.io/ezbids/)
5. Delorme A, et al. *bids-matlab-tools (EEGLAB plugin)*. [github.com/sccn/bids-matlab-tools](https://github.com/sccn/bids-matlab-tools)
6. Oostenveld R, Fries P, Maris E, Schoffelen JM. FieldTrip: open source software for advanced analysis of MEG, EEG, and invasive electrophysiological data. *Comput Intell Neurosci*. 2011;2011:156869. [doi:10.1155/2011/156869](https://doi.org/10.1155/2011/156869)
