#!/usr/bin/env python
"""
Gera todas as figuras didáticas do site em docs/eeg/assets/figuras/.

Uso:
    python scripts/gerar_figuras.py            # gera todas
    python scripts/gerar_figuras.py bandas hh  # gera apenas as figuras indicadas

Cada figura é uma função `fig_<nome>()` registrada em FIGURAS. Para criar uma
figura nova, escreva uma função que salve o arquivo com `salvar(fig, "nome")`
e acrescente-a ao dicionário FIGURAS no final do arquivo.

Todas as figuras são reprodutíveis (semente fixa) e geradas a partir de
simulações ou de sinais sintéticos, com parâmetros documentados no código.
"""
from __future__ import annotations

import sys

import matplotlib.pyplot as plt  # noqa: F401
import numpy as np
from scipy import signal

from figuras.base import BANDAS, COR, RAIZ, RNG, SAIDA, ruido_rosa, salvar  # noqa: F401
from figuras import neuro, aquisicao, dados, analise, preproc, fm_analyzer  # módulos por seção (fm_analyzer: tópico EEG-FM-Analyzer)

# ---------------------------------------------------------------------------
# 1. Neurofisiologia
# ---------------------------------------------------------------------------
def fig_hh():
    """Modelo de Hodgkin-Huxley (1952), parâmetros clássicos, repouso -65 mV."""
    dt, T = 0.01, 40.0
    t = np.arange(0, T, dt)
    Cm, gNa, gK, gL = 1.0, 120.0, 36.0, 0.3
    ENa, EK, EL = 50.0, -77.0, -54.387
    I = np.where((t > 5) & (t < 6), 20.0, 0.0) + np.where((t > 25) & (t < 26), 6.0, 0.0)

    def a_m(V): return 0.1 * (V + 40) / (1 - np.exp(-(V + 40) / 10))
    def b_m(V): return 4 * np.exp(-(V + 65) / 18)
    def a_h(V): return 0.07 * np.exp(-(V + 65) / 20)
    def b_h(V): return 1 / (1 + np.exp(-(V + 35) / 10))
    def a_n(V): return 0.01 * (V + 55) / (1 - np.exp(-(V + 55) / 10))
    def b_n(V): return 0.125 * np.exp(-(V + 65) / 80)

    V = np.empty_like(t); m = np.empty_like(t); h = np.empty_like(t); n = np.empty_like(t)
    V[0] = -65.0
    m[0] = a_m(V[0]) / (a_m(V[0]) + b_m(V[0]))
    h[0] = a_h(V[0]) / (a_h(V[0]) + b_h(V[0]))
    n[0] = a_n(V[0]) / (a_n(V[0]) + b_n(V[0]))
    for k in range(t.size - 1):
        INa = gNa * m[k] ** 3 * h[k] * (V[k] - ENa)
        IK = gK * n[k] ** 4 * (V[k] - EK)
        IL = gL * (V[k] - EL)
        V[k + 1] = V[k] + dt * (I[k] - INa - IK - IL) / Cm
        m[k + 1] = m[k] + dt * (a_m(V[k]) * (1 - m[k]) - b_m(V[k]) * m[k])
        h[k + 1] = h[k] + dt * (a_h(V[k]) * (1 - h[k]) - b_h(V[k]) * h[k])
        n[k + 1] = n[k] + dt * (a_n(V[k]) * (1 - n[k]) - b_n(V[k]) * n[k])

    fig, ax = plt.subplots(3, 1, figsize=(7.5, 6), sharex=True,
                           gridspec_kw={"height_ratios": [3, 2, 1]})
    ax[0].plot(t, V, color=COR["azul"], lw=1.6)
    ax[0].axhline(ENa, ls=":", color=COR["beta"]); ax[0].text(39.5, ENa + 2, "E_Na = +50 mV", ha="right", color=COR["beta"])
    ax[0].axhline(EK, ls=":", color=COR["delta"]); ax[0].text(39.5, EK - 9, "E_K = −77 mV", ha="right", color=COR["delta"])
    ax[0].axhline(-55, ls="--", color=COR["cinza"], lw=.8); ax[0].text(15, -52, "limiar ≈ −55 mV", color=COR["cinza"])
    ax[0].annotate("estímulo supralimiar\n→ potencial de ação", xy=(7.5, 30), xytext=(11, 25), arrowprops=dict(arrowstyle="->"))
    ax[0].annotate("estímulo sublimiar\n→ resposta graduada", xy=(26.5, -60), xytext=(29, -25), arrowprops=dict(arrowstyle="->"))
    ax[0].set_ylabel("V_m (mV)"); ax[0].set_title("Modelo de Hodgkin-Huxley: potencial de membrana")
    ax[1].plot(t, m, label="m (ativação Na⁺)", color=COR["beta"])
    ax[1].plot(t, h, label="h (inativação Na⁺)", color=COR["alpha"])
    ax[1].plot(t, n, label="n (ativação K⁺)", color=COR["delta"])
    ax[1].set_ylabel("probabilidade"); ax[1].legend(loc="upper right", ncol=3, fontsize=8, frameon=False)
    ax[2].plot(t, I, color="k"); ax[2].set_ylabel("I (µA/cm²)"); ax[2].set_xlabel("tempo (ms)")
    salvar(fig, "hh_potencial_acao")


def fig_psp():
    """PSPs: EPSP, IPSP, somação temporal (função alfa)."""
    t = np.arange(0, 120, 0.1)

    def alfa(t0, tau=5.0, amp=1.0):
        s = np.clip(t - t0, 0, None)
        return amp * (s / tau) * np.exp(1 - s / tau)

    fig, ax = plt.subplots(1, 3, figsize=(9.5, 2.8), sharey=True)
    ax[0].plot(t, -65 + alfa(10, amp=4), color=COR["beta"]); ax[0].set_title("EPSP (despolarização)")
    ax[1].plot(t, -65 - alfa(10, tau=8, amp=3), color=COR["delta"]); ax[1].set_title("IPSP (hiperpolarização)")
    v = -65 + sum(alfa(t0, amp=4) for t0 in (10, 16, 22, 28))
    ax[2].plot(t, v, color=COR["theta"]); ax[2].axhline(-55, ls="--", color=COR["cinza"])
    ax[2].text(60, -54.3, "limiar", color=COR["cinza"]); ax[2].set_title("Somação temporal")
    for a in ax:
        a.set_xlabel("tempo (ms)")
    ax[0].set_ylabel("V_m (mV)")
    fig.suptitle("Potenciais pós-sinápticos: duração de dezenas de ms → principal fonte do EEG", fontsize=9, y=1.03)
    salvar(fig, "psp_somacao")


