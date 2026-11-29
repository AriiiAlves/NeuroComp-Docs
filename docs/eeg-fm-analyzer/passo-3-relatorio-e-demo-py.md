# Passo 3: relatório e demo.py

!!! abstract "Em uma frase"
    O `UMAPReport` lê os gráficos que já estão no disco (sem modelo e sem GPU) e monta um PDF navegável; o `demo.py` encadeia os três passos para vários datasets.

## Gerar o relatório

```python
from models_bench import full_report, BenchLabram, UMAPReport

full_report()           # todos os modelos de Model-Benchmarks/  -> Reports/UMAP-Report.pdf
BenchLabram.report()    # um modelo                              -> Reports/UMAP-Report-labram.pdf

# qualquer seleção, na ordem dada
UMAPReport("Model-Benchmarks", models=["cbramod", "brainomni_base"]).build(
    "Reports/CBraMod-vs-BrainOmni.pdf", title="CBraMod vs BrainOmni")
```

**O que vem no PDF:**

1. Capa e **tabela-resumo**: quais gráficos e status existem para cada modelo × dataset, modelos pulados e etapas que falharam.
2. Sumário, também como marcadores do PDF.
3. Seções **modelo → dataset → visualização**; cada dataset começa pelos avisos e erros.

As imagens entram como JPEG reduzido. Um relatório completo (8 modelos × 5 datasets) tem cerca de 220 MB, a maior parte vinda das grades do modo `windows-detailed`.

## Receita completa em um script

Os três passos para um dataset e dois modelos:

```python title="rodar_tudo.py"
import mne
from preprocessing import DatasetManager
from models_bench import BenchLabram, BenchEEGPT, full_report

DS = "DS006576"


def meus_canais(raw: mne.io.Raw) -> mne.io.Raw:
    raw.rename_channels({ch: ch.split("_")[-1] for ch in raw.ch_names})   # "EEG_Fp1" -> "Fp1"
    return raw


if __name__ == "__main__":
    # Passo 1: limpar e cortar em janelas
    dm = DatasetManager()
    dm.load_eegdash_dataset("ds006576")
    dm.preprocess_and_window(
        DS, channels_treatment=meus_canais, montage="colin27_1020",
        l_freq=0.1, h_freq=75, notch_freqs=[50, 60], bad_ch_tolerance=0.2,
        down_freq=256, window_size=512, n_jobs=4,
    )

    # Passo 2: codificar e desenhar os UMAPs
    for Modelo in (BenchLabram, BenchEEGPT):
        bench = Modelo(f"PreProcessed-Datasets/{DS}/PreProcessed-EEG", DS)
        bench.use_latent_space("windows")
        bench.umap()
        for agrupar in ("recording", "subject"):
            for modo in ("avg", "median", "std"):
                bench.use_latent_space(modo, group_by=agrupar)
                bench.umap()

    # Passo 3: relatório
    full_report()
```

Pode interromper a qualquer momento: ao rodar de novo, o que já existe é pulado.

## O `demo.py`

O repositório traz um `demo.py` que faz o mesmo para os datasets do projeto, com tratamento de erros (um modelo que falha é registrado e pulado, e o laço continua). Você o usa **editando as configurações no topo** e rodando `python demo.py`:

| Configuração | Controla |
|---|---|
| `RUN_PREPROCESSING`, `RUN_BENCHMARK`, `RUN_REPORT` | Quais passos rodam |
| `OVERWRITE` | Refazer gravações e gráficos que já existem |
| `DATASETS` | Lista de datasets: `name`, `source` (`"moabb"` ou `"eegdash"`), `montage`, `channels`, `preprocessed`, `file_filter`, `enabled` |
| `WINDOWING` | Comum a todos os datasets: 256 Hz, janelas de 512 amostras (2 s), referência média, unidade, `n_jobs` |
| `CLEANING` | Só para `preprocessed=False`: 0,1–75 Hz, notch 50/60 Hz, RANSAC, ICA, tolerância 0,2 |
| `WINDOWS_MODE` | `"windows"` ou `"windows-detailed"` |
| `models()` | As classes `Bench*` comparadas (apague uma linha para pular um modelo) |
| `REPORT_PATH` | O PDF final (`Reports/UMAP-Full-Report.pdf`) |

**Para incluir o seu dataset**, acrescente um item em `DATASETS` e deixe `enabled=True` só nos que quer rodar:

```python
DATASETS = [
    # ...
    dict(name="ds006576", source="eegdash", montage="colin27_1020", channels=ds006576_channels,
         preprocessed=False, enabled=True),   # sono REM e memória
]
```

A função de canais (`channels=`) segue as mesmas regras do [passo 1](passo-1-pre-processar.md#nomes-dos-canais-e-montagem): definida no nível do módulo, recebendo e devolvendo o `raw`.

Próximo: veja como ler os resultados no [exemplo guiado](exemplo-guiado-sono-ds006576.md).
