# Instalação

!!! abstract "Em uma frase"
    Clone o repositório, crie um ambiente Python 3.12, instale o `requirements.txt` e **rode tudo a partir da pasta do repositório**.

## O que você precisa

| Item | Necessário? | Observação |
|---|---|---|
| Python **3.12** | sim | É a versão usada pelo projeto |
| `git` | sim | Para clonar o repositório |
| GPU NVIDIA (CUDA) | recomendada | Só para o passo 2 (codificar com os modelos). Sem GPU, roda na CPU, mais devagar |
| Internet | sim, na primeira vez | Os datasets (EEGDash, MOABB, Sleep-EDF) e os pesos dos modelos (Hugging Face) são baixados no primeiro uso |
| Espaço em disco | depende do dataset | Dados brutos, janelas limpas e embeddings ficam salvos para não serem refeitos |

## Passo a passo

**1. Clone o repositório e entre na pasta**

```bash
git clone https://github.com/AriiiAlves/EEG-FM-Analyzer.git
cd EEG-FM-Analyzer
```

**2. Crie e ative um ambiente virtual**

=== "Linux / macOS"

    ```bash
    python3.12 -m venv .venv
    source .venv/bin/activate
    ```

=== "Windows (PowerShell)"

    ```powershell
    py -3.12 -m venv .venv
    .venv\Scripts\Activate.ps1
    ```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

As versões estão fixadas no arquivo (por exemplo, MNE 1.13.2, Braindecode 1.8.1, PyTorch 2.14.0), o que garante o mesmo comportamento descrito neste guia.

**4. Confira se funcionou**

```bash
python -c "import preprocessing, models_bench; print('ok')"
python -c "import torch; print('GPU disponível:', torch.cuda.is_available())"
```

O primeiro comando deve imprimir `ok`. O segundo diz se o passo 2 vai usar a GPU (`True`) ou a CPU (`False`).

!!! warning "Sempre rode a partir da pasta do repositório"
    As pastas de saída (`data/`, `PreProcessed-Datasets/`, `Model-Benchmarks/`, `Reports/`) são criadas **relativas à pasta atual**. Rodando de outro lugar, os resultados vão parar em outro lugar, e a ferramenta não encontra o que já foi feito.

## Pastas que a ferramenta cria

```text
EEG-FM-Analyzer/
├── data/                     dados brutos baixados (cache dos datasets)
├── PreProcessed-Datasets/    passo 1: janelas limpas, PSDs, params.json
├── Model-Benchmarks/         passo 2: embeddings (cache), UMAPs, benchmark-info.json
└── Reports/                  passo 3: relatórios em PDF
```

Nenhuma delas vai para o git (estão no `.gitignore`).

!!! tip "Pasta de rede deixa tudo lento"
    Se o ambiente virtual estiver num disco de rede, só importar MNE e Braindecode pode levar minutos, e cada processo paralelo importa tudo de novo. Prefira um disco local.

Próximo: [Passo 1: pré-processar](passo-1-pre-processar.md).