def fig_dipolo():
    """Campo de potencial de um dipolo de corrente num meio homogêneo infinito."""
    sigma = 0.33  # S/m (condutividade típica do córtex)
    p = 1.0
    x, y = np.meshgrid(np.linspace(-3, 3, 400), np.linspace(-3, 3, 400))
    # dipolo vertical (eixo y) na origem; fonte em +y (superficial), sumidouro em -y
    r3 = (x ** 2 + y ** 2) ** 1.5 + 1e-3
    V = p * y / (4 * np.pi * sigma * r3)
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 4.3))
    niveis = np.linspace(-1, 1, 25)
    cs = ax[0].contourf(x, y, np.clip(V, -1, 1), levels=niveis, cmap="RdBu_r")
    cs.set_rasterized(True)
    ax[0].contour(x, y, np.clip(V, -1, 1), levels=niveis[::2], colors="k", linewidths=.3)
    ax[0].streamplot(x, y, x * 3 * y / r3, (3 * y ** 2 - (x ** 2 + y ** 2)) / r3 * 1.0,
                     color="#333", density=.8, linewidth=.5, arrowsize=.6)
    ax[0].annotate("", xy=(0, .45), xytext=(0, -.45), arrowprops=dict(arrowstyle="-|>", lw=2.5, color="k"))
    ax[0].set_title("Dipolo de corrente: potencial (cor) e linhas de corrente")
    ax[0].set_aspect("equal"); ax[0].set_xticks([]); ax[0].set_yticks([])
    fig.colorbar(cs, ax=ax[0], shrink=.8, label="potencial (u.a.)")
    # Desenho esquemático de neurônio piramidal + sink/source
    a = ax[1]
    a.set_xlim(-3, 3); a.set_ylim(-3.2, 3.2); a.set_aspect("equal"); a.axis("off")
    a.fill_between([-3, 3], 2.6, 3.2, color="#ffe0b2"); a.text(0, 2.85, "superfície cortical / escalpo (eletrodo EEG)", ha="center", fontsize=8)
    a.plot([0, 0], [-1.6, 2.4], color="k", lw=3)  # dendrito apical
    for dy in (1.2, 1.8, 2.2):
        a.plot([0, -.7], [dy, dy + .3], color="k", lw=1.2); a.plot([0, .7], [dy, dy + .3], color="k", lw=1.2)
    a.add_patch(plt.Polygon([[-.5, -1.9], [.5, -1.9], [0, -1.1]], closed=True, color="k"))
    a.plot([0, 0], [-1.9, -3.0], color="k", lw=1)
    a.plot([-.5, -1.2], [-1.9, -2.4], color="k", lw=1.2); a.plot([.5, 1.2], [-1.9, -2.4], color="k", lw=1.2)
    a.text(0.9, 2.0, "EPSP apical:\ncorrente entra\n(sumidouro, −)", fontsize=8, color=COR["delta"])
    a.text(0.9, -1.4, "corrente sai pelo\nsoma/basal\n(fonte, +)", fontsize=8, color=COR["beta"])
    for yy in np.linspace(-1.2, 1.8, 4):
        a.annotate("", xy=(-1.4, yy + .5), xytext=(-1.4, yy), arrowprops=dict(arrowstyle="->", color=COR["cinza"]))
    a.text(-2.9, 0.3, "corrente\nextracelular\n(volume)", fontsize=8, color=COR["cinza"])
    a.text(-.2, -3.15, "axônio", fontsize=7)
    a.set_title("Neurônio piramidal como dipolo")
    salvar(fig, "dipolo_piramidal")


def fig_dipolo_topo():
    """Topografias de dipolo radial vs. tangencial (modelo esférico de 3 camadas, MNE)."""
    import mne
    mne.set_log_level("ERROR")
    montage = mne.channels.make_standard_montage("standard_1005")
    nomes = [c for c in mne.channels.make_standard_montage("standard_1020").ch_names
             if c not in ("A1", "A2", "M1", "M2", "T3", "T4", "T5", "T6")]
    # 10-10 subset for nicer maps
    ch = [c for c in montage.ch_names if c in mne.channels.make_standard_montage("standard_1005").ch_names
          and (len(c) <= 3) and not c.endswith("h") and "A" not in c[:1] and c not in ("M1", "M2", "T3", "T4", "T5", "T6", "Nz", "Iz", "LPA", "RPA")]
    ch = [c for c in ch if c in nomes or c in
          "Fp1 Fpz Fp2 AF7 AF3 AFz AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 FT8 T7 C5 C3 C1 Cz C2 C4 C6 T8 TP7 CP5 CP3 CP1 CPz CP2 CP4 CP6 TP8 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO3 POz PO4 PO8 O1 Oz O2".split()]
    info = mne.create_info(ch, 1000.0, "eeg")
    info.set_montage(montage)
    sphere = mne.make_sphere_model("auto", "auto", info)
    # Dipolo ~ sob C3 (córtex motor esquerdo), 7 cm do centro
    pos = np.array([[-0.035, 0.0, 0.06]])
    radial = pos[0] / np.linalg.norm(pos[0])
    tang = np.cross(radial, [0, 0, 1.0]); tang /= np.linalg.norm(tang)
    tang2 = np.array([0, 1.0, 0])  # anteroposterior
    tang2 = tang2 - tang2 @ radial * radial; tang2 /= np.linalg.norm(tang2)
    fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.6))
    for ax, ori, tit in zip(axes, (radial, tang2), ("Dipolo radial (giro)", "Dipolo tangencial (sulco)")):
        dip = mne.Dipole(np.zeros(1), pos, np.array([20e-9]), ori[None, :], np.ones(1))
        fwd, stc = mne.make_forward_dipole(dip, sphere, info)
        data = fwd["sol"]["data"][:, 0] * 20e-9 * 1e6
        im, _ = mne.viz.plot_topomap(data, info, axes=ax, show=False, cmap="RdBu_r", contours=8, extrapolate="head")
        ax.set_title(tit)
    fig.colorbar(im, ax=axes, shrink=.7, label="µV (Q = 20 nA·m)")
    fig.suptitle("Mesma fonte cortical (sob C3), orientações diferentes → mapas de escalpo diferentes", fontsize=9)
    salvar(fig, "dipolo_radial_tangencial")


