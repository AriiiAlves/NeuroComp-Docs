"""Figuras do tópico EEG-FM-Analyzer (docs/eeg-fm-analyzer/).

Diagramas explicativos da ferramenta https://github.com/AriiiAlves/EEG-FM-Analyzer.
As saídas reais da ferramenta (PSDs, UMAPs) vêm da pasta Examples/ do repositório
e são copiadas por scripts/copiar_exemplos_fm.py.
"""
from __future__ import annotations

import numpy as np
from matplotlib.patches import Polygon, Rectangle

from figuras.base import RAIZ, plt, salvar
from figuras.desenho import SUAVE, TINTA, caixa, seta, tela

PASTA = RAIZ / "docs" / "eeg-fm-analyzer" / "assets" / "figuras"
P1, P2, P3 = "#00897b", "#5e35b1", "#ef6c00"          # cores dos passos 1, 2 e 3
INIB_ = "#c62828"                                       # descarte
GRUPOS = {"WAKE": "#7cb342", "REM": "#26a69a", "NREM": "#3949ab"}


def _disco(ax, x, y, w, h, texto, cor, fs=7):
    """Caixa de 'arquivos no disco' (borda tracejada)."""
    caixa(ax, x, y, w, h, texto, cor="white", borda=cor, fs=fs, lw=1.1).set_linestyle("--")


def fig_fluxo_ferramenta():
    """Visão geral: dataset → pré-processamento → benchmark → relatório."""
    fig, ax = tela((11.0, 4.4), (0, 22.4), (0, 9.0))
    caixa(ax, 0.2, 3.0, 3.6, 3.0, "Dataset de EEG\n\nEEGDash, MOABB,\nSleep-EDF, TUH, NMT\nou o seu (Braindecode)",
          cor="#eceff1", borda="#607d8b", fs=7.4)
    passos = [
        (4.8, P1, "Passo 1 · preprocessing.py", "DatasetManager\nlimpa cada gravação e\ncorta em janelas de 2 s",
         "PreProcessed-Datasets/<DS>/\njanelas limpas (em volts)\nPSDs antes/depois · params.json", "CPU"),
         (10.6, P2, "Passo 2 · models_bench.py", "Bench<Modelo>\ncodifica as janelas com\num modelo de fundação",
         "Model-Benchmarks/<modelo>/\nembeddings (cache) · UMAPs (PNG)\nbenchmark-info.json", "GPU recomendada"),
        (16.4, P3, "Passo 3 · models_bench.py", "UMAPReport\njunta os gráficos\njá salvos em disco",
         "Reports/\nrelatório PDF com todos\nos modelos e datasets", "CPU"),
    ]
    for x, cor, titulo, proc, saida, hw in passos:
        ax.text(x + 2.7, 8.55, titulo, ha="center", fontsize=8.6, fontweight="bold", color=cor)
        caixa(ax, x, 5.4, 5.4, 2.6, proc, cor="white", borda=cor, fs=7.6, lw=1.6)
        ax.text(x + 5.3, 5.55, hw, ha="right", fontsize=6.2, color=cor, style="italic")
        seta(ax, (x + 2.7, 5.35), (x + 2.7, 4.25), cor=cor, lw=1.4, ms=10)
        _disco(ax, x, 1.1, 5.4, 3.1, saida, cor, fs=7)
    seta(ax, (3.85, 4.5), (4.75, 6.4), cor="#607d8b", lw=1.4, ms=10)
    seta(ax, (10.25, 2.65), (10.55, 6.7), cor=P2, lw=1.4, ms=10, curva=-0.35)
    seta(ax, (16.05, 2.65), (16.35, 6.7), cor=P3, lw=1.4, ms=10, curva=-0.35)
    ax.text(11.2, 0.35, "Cada passo lê o que o anterior salvou no disco: dá para rodar um de cada vez, "
            "interromper e continuar depois.", ha="center", fontsize=7.4, color=SUAVE)
    salvar(fig, "fluxo_ferramenta", PASTA)


