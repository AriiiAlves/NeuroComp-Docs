# Passo 1: pré-processar

!!! abstract "Em uma frase"
    O `DatasetManager` carrega um dataset, limpa **cada gravação** separadamente (várias ao mesmo tempo) e salva janelas de tamanho fixo no disco, prontas para qualquer modelo.

!!! tip "Prefere vídeo?"
    O [Vídeo 2 · Pré-processamento](https://youtu.be/Kf_1j0Y-RIo) mostra este passo em ação.

## Exemplo mínimo

```python title="passo1.py"
import mne
from preprocessing import DatasetManager


def meus_canais(raw: mne.io.Raw) -> mne.io.Raw:
    """Deixa os nomes dos canais iguais aos da montagem: "EEG_Fp1" -> "Fp1"."""
    raw.rename_channels({ch: ch.split("_")[-1] for ch in raw.ch_names})
    return raw


if __name__ == "__main__":
    dm = DatasetManager()                      # um por dataset
    dm.load_eegdash_dataset("ds006576")        # baixa (na 1ª vez) e abre o dataset

    dm.preprocess_and_window(
        output_dir="DS006576",                 # vai para PreProcessed-Datasets/DS006576/
        channels_treatment=meus_canais,
        montage="colin27_1020",                # posições dos eletrodos
        l_freq=0.1, h_freq=75,                 # passa-banda (Hz)
        notch_freqs=[50, 60],                  # ruído da rede elétrica
        bad_ch_tolerance=0.2,                  # descarta a gravação se > 20 % dos canais forem ruins
        down_freq=256, window_size=512,        # 256 Hz, janelas de 512 amostras = 2 s
        n_jobs=4,                              # 4 gravações em paralelo
    )
```

Rode com `python passo1.py`, a partir da pasta do repositório.

!!! note "Por que `if __name__ == "__main__":` e uma função fora dele?"
    As gravações são processadas em paralelo por processos separados (`joblib`). A função `meus_canais` é enviada para esses processos, então precisa estar **no nível do módulo** (nada de `lambda` nem função definida dentro de outra). O bloco `if __name__ == "__main__":` evita que cada processo rode o script inteiro de novo.

## O que acontece com cada gravação

![As duas etapas do pré-processamento](assets/figuras/etapas_preprocessamento.svg){ .fig loading=lazy }
/// caption
**Figura 1.** A etapa 1 é rápida e termina na detecção de canais ruins. Se houver canais ruins demais, a gravação é descartada **antes** da etapa 2, que é a demorada (ICA, filtros, reamostragem). O motivo do descarte fica registrado em `params.json`.
///

Algumas decisões de ordem que valem entender:

| Decisão | Por quê |
|---|---|
| Converter para **volts** logo no início (passo 4) | O MNE e os modelos esperam volts; todas as etapas seguintes veem a mesma unidade |
| Remover artefatos **antes** de interpolar | Um canal interpolado é uma cópia dos vizinhos e atrapalharia a ICA. Os canais ruins são reconstruídos depois |
| Processar por **gravação**, não por sujeito | Se uma execução de um sujeito for ruim, só ela é descartada |
| Notch em 50 **e** 60 Hz | Cada notch remove bem menos de 1 Hz, e tratar todos os datasets igual impede o modelo de separá-los pela frequência da rede elétrica |

## Carregar os dados

| Método | Fonte | Download |
|---|---|---|
| `load_eegdash_dataset(id, subject_limit=0, file_filter=None)` | [EEGDash](../eeg/07-datasets/eegdash.md): centenas de datasets do OpenNeuro/NEMAR (`ds00xxxx`) | automático |
| `load_moabb_dataset(nome, subject_limit=0)` | [MOABB](../eeg/07-datasets/moabb.md): benchmarks de BCI | automático |
| `load_sleep_physionet_dataset(subject_limit=0, crop_wake_mins=30)` | Sleep-EDF | automático |
| `load_tuh_dataset(caminho, abnormal=True, subject_limit=0)` | TUH / TUH Abnormal | manual (pasta local) |
| `load_nmt_dataset(caminho, subject_limit=0)` | NMT | manual (pasta local) |
| `load_generic_dataset(dataset, subject_limit=0)` | qualquer `BaseConcatDataset` do Braindecode | — |

- **Teste rápido:** `subject_limit=3` usa só as 3 primeiras **gravações** (não sujeitos). `0` usa todas.
- **Só alguns arquivos:** `file_filter="acq-epochs"` mantém apenas os arquivos cujo caminho BIDS contém esse texto; os outros nem são baixados.
- **Procurar datasets:** `dm.get_eegdash_datasets(task="rest", limit=50)` e `dm.get_moabb_datasets()`.
- **Conhecer os dados antes de limpar:** `dm.inspect_dataset()` grava um relatório completo (canais, taxas, eventos, estatísticas por canal) num `.txt`. É lento em datasets grandes.

## Escolher os parâmetros

Os valores na coluna **Recomendado** são os usados no `demo.py` para comparar modelos. Os padrões da função são outros (por exemplo, `h_freq=40` e `down_freq=200`), então **passe os valores explicitamente**.

=== "Saída e canais"

    | Parâmetro | Padrão | Recomendado | O que faz e como escolher |
    |---|---|---|---|
    | `output_dir` | — | nome do dataset | Pasta dentro de `PreProcessed-Datasets/`. Use uma por dataset **e** por conjunto de parâmetros: mudou um parâmetro, mude o nome |
    | `channels_treatment` | `None` | sua função | Ajusta os canais antes de tudo (renomear, definir tipos, remover). Veja [abaixo](#nomes-dos-canais-e-montagem) |
    | `montage` | `""` | `"colin27_1020"` | Posições 3D dos eletrodos. `"keep"` se o arquivo já tem posições. `""` detecta sozinho, mas **pergunta** quando há dúvida |
    | `value_multiplier` | `1.0` | `1.0` | Converte para volts: `1.0` se o arquivo já está em V (a maioria no EEGDash e no MOABB), `1e-6` se está em µV |

=== "Limpeza"

    | Parâmetro | Padrão | Recomendado | O que faz e como escolher |
    |---|---|---|---|
    | `l_freq` | `1` | `0.1` | Passa-alta (Hz). `0.1` preserva a atividade lenta, usada pela maioria dos modelos; `1` deixa a ICA mais limpa, mas corta o delta abaixo de 1 Hz |
    | `h_freq` | `40` | `75` | Passa-baixa (Hz). `75` preserva o gama (LaBraM, LUNA). Mantenha abaixo de `down_freq / 2` |
    | `notch_freqs` | `[]` | `[50, 60]` | Frequências da rede elétrica removidas. `[]` se o dataset já foi filtrado |
    | `bad_ch_tolerance` | `0.15` | `0.2` | Fração máxima de canais ruins; acima dela a gravação é **descartada**. Aumentar mantém mais gravações, com mais canais interpolados |
    | `ransac` | `True` | `True` | Detecção de canais ruins mais precisa e bem mais lenta. `False` para testes rápidos |
    | `treat_artifacts` | `True` | `True` | Remove piscadas (EOG) e batimentos (ECG). **Só funciona se houver canais com tipo `eog`/`ecg`**; senão é pulado sem aviso |
    | `ica` | `True` | `True` | Método de remoção de artefatos: ICA (melhor) ou SSP (`False`, mais rápido) |
    | `skip_cleaning` | `False` | — | `True` para datasets **já limpos**: pula canais ruins, artefatos, notch e passa-banda |

=== "Formato"

    | Parâmetro | Padrão | Recomendado | O que faz e como escolher |
    |---|---|---|---|
    | `ref_channels` | `[]` | `[]` | `[]` = referência média, a que a maioria dos modelos espera. Uma lista (ex.: `["M1", "M2"]`) usa esses canais, que depois são **removidos** |
    | `down_freq` | `200` | `256` | Taxa final (Hz). Use **256** para servir a todos os modelos: a ferramenta reduz a taxa para cada modelo depois, mas não consegue aumentá-la |
    | `window_size` | `512` | `512` | Amostras por janela, sem sobreposição. Segundos = `window_size / down_freq`: 512 a 256 Hz = 2 s. Não precisa coincidir com os modelos, que reagrupam as janelas |

=== "Execução"

    | Parâmetro | Padrão | Recomendado | O que faz e como escolher |
    |---|---|---|---|
    | `n_jobs` | `4` | `4` | Gravações processadas ao mesmo tempo. A memória cresce com ele (cada processo segura uma gravação inteira rodando ICA). `1` = sequencial, mais fácil de depurar |
    | `overwrite` | `False` | `False` | `False` retoma uma execução interrompida; `True` refaz tudo |

## Nomes dos canais e montagem

Todo canal de EEG precisa de uma posição 3D, e o **nome precisa ser idêntico** ao da montagem, inclusive maiúsculas e minúsculas. O catálogo de montagens do MNE, com todos os nomes, está em [Catálogo de sistemas de eletrodos](../eeg/02-aquisicao/catalogo-de-eletrodos.md). Corrija as diferenças numa função `channels_treatment`:

```python
def meus_canais(raw):
    raw.rename_channels({ch: ch.split("_")[-1] for ch in raw.ch_names})            # "EEG_Fp1" -> "Fp1"
    raw.set_channel_types({"LOC": "eog", "EKG": "ecg"}, on_unit_change="ignore")   # ativa a remoção de artefatos
    raw.drop_channels(["Status"], on_missing="ignore")                              # canal sem posição no escalpo
    return raw                                                                      # sempre devolva o raw
```

!!! warning "Prefira as montagens `colin27_*`"
    O MNE 1.14 remove os nomes antigos `standard_*`. Para nomes do sistema 10-20, use `montage="colin27_1020"`.

## Datasets já limpos ou em épocas

**Já limpo?** Mantenha só as etapas de formato:

```python
dm.load_eegdash_dataset("ds006923", file_filter="acq-epochs")
dm.preprocess_and_window("DS006923", montage="keep", skip_cleaning=True, down_freq=256, window_size=512)
```

**Em épocas?** Alguns arquivos (`.set` do EEGLAB) já vêm cortados em épocas. O EEGDash as emenda num sinal só, que **parece** contínuo, mas tem emendas artificiais. A ferramenta detecta isso, emite um `EpochedRecordingWarning` e corta as janelas **dentro** de cada época, de modo que nenhuma janela misture duas épocas; cada janela recebe o rótulo da sua época. Os filtros ainda passam pelas emendas, então pode haver pequenos efeitos de borda perto delas.

## O que fica no disco

```text
PreProcessed-Datasets/<output_dir>/
├── params.json                 parâmetros usados + gravações descartadas e o motivo
├── PreProcessed-EEG/<idx>/     janelas limpas da gravação <idx> (números faltando = descartadas)
└── Recordings-PSDs/
    ├── before/                 PSD e topomapas de cada gravação antes da limpeza
    └── after/                  os mesmos gráficos depois da limpeza
```

**Confira sempre a pasta `Recordings-PSDs/after/`**: é a forma mais rápida de ver se a limpeza funcionou. O [exemplo guiado](exemplo-guiado-sono-ds006576.md#1-a-limpeza-funcionou-psds-antes-e-depois) mostra como ler esses gráficos.

As janelas são um dataset comum do Braindecode e podem ser abertas em qualquer lugar:

```python
from braindecode.datautil import load_concat_dataset

janelas = load_concat_dataset("PreProcessed-Datasets/DS006576/PreProcessed-EEG", preload=False)
```

## Interromper e continuar

| Situação | `overwrite=False` | `overwrite=True` |
|---|---|---|
| Gravação já salva | pulada | refeita |
| Gravação listada como descartada em `params.json` | pulada | tentada de novo |
| Parâmetros diferentes dos salvos em `params.json` | a ferramenta **pergunta**: manter os parâmetros salvos ou refazer tudo com os novos | igual |

Para tentar de novo uma única gravação descartada, apague a entrada dela em `params.json["dropped"]`.

## Antes de rodar o dataset inteiro

- [ ] Rodei um teste com `subject_limit=2` e o `Recordings-PSDs/after/` parece limpo
- [ ] Os nomes dos canais batem com a montagem (sem `EEG_`, `-REF` etc.)
- [ ] Canais de EOG/ECG estão com o tipo certo (senão não há remoção de artefatos)
- [ ] `value_multiplier` deixa o sinal em volts
- [ ] Passei `montage=` explicitamente (rodando sem supervisão, a detecção automática fica esperando resposta no teclado)

Próximo: [Passo 2: modelos e UMAPs](passo-2-modelos-e-umaps.md).