def fig_bandas():
    """Sinais sintéticos típicos de cada faixa de frequência."""
    fs = 250
    t = np.arange(0, 2, 1 / fs)
    exemplos = [("δ delta (0,5–4 Hz)", 2, 1.4, COR["delta"]), ("θ teta (4–8 Hz)", 6, 1.0, COR["theta"]),
                ("α alfa (8–13 Hz)", 10, 1.0, COR["alpha"]), ("β beta (13–30 Hz)", 20, .5, COR["beta"]),
                ("γ gama (30–80 Hz)", 40, .3, COR["gamma"])]
    fig, ax = plt.subplots(len(exemplos), 1, figsize=(8, 5.2), sharex=True)
    for a, (nome, f, amp, cor) in zip(ax, exemplos):
        env = 0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t + RNG.uniform(0, 6))
        x = amp * env * np.sin(2 * np.pi * f * t + RNG.uniform(0, 6)) + 0.08 * ruido_rosa(t.size, fs)
        a.plot(t, x, color=cor, lw=1.1)
        a.set_ylabel(nome, rotation=0, ha="right", va="center", color=cor, fontweight="bold")
        a.set_yticks([]); a.spines["left"].set_visible(False)
    ax[-1].set_xlabel("tempo (s)")
    ax[0].set_title("Faixas de frequência clássicas do EEG (sinais sintéticos; amplitude relativa ilustrativa)")
    salvar(fig, "bandas_frequencia")


def fig_espectro():
    """Espectro de potência típico de adulto em vigília de olhos fechados (sintético)."""
    f = np.linspace(0.5, 60, 600)
    aperiod = 10 ** (1.5 - 1.6 * np.log10(f))
    alfa = 3.0 * np.exp(-((f - 10) ** 2) / (2 * 1.0 ** 2))
    beta = 0.25 * np.exp(-((f - 20) ** 2) / (2 * 3 ** 2))
    psd = aperiod + alfa + beta
    linha = 0.6 * np.exp(-((f - 60) ** 2) / (2 * .25 ** 2))
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.6))
    for a, loglog in zip(ax, (False, True)):
        for nome, f1, f2, cor in BANDAS:
            a.axvspan(f1, f2, color=cor, alpha=.12)
            if not loglog:
                a.text((f1 + min(f2, 62)) / 2, 0.95, nome.split()[0], ha="center", color=cor, transform=a.get_xaxis_transform(), fontsize=11, fontweight="bold")
        a.plot(f, psd + linha, color="k", lw=1.4, label="PSD total")
        a.plot(f, aperiod, color=COR["cinza"], ls="--", lw=1, label="componente aperiódica (1/f^χ)")
        a.set_xlabel("frequência (Hz)"); a.set_yscale("log")
        if loglog:
            a.set_xscale("log"); a.set_title("Escala log-log: aperiódico vira reta (inclinação −χ)")
        else:
            a.set_title("Escala semilog: pico alfa ≈ 10 Hz"); a.set_xlim(0, 62)
            a.annotate("pico alfa\n(occipital, olhos fechados)", xy=(10, psd[np.argmin(abs(f - 10))]), xytext=(22, 2.5), arrowprops=dict(arrowstyle="->"))
            a.annotate("ruído de linha 60 Hz", xy=(59.5, .6), xytext=(38, 1.2), arrowprops=dict(arrowstyle="->"), fontsize=8)
    ax[0].set_ylabel("potência (µV²/Hz)"); ax[1].legend(frameon=False, fontsize=8)
    salvar(fig, "espectro_1f")


def fig_sono():
    """Hipnograma e grafoelementos do sono (sintéticos)."""
    fs = 200
    fig = plt.figure(figsize=(9.5, 6.2))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.3, 1, 1])
    ax = fig.add_subplot(gs[0, :])
    est = {"W": 5, "REM": 4, "N1": 3, "N2": 2, "N3": 1}
    seq = (["W"] * 2 + ["N1", "N2", "N2", "N3", "N3", "N3", "N2", "REM"] + ["N2"] * 2 + ["N3"] * 2 + ["N2", "REM", "REM"]
           + ["N2"] * 3 + ["N3", "N2", "REM", "REM", "REM", "W", "N1", "N2", "N2", "REM", "REM", "REM", "REM", "W"])
    y = [est[s] for s in seq]
    h = np.linspace(0, 8, len(y) + 1)
    ax.step(h[:-1], y, where="post", color=COR["azul"], lw=1.6)
    for i, s in enumerate(seq):
        if s == "REM":
            ax.plot([h[i], h[i + 1]], [4, 4], color=COR["beta"], lw=4)
    ax.set_yticks(list(est.values())); ax.set_yticklabels(list(est.keys())); ax.set_xlabel("horas de sono")
    ax.set_title("Hipnograma típico: N3 concentra-se no início da noite, REM no final; ciclos de ~90 min")
    t = np.arange(0, 3, 1 / fs)

    def painel(pos, x, tit, cor):
        a = fig.add_subplot(gs[pos]); a.plot(t[:x.size], x, color=cor, lw=.9); a.set_title(tit, fontsize=9)
        a.set_yticks([]); a.spines["left"].set_visible(False); a.set_xlabel("s")
    bg = 8 * ruido_rosa(t.size, fs, 1.2)
    fuso = bg + 25 * np.exp(-((t - 1.5) ** 2) / (2 * .25 ** 2)) * np.sin(2 * np.pi * 13 * t)
    painel((1, 0), fuso, "N2 · fuso do sono (11–16 Hz, ≥0,5 s)", COR["alpha"])
    kc = bg - 120 * np.exp(-((t - 1.2) ** 2) / (2 * .12 ** 2)) + 60 * np.exp(-((t - 1.6) ** 2) / (2 * .2 ** 2))
    painel((1, 1), kc, "N2 · complexo K (onda bifásica ≥0,5 s)", COR["delta"])
    sws = bg + 60 * np.sin(2 * np.pi * 1.0 * t) + 30 * np.sin(2 * np.pi * 0.7 * t + 1)
    painel((2, 0), sws, "N3 · ondas lentas (0,5–2 Hz, >75 µV pico-a-pico)", COR["delta"])
    saw = bg * .6 + 18 * np.sin(2 * np.pi * 3 * t) * (np.sin(2 * np.pi * .7 * t) > .2)
    painel((2, 1), saw, "REM · ondas em dente de serra (2–6 Hz), EEG de baixa voltagem", COR["beta"])
    fig.tight_layout()
    salvar(fig, "sono_hipnograma")