def fig_conceito_embedding():
    """Do sinal ao ponto no gráfico: janela → modelo → embedding → UMAP."""
    rng = np.random.default_rng(3)
    fig, ax = tela((11.0, 3.7), (0, 25.0), (0, 8.6))
    # janela de EEG
    t = np.linspace(0, 3.6, 300)
    for k in range(6):
        y = 6.6 - k * 0.95 + 0.22 * np.sin(2 * np.pi * (1.5 + 0.4 * k) * t + k) + 0.08 * rng.standard_normal(t.size)
        ax.plot(0.4 + t, y, color="#37474f", lw=0.8)
    ax.add_patch(Rectangle((0.25, 1.4), 3.9, 6.0, fc="none", ec="#90a4ae", lw=1))
    ax.text(2.2, 0.75, "1 janela de EEG\n(ex.: 2 s × 64 canais)", ha="center", va="center", fontsize=7.2, color=TINTA)
    seta(ax, (4.4, 4.4), (5.6, 4.4), cor=TINTA, lw=1.4, ms=10)
    # modelo (trapézio que afunila)
    ax.add_patch(Polygon([[5.8, 7.2], [9.4, 5.6], [9.4, 3.2], [5.8, 1.6]], closed=True, fc="#ede7f6", ec=P2, lw=1.6))
    ax.text(7.5, 4.4, "modelo de\nfundação\n(pré-treinado,\nsem ajuste)", ha="center", va="center", fontsize=7.4,
            color=P2, fontweight="bold")
    seta(ax, (9.6, 4.4), (10.8, 4.4), cor=TINTA, lw=1.4, ms=10)
    # embedding (vetor)
    vals = rng.random(14)
    for i, v in enumerate(vals):
        ax.add_patch(Rectangle((11.0, 7.2 - i * 0.42), 0.8, 0.4, fc=plt.cm.Purples(0.25 + 0.7 * v), ec="white", lw=0.5))
    ax.text(11.4, 0.75, "embedding:\n200 a 2048 números", ha="center", va="center", fontsize=7.2, color=TINTA)
    ax.text(12.3, 4.4, "⋮", fontsize=12, color=SUAVE, va="center")
    # muitas janelas → UMAP
    seta(ax, (13.0, 4.4), (15.6, 4.4), cor=TINTA, lw=1.4, ms=10)
    ax.text(14.3, 5.0, "milhares de\nembeddings", ha="center", fontsize=6.8, color=SUAVE)
    ax.text(14.3, 3.2, "UMAP\n(reduz para 2D)", ha="center", va="top", fontsize=7.2, color=P3, fontweight="bold")
    ax.add_patch(Rectangle((16.0, 1.4), 6.4, 6.0, fc="white", ec="#90a4ae", lw=1))
    for (cx, cy), (nome, cor) in zip(((17.7, 5.6), (20.6, 5.8), (19.2, 3.0)), GRUPOS.items()):
        ax.scatter(cx + 0.55 * rng.standard_normal(25), cy + 0.5 * rng.standard_normal(25), s=9, color=cor, zorder=3)
        ax.text(cx, cy - 1.15 if cy > 4 else cy - 1.2, nome, ha="center", fontsize=6.8, color=cor, fontweight="bold")
    ax.text(19.2, 0.75, "cada ponto = uma janela;\npontos próximos = representações parecidas", ha="center",
            va="center", fontsize=7.2, color=TINTA)
    ax.text(22.7, 4.4, "o modelo\nseparou os\ngrupos?", ha="left", va="center", fontsize=7.4, color=P3, style="italic")
    salvar(fig, "conceito_embedding", PASTA)


