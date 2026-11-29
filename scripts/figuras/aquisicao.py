"""Figuras da seção 2 (Aquisição) do Guia Técnico em EEG."""
from __future__ import annotations

import numpy as np

from figuras.base import COR, plt, salvar
from figuras.desenho import EXC, FONTE, INIB, SUAVE, TINTA, caixa, letra, seta, tela


def fig_divisor_rc():
    """Divisor de tensão eletrodo/entrada e resposta de filtros RC de 1ª ordem."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 3.5), gridspec_kw=dict(wspace=0.3))
    ze = np.logspace(3, 7.3, 300)
    for zin, cor in ((1e6, COR["beta"]), (1e7, COR["alpha"]), (1e9, EXC)):
        rot = f"Z_in = {zin / 1e6:g} MΩ" if zin < 1e9 else "Z_in = 1 GΩ"
        a1.semilogx(ze, 100 * zin / (zin + ze), color=cor, lw=1.8, label=rot)
    for x0, x1, txt in ((1e3, 1e4, "gel,\npele\npreparada"), (2e4, 1e5, "ativo"), (1e5, 2e7, "seco")):
        a1.axvspan(x0, x1, ymin=0, ymax=0.06, color="#eceff1", lw=0)
        a1.text(np.sqrt(x0 * x1), 40.5, txt, ha="center", va="bottom", fontsize=6.5, color=SUAVE)
    a1.set_ylim(40, 101)
    a1.set_xlabel("impedância do eletrodo Z_e (Ω)")
    a1.set_ylabel("fração do sinal medida (%)")
    a1.set_title("Divisor de tensão: Z_in ≫ Z_e preserva o sinal", fontsize=9, loc="left")
    a1.legend(fontsize=7.5, frameon=False, loc="lower left", bbox_to_anchor=(0, 0.12))
    letra(a1, "A")
    f = np.logspace(-3, 3, 600)
    for tau, cor in ((10, COR["delta"]), (1, COR["theta"]), (0.3, COR["alpha"]), (0.1, COR["beta"])):
        fc = 1 / (2 * np.pi * tau)
        h = (f / fc) / np.sqrt(1 + (f / fc) ** 2)
        a2.semilogx(f, 20 * np.log10(h), color=cor, lw=1.6, label=f"τ = {tau:g} s → {fc:.2g} Hz".replace(".", ","))
    fc = 70
    a2.semilogx(f, 20 * np.log10(1 / np.sqrt(1 + (f / fc) ** 2)), color=SUAVE, lw=1.4, ls="--",
                label="passa-baixa 70 Hz")
    a2.axhline(-3, color=TINTA, lw=0.6, ls=":")
    a2.text(1.2e-3, -2.6, "−3 dB (corte)", fontsize=6.5, color=TINTA)
    a2.text(0.02, -30, "inclinação:\n20 dB/década", fontsize=6.5, color=SUAVE)
    a2.set_ylim(-40, 3)
    a2.set_xlabel("frequência (Hz)")
    a2.set_ylabel("ganho (dB)")
    a2.set_title("Filtros RC de 1ª ordem (passa-alta por constante de tempo)", fontsize=9, loc="left")
    a2.legend(fontsize=6.8, frameon=False, loc="lower right")
    letra(a2, "B")
    salvar(fig, "divisor_rc")


def _z_pele(f, Rd, Cd, Rgel, Re, Ce, Ru):
    w = 2j * np.pi * f
    par = lambda R, C: R / (1 + w * R * C)  # noqa: E731
    return par(Rd, Cd) + Rgel + par(Re, Ce) + Ru


def fig_impedancia_pele():
    """Impedância do modelo pele-eletrodo em função da frequência e do preparo da pele."""
    f = np.logspace(-1, 4, 400)
    casos = [("gel, pele preparada (abrasão)", dict(Rd=2e3, Cd=10e-6, Rgel=200, Re=3e3, Ce=50e-9, Ru=300), EXC),
             ("gel, pele sem preparo", dict(Rd=2e3, Cd=10e-6, Rgel=200, Re=150e3, Ce=30e-9, Ru=300), COR["alpha"]),
             ("eletrodo seco", dict(Rd=1e6, Cd=1e-9, Rgel=0, Re=1.5e6, Ce=5e-9, Ru=300), COR["beta"])]
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.axvspan(10, 30, color="#eceff1", lw=0)
    ax.text(17, 2.5e6 * 3, "medição de\nimpedância\n(10–30 Hz)", ha="center", va="top", fontsize=6.8, color=SUAVE)
    ax.axvspan(0.5, 40, ymin=0, ymax=0.04, color="#fff3e0", lw=0)
    for rot, p, cor in casos:
        ax.loglog(f, np.abs(_z_pele(f, **p)), color=cor, lw=1.8, label=rot)
    ax.axhline(5e3, color=INIB, lw=0.8, ls="--")
    ax.text(150, 5.6e3, "alvo clínico: < 5 kΩ", fontsize=7, color=INIB, va="bottom")
    ax.set_ylim(1e2, 1e7)
    ax.set_xlabel("frequência (Hz)")
    ax.set_ylabel("|Z| (Ω)")
    ax.set_title("A camada córnea domina a impedância; a parte capacitiva a reduz em frequências altas",
                 fontsize=8.5, loc="left")
    ax.legend(fontsize=7.5, frameon=False, loc="lower left")
    salvar(fig, "impedancia_pele")


def fig_ruido_termico():
    """Ruído térmico de Johnson-Nyquist em função da resistência, comparado a sinais de EEG."""
    kB, T, B = 1.380649e-23, 310.0, 100.0
    R = np.logspace(2, 8, 300)
    v = np.sqrt(4 * kB * T * R * B) * 1e6
    fig, ax = plt.subplots(figsize=(7.6, 3.7))
    ax.axhspan(10, 100, color="#e8eaf6", lw=0)
    ax.text(1.3e2, 60, "EEG espontâneo (10–100 µV)", fontsize=7.5, color=EXC, va="center")
    ax.axhspan(1, 10, color="#f3e5f5", lw=0)
    ax.text(1.3e2, 3.2, "ERPs (1–10 µV)", fontsize=7.5, color=COR["gamma"], va="center")
    ax.axhspan(0.1, 1, color="#fafafa", lw=0)
    ax.text(1.3e2, 0.32, "componentes precoces, BAEP (< 1 µV)", fontsize=7.5, color=SUAVE, va="center")
    ax.loglog(R, v, color=INIB, lw=2.0)
    for r, rot in ((5e3, "gel preparado\n(5 kΩ)"), (5e4, "ativo\n(50 kΩ)"), (2e6, "seco\n(2 MΩ)")):
        vr = np.sqrt(4 * kB * T * r * B) * 1e6
        ax.plot(r, vr, "o", color=INIB, ms=5)
        ax.annotate(f"{rot}\n{vr:.2f} µV".replace(".", ","), xy=(r, vr), xytext=(r, vr * 0.18), ha="center",
                    fontsize=6.8, color=INIB, arrowprops=dict(arrowstyle="-", color=INIB, lw=0.6))
    ax.set_xlim(1e2, 1e8)
    ax.set_ylim(5e-3, 200)
    ax.set_xlabel("resistência (parte real da impedância), Ω")
    ax.set_ylabel("ruído térmico RMS (µV)")
    ax.set_title("v = √(4 k T R Δf), com Δf = 100 Hz e T = 310 K", fontsize=8.5, loc="left")
    salvar(fig, "ruido_termico")


def fig_latencias_estimulo():
    """Latência e jitter entre trigger e estímulo na tela, medidos com fotodiodo."""
    rng = np.random.default_rng(2)
    fig = plt.figure(figsize=(10.2, 4.2))
    a0 = fig.add_axes([0.03, 0.5, 0.94, 0.46])
    a1 = fig.add_axes([0.08, 0.1, 0.38, 0.32])
    a2 = fig.add_axes([0.58, 0.1, 0.38, 0.32])
    # linha do tempo de um ensaio
    tela(None, (-4, 52), (-0.2, 5.6), ax=a0)
    linhas = [(4.6, "software", "comando de\nexibir + trigger", 0.0), (3.4, "TTL no EEG", "marcador\nno arquivo", 0.4),
              (2.2, "monitor (60 Hz)", "espera o próximo\nquadro + input lag", None), (1.0, "fotodiodo", "luz detectada", 23.5)]
    for y, nome, nota, tx in linhas:
        a0.plot([0, 50], [y, y], color="#cfd8dc", lw=1)
        a0.text(-0.8, y, nome, ha="right", va="center", fontsize=7.5, color=TINTA)
    a0.plot([0, 0], [4.3, 4.9], color=EXC, lw=2.5)
    a0.plot([0.4, 0.4], [3.1, 3.7], color=EXC, lw=2.5)
    for q in np.arange(0, 50, 16.7):
        a0.plot([q + 6, q + 6], [1.95, 2.45], color=SUAVE, lw=1)
    a0.text(14.35, 2.62, "quadros (16,7 ms)", ha="center", fontsize=6.5, color=SUAVE)
    a0.add_patch(plt.Rectangle((22.7, 1.95), 6, 0.5, fc="#fff3e0", ec="#ef6c00", lw=0.8))
    a0.text(25.7, 2.2, "desenho", ha="center", va="center", fontsize=6.3, color="#e65100")
    a0.plot([23.5, 23.5], [0.7, 1.3], color=COR["alpha"], lw=2.5)
    seta(a0, (0.4, 0.2), (23.5, 0.2), cor=INIB, estilo="<->", ms=8, lw=1.1)
    a0.text(12, -0.05, "Δt = t_fotodiodo − t_trigger (neste ensaio, 23 ms)", ha="center", va="top", fontsize=7.2,
            color=INIB)
    a0.text(36, 4.6, "o trigger sai na hora do comando,\nmas o estímulo só aparece no próximo quadro", fontsize=7.2,
            color=TINTA, va="center")
    letra(a0, "A", x=-0.0, y=0.98)
    # distribuição de Δt em 500 ensaios
    n = 500
    nao_sinc = 10 + rng.uniform(0, 16.7, n) + rng.normal(0, 0.4, n)
    sinc = 18 + rng.normal(0, 0.5, n)
    for a, d, cor, tit, rot in ((a1, nao_sinc, INIB, "Estímulo não sincronizado ao quadro", "B"),
                                (a2, sinc, FONTE, "Estímulo sincronizado ao quadro (flip)", "C")):
        a.hist(d, bins=np.arange(5, 32, 0.5), color=cor, alpha=0.8)
        a.axvline(d.mean(), color=TINTA, lw=1, ls="--")
        a.text(0.98, 0.92, f"latência média {d.mean():.1f} ms\njitter (dp) {d.std():.1f} ms".replace(".", ","),
               transform=a.transAxes, ha="right", va="top", fontsize=7.2, color=TINTA)
        a.set_xlabel("Δt (ms)")
        a.set_title(tit, fontsize=8.5, loc="left")
        a.set_yticks([])
        a.spines["left"].set_visible(False)
        letra(a, rot, x=-0.06, y=1.04)
    salvar(fig, "latencias_estimulo")


FIGURAS = {
    "divisor_rc": fig_divisor_rc,
    "impedancia_pele": fig_impedancia_pele,
    "ruido_termico": fig_ruido_termico,
    "latencias_estimulo": fig_latencias_estimulo,
}