def fig_erp():
    """ERP sintético com componentes clássicos (convenção: positivo para cima)."""
    t = np.arange(-0.2, 0.8, 0.002)

    def g(c, s, a):
        return a * np.exp(-((t - c) ** 2) / (2 * s ** 2))
    padrao = g(.1, .015, 2.5) + g(.17, .02, -4) + g(.23, .025, 3) + g(.3, .03, -1.5)
    alvo = padrao + g(.38, .07, 9) + g(.27, .03, -2)
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.axvspan(-.2, 0, color="#eee"); ax.text(-.19, 9.5, "baseline", fontsize=8, color=COR["cinza"])
    ax.plot(t * 1000, padrao, color=COR["cinza"], label="estímulo frequente (padrão)")
    ax.plot(t * 1000, alvo, color=COR["beta"], lw=1.8, label="estímulo raro (alvo, oddball)")
    for nome, x, yv in [("P1", 100, 2.8), ("N1", 170, -4.6), ("P2", 230, 3.4), ("N2", 280, -3.8), ("P3 (P300)", 380, 9.6)]:
        ax.text(x, yv, nome, ha="center", fontweight="bold", fontsize=8)
    ax.axvline(0, color="k", lw=.8); ax.axhline(0, color="k", lw=.5)
    ax.set_xlabel("tempo após o estímulo (ms)"); ax.set_ylabel("amplitude (µV) · Pz")
    ax.legend(frameon=False, loc="upper right"); ax.set_ylim(-6, 11)
    ax.set_title("Potencial relacionado a evento (ERP) — paradigma oddball")
    salvar(fig, "erp_componentes")


def fig_epilepsia():
    """Padrões epileptiformes sintéticos."""
    fs = 256
    t = np.arange(0, 4, 1 / fs)
    bg = 10 * ruido_rosa(t.size, fs, 1.3)
    fig, ax = plt.subplots(4, 1, figsize=(9, 6.4), sharex=True)

    def espicula(t0, larg=.025, amp=90):
        return amp * np.exp(-((t - t0) ** 2) / (2 * larg ** 2))
    # Convenção: valores positivos no gráfico = negatividade de superfície (negativo para cima).
    x1 = bg + espicula(1.2) + 35 * np.exp(-((t - 1.42) ** 2) / (2 * .09 ** 2)) + espicula(2.9, .045, 70) + 30 * np.exp(-((t - 3.15) ** 2) / (2 * .1 ** 2))
    ax[0].plot(t, x1, color="k", lw=.8); ax[0].set_title("Espícula (20–70 ms) e onda aguda (70–200 ms), cada uma seguida de onda lenta", fontsize=9, loc="left")
    ax[0].annotate("espícula", xy=(1.2, 95), xytext=(.55, 80), fontsize=8, arrowprops=dict(arrowstyle="->"))
    ax[0].annotate("onda aguda", xy=(2.9, 75), xytext=(2.1, 80), fontsize=8, arrowprops=dict(arrowstyle="->"))
    x2 = bg.copy()
    for t0 in np.arange(0.5, 4, 1 / 3):
        x2 += espicula(t0, .02, 100) + 70 * np.exp(-((t - t0 - .15) ** 2) / (2 * .06 ** 2)) - 25 * np.exp(-((t - t0 - .04) ** 2) / (2 * .02 ** 2))
    ax[1].plot(t, x2, color=COR["beta"], lw=.8); ax[1].set_title("Complexos espícula-onda generalizados a 3 Hz (crise de ausência)", fontsize=9, loc="left")
    x3 = bg.copy()
    for t0 in (1.0, 2.6):
        for k in range(4):
            x3 += espicula(t0 + k * .05, .012, 70)
        x3 += 50 * np.exp(-((t - t0 - .35) ** 2) / (2 * .1 ** 2))
    ax[2].plot(t, x3, color=COR["gamma"], lw=.8); ax[2].set_title("Poliespícula-onda (epilepsias generalizadas, mioclonias)", fontsize=9, loc="left")
    f_ev = np.clip(3 + 4 * (t / 4), 3, 7)
    amp = 10 + 60 * (t / 4)
    x4 = bg * .7 + amp * np.sin(2 * np.pi * np.cumsum(9 - f_ev) / fs)
    ax[3].plot(t, x4, color=COR["delta"], lw=.8); ax[3].set_title("Evolução ictal: aumento de amplitude e lentificação progressiva (crise focal)", fontsize=9, loc="left")
    for a in ax:
        a.set_yticks([]); a.spines["left"].set_visible(False)
    ax[-1].set_xlabel("tempo (s) · convenção clínica: negativo para cima")
    fig.tight_layout()
    salvar(fig, "epilepsia_padroes")


