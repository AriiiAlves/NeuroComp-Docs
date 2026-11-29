"""Copia as saídas de exemplo do EEG-FM-Analyzer para o tópico docs/eeg-fm-analyzer/.

As imagens vêm da pasta Examples/ do repositório da ferramenta
(https://github.com/AriiiAlves/EEG-FM-Analyzer, licença MIT): PSDs antes/depois do
pré-processamento e UMAPs do dataset ds006576. Também monta uma grade com os UMAPs
por sujeito dos seis modelos que rodaram (umaps_modelos.png).

Uso:
    git clone --depth 1 https://github.com/AriiiAlves/EEG-FM-Analyzer.git /tmp/eeg-fm
    .venv/bin/python scripts/copiar_exemplos_fm.py /tmp/eeg-fm
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.image as mpimg  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
DESTINO = RAIZ / "docs" / "eeg-fm-analyzer" / "assets" / "exemplos"

PSD = "Examples/PreProcessed-Datasets/DS006576/Recordings-PSDs"
UMAP = "Examples/Model-Benchmarks/{m}/umap_plots/DS006576/{v}/{arq}"
COPIAS = {
    "psd_antes_rec6.png": f"{PSD}/before/psd_recording_6_before.png",
    "psd_depois_rec6.png": f"{PSD}/after/psd_recording_6_after.png",
    "topomap_antes_rec6.png": f"{PSD}/before/psd_topomap_recording_6_before.png",
    "topomap_depois_rec6.png": f"{PSD}/after/psd_topomap_recording_6_after.png",
    "psd_antes_rec8_descartada.png": f"{PSD}/before/psd_recording_8_before.png",
    "umap_labram_sujeitos.png": UMAP.format(m="labram", v="avg", arq="labram_DS006576_avg_by_subject_umap_label_group.png"),
    "umap_labram_janelas.png": UMAP.format(m="labram", v="windows", arq="labram_DS006576_windows_umap_label_group.png"),
}
MODELOS = [  # (pasta, nome exibido, sufixo do arquivo: z-score ou não)
    ("brainomni_base", "BrainOmni", "_with_z_score"), ("cbramod", "CBraMod", ""), ("eegpt", "EEGPT", ""),
    ("labram", "LaBraM", ""), ("luna", "LUNA", "_with_z_score"), ("reve", "REVE", "_with_z_score"),
]


def main(repo: Path) -> None:
    DESTINO.mkdir(parents=True, exist_ok=True)
    for nome, origem in COPIAS.items():
        shutil.copy2(repo / origem, DESTINO / nome)
        print(f"  ✓ {nome}")
    fig, axs = plt.subplots(2, 3, figsize=(15, 7.4))
    for ax, (pasta, rotulo, suf) in zip(axs.flat, MODELOS):
        arq = repo / UMAP.format(m=pasta, v="avg", arq=f"{pasta}_DS006576_avg_by_subject_umap{suf}_label_group.png")
        ax.imshow(mpimg.imread(arq))
        ax.set_title(rotulo, fontsize=15, fontweight="bold")
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(DESTINO / "umaps_modelos.png", dpi=110, facecolor="white")
    print("  ✓ umaps_modelos.png")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