def fig_etapas_preprocessamento():
    """As duas etapas do preprocessing.py, com o descarte antecipado de gravações ruins."""
    fig, ax = tela((10.6, 5.8), (0, 21.0), (0, 11.6))
    e1 = ["1  channels_treatment: renomeia / remove canais", "2  montage: posições 3D dos eletrodos",
          "3  confere se todo canal tem posição", "4  × value_multiplier: converte para volts",
          "5  PSD \"antes\" (figura)", "6  detecta canais ruins (pyprep + RANSAC)"]
    e2 = ["7  ICA ou SSP: remove piscadas e ECG", "8  mantém só canais de EEG",
          "9  interpola canais ruins (spline esférica)", "10 re-referência (média ou canais escolhidos)",
          "11 notch 50/60 Hz", "12 passa-banda l_freq – h_freq", "13 reamostra para down_freq",
          "14 PSD \"depois\" (figura)"]
    ax.text(0.3, 11.1, "ETAPA 1 · rápida", fontsize=9, fontweight="bold", color=P1)
    for i, txt in enumerate(e1):
        caixa(ax, 0.3, 9.6 - i * 1.15, 8.4, 0.9, txt, cor="#e0f2f1", borda=P1, fs=7.2, ha="left")
    # decisão
    d = Polygon([[4.5, 2.25], [6.9, 1.35], [4.5, 0.45], [2.1, 1.35]], closed=True, fc="#fff3e0", ec="#ef6c00", lw=1.3)
    ax.add_patch(d)
    ax.text(4.5, 1.35, "canais ruins >\nbad_ch_tolerance?", ha="center", va="center", fontsize=6.6, color="#e65100")
    seta(ax, (4.5, 3.8), (4.5, 2.3), cor=TINTA, lw=1.1, ms=8)
    seta(ax, (2.05, 1.35), (0.9, 1.35), cor=INIB_, lw=1.2, ms=8)
    ax.text(0.2, 0.25, "sim: descarta a gravação\n(motivo em params.json)", fontsize=6.6, color=INIB_)
    seta(ax, (6.95, 1.35), (10.9, 9.9), cor=P1, lw=1.3, ms=9, curva=-0.25)
    ax.text(9.2, 3.6, "não", fontsize=7, color=P1, fontweight="bold")
    ax.text(11.1, 11.1, "ETAPA 2 · demorada", fontsize=9, fontweight="bold", color=P2)
    for i, txt in enumerate(e2):
        caixa(ax, 11.1, 9.6 - i * 1.15, 9.6, 0.9, txt, cor="#ede7f6", borda=P2, fs=7.2, ha="left")
    seta(ax, (15.9, 1.45), (15.9, 0.95), cor=P2, lw=1.2, ms=8)
    caixa(ax, 11.1, 0.1, 9.6, 0.8, "janelas de tamanho fixo → salvas no disco", cor=P2, borda=P2, fs=7.4,
          cor_texto="white", peso="bold")
    salvar(fig, "etapas_preprocessamento", PASTA)



