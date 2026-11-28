# Instalação e ambiente

!!! abstract "Resumo"
    Use um **ambiente isolado** (venv, conda ou uv) com Python ≥ 3.10. Instale `mne` (núcleo), `mne-bids`, `mne-connectivity`, `mne-icalabel`, `autoreject`, `pyprep`, `braindecode` (que traz PyTorch e skorch) e `eegdash`. Para gráficos interativos: `mne-qt-browser`; para 3D: `pyvista`/`pyvistaqt`. As versões abaixo foram **testadas com todo o código deste guia**.

## Versões testadas

| Pacote | Versão testada |
|---|---|
| Python | 3.12 |
| mne | 1.13.2 |
| mne-bids | 0.20.0 |
| mne-connectivity | 0.9.0 |
| mne-icalabel | 0.10.0 |
| autoreject | 0.5.2 |
| pyprep | 0.10.0 |
| braindecode | 2.1.0 |
| torch | 2.15 (CPU) |
| eegdash | 0.9.1 |
| moabb | 1.7.2 |
| pyriemann | 0.12 |
| scikit-learn | 1.9.1 |
| specparam | 2.0.0rc7 |
| hedtools | (validação HED) |

Os números exatos do seu ambiente: `python -c "import mne; mne.sys_info()"`.

## Instalação

=== "pip + venv (recomendado)"

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate              # Windows: .venv\Scripts\activate
    pip install --upgrade pip
    pip install "mne[full]" nibabel mne-bids mne-connectivity mne-icalabel autoreject pyprep \
                braindecode eegdash moabb pyriemann specparam edfio eeglabio pybv onnxruntime
    ```

=== "conda / mamba"

    ```bash
    conda create -n eeg -c conda-forge python=3.12 mne mne-bids mne-connectivity autoreject
    conda activate eeg
    pip install mne-icalabel pyprep braindecode eegdash moabb pyriemann specparam
    ```

=== "uv"

    ```bash
    uv venv && source .venv/bin/activate
    uv pip install "mne[full]" mne-bids braindecode eegdash
    ```

=== "Somente CPU (PyTorch leve)"

    ```bash
    pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
    pip install braindecode
    ```

!!! tip "GPU (CUDA)"
    Para treinar modelos grandes, instale o PyTorch com CUDA seguindo [pytorch.org](https://pytorch.org/get-started/locally/) **antes** do Braindecode. Verifique com `python -c "import torch; print(torch.cuda.is_available())"`. Instale `torch` e `torchaudio` da mesma origem (CPU ou CUDA): versões misturadas causam erros de biblioteca (`libcudart`).

## Jupyter

```bash
pip install jupyterlab ipympl
jupyter lab
```

No notebook: `%matplotlib inline` (estático), `%matplotlib widget` (interativo no notebook) ou `%matplotlib qt` (janelas Qt, recomendado para `raw.plot()`).

## Dados de exemplo usados no guia

| Dataset | Função | Tamanho aprox. | Usado em |
|---|---|---|---|
| EEG Motor Movement/Imagery (PhysioNet) | `mne.datasets.eegbci.load_data` | ~2,5 MB por run | Trilha 01–04, 06–08, 11 |
| ERP CORE (tarefa Flanker, sujeito 001) | `mne.datasets.erp_core.data_path()` | ~120 MB | Trilha 05, 10 |
| Sleep-EDF (PhysioNet) | `mne.datasets.sleep_physionet.age.fetch_data` | ~50 MB/sujeito | Trilha 13 |
| fsaverage (template FreeSurfer) | `mne.datasets.fetch_fsaverage` | ~760 MB | Trilha 09 |
| BCI Competition IV 2a (via MOABB) | `braindecode.datasets.MOABBDataset("BNCI2014_001")` | ~40 MB/sujeito | Trilha 12 |
| Datasets do OpenNeuro/NEMAR | `eegdash.EEGDashDataset` | variável | Seção 7 |

Os dados vão para `~/mne_data` (MNE), `~/mne_data/MNE-BNCI-data` (MOABB) ou para o `cache_dir` indicado. Mude o local com `mne.set_config("MNE_DATA", "/caminho")`.

## Testando o código deste guia

Todo o código da trilha é extraído e executado automaticamente pelo script do projeto:

```bash
python scripts/testar_codigo.py               # executa todas as páginas da trilha
python scripts/testar_codigo.py 05-erp        # apenas uma etapa
```

Blocos marcados com o comentário `# nao-executar` na primeira linha (por exemplo, os que exigem GPU, dados credenciados ou interface gráfica) são ignorados.

## Referências

1. MNE-Python. *Installing MNE-Python*. [mne.tools/stable/install](https://mne.tools/stable/install/index.html)
2. Braindecode. *Installation*. [braindecode.org/stable/install/install.html](https://braindecode.org/stable/install/install.html)
3. Paszke A, Gross S, Massa F, et al. PyTorch: an imperative style, high-performance deep learning library. *NeurIPS*. 2019;32:8024–8035. [arXiv:1912.01703](https://arxiv.org/abs/1912.01703)