# ---------------------------------------------------------------------------
# 2. Aquisição
# ---------------------------------------------------------------------------
def fig_montagem_1020():
    """Sistema 10-20 (vista de cima e corte sagital) e sistema 10-10, em geometria idealizada."""
    from matplotlib.patches import Arc, Circle, Ellipse
    from figuras.desenho import SISTEMA_1020, SUAVE, TINTA, cabeca, eletrodo, letra, posicoes_1010, tela
    xy = posicoes_1010()
    azul, cinza = "#3f51b5", "#90a4ae"
    fig = plt.figure(figsize=(10.4, 5.0))
    ax = fig.add_axes([0.0, 0.02, 0.52, 0.92])
    ax2 = fig.add_axes([0.55, 0.1, 0.44, 0.8])
    tela(None, (-1.3, 1.3), (-1.12, 1.2), ax=ax)
    cabeca(ax)
    ax.add_patch(Circle((0, 0), 0.8, fc="none", ec=cinza, lw=0.9, ls="--", zorder=2))
    ax.plot([0, 0], [0.8, -0.8], color=cinza, lw=0.9, ls="--", zorder=2)
    ax.plot([-0.8, 0.8], [0, 0], color=cinza, lw=0.9, ls="--", zorder=2)
    for n in SISTEMA_1020:
        eletrodo(ax, *xy[n], n, cor=azul, r=0.085, fs=6.6)
    for n, s in (("A1", -1), ("A2", 1)):
        eletrodo(ax, s * 1.04, -0.12, n, cor="#78909c", r=0.075, fs=6.2)
    ax.text(0, 1.13, "nariz (násio)", ha="center", va="bottom", fontsize=7, color=SUAVE)
    ax.text(0, -1.05, "ínio", ha="center", va="top", fontsize=7, color=SUAVE)
    ax.text(0.57, 0.62, "circunferência\n(10 % acima de Nz/Iz)", fontsize=6.5, color=SUAVE, rotation=-45,
            ha="center", va="center")
    ax.text(-1.2, 0.3, "E", fontsize=9, color=SUAVE, fontweight="bold", ha="center")
    ax.text(1.2, 0.3, "D", fontsize=9, color=SUAVE, fontweight="bold", ha="center")
    ax.set_title("Vista de cima", fontsize=9, loc="left")
    letra(ax, "A", x=0.02, y=0.97)
    # corte sagital: násio → ínio com as frações 10/20/20/20/20/10 %
    tela(None, (-1.45, 1.45), (-0.55, 1.35), ax=ax2)
    ax2.add_patch(Arc((0, 0), 2, 2, theta1=0, theta2=180, color=TINTA, lw=1.4))
    ax2.plot([-1.0, -1.08, -1.0], [0.0, -0.18, -0.3], color=TINTA, lw=1.4)   # nariz
    ax2.plot([1.0, 0.95, 0.55], [0.0, -0.45, -0.55], color=TINTA, lw=1.4)   # nuca
    ax2.plot([-1.0, -0.75], [-0.3, -0.5], color=TINTA, lw=1.4)
    ax2.add_patch(Ellipse((0.1, -0.12), 0.18, 0.32, fc="#fafafa", ec=TINTA, lw=1.1))
    ax2.text(0.1, -0.35, "ponto pré-auricular", ha="center", va="top", fontsize=6.5, color=SUAVE)
    marcos = [("Nz", 180), ("Fpz", 162), ("Fz", 126), ("Cz", 90), ("Pz", 54), ("Oz", 18), ("Iz", 0)]
    for nome, a in marcos:
        x, y = np.cos(np.radians(a)), np.sin(np.radians(a))
        if nome in ("Nz", "Iz"):
            ax2.plot(x, y, "s", color=TINTA, ms=5)
            ax2.text(x * 1.12, y - 0.04, nome, ha="center", va="top", fontsize=7.5, color=TINTA, fontweight="bold")
        else:
            eletrodo(ax2, x, y, nome, cor=azul, r=0.085, fs=6.4)
    for (_, a0), (_, a1) in zip(marcos[:-1], marcos[1:]):
        am = np.radians((a0 + a1) / 2)
        pct = "10 %" if abs(a0 - a1) == 18 else "20 %"
        ax2.text(1.24 * np.cos(am), 1.24 * np.sin(am), pct, ha="center", va="center", fontsize=7.5,
                 color="#e64a19", fontweight="bold")
    ax2.text(0, 0.35, "distância násio–ínio\n= 100 %", ha="center", fontsize=7.5, color=SUAVE)
    ax2.set_title("Linha média sagital (perfil, nariz à esquerda)", fontsize=9, loc="left")
    letra(ax2, "B", x=0.0, y=1.0)
    salvar(fig, "sistema_1020")
    # 10-10
    fig, ax = plt.subplots(figsize=(6.6, 6.4))
    tela(None, (-1.32, 1.32), (-1.18, 1.25), ax=ax)
    cabeca(ax, R=1.1)
    for n, (x, y) in xy.items():
        principal = n in SISTEMA_1020
        eletrodo(ax, x, y, n, cor=azul if principal else "white", cor_texto="white" if principal else TINTA,
                 borda=azul if not principal else "white", r=0.066, fs=5.6)
    ax.add_patch(Circle((-1.25, -1.08), 0.04, fc=azul, ec="white"))
    ax.text(-1.18, -1.08, "posições do 10-20", va="center", fontsize=7)
    ax.add_patch(Circle((-1.25, -1.17), 0.04, fc="white", ec=azul))
    ax.text(-1.18, -1.17, "acrescentadas no 10-10", va="center", fontsize=7)
    ax.text(0, 1.21, "nariz", ha="center", va="bottom", fontsize=7, color=SUAVE)
    salvar(fig, "sistema_1010")


