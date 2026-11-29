"""Utilitários comuns a todas as figuras: caminhos, paleta, estilo e salvamento.

Importado por scripts/gerar_figuras.py e pelos módulos de scripts/figuras/.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import signal  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "docs" / "eeg" / "assets" / "figuras"
SAIDA.mkdir(parents=True, exist_ok=True)

# Paleta consistente com docs/assets/css/extra.css
COR = {
    "delta": "#4e79a7", "theta": "#59a14f", "alpha": "#f28e2b",
    "beta": "#e15759", "gamma": "#b07aa1", "cinza": "#666666",
    "azul": "#3f51b5", "laranja": "#ff7043",
}
BANDAS = [  # (nome, fmin, fmax, cor)
    ("δ delta", 0.5, 4, COR["delta"]), ("θ teta", 4, 8, COR["theta"]),
    ("α alfa", 8, 13, COR["alpha"]), ("β beta", 13, 30, COR["beta"]),
    ("γ gama", 30, 80, COR["gamma"]),
]

plt.rcParams.update({
    "figure.dpi": 110, "savefig.bbox": "tight", "font.size": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 10, "axes.titleweight": "bold",
    "svg.fonttype": "none", "figure.facecolor": "white",
})
RNG = np.random.default_rng(42)


def salvar(fig, nome: str, pasta: Path | None = None) -> None:
    """Salva a figura como SVG em `pasta` (padrão: figuras do guia de EEG)."""
    pasta = pasta or SAIDA
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / f"{nome}.svg"
    fig.savefig(caminho, facecolor="white")
    previa = os.environ.get("EEG_FIG_PREVIA")  # opcional: também salva PNG para revisão
    if previa:
        Path(previa).mkdir(parents=True, exist_ok=True)
        fig.savefig(Path(previa) / f"{nome}.png", facecolor="white", dpi=80)
    plt.close(fig)
    print(f"  ✓ {caminho.relative_to(RAIZ)}")


def ruido_rosa(n: int, fs: float, expoente: float = 1.0) -> np.ndarray:
    """Ruído com espectro 1/f^expoente (componente aperiódica do EEG)."""
    f = np.fft.rfftfreq(n, 1 / fs)
    f[0] = f[1]
    espectro = (RNG.standard_normal(f.size) + 1j * RNG.standard_normal(f.size)) / f ** (expoente / 2)
    x = np.fft.irfft(espectro, n)
    return x / x.std()


