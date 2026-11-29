"""Figuras da seção 3 (Dados) do Guia Técnico em EEG."""
from __future__ import annotations

import numpy as np
from matplotlib.patches import Rectangle

from figuras.base import COR, plt, salvar
from figuras.desenho import EXC, INIB, SUAVE, TINTA, caixa, seta, tela


def fig_eventos_epochs():
    """Eventos, anotações e epochs: do sinal contínuo às estruturas do MNE."""
    fs = 250
    t = np.arange(0, 12, 1 / fs)
    rng = np.random.default_rng(3)
    f = np.fft.rfftfreq(t.size, 1 / fs)
    f[0] = f[1]
    x = np.fft.irfft((rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size)) / f ** 0.6, t.size)
    x = 0.6 * x / x.std()
    eventos = [(1.2, 1), (3.0, 1), (4.6, 2), (6.4, 1), (8.3, 2), (10.2, 1)]
    for c, k in eventos:
        x += (0.8 if k == 1 else 1.6) * np.exp(-((t - c - 0.35) / 0.08) ** 2)
    bad = (6.0, 7.1)
    sel = (t > bad[0]) & (t < bad[1])
    x[sel] += 0.9 * rng.standard_normal(sel.sum())
    fig = plt.figure(figsize=(10.4, 6.6))
    a1 = fig.add_axes([0.07, 0.56, 0.9, 0.4])
    a2 = fig.add_axes([0.0, 0.0, 1.0, 0.52])
    cor_ev = {1: COR["azul"], 2: COR["beta"]}
    # sinal, canal de trigger e anotações
    a1.plot(t, x + 6, color=TINTA, lw=0.6)
    trig = np.zeros_like(t)
    for c, k in eventos:
        trig[(t >= c) & (t < c + 0.06)] = k
    a1.plot(t, 1.0 * trig + 1.2, color=SUAVE, lw=1.0, drawstyle="steps-post")
    a1.add_patch(Rectangle((bad[0], 0.4), bad[1] - bad[0], 9.4, fc="#ffebee", ec="none", zorder=0))
    a1.text(np.mean(bad), 9.55, "BAD_muscle", ha="center", fontsize=7, color=INIB, fontweight="bold")
    for c, k in eventos:
        a1.axvline(c, color=cor_ev[k], lw=0.8, ls=":", ymin=0.06, ymax=0.88)
        a1.text(c + 0.3, 3.05, "padrão" if k == 1 else "desviante", ha="center", fontsize=6.3, color=cor_ev[k])
        rej = bad[0] < c + 0.8 and c - 0.2 < bad[1]
        a1.add_patch(Rectangle((c - 0.2, 3.7), 1.0, 0.45, fc="none" if rej else cor_ev[k],
                               ec=cor_ev[k], alpha=0.35 if not rej else 1, lw=1, ls="--" if rej else "-"))
        if rej:
            a1.text(c + 0.3, 3.92, "✕", ha="center", va="center", fontsize=8, color=INIB, fontweight="bold")
    a1.text(-0.15, 6, "EEG", ha="right", va="center", fontsize=7.5, color=TINTA)
    a1.text(-0.15, 3.92, "epochs\n(−0,2 a 0,8 s)", ha="right", va="center", fontsize=6.8, color=TINTA)
    a1.text(-0.15, 1.6, "trigger\n(STI)", ha="right", va="center", fontsize=6.8, color=SUAVE)
    a1.text(6.05, 4.5, "epoch rejeitada:\nsobrepõe um BAD_", fontsize=6.3, color=INIB, va="bottom", ha="right")
    a1.set_xlim(0, 12)
    a1.set_ylim(0.4, 10.0)
    a1.set_yticks([])
    a1.spines["left"].set_visible(False)
    a1.set_xlabel("tempo (s)")
    a1.set_title("Sinal contínuo (Raw): eventos pontuais, anotações com duração e janelas de epoch",
                 loc="left", fontsize=9)
    # estruturas de dados
    tela(None, (0, 15.6), (0, 7.2), ax=a2)
    caixa(a2, 0.2, 4.6, 3.2, 1.9, "Canal de trigger\n(STI 014, Status)\nou arquivo de eventos", cor="#eceff1",
          borda=SUAVE, fs=7.2)
    caixa(a2, 0.2, 1.2, 3.2, 1.9, "Arquivo EDF+, .vmrk\nou BIDS _events.tsv", cor="#eceff1", borda=SUAVE, fs=7.2)
    caixa(a2, 5.0, 4.4, 3.8, 2.3, "", cor="#e8eaf6", borda=EXC)
    a2.text(6.9, 6.35, "events  (n, 3)", ha="center", fontsize=8, fontweight="bold", color=EXC)
    a2.text(6.9, 5.4, "[[ 300, 0, 1],\n [ 750, 0, 1],\n [1150, 0, 2], …]", ha="center", va="center",
            fontsize=6.8, family="monospace", color=TINTA)
    a2.text(6.9, 4.55, "amostra · anterior · código", ha="center", fontsize=6, color=SUAVE)
    caixa(a2, 5.0, 0.6, 3.8, 2.9, "", cor="#fff3e0", borda="#ef6c00")
    a2.text(6.9, 3.15, "raw.annotations", ha="center", fontsize=8, fontweight="bold", color="#ef6c00")
    a2.text(6.9, 1.95, "onset  duration  description\n 1.2    0.0     padrão\n 6.0    1.1     BAD_muscle\n …",
            ha="center", va="center", fontsize=6.4, family="monospace", color=TINTA)
    seta(a2, (3.45, 5.55), (4.95, 5.55), cor=TINTA, lw=1.2, ms=9)
    a2.text(4.2, 5.7, "find_events", ha="center", fontsize=6.5, color=TINTA)
    seta(a2, (3.45, 2.15), (4.95, 2.15), cor=TINTA, lw=1.2, ms=9)
    a2.text(4.2, 2.3, "leitura", ha="center", fontsize=6.5, color=TINTA)
    seta(a2, (6.4, 3.55), (6.4, 4.35), cor=TINTA, lw=1.1, ms=8)
    seta(a2, (7.4, 4.35), (7.4, 3.55), cor=TINTA, lw=1.1, ms=8)
    a2.text(6.3, 3.95, "events_from_\nannotations", ha="right", va="center", fontsize=6.2, color=TINTA)
    a2.text(7.5, 3.95, "annotations_\nfrom_events", ha="left", va="center", fontsize=6.2, color=TINTA)
    # epochs (cubo) e saídas
    x0, y0 = 10.6, 2.0
    for k in range(4):
        caixa(a2, x0 + 0.22 * k, y0 + 0.22 * k, 2.4, 2.4, "", cor="#ede7f6", borda="#5e35b1", raio=0.05, z=2 + k)
    a2.text(x0 + 1.86, y0 + 1.86, "Epochs\n(n_epochs,\nn_ch, n_times)", ha="center", va="center", fontsize=7.4,
            fontweight="bold", color="#5e35b1", zorder=8)
    seta(a2, (8.85, 5.55), (10.55, 4.0), cor="#5e35b1", lw=1.3, ms=9)
    a2.text(9.8, 5.15, "tmin, tmax,\nbaseline", fontsize=6.3, color="#5e35b1")
    seta(a2, (8.85, 2.15), (10.55, 2.6), cor=INIB, lw=1.2, ms=9, ls="--")
    a2.text(9.7, 1.35, "BAD_* →\nreject_by_annotation", fontsize=6.2, color=INIB, ha="center")
    caixa(a2, 13.6, 4.6, 1.9, 0.9, "Evoked (ERP)", cor="white", borda="#5e35b1", fs=7)
    caixa(a2, 13.6, 2.4, 1.9, 0.9, "NumPy (ML)", cor="white", borda="#5e35b1", fs=7)
    seta(a2, (13.3, 4.3), (13.55, 5.0), cor="#5e35b1", lw=1.1, ms=8)
    seta(a2, (13.3, 2.85), (13.55, 2.85), cor="#5e35b1", lw=1.1, ms=8)
    a2.text(14.55, 5.6, ".average()", ha="center", fontsize=6.3, color="#5e35b1")
    a2.text(14.55, 3.4, ".get_data()", ha="center", fontsize=6.3, color="#5e35b1")
    a2.text(10.6, 0.7, "Sem eventos (repouso, sono):\nmake_fixed_length_epochs(raw, duration=…)", fontsize=6.6,
            color=SUAVE, va="center")
    salvar(fig, "eventos_epochs")