def fig_montagens_catalogo():
    """Uma figura para cada montagem embutida no MNE (usada no catálogo)."""
    import mne
    mne.set_log_level("ERROR")
    pasta = SAIDA / "montagens"
    pasta.mkdir(exist_ok=True)
    for nome in mne.channels.get_builtin_montages():
        if nome.startswith("artinis"):
            continue
        m = mne.channels.make_standard_montage(nome)
        n = len(m.ch_names)
        try:
            fig = m.plot(show_names=n <= 130, show=False, sphere="eeglab" if n <= 100 else None)
        except ValueError:  # montagens sem Fpz/Oz/T7/T8: usa esfera automática
            fig = m.plot(show_names=n <= 130, show=False)
        fig.set_size_inches(6 if n <= 130 else 5, 6 if n <= 130 else 5)
        for txt in fig.axes[0].texts:
            txt.set_fontsize(7 if n <= 74 else 5)
        fig.axes[0].set_title(f"{nome} — {n} eletrodos")
        fig.savefig(pasta / f"{nome}.svg", facecolor="white")
        plt.close(fig)
    print(f"  ✓ {pasta.relative_to(RAIZ)}/*.svg")


def fig_amostragem():
    """Amostragem, aliasing e quantização."""
    fig, ax = plt.subplots(1, 3, figsize=(10, 3))
    tc = np.linspace(0, 1, 2000)
    f_sinal, fs = 9, 10
    ts = np.arange(0, 1, 1 / fs)
    ax[0].plot(tc, np.sin(2 * np.pi * f_sinal * tc), color=COR["cinza"], lw=.8, label="sinal real 9 Hz")
    ax[0].plot(ts, np.sin(2 * np.pi * f_sinal * ts), "o", color=COR["beta"], label="amostras (fs=10 Hz)")
    ax[0].plot(tc, np.sin(2 * np.pi * (f_sinal - fs) * tc), color=COR["beta"], ls="--", label="alias percebido: 1 Hz")
    ax[0].set_title("Aliasing (fs < 2·f)"); ax[0].legend(fontsize=7, frameon=False, loc="lower left"); ax[0].set_xlabel("s")
    x = np.sin(2 * np.pi * 2 * tc) * .9
    for bits, cor in ((3, COR["beta"]),):
        q = np.round((x + 1) / 2 * (2 ** bits - 1)) / (2 ** bits - 1) * 2 - 1
        ax[1].plot(tc, x, color=COR["cinza"], lw=.8); ax[1].step(tc, q, color=cor, where="mid", label=f"{bits} bits = {2**bits} níveis")
    ax[1].set_title("Quantização (ADC)"); ax[1].legend(fontsize=7, frameon=False); ax[1].set_xlabel("s")
    bits = np.array([12, 16, 18, 22, 24, 32])
    faixa = 2 * np.array([500e3, 500e3, 500e3, 400e3, 375e3, 375e3])  # µV de faixa dinâmica típica
    lsb = faixa / 2 ** bits
    ax[2].bar([str(b) for b in bits], lsb, color=COR["azul"])
    ax[2].set_yscale("log"); ax[2].set_ylabel("resolução (µV/bit, log)"); ax[2].set_xlabel("bits do ADC")
    ax[2].axhline(0.5, color=COR["beta"], ls="--"); ax[2].text(0, .6, "ruído típico do amplificador ≈ 0,5 µV RMS", fontsize=7, color=COR["beta"])
    ax[2].set_title("Resolução vs. bits (faixa ±375–500 mV)")
    fig.tight_layout()
    salvar(fig, "amostragem_quantizacao")


def fig_artefatos():
    """Artefatos comuns (sintéticos, escala típica)."""
    fs = 250
    t = np.arange(0, 5, 1 / fs)
    eeg = lambda: 8 * ruido_rosa(t.size, fs, 1.2) + 6 * np.sin(2 * np.pi * 10 * t + RNG.uniform(0, 6))  # noqa: E731
    casos = []
    x = eeg()
    for t0 in (1.0, 3.2):
        x += 150 * np.exp(-((t - t0) ** 2) / (2 * .08 ** 2))
    casos.append(("Piscada (Fp1/Fp2): deflexão de 100–200 µV, 200–400 ms", x, COR["delta"]))
    x = eeg() + 60 * (np.clip(t - 1.5, 0, None) > 0) * (t < 3.5) - 0 * t
    x = signal.lfilter([1], [1, -0.995], np.diff(np.r_[0, x])) * 0 + eeg() + 60 * ((t > 1.5) & (t < 3.5))
    casos.append(("Sacada horizontal (F7/F8): degraus de polaridade oposta", x, COR["theta"]))
    x = eeg()
    burst = (t > 2) & (t < 3.2)
    x[burst] += 35 * RNG.standard_normal(burst.sum()) * signal.windows.tukey(burst.sum(), .3)
    casos.append(("EMG (temporais/frontais): atividade rápida de alta frequência", x, COR["beta"]))
    x = eeg()
    for t0 in np.arange(0.3, 5, 0.85):
        x += 45 * np.exp(-((t - t0) ** 2) / (2 * .01 ** 2)) - 12 * np.exp(-((t - t0 - .02) ** 2) / (2 * .01 ** 2)) + 8 * np.exp(-((t - t0 - .25) ** 2) / (2 * .05 ** 2))
    casos.append(("ECG: complexos periódicos (~70 bpm) sincronizados ao QRS", x, COR["gamma"]))
    x = eeg() + 25 * np.sin(2 * np.pi * 60 * t)
    casos.append(("Ruído de linha 60 Hz (50 Hz na Europa): senoide contínua", x, COR["alpha"]))
    x = eeg()
    x[t > 2.4] += 200 * np.exp(-(t[t > 2.4] - 2.4) / .4)
    casos.append(("Estalo de eletrodo (pop): salto abrupto com decaimento exponencial", x, "k"))
    x = eeg() + 80 * np.sin(2 * np.pi * 0.15 * t) + 40 * np.sin(2 * np.pi * 0.31 * t)
    casos.append(("Suor/deriva: oscilação muito lenta (< 0,5 Hz) de grande amplitude", x, COR["cinza"]))
    fig, ax = plt.subplots(len(casos), 1, figsize=(9.5, 9), sharex=True)
    for a, (tit, x, cor) in zip(ax, casos):
        a.plot(t, x, color=cor, lw=.7); a.set_title(tit, fontsize=8.5, loc="left")
        a.set_yticks([]); a.spines["left"].set_visible(False)
    ax[-1].set_xlabel("tempo (s)")
    fig.tight_layout()
    salvar(fig, "artefatos")