def fig_adaptacao_janelas():
    """Uma única saída do pré-processamento serve a todos os modelos."""
    fig, ax = tela((10.6, 4.2), (-4.2, 17.4), (0, 8.4))
    escala = 1.0       # 1 unidade = 1 s; gravação de 16 s
    linhas = [("pré-processado", 2, "256 Hz", "#90a4ae", 7.2),
              ("BrainOmni", 2, "256 Hz", P2, 5.6), ("EEGPT", 4, "256 Hz", P2, 4.4),
              ("LUNA", 5, "256 Hz", P2, 3.2), ("LaBraM", 15, "200 Hz", P2, 2.0)]
    for nome, dur, fs, cor, y in linhas:
        ax.text(-0.3, y + 0.35, nome, ha="right", va="center", fontsize=8, fontweight="bold", color=cor)
        n = int(16 // dur)
        for k in range(n):
            ax.add_patch(Rectangle((k * dur * escala, y), dur * escala - 0.08, 0.7, fc=cor, ec="white", alpha=0.85))
            if dur <= 5 or k == 0:
                ax.text((k + 0.5) * dur, y + 0.35, f"{dur} s", ha="center", va="center", fontsize=6.4, color="white")
        sobra = 16 - n * dur
        if sobra:
            ax.add_patch(Rectangle((n * dur, y), sobra - 0.08, 0.7, fc="white", ec=cor, hatch="////", lw=0.8))
        ax.text(16.3, y + 0.35, fs, va="center", fontsize=7, color=SUAVE)
    seta(ax, (8, 7.1), (8, 6.4), cor=TINTA, lw=1, ms=8)
    ax.text(8.3, 6.75, "junta → reamostra uma vez → corta no tamanho de cada modelo",
            fontsize=7.2, color=TINTA, va="center")
    ax.text(0, 0.9, "hachurado = sobra no fim da gravação, descartada", fontsize=7, color=SUAVE)
    ax.text(0, 0.3, "Exemplo: gravação de 16 s. LaBraM só aceita janelas de 15 s, por isso gera bem menos janelas.",
            fontsize=7, color=SUAVE)
    salvar(fig, "adaptacao_janelas", PASTA)


def fig_agregacao_umap():
    """Agregação por sujeito: as janelas são empilhadas e resumidas num único vetor antes do UMAP."""
    rng = np.random.default_rng(7)
    fig, ax = tela((11.0, 4.0), (0, 26.0), (0, 9.2))
    # gravação A (300 janelas) e B (100 janelas) do sub-01
    for y0, h, rot in ((4.6, 3.6, "gravação A\n300 janelas"), (2.6, 1.2, "gravação B\n100 janelas")):
        ax.add_patch(Rectangle((2.6, y0), 2.4, h, fc="#d1c4e9", ec=P2, lw=1))
        ax.text(2.35, y0 + h / 2, rot, ha="right", va="center", fontsize=7, color=TINTA)
        ax.text(3.8, y0 + h / 2, f"[{300 if h > 2 else 100}, 1000]", ha="center", va="center", fontsize=6.6,
                family="monospace", color=P2)
    ax.text(3.8, 8.55, "sub-01", ha="center", fontsize=8.5, fontweight="bold", color=TINTA)
    seta(ax, (5.2, 5.4), (6.6, 5.4), cor=TINTA, lw=1.2, ms=9)
    ax.text(5.9, 5.75, "empilha", ha="center", fontsize=6.6, color=SUAVE)
    ax.add_patch(Rectangle((6.8, 2.6), 2.4, 5.6, fc="#d1c4e9", ec=P2, lw=1))
    ax.text(8.0, 5.4, "[400, 1000]", ha="center", va="center", fontsize=6.6, family="monospace", color=P2)
    seta(ax, (9.4, 5.4), (11.0, 5.4), cor=TINTA, lw=1.2, ms=9)
    ax.text(10.2, 5.75, "média\n(ou mediana, dp)", ha="center", va="bottom", fontsize=6.6, color=SUAVE)
    ax.add_patch(Rectangle((11.2, 5.1), 2.4, 0.6, fc=P2, ec=P2))
    ax.text(12.4, 4.6, "[1000]: um vetor\n= um ponto", ha="center", va="top", fontsize=6.8, color=P2)
    # todos os sujeitos → UMAP
    seta(ax, (14.0, 5.4), (15.6, 5.4), cor=TINTA, lw=1.2, ms=9)
    ax.text(14.8, 5.75, "50 sujeitos", ha="center", fontsize=6.6, color=SUAVE)
    ax.text(14.8, 4.75, "[50, 1000]", ha="center", fontsize=6.4, family="monospace", color=P2)
    ax.add_patch(Rectangle((15.9, 2.0), 6.0, 6.4, fc="white", ec="#90a4ae"))
    for (cx, cy), (nome, cor) in zip(((17.6, 6.6), (20.2, 6.4), (18.9, 3.6)), GRUPOS.items()):
        ax.scatter(cx + 0.6 * rng.standard_normal(17), cy + 0.55 * rng.standard_normal(17), s=16, color=cor, zorder=3)
    ax.text(18.9, 1.45, "UMAP: 50 pontos", ha="center", fontsize=7, color=P3, fontweight="bold")
    ax.text(22.3, 6.7, "WAKE", fontsize=7, color=GRUPOS["WAKE"], fontweight="bold")
    ax.text(22.3, 5.9, "REM", fontsize=7, color=GRUPOS["REM"], fontweight="bold")
    ax.text(22.3, 5.1, "NREM", fontsize=7, color=GRUPOS["NREM"], fontweight="bold")
    ax.text(13.0, 0.4, "Todas as janelas pesam igual: aqui o sub-01 = 0,75 × média de A + 0,25 × média de B.",
            ha="center", fontsize=7.2, color=SUAVE)
    salvar(fig, "agregacao_umap", PASTA)


FIGURAS = {
    "fluxo_ferramenta": fig_fluxo_ferramenta,
    "conceito_embedding": fig_conceito_embedding,
    "etapas_preprocessamento": fig_etapas_preprocessamento,
    "adaptacao_janelas": fig_adaptacao_janelas,
    "agregacao_umap": fig_agregacao_umap,
}