FIGURAS = {
    "eventos_epochs": fig_eventos_epochs,
}


def fig_heranca_bids():
    """Princípio de herança do BIDS: sidecars JSON em vários níveis se combinam para um arquivo."""
    fig, ax = tela((10.2, 4.4), (0, 15.4), (0, 6.6))
    niveis = [(0.2, 4.6, "task-rest_eeg.json  (raiz: todos os sujeitos)",
               ['"TaskName": "rest"', '"PowerLineFrequency": 60', '"SamplingFrequency": 500']),
              (1.0, 2.5, "sub-01/sub-01_task-rest_eeg.json",
               ['"SamplingFrequency": 1000']),
              (1.8, 0.4, "sub-01/ses-1/eeg/sub-01_ses-1_task-rest_eeg.json",
               ['"EEGReference": "Cz"'])]
    cores = ["#90a4ae", "#5c6bc0", "#283593"]
    for (x, y, nome, chaves), cor in zip(niveis, cores):
        caixa(ax, x, y, 7.6, 1.7, "", cor="white", borda=cor, lw=1.3)
        ax.text(x + 0.2, y + 1.42, nome, fontsize=7.5, fontweight="bold", color=cor, va="center", family="monospace")
        ax.text(x + 0.35, y + 0.6, "\n".join(chaves), fontsize=7, va="center", family="monospace", color=TINTA)
    seta(ax, (0.6, 4.55), (0.6, 2.9), cor=SUAVE, lw=1, ms=8)
    seta(ax, (1.4, 2.45), (1.4, 0.8), cor=SUAVE, lw=1, ms=8)
    ax.text(0.3, 3.7, "mais\ngeral", fontsize=6.3, color=SUAVE, ha="right")
    ax.text(1.1, 1.6, "mais\nespecífico", fontsize=6.3, color=SUAVE, ha="right")
    # resultado
    caixa(ax, 10.2, 1.4, 5.0, 3.9, "", cor="#e8eaf6", borda=EXC, lw=1.4)
    ax.text(12.7, 4.95, "Metadados efetivos de\nsub-01_ses-1_task-rest_eeg.edf", ha="center", va="center", fontsize=7.5,
            fontweight="bold", color=EXC)
    linhas = [('"TaskName": "rest"', "raiz", cores[0]), ('"PowerLineFrequency": 60', "raiz", cores[0]),
              ('"SamplingFrequency": 1000', "sub-01 sobrescreve", cores[1]), ('"EEGReference": "Cz"', "ses-1", cores[2])]
    for i, (k, origem, cor) in enumerate(linhas):
        y = 3.95 - 0.62 * i
        ax.text(10.45, y, k, fontsize=6.9, family="monospace", color=TINTA, va="center")
        ax.text(15.0, y - 0.25, origem, fontsize=6.2, color=cor, ha="right", va="center", style="italic")
    seta(ax, (9.5, 3.4), (10.15, 3.4), cor=EXC, lw=1.6, ms=11)
    ax.text(12.7, 0.75, "JSON: as chaves se combinam (vale a do nível mais baixo).\nTSV: não se combinam (vale só o mais próximo).",
            ha="center", va="center", fontsize=6.6, color=SUAVE)
    salvar(fig, "heranca_bids")


FIGURAS["heranca_bids"] = fig_heranca_bids