def fig_cmrr():
    """Amplificador diferencial: rejeição de modo comum."""
    fs = 1000
    t = np.arange(0, .5, 1 / fs)
    eeg = 20 * np.sin(2 * np.pi * 10 * t)
    cm = 20000 * np.sin(2 * np.pi * 60 * t)  # 20 mV de modo comum (acoplamento capacitivo)
    v1, v2 = eeg / 2 + cm, -eeg / 2 + cm
    fig, ax = plt.subplots(1, 3, figsize=(10, 2.8))
    ax[0].plot(t, v1 / 1000, color=COR["beta"], label="eletrodo ativo"); ax[0].plot(t, v2 / 1000, color=COR["delta"], ls="--", label="referência")
    ax[0].set_title("Entradas (mV): dominadas por 60 Hz de modo comum"); ax[0].legend(fontsize=7, frameon=False)
    for a, cmrr_db, tit in ((ax[1], 60, "Saída, CMRR = 60 dB"), (ax[2], 110, "Saída, CMRR = 110 dB")):
        ganho_cm = 10 ** (-cmrr_db / 20)
        out = (v1 - v2) + ganho_cm * cm
        a.plot(t, out, color="k", lw=.9); a.set_title(tit + " (µV)")
    for a in ax:
        a.set_xlabel("s")
    salvar(fig, "cmrr")


def fig_filtros():
    """Respostas de filtros FIR vs IIR (passa-alta 1 Hz) via MNE."""
    import mne
    mne.set_log_level("ERROR")
    fs = 250.0
    fir = mne.filter.create_filter(None, fs, l_freq=1.0, h_freq=None, method="fir", fir_design="firwin", phase="zero")
    iir = mne.filter.create_filter(None, fs, l_freq=1.0, h_freq=None, method="iir",
                                   iir_params=dict(order=4, ftype="butter", output="sos"))
    fig, ax = plt.subplots(1, 3, figsize=(10.5, 3))
    w, h = signal.freqz(fir, worN=8192, fs=fs)
    ax[0].semilogx(w[1:], 20 * np.log10(np.abs(h[1:]) + 1e-12), color=COR["azul"], label=f"FIR zero-fase ({fir.size} taps)")
    w2, h2 = signal.sosfreqz(iir["sos"], worN=8192, fs=fs)
    ax[0].semilogx(w2[1:], 20 * np.log10(np.abs(h2[1:]) + 1e-12), color=COR["laranja"], label="IIR Butterworth ordem 4")
    ax[0].set_ylim(-80, 5); ax[0].set_xlim(.05, 100); ax[0].axvline(1, color=COR["cinza"], ls=":")
    ax[0].set_title("Magnitude (dB)"); ax[0].set_xlabel("Hz"); ax[0].legend(fontsize=7, frameon=False)
    ax[1].plot(np.arange(fir.size) / fs - fir.size / 2 / fs, fir, color=COR["azul"])
    ax[1].set_title("Resposta ao impulso FIR (simétrica)"); ax[1].set_xlabel("s")
    imp = np.zeros(int(fs * 4)); imp[int(fs)] = 1
    ax[2].plot(np.arange(imp.size) / fs - 1, signal.sosfilt(iir["sos"], imp), color=COR["laranja"], label="causal (sosfilt)")
    ax[2].plot(np.arange(imp.size) / fs - 1, signal.sosfiltfilt(iir["sos"], imp), color="k", lw=.8, label="zero-fase (filtfilt)")
    ax[2].set_title("Resposta ao impulso IIR"); ax[2].set_xlabel("s"); ax[2].legend(fontsize=7, frameon=False)
    fig.tight_layout()
    salvar(fig, "filtros_fir_iir")


def fig_filtro_distorcao():
    """Distorção de ERP por passa-alta agressivo (cf. Acunzo 2012; Tanner 2015)."""
    fs = 500
    t = np.arange(-1, 2, 1 / fs)
    erp = 8 * np.exp(-((t - .4) ** 2) / (2 * .1 ** 2))
    fig, ax = plt.subplots(figsize=(7.5, 3))
    ax.plot(t, erp, color="k", lw=2, label="original")
    for fc, cor in ((0.1, COR["theta"]), (0.5, COR["alpha"]), (2.0, COR["beta"])):
        b, a = signal.butter(2, fc, "highpass", fs=fs)
        ax.plot(t, signal.filtfilt(b, a, erp), color=cor, label=f"passa-alta {fc} Hz (zero-fase)")
    ax.set_xlim(-.6, 1.4); ax.set_xlabel("s"); ax.set_ylabel("µV"); ax.legend(frameon=False, fontsize=8)
    ax.set_title("Passa-alta alto demais cria picos artificiais antes/depois do componente")
    salvar(fig, "filtro_distorcao_erp")


# ---------------------------------------------------------------------------
# 3. Análise / pré-processamento
# ---------------------------------------------------------------------------
def fig_ica():
    """Mistura e desmistura de fontes (ICA) — demonstração conceitual."""
    from sklearn.decomposition import FastICA
    fs = 200
    t = np.arange(0, 4, 1 / fs)
    s1 = np.sin(2 * np.pi * 10 * t) * (0.7 + 0.3 * np.sin(2 * np.pi * .5 * t))
    s2 = np.zeros_like(t)
    for t0 in (0.8, 2.5, 3.4):
        s2 += 6 * np.exp(-((t - t0) ** 2) / (2 * .08 ** 2))
    s3 = signal.sawtooth(2 * np.pi * 1.2 * t) * .3 + .3 * RNG.standard_normal(t.size)
    S = np.c_[s1, s2, s3]
    A = np.array([[1, 1.0, .3], [.8, .25, .6], [.6, .05, 1]])
    X = S @ A.T
    ica = FastICA(3, random_state=0, whiten="unit-variance")
    Y = ica.fit_transform(X)
    fig, ax = plt.subplots(3, 3, figsize=(10, 4.5), sharex=True)
    tit = ["Fontes verdadeiras s(t)", "Canais medidos x = A·s", "Componentes ICA ŝ = W·x"]
    for j, M in enumerate((S, X, Y)):
        for i in range(3):
            ax[i, j].plot(t, M[:, i], lw=.7, color=[COR["alpha"], COR["delta"], COR["gamma"]][i] if j != 1 else "k")
            ax[i, j].set_yticks([]); ax[i, j].spines["left"].set_visible(False)
        ax[0, j].set_title(tit[j])
    ax[0, 1].set_ylabel("Fp1"); ax[1, 1].set_ylabel("Fz"); ax[2, 1].set_ylabel("Cz")
    ax[0, 0].set_ylabel("alfa"); ax[1, 0].set_ylabel("piscada"); ax[2, 0].set_ylabel("ruído")
    for a in ax[-1]:
        a.set_xlabel("s")
    fig.suptitle("ICA: recupera fontes estatisticamente independentes (ordem e escala são arbitrárias)", fontsize=9)
    fig.tight_layout()
    salvar(fig, "ica_conceito")


def fig_tfr():
    """Mapa tempo-frequência sintético com ERD alfa/beta e rebote beta (ERS)."""
    import mne
    fs = 250
    t = np.arange(-1, 3, 1 / fs)
    n_ep = 40
    data = np.zeros((n_ep, 1, t.size))
    for k in range(n_ep):
        alfa_amp = np.where((t > .2) & (t < 1.6), .35, 1.0)
        beta_amp = np.where((t > .2) & (t < 1.5), .5, 1.0) + np.where((t > 1.8) & (t < 2.5), 1.3, 0)
        x = (3 * alfa_amp * np.sin(2 * np.pi * 10.5 * t + RNG.uniform(0, 6))
             + 1.5 * beta_amp * np.sin(2 * np.pi * 21 * t + RNG.uniform(0, 6))
             + 2 * ruido_rosa(t.size, fs))
        data[k, 0] = x
    freqs = np.arange(4, 40, 1.0)
    power = mne.time_frequency.tfr_array_morlet(data, fs, freqs, n_cycles=freqs / 2, output="power").mean(0)[0]
    base = power[:, (t > -.8) & (t < -.2)].mean(1, keepdims=True)
    db = 10 * np.log10(power / base)
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    im = ax.pcolormesh(t, freqs, db, cmap="RdBu_r", vmin=-6, vmax=6, shading="auto", rasterized=True)
    ax.axvline(0, color="k", lw=.8); ax.set_xlim(-.8, 2.8)
    ax.set_xlabel("tempo (s) — 0 = início do movimento imaginado"); ax.set_ylabel("frequência (Hz)")
    ax.text(.6, 11, "ERD μ/alfa", fontweight="bold"); ax.text(.6, 24, "ERD beta", fontweight="bold")
    ax.text(1.85, 26, "rebote beta\n(ERS)", fontweight="bold")
    fig.colorbar(im, label="potência relativa ao baseline (dB)")
    ax.set_title("Mapa tempo-frequência (Morlet) — C3, imagética motora (sintético)")
    salvar(fig, "tfr_erd_ers")


def fig_pipeline_psd_referencias():
    """Efeito da escolha da referência num mesmo dado (sintético via modelo direto)."""
    import mne
    mne.set_log_level("ERROR")
    nomes = ("Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2").split()
    info = mne.create_info(nomes, 250.0, "eeg"); info.set_montage("standard_1020")
    sphere = mne.make_sphere_model("auto", "auto", info)
    pos = np.array([[0.0, -0.06, 0.04]])  # fonte occipito-parietal (alfa)
    ori = pos[0] / np.linalg.norm(pos[0])
    dip = mne.Dipole(np.zeros(1), pos, np.array([30e-9]), ori[None, :], np.ones(1))
    fwd, _ = mne.make_forward_dipole(dip, sphere, info)
    topo = fwd["sol"]["data"][:, 0] * 30e-9 * 1e6
    # referência ideal (infinito) — o modelo já é "sem referência"; computamos 3 variantes
    ref_cz = topo - topo[nomes.index("Cz")]
    ref_avg = topo - topo.mean()
    ref_fz = topo - topo[nomes.index("Fz")]
    fig, ax = plt.subplots(1, 3, figsize=(9, 3.2))
    for a, d, tit in zip(ax, (ref_avg, ref_cz, ref_fz), ("Média comum", "Referência em Cz", "Referência em Fz")):
        mne.viz.plot_topomap(d, info, axes=a, show=False, cmap="RdBu_r", contours=6, extrapolate="head")
        a.set_title(tit)
    fig.suptitle("A mesma fonte posterior vista com três referências diferentes", fontsize=9)
    salvar(fig, "efeito_referencia")


FIGURAS = {
    "hh": fig_hh, "psp": fig_psp, "dipolo": fig_dipolo, "dipolo_topo": fig_dipolo_topo,
    "bandas": fig_bandas, "espectro": fig_espectro, "sono": fig_sono, "erp": fig_erp,
    "epilepsia": fig_epilepsia, "1020": fig_montagem_1020, "montagens": fig_montagens_catalogo,
    "amostragem": fig_amostragem, "artefatos": fig_artefatos, "cmrr": fig_cmrr,
    "filtros": fig_filtros, "filtro_erp": fig_filtro_distorcao, "ica": fig_ica, "tfr": fig_tfr,
    "referencia": fig_pipeline_psd_referencias,
}
# Figuras dos módulos de scripts/figuras/ (cada um define seu próprio FIGURAS)
for _modulo in (neuro, aquisicao, dados, analise, preproc, fm_analyzer):
    for _nome, _func in _modulo.FIGURAS.items():
        assert _nome not in FIGURAS, f"nome de figura duplicado: {_nome}"
        FIGURAS[_nome] = _func

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(FIGURAS)
    print(f"Gerando {len(pedidas)} figura(s) em {SAIDA.relative_to(RAIZ)}/")
    for nome in pedidas:
        FIGURAS[nome]()
