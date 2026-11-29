"""Figuras da seção 1 (Neurociência) do Guia Técnico em EEG.

Cada função `fig_*` gera um SVG em docs/eeg/assets/figuras/ e está registrada
em FIGURAS no fim do arquivo. Diagramas usam figuras/desenho.py; curvas vêm de
modelos (Nernst, GHK, cabo, Izhikevich, dipolos) com parâmetros citados.
"""
from __future__ import annotations

import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

from figuras.base import COR, RNG, plt, salvar
from figuras.desenho import (EXC, FONTE, FUNDO_IN, FUNDO_OUT, INIB, ION, SUAVE, SUMIDOURO, TINTA, caixa,
                             bateria, capacitor, carga, interneuronio, letra, piramidal, resistor,
                             rotulo, seta, estrelado, tela)

RT_F = 8.314 * 310.15 / 96485 * 1e3   # mV, 37 °C
CONC = {  # mM: (intracelular, extracelular, valência). Valores da tabela da página.
    "K": (140.0, 5.0, 1), "Na": (15.0, 145.0, 1), "Cl": (7.0, 110.0, -1), "Ca": (1e-4, 1.2, 2),
}
P_REPOUSO = {"K": 1.0, "Na": 0.04, "Cl": 0.45}


def nernst(ion: str, ko=None) -> float:
    i, o, z = CONC[ion]
    o = ko if ko is not None else o
    return RT_F / z * np.log(o / i)


def ghk(ko=None) -> float:
    ki, k_o, _ = CONC["K"]
    k_o = ko if ko is not None else k_o
    nai, nao, _ = CONC["Na"]
    cli, clo, _ = CONC["Cl"]
    p = P_REPOUSO
    num = p["K"] * k_o + p["Na"] * nao + p["Cl"] * cli
    den = p["K"] * ki + p["Na"] * nai + p["Cl"] * clo
    return RT_F * np.log(num / den)


# =================================================================== neurônio
def fig_neuronio_anatomia():
    """Anatomia funcional de um neurônio piramidal e o caminho da corrente que gera o EEG."""
    fig, ax = tela((8.8, 8.6), (-2.6, 11.8), (-0.7, 15.3))
    x0, C = 2.6, EXC
    kw = dict(color=C, solid_capstyle="round", zorder=3)

    # dendrito apical (afina para cima) com espinhas
    ys = np.linspace(7.0, 12.2, 8)
    for i in range(7):
        ax.plot([x0, x0], [ys[i], ys[i + 1]], lw=4.4 - 0.42 * i, **kw)
    for yy in np.arange(7.7, 12.0, 0.5):
        ax.plot([x0 - 0.14, x0 - 0.36], [yy, yy + 0.12], lw=0.8, **kw)
        ax.plot([x0 + 0.14, x0 + 0.36], [yy + 0.25, yy + 0.37], lw=0.8, **kw)
    # oblíquos
    ax.plot([x0, x0 - 1.3], [8.6, 9.5], lw=1.4, **kw)
    ax.plot([x0 - 1.3, x0 - 1.8], [9.5, 9.95], lw=1.0, **kw)
    ax.plot([x0, x0 + 1.15], [9.7, 10.35], lw=1.3, **kw)
    # tufo apical
    for dx, dy in ((-1.6, 1.3), (-0.6, 1.8), (0.5, 1.7), (1.5, 1.2)):
        ax.plot([x0, x0 + dx], [12.2, 12.2 + dy], lw=1.5, **kw)
        ax.plot([x0 + dx, x0 + dx * 1.3 - 0.2], [12.2 + dy, 12.2 + dy * 1.3 + 0.25], lw=1.0, **kw)
        ax.plot([x0 + dx, x0 + dx * 1.25 + 0.3], [12.2 + dy, 12.2 + dy * 1.15 + 0.1], lw=0.9, **kw)
    # dendritos basais
    for x1, y1, x2, y2 in ((-0.5, 5.5, -1.9, 4.6), (-0.4, 5.35, -1.2, 3.9),
                           (0.4, 5.35, 1.3, 3.9), (0.5, 5.5, 1.9, 4.7)):
        ax.plot([x0 + x1, x0 + x2], [y1, y2], lw=1.5, **kw)
        ax.plot([x0 + x2, x0 + x2 * 1.2], [y2, y2 - 0.5], lw=1.0, **kw)
    # soma com núcleo
    ax.add_patch(Polygon([[x0 - 0.75, 5.3], [x0 + 0.75, 5.3], [x0, 7.15]], fc=C, ec=C, zorder=4))
    ax.add_patch(Circle((x0, 5.95), 0.24, fc="#c5cae9", ec="none", zorder=5))
    # axônio: segmento inicial, mielina, nós de Ranvier e terminais
    ax.plot([x0, x0], [4.4, 0.7], color=C, lw=1.2, zorder=3)
    ax.plot([x0, x0], [5.3, 4.4], color="#ff7043", lw=3.4, solid_capstyle="butt", zorder=4)
    for a, b in ((4.25, 3.25), (3.05, 2.05), (1.85, 1.05)):
        ax.add_patch(FancyBboxPatch((x0 - 0.22, b), 0.44, a - b, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc="#eceff1", ec="#90a4ae", lw=0.9, zorder=4))
    for dx in (-0.9, 0.0, 0.9):
        ax.plot([x0, x0 + dx], [0.7, 0.05], color=C, lw=1.0, zorder=3)
        ax.add_patch(Circle((x0 + dx, 0.0), 0.16, fc=C, ec=C, zorder=4))

    # sinapse excitatória no dendrito apical (axônio aferente cinza)
    ys_sin = 10.8
    ax.plot([x0 + 2.4, x0 + 0.42], [11.9, ys_sin + 0.05], color="#546e7a", lw=1.1, zorder=3)
    ax.add_patch(Circle((x0 + 0.34, ys_sin), 0.17, fc="#546e7a", ec="#546e7a", zorder=5))

    # fontes e sumidouros + caminho da corrente
    for px, py in ((x0 - 0.6, 11.0), (x0 + 0.75, 10.35), (x0 - 0.55, 10.25)):
        carga(ax, px, py, "−")
    for px, py in ((x0 - 1.15, 6.1), (x0 + 1.15, 6.1)):
        carga(ax, px, py, "+")
    seta(ax, (x0 - 0.5, 9.9), (x0 - 0.5, 7.5), cor=TINTA, lw=1.3, ms=8)
    ax.text(x0 - 0.62, 8.7, "corrente\nintracelular", fontsize=6.5, color=TINTA, ha="right", va="center")
    seta(ax, (x0 + 1.35, 6.45), (x0 + 1.05, 10.0), cor=SUAVE, lw=1.0, ms=8, curva=0.45, ls="--")
    seta(ax, (x0 - 1.35, 6.45), (x0 - 1.0, 10.05), cor=SUAVE, lw=1.0, ms=8, curva=-0.45, ls="--")
    ax.text(x0 + 2.35, 8.25, "corrente de\nretorno\n(volume)", fontsize=6.5, color=SUAVE, ha="center")
    # dipolo equivalente
    seta(ax, (-1.6, 10.6), (-1.6, 6.6), cor=C, lw=2.6, ms=14)
    ax.text(-1.95, 8.6, "dipolo de corrente  q", rotation=90, ha="center", va="center",
            fontsize=8, color=C, fontweight="bold")
    ax.text(-2.4, 15.0, "↑ superfície do córtex (pia-máter)", fontsize=7.5, color=SUAVE, va="top")

    # rótulos
    X = 5.6
    rotulo(ax, (x0 + 1.4, 13.6), (X, 14.25), "Tufo apical (camada 1)",
           "integra entradas de longo alcance;\nespículas dendríticas de Ca²⁺ (dipolos grandes)")
    rotulo(ax, (x0 + 0.5, ys_sin + 0.05), (X, 12.15), "Sinapse excitatória",
           "o glutamato abre canais: corrente positiva\nENTRA na célula → sumidouro (−) extracelular")
    rotulo(ax, (x0 + 0.05, 9.2), (X, 10.0), "Dendrito apical",
           "a corrente percorre o dendrito por dentro:\né a principal fonte do EEG")
    rotulo(ax, (x0 + 0.45, 6.1), (X, 7.75), "Soma",
           "integra as correntes; aqui a corrente\nSAI da célula → fonte (+) extracelular")
    rotulo(ax, (x0 + 1.95, 4.55), (X, 5.8), "Dendritos basais", "entradas locais (camadas vizinhas)")
    rotulo(ax, (x0 + 0.12, 4.85), (X, 4.35), "Segmento inicial do axônio (AIS)",
           "maior densidade de canais Naᵥ1.6:\nonde o potencial de ação é disparado", cor="#e64a19")
    rotulo(ax, (x0 + 0.22, 2.55), (X, 2.55), "Axônio mielinizado",
           "condução saltatória (1–100 m/s); campo breve\ne quadrupolar: quase invisível no EEG")
    rotulo(ax, (x0 + 0.95, 0.0), (X, 0.75), "Terminal pré-sináptico",
           "o influxo de Ca²⁺ libera o neurotransmissor")

    # legenda
    carga(ax, -2.2, 2.2, "−"); ax.text(-1.9, 2.2, "sumidouro\n(corrente entra)", va="center", fontsize=6.8)
    carga(ax, -2.2, 1.2, "+"); ax.text(-1.9, 1.2, "fonte\n(corrente sai)", va="center", fontsize=6.8)
    seta(ax, (-2.35, 0.2), (-2.05, 0.2), cor=C, lw=2, ms=8)
    ax.text(-1.9, 0.2, "dipolo q", va="center", fontsize=6.8)
    salvar(fig, "neuronio_anatomia")


def fig_neuronios_corticais():
    """Campo aberto (piramidais) × campo fechado (estrelados) e alvos dos interneurônios."""
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 4.6), gridspec_kw=dict(width_ratios=[1.25, 0.9, 1.25]))
    # A: piramidais em paliçada
    _, ax = tela(None, (-0.5, 8.5), (-1.2, 9.6), ax=axs[0])
    for xi in (1.0, 3.0, 5.0, 7.0):
        piramidal(ax, xi, 1.5, s=0.55, apical=9.0)
        carga(ax, xi - 0.5, 6.3, "−", r=0.2)
        carga(ax, xi + 0.55, 1.6, "+", r=0.2)
        seta(ax, (xi + 0.55, 5.6), (xi + 0.55, 2.4), cor=EXC, lw=1.6, ms=8)
    ax.text(4, 9.4, "A  Piramidais: campo aberto", ha="center", fontsize=9, fontweight="bold")
    ax.text(4, -0.9, "dendritos apicais paralelos: os dipolos\nse somam → sinal visível no escalpo",
            ha="center", fontsize=7.5, color=TINTA)
    # B: estrelado
    _, ax = tela(None, (-3.4, 3.4), (-4.2, 6.0), ax=axs[1])
    estrelado(ax, 0, 1.2, s=1.15)
    for ang in np.linspace(0, 2 * np.pi, 9)[:-1]:
        carga(ax, 2.35 * np.cos(ang), 1.2 + 2.35 * np.sin(ang), "+", r=0.22)
    carga(ax, 0, 1.2, "−", r=0.24)
    ax.add_patch(Circle((0, 1.2), 2.85, fc="none", ec=SUAVE, lw=0.8, ls="--"))
    ax.text(0, 5.8, "B  Estrelados: campo fechado", ha="center", fontsize=9, fontweight="bold")
    ax.text(0, -3.9, "dendritos radialmente simétricos:\nas correntes se cancelam a distância",
            ha="center", fontsize=7.5)
    # C: interneurônios e seus alvos
    _, ax = tela(None, (-4.5, 5.2), (-1.6, 9.6), ax=axs[2])
    pts = piramidal(ax, 0.6, 1.6, s=0.75, apical=7.2, cor="#9fa8da")
    PV, SST, VIP = INIB, "#f28e2b", "#b07aa1"
    interneuronio(ax, -2.6, 1.4, s=0.9, cor=PV)
    seta(ax, (-2.1, 1.55), (0.0, 1.55), cor=PV, lw=1.4, estilo="-[,widthB=0.35,lengthB=0", ms=10)
    seta(ax, (-2.2, 1.0), (0.45, 0.85), cor=PV, lw=1.4, estilo="-[,widthB=0.35,lengthB=0", ms=10, curva=0.15)
    ax.text(-2.6, 0.2, "PV⁺ (cesto,\ncandelabro)", ha="center", va="top", fontsize=7, color=PV, fontweight="bold")
    ax.text(-2.6, -0.85, "soma e AIS → gama", ha="center", va="top", fontsize=6.5, color=TINTA)
    interneuronio(ax, 3.3, 3.2, s=0.9, cor=SST)
    ax.plot([3.3, 3.3], [3.5, 7.9], color=SST, lw=1.0)
    seta(ax, (3.3, 7.9), (1.25, 8.2), cor=SST, lw=1.4, estilo="-[,widthB=0.35,lengthB=0", ms=10)
    ax.text(3.95, 2.6, "SST⁺\n(Martinotti)", ha="left", va="top", fontsize=7, color=SST, fontweight="bold")
    ax.text(3.95, 1.55, "dendritos distais\n→ beta/teta", ha="left", va="top", fontsize=6.5)
    interneuronio(ax, 3.4, 0.2, s=0.75, cor=VIP)
    seta(ax, (3.4, 0.55), (3.35, 2.75), cor=VIP, lw=1.4, estilo="-[,widthB=0.35,lengthB=0", ms=10)
    ax.text(4.0, 0.0, "VIP⁺: inibe SST⁺\n(desinibição)", ha="left", va="center", fontsize=6.5, color=VIP,
            fontweight="bold")
    ax.text(0.6, 9.4, "C  Interneurônios: onde inibem", ha="center", fontsize=9, fontweight="bold")
    ax.text(0.6, -1.4, "⊣  sinapse inibitória (GABA)", ha="center", fontsize=7, color=SUAVE)
    salvar(fig, "neuronios_corticais")


def fig_ions_equilibrio():
    """Gradientes iônicos, canais, bomba Na⁺/K⁺ e potenciais de equilíbrio (Nernst)."""
    fig = plt.figure(figsize=(10, 4.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.65, 1], wspace=0.15)
    ax = fig.add_subplot(gs[0])
    tela(None, (0, 10.4), (0, 6.4), ax=ax)
    ax.add_patch(Rectangle((0, 3.5), 10.4, 2.9, fc=FUNDO_OUT, ec="none"))
    ax.add_patch(Rectangle((0, 0), 10.4, 2.7, fc=FUNDO_IN, ec="none"))
    for xx in np.arange(0.15, 10.4, 0.3):  # bicamada lipídica
        for yy in (3.33, 2.87):
            ax.add_patch(Circle((xx, yy), 0.12, fc="#bcaaa4", ec="#8d6e63", lw=0.4, zorder=2))
        ax.plot([xx, xx], [2.98, 3.22], color="#a1887f", lw=0.6, zorder=1)
    ax.text(0.2, 6.15, "Meio extracelular", fontsize=8.5, fontweight="bold", va="top")
    ax.text(0.2, 0.25, "Meio intracelular", fontsize=8.5, fontweight="bold", va="bottom")

    def lista(y, ordem):
        x = 0.2
        for ion, rot in ordem:
            ax.text(x, y, rot, fontsize=8, color=ION[ion], fontweight="bold", va="center")
            x += 2.5
    lista(5.45, (("Na", "Na⁺ 145"), ("Cl", "Cl⁻ 110"), ("K", "K⁺ 5"), ("Ca", "Ca²⁺ 1,2 mM")))
    lista(1.25, (("K", "K⁺ 140"), ("Na", "Na⁺ 15"), ("Cl", "Cl⁻ 7"), ("Ca", "Ca²⁺ 0,0001 mM")))

    def canal(x, cor):
        for dx in (-0.32, 0.32):
            ax.add_patch(FancyBboxPatch((x + dx - 0.16, 2.45), 0.32, 1.3, boxstyle="round,pad=0,rounding_size=0.12",
                                        fc=cor, ec="none", alpha=0.85, zorder=3))
    canal(2.2, "#90caf9")
    seta(ax, (2.2, 2.2), (2.2, 4.35), cor=ION["K"], lw=1.8, ms=11)
    ax.text(2.2, 4.5, "K⁺ sai", ha="center", fontsize=7.5, color=ION["K"], fontweight="bold")
    ax.text(2.2, 4.85, "canal de K⁺ (vazamento)", ha="center", fontsize=7)
    canal(5.0, "#ef9a9a")
    seta(ax, (5.0, 4.15), (5.0, 2.0), cor=ION["Na"], lw=1.8, ms=11)
    ax.text(5.0, 4.5, "canal de Na⁺", ha="center", fontsize=7)
    ax.text(5.0, 1.75, "Na⁺ entra", ha="center", fontsize=7.5, color=ION["Na"], fontweight="bold", va="top")
    ax.add_patch(FancyBboxPatch((7.35, 2.35), 1.7, 1.5, boxstyle="round,pad=0,rounding_size=0.35",
                                fc="#ffe082", ec="#f9a825", lw=1, zorder=3))
    ax.text(8.2, 3.1, "ATP\n→ ADP", ha="center", va="center", fontsize=6.5, zorder=4)
    seta(ax, (7.75, 2.1), (7.75, 4.4), cor=ION["Na"], lw=1.8, ms=11)
    seta(ax, (8.65, 4.4), (8.65, 2.1), cor=ION["K"], lw=1.8, ms=11)
    ax.text(7.7, 4.55, "3 Na⁺", ha="center", fontsize=7.5, color=ION["Na"], fontweight="bold")
    ax.text(8.7, 1.9, "2 K⁺", ha="center", va="top", fontsize=7.5, color=ION["K"], fontweight="bold")
    ax.text(8.2, 4.95, "bomba Na⁺/K⁺-ATPase", ha="center", fontsize=7)

    ax2 = fig.add_subplot(gs[1])
    marcas = [
        ("E_Ca", nernst("Ca"), ION["Ca"]), ("E_Na", nernst("Na"), ION["Na"]),
        ("0 mV", 0.0, "#bdbdbd"), ("limiar do PA", -55.0, SUAVE),
        ("V repouso (GHK)", ghk(), TINTA), ("E_Cl", nernst("Cl"), ION["Cl"]), ("E_K", nernst("K"), ION["K"]),
    ]
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-105, 145)
    ax2.spines[["bottom", "right", "top"]].set_visible(False)
    ax2.set_xticks([])
    ax2.set_ylabel("Potencial de membrana (mV)")
    ax2.axhspan(-105, 0, color="#f5f5f5", zorder=0)
    pos_txt = {"E_Cl": -80, "V repouso (GHK)": -64}  # evita sobreposição de rótulos próximos
    for nome, v, cor in marcas:
        forte = nome.startswith(("E_", "V "))
        ax2.plot([0, 0.32], [v, v], color=cor, lw=2.4 if forte else 1.0, ls="-" if forte else "--")
        rot = nome.replace("E_Ca", "E$_{Ca}$").replace("E_Na", "E$_{Na}$").replace("E_Cl", "E$_{Cl}$").replace("E_K", "E$_K$")
        txt = f"{rot}  {v:+.0f} mV" if nome != "0 mV" else "0 mV"
        ax2.text(0.37, pos_txt.get(nome, v), txt, va="center", fontsize=8, color=cor,
                 fontweight="bold" if forte else "normal")
    ax2.set_title("Potenciais de equilíbrio\n(Nernst, 37 °C)", fontsize=9)
    salvar(fig, "ions_equilibrio")


def fig_ghk_potassio():
    """Potencial de repouso (GHK) e E_K (Nernst) em função do K⁺ extracelular."""
    ko = np.logspace(np.log10(1.5), np.log10(40), 300)
    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    ax.axvspan(3.5, 5.0, color="#c8e6c9", alpha=0.7, lw=0)
    ax.axvspan(5.5, 40, color="#ffe0b2", alpha=0.55, lw=0)
    ax.text(4.18, 8, "normal", ha="center", fontsize=7.5, color="#2e7d32")
    ax.text(12, 8, "hipercalemia", ha="center", fontsize=7.5, color="#e65100")
    ax.plot(ko, [nernst("K", k) for k in ko], color=ION["K"], ls="--", lw=1.6, label="E$_K$ (Nernst)")
    ax.plot(ko, [ghk(k) for k in ko], color=TINTA, lw=2.0, label="V repouso (GHK, P$_K$:P$_{Na}$:P$_{Cl}$ = 1 : 0,04 : 0,45)")
    ax.axhline(-55, color=SUAVE, lw=0.8, ls=":")
    ax.text(1.55, -53, "limiar aproximado do potencial de ação", fontsize=7, color=SUAVE)
    ax.set_xscale("log")
    ax.set_xticks([2, 3, 5, 10, 20, 40])
    ax.set_xticklabels(["2", "3", "5", "10", "20", "40"])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_xlabel("[K⁺] extracelular (mM)")
    ax.set_ylabel("mV")
    ax.set_ylim(-120, 15)
    ax.legend(fontsize=7.5, loc="lower right", frameon=False)
    ax.set_title("K⁺ extracelular despolariza a membrana")
    salvar(fig, "ghk_potassio")


def fig_circuito_membrana():
    """Circuito equivalente da membrana (modelo de Hodgkin-Huxley)."""
    fig, ax = tela((7.6, 4.0), (-0.6, 10.6), (-0.1, 5.4))
    yt, yb = 4.5, 0.8
    ax.plot([0.8, 9.6], [yt, yt], color=TINTA, lw=1.3)
    ax.plot([0.8, 9.6], [yb, yb], color=TINTA, lw=1.3)
    ax.text(5.2, yt + 0.35, "meio extracelular", ha="center", fontsize=8, color=SUAVE)
    ax.text(5.2, yb - 0.45, "meio intracelular", ha="center", fontsize=8, color=SUAVE)
    capacitor(ax, 1.4, yb, yt, larg=0.5)
    ax.text(1.85, 2.65, "$C_m$", fontsize=10, va="center")
    ramos = [(3.4, "Na", False, ION["Na"], True), (5.4, "K", True, ION["K"], True), (7.4, "L", True, SUAVE, False)]
    for x, nome, pos_acima, cor, var in ramos:
        resistor(ax, x, 2.75, yt, variavel=var, cor=cor)
        bateria(ax, x, yb, 2.75, positivo_acima=pos_acima, cor=cor)
        sub = "{" + nome + "}"
        ax.text(x + 0.32, 3.65, f"$g_{sub}$", fontsize=10, color=cor, va="center")
        ax.text(x + 0.32, 1.75, f"$E_{sub}$", fontsize=10, color=cor, va="center")
    # fonte de corrente
    ax.plot([9.2, 9.2], [yt, 3.05], color=TINTA, lw=1.2)
    ax.plot([9.2, 9.2], [2.25, yb], color=TINTA, lw=1.2)
    ax.add_patch(Circle((9.2, 2.65), 0.4, fc="white", ec=TINTA, lw=1.2))
    seta(ax, (9.2, 2.35), (9.2, 2.98), cor=TINTA, lw=1.2, ms=8)
    ax.text(9.7, 2.65, "$I_{ext}$", fontsize=10, va="center")
    # V_m
    ax.text(0.15, yb + 0.15, "+", fontsize=11, ha="center", color=TINTA)
    ax.text(0.15, yt - 0.45, "−", fontsize=11, ha="center", color=TINTA)
    seta(ax, (0.15, 1.45), (0.15, 3.75), cor=SUAVE, estilo="<->", lw=0.9, ms=7)
    ax.text(-0.15, 2.6, "$V_m$", fontsize=10, ha="right", va="center")
    ax.text(5.2, -0.05, "bicamada = capacitor  ·  canais = condutâncias  ·  gradientes = baterias",
            ha="center", fontsize=7.5, color=TINTA)
    salvar(fig, "circuito_membrana")


def fig_cabo_dendritico():
    """Teoria do cabo: decaimento espacial (λ) e filtragem passa-baixa dendrítica."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.3))
    x = np.linspace(0, 2.0, 400)
    for lam, cor in ((0.2, COR["beta"]), (0.5, COR["azul"]), (1.0, COR["theta"])):
        a1.plot(x, np.exp(-x / lam), color=cor, lw=1.8, label=f"λ = {lam:g} mm".replace(".", ","))
        a1.plot(lam, np.exp(-1), "o", color=cor, ms=4)
    a1.axhline(np.exp(-1), color=SUAVE, ls=":", lw=0.9)
    a1.text(1.98, np.exp(-1) + 0.03, "37 %", ha="right", fontsize=7.5, color=SUAVE)
    a1.set_xlabel("distância da sinapse (mm)")
    a1.set_ylabel("V(x) / V(0)")
    a1.set_title("Sinal estacionário decai com λ")
    a1.legend(fontsize=7.5, frameon=False)
    letra(a1, "A")
    f = np.logspace(-1, 3, 400)
    tau = 20e-3
    lam = 0.5
    for dist, ls in ((0.25, "--"), (0.5, "-"), (1.0, ":")):
        atten = np.exp(-(dist / lam) * np.real(np.sqrt(1 + 1j * 2 * np.pi * f * tau)))
        a2.semilogx(f, atten, color=COR["azul"], ls=ls, lw=1.8, label=f"a {dist:g} mm da sinapse".replace(".", ","))
    a2.axvspan(1, 30, color="#e8eaf6", lw=0)
    a2.text(5.5, 0.92, "faixa do EEG", ha="center", fontsize=7.5, color=COR["azul"])
    a2.axvspan(300, 1000, color="#fbe9e7", lw=0)
    a2.text(550, 0.92, "espículas", ha="center", fontsize=7.5, color="#e64a19")
    a2.set_ylim(0, 1)
    a2.set_xlabel("frequência do sinal (Hz)")
    a2.set_ylabel("amplitude relativa")
    a2.set_title("Dendrito como filtro passa-baixa")
    a2.legend(fontsize=7.5, frameon=False, loc="lower left", title="λ = 0,5 mm, τ = 20 ms", title_fontsize=7.5)
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "cabo_dendritico")


def _izhikevich(a, b, c, d, corrente, T=300.0, dt=0.25, v0=-65.0):
    n = int(T / dt)
    t = np.arange(n) * dt
    v, u = v0, b * v0
    vs = np.empty(n)
    for k in range(n):
        I = corrente(t[k])
        for _ in range(2):  # meio passo duplo (como no código original)
            v += 0.5 * dt * (0.04 * v * v + 5 * v + 140 - u + I)
        u += dt * a * (b * v - u)
        if v >= 30:
            vs[k] = 30
            v, u = c, u + d
        else:
            vs[k] = v
    return t, vs


def fig_padroes_disparo():
    """Padrões de disparo simulados com o modelo de Izhikevich (2003)."""
    degrau = lambda amp, t0=20, t1=280: (lambda t: amp if t0 <= t < t1 else 0.0)
    casos = [
        ("RS: piramidal (regular, com adaptação)", (0.02, 0.2, -65, 8), degrau(10), EXC),
        ("IB: piramidal da camada 5 (salva inicial)", (0.02, 0.2, -55, 4), degrau(10), EXC),
        ("CH: chattering (salvas rápidas repetidas)", (0.02, 0.2, -50, 2), degrau(10), EXC),
        ("FS: interneurônio PV⁺ (rápido, sem adaptação)", (0.1, 0.2, -65, 2), degrau(10), INIB),
        ("LTS: interneurônio SST⁺ (limiar baixo)", (0.02, 0.25, -65, 2), degrau(10), "#f28e2b"),
    ]
    fig, axs = plt.subplots(3, 2, figsize=(9.6, 6.2), sharex=True)
    for ax, (tit, p, I, cor) in zip(axs.flat, casos):
        t, v = _izhikevich(*p, I)
        ax.plot(t, v, color=cor, lw=0.9)
        ax.set_title(tit, fontsize=8.5, loc="left")
    # tálamo-cortical: tônico × salva de rebote
    ax = axs.flat[5]
    p = (0.02, 0.25, -65, 0.05)
    t, v1 = _izhikevich(*p, degrau(1.5, 20, 280), v0=-63)
    t, v2 = _izhikevich(*p, lambda t: -15.0 if t < 120 else 0.0, v0=-87)
    ax.plot(t, v1 + 0, color="#00897b", lw=0.9, label="despolarizado: modo tônico")
    ax.plot(t, v2 - 0, color="#6d4c41", lw=0.9, alpha=0.85, label="após hiperpolarização: salva (Ca²⁺ T)")
    ax.set_title("TC: tálamo-cortical (tônico × salva)", fontsize=8.5, loc="left")
    for ax_ in axs.flat:
        ax_.set_ylim(-95, 40)
        ax_.set_yticks([-80, -40, 0])
    ax.set_ylim(-95, 75)
    ax.legend(fontsize=6.5, frameon=False, loc="upper center", ncol=2, handlelength=1.2, columnspacing=0.8)
    for ax in axs[:, 0]:
        ax.set_ylabel("V (mV)")
    for ax in axs[-1]:
        ax.set_xlabel("tempo (ms)")
    fig.suptitle("Padrões de disparo (modelo de Izhikevich; degrau de corrente de 20 a 280 ms)", fontsize=9.5)
    fig.tight_layout()
    salvar(fig, "padroes_disparo")


def fig_pa_vs_psp():
    """Por que potenciais de ação quase não aparecem no EEG: decaimento e somação."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.5), gridspec_kw=dict(width_ratios=[1, 1.35]))
    r = np.logspace(0, 1.5, 200)
    a1.loglog(r, 1 / r ** 2, color=EXC, lw=2, label="dipolo (correntes sinápticas) ∝ 1/r²")
    a1.loglog(r, 1 / r ** 3, color=INIB, lw=2, label="quadrupolo (potencial de ação) ∝ 1/r³")
    a1.set_xlabel("distância / tamanho da fonte")
    a1.set_ylabel("potencial relativo")
    a1.set_title("Decaimento com a distância")
    a1.annotate("a 20×: 20 vezes\nmenor que o dipolo", xy=(20, 1 / 8000), xytext=(2.2, 2e-4), fontsize=7.5,
                arrowprops=dict(arrowstyle="->", color=SUAVE, lw=0.8))
    a1.legend(fontsize=7, frameon=False, loc="lower left")
    letra(a1, "A")

    N, sigma = 1000, 5.0
    t = np.arange(-40, 80, 0.05)
    tau = 8.0
    psp = lambda tt: np.where(tt > 0, (tt / tau) * np.exp(1 - tt / tau), 0.0)
    pa = lambda tt: -tt / 0.3 * np.exp(0.5 - (tt / 0.3) ** 2 / 2)   # bifásico, pico 1
    atrasos = RNG.normal(0, sigma, N)
    orient = np.cos(RNG.uniform(0, np.pi, N))                       # axônios com orientações variadas
    soma_psp = sum(psp(t - a) for a in atrasos) / N
    soma_pa = sum(o * pa(t - a) for a, o in zip(atrasos, orient)) / N
    a2.plot(t, psp(t), color=EXC, lw=0.8, alpha=0.4, ls="--", label="1 PSP (≈ 20 ms)")
    a2.plot(t, pa(t), color=INIB, lw=0.8, alpha=0.4, ls="--", label="1 potencial de ação (≈ 1 ms)")
    a2.plot(t, soma_psp, color=EXC, lw=2.2, label=f"soma de {N} PSPs / N")
    a2.plot(t, soma_pa, color=INIB, lw=2.2, label=f"soma de {N} PAs / N")
    a2.set_xlim(-30, 70)
    a2.set_xlabel("tempo (ms)")
    a2.set_ylabel("fração do máximo (sincronia perfeita)")
    a2.set_title(f"Somação com dispersão temporal (σ = {sigma:g} ms)")
    a2.legend(fontsize=7, frameon=False, loc="upper right")
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "pa_vs_psp")


# =================================================================== sinapses
def _dupla_exp(t, tr, td):
    g = np.where(t > 0, np.exp(-t / td) - np.exp(-t / tr), 0.0)
    return g / g.max()


def fig_sinapse_quimica():
    """Etapas da transmissão química, com tempos típicos."""
    fig, ax = tela((9.2, 6.0), (0, 12.4), (0, 8.2))
    # terminal pré-sináptico
    ax.add_patch(FancyBboxPatch((1.2, 4.6), 5.6, 3.3, boxstyle="round,pad=0,rounding_size=1.4",
                                fc="#e8eaf6", ec=EXC, lw=1.4))
    ax.plot([4.0, 4.0], [7.9, 8.2], color=EXC, lw=3)
    ax.text(4.3, 8.05, "axônio", fontsize=7, color=EXC, va="center")
    for (vx, vy) in ((2.4, 6.6), (3.3, 7.1), (4.6, 7.0), (5.5, 6.5), (3.0, 6.0), (5.0, 5.9), (4.1, 6.3)):
        ax.add_patch(Circle((vx, vy), 0.33, fc="white", ec=EXC, lw=1))
        for dx, dy in ((-0.1, 0.06), (0.1, 0.04), (0.0, -0.1)):
            ax.add_patch(Circle((vx + dx, vy + dy), 0.045, fc="#f28e2b", ec="none"))
    # vesícula fundindo (zona ativa)
    ax.add_patch(Circle((3.9, 4.95), 0.33, fc="white", ec=EXC, lw=1))
    # canais de Ca²⁺
    for cx in (2.3, 5.6):
        ax.add_patch(Rectangle((cx - 0.15, 4.4), 0.3, 0.45, fc=ION["Ca"], ec="none"))
        seta(ax, (cx, 3.95), (cx, 5.25), cor=ION["Ca"], lw=1.4, ms=8)
    ax.text(5.95, 5.3, "Ca²⁺", fontsize=7.5, color=ION["Ca"], fontweight="bold")
    # fenda e neurotransmissor
    for (nx, ny) in ((3.6, 4.25), (3.9, 4.1), (4.2, 4.28), (3.75, 3.92), (4.1, 3.85), (4.45, 4.0), (3.4, 3.95)):
        ax.add_patch(Circle((nx, ny), 0.06, fc="#f28e2b", ec="none"))
    ax.annotate("", xy=(6.9, 4.45), xytext=(6.9, 3.55), arrowprops=dict(arrowstyle="<->", color=SUAVE, lw=0.8))
    ax.text(7.05, 4.0, "fenda ~20 nm", fontsize=7, color=SUAVE, va="center")
    # pós-sináptico
    ax.add_patch(FancyBboxPatch((1.2, 0.4), 5.6, 3.1, boxstyle="round,pad=0,rounding_size=1.2",
                                fc="#fff3e0", ec="#ef6c00", lw=1.4))
    ax.add_patch(Rectangle((2.6, 3.25), 2.8, 0.22, fc="#ffcc80", ec="none"))  # densidade pós-sináptica
    for rx, cor in ((3.0, "#5c6bc0"), (3.6, "#26a69a"), (4.2, "#5c6bc0"), (4.8, "#26a69a")):
        ax.add_patch(Rectangle((rx - 0.12, 3.05), 0.24, 0.55, fc=cor, ec="none"))
    ax.text(5.5, 3.25, "AMPA", fontsize=6.5, color="#5c6bc0", fontweight="bold", va="center")
    ax.text(5.5, 2.85, "NMDA", fontsize=6.5, color="#26a69a", fontweight="bold", va="center")
    seta(ax, (3.6, 2.95), (3.6, 1.6), cor=ION["Na"], lw=1.6, ms=9)
    ax.text(3.75, 2.0, "Na⁺ entra\n(EPSC)", fontsize=7, color=ION["Na"], va="center")
    # astrócito com transportador
    ax.add_patch(FancyBboxPatch((7.0, 1.7), 1.0, 2.0, boxstyle="round,pad=0,rounding_size=0.45",
                                fc="#e8f5e9", ec="#43a047", lw=1.1))
    ax.text(7.5, 1.55, "astrócito", fontsize=6.5, color="#43a047", ha="center", va="top")
    seta(ax, (4.6, 4.0), (6.95, 2.9), cor="#43a047", lw=1.1, ms=8, curva=-0.2, ls="--")

    passos = [
        ((4.0, 7.75), "1", "Potencial de ação chega ao terminal"),
        ((1.75, 4.6), "2", "Canais de Ca²⁺ (P/Q, N) abrem: Ca²⁺ local ~100 µM"),
        ((3.4, 5.25), "3", "Vesícula se funde (SNAREs, sinaptotagmina): < 1 ms"),
        ((3.0, 4.15), "4", "Neurotransmissor difunde pela fenda (µs)"),
        ((2.55, 3.0), "5", "Receptores abrem: corrente pós-sináptica → PSP (10–100 ms)"),
        ((8.25, 2.9), "6", "Recaptação (EAAT, GAT) ou degradação (AChE)"),
    ]
    for i, ((px, py), n, txt) in enumerate(passos):
        ax.add_patch(Circle((px, py), 0.24, fc=TINTA, ec="white", lw=1, zorder=8))
        ax.text(px, py - 0.01, n, ha="center", va="center", fontsize=7.5, color="white", fontweight="bold", zorder=9)
        ax.add_patch(Circle((9.0, 7.6 - i * 0.62), 0.2, fc=TINTA, ec="none"))
        ax.text(9.0, 7.6 - i * 0.62 - 0.01, n, ha="center", va="center", fontsize=7, color="white", fontweight="bold")
        ax.text(9.3, 7.6 - i * 0.62, txt, va="center", fontsize=7.2, color=TINTA, wrap=True)
    ax.text(9.0, 3.6, "Retardo sináptico total: ~0,5–2 ms", fontsize=7.5, color=SUAVE)
    ax.text(4.0, 0.15, "neurônio pós-sináptico", fontsize=7.5, color="#ef6c00", ha="center")
    ax.text(1.35, 7.55, "terminal pré-sináptico", fontsize=7.5, color=EXC)
    salvar(fig, "sinapse_quimica")


def fig_receptores_cinetica():
    """Curso temporal das condutâncias sinápticas e bloqueio do NMDA por Mg²⁺."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.4), gridspec_kw=dict(width_ratios=[1.5, 1]))
    t = np.logspace(-1.3, np.log10(1000), 4000)
    tipos = [("AMPA", 0.5, 3.0, "#5c6bc0", "-"), ("NMDA", 5.0, 100.0, "#26a69a", "-"),
             ("GABA-A", 0.5, 15.0, INIB, "--"), ("GABA-B", 50.0, 250.0, "#b07aa1", "--")]
    for nome, tr, td, cor, ls in tipos:
        a1.plot(t, _dupla_exp(t, tr, td), color=cor, lw=1.8, ls=ls, label=f"{nome} (subida {tr:g} ms, decaimento {td:g} ms)".replace(".", ","))
    a1.set_xscale("log")
    a1.set_xlim(0.1, 1000)
    a1.set_xticks([0.1, 1, 10, 100, 1000])
    a1.set_xticklabels(["0,1", "1", "10", "100", "1000"])
    a1.set_xlabel("tempo após a liberação (ms, escala log)")
    a1.set_ylabel("condutância normalizada")
    a1.set_title("Receptores rápidos e lentos")
    a1.legend(fontsize=6.8, frameon=False, loc="upper left")
    a1.set_ylim(0, 1.45)
    letra(a1, "A")
    V = np.linspace(-100, 40, 300)
    for mg, ls in ((1.0, "-"), (0.1, ":")):
        a2.plot(V, 1 / (1 + mg / 3.57 * np.exp(-0.062 * V)), color="#26a69a", lw=1.8, ls=ls,
                label=f"[Mg²⁺]ₒ = {mg:g} mM".replace(".", ","))
    a2.axvline(-65, color=SUAVE, lw=0.8, ls=":")
    a2.text(-63, 0.92, "repouso", fontsize=7, color=SUAVE)
    a2.set_xlabel("potencial de membrana (mV)")
    a2.set_ylabel("fração não bloqueada")
    a2.set_title("NMDA: bloqueio por Mg²⁺")
    a2.legend(fontsize=7, frameon=False, loc="center right")
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "receptores_cinetica")


def fig_shunting():
    """Inibição por shunting: GABA-A com E_Cl ≈ repouso reduz o EPSP sem hiperpolarizar."""
    dt = 0.05
    t = np.arange(0, 120, dt)
    C, gL, EL, EE = 1.0, 0.05, -65.0, 0.0      # µF/cm², mS/cm², mV  (τ = 20 ms)
    gE = 0.04 * _dupla_exp(t - 30, 0.5, 3.0)
    gI = 0.25 * _dupla_exp(t - 27, 0.5, 15.0)

    def simula(gi, EI):
        V = np.full(t.size, EL)
        for k in range(1, t.size):
            v = V[k - 1]
            dv = (-gL * (v - EL) - gE[k] * (v - EE) - gi[k] * (v - EI)) / C
            V[k] = v + dt * dv
        return V
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.plot(t, simula(np.zeros_like(t), -65), color=EXC, lw=2, label="EPSP sozinho")
    ax.plot(t, _so_inib(t, gI, gL, EL, C, dt), color=INIB,
            lw=1.4, ls="--", label="GABA-A sozinho (E$_{Cl}$ = repouso): nenhuma mudança de V")
    ax.plot(t, simula(gI, -65), color="#8e24aa", lw=2, label="EPSP + GABA-A (shunting)")
    ax.plot(t, simula(gI, -75), color=SUAVE, lw=1.2, ls=":", label="EPSP + GABA-A (E$_{Cl}$ = −75 mV)")
    ax.set_xlim(15, 120)
    ax.set_xlabel("tempo (ms)")
    ax.set_ylabel("V (mV)")
    ax.set_title("Inibição por shunting: o EPSP diminui sem hiperpolarização")
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    salvar(fig, "shunting")


def _so_inib(t, gI, gL, EL, C, dt):
    V = np.full(t.size, EL)
    for k in range(1, t.size):
        V[k] = V[k - 1] + dt * (-gL * (V[k - 1] - EL) - gI[k] * (V[k - 1] - EL)) / C
    return V


def fig_polaridade_sinapses():
    """Polaridade no escalpo conforme a posição e o tipo da sinapse."""
    casos = [
        ("Excitatória apical", True, True), ("Excitatória perissomática", True, False),
        ("Inibitória apical", False, True), ("Inibitória perissomática", False, False),
    ]
    fig, axs = plt.subplots(1, 4, figsize=(11.5, 4.6))
    for ax, (tit, exc, apical) in zip(axs, casos):
        tela(None, (-2.6, 2.6), (-1.4, 10.6), ax=ax)
        ax.add_patch(Rectangle((-2.6, 0.3), 5.2, 7.6, fc="#f5f5f5", ec="none", zorder=0))
        ax.plot([-2.6, 2.6], [7.9, 7.9], color="#bcaaa4", lw=1.2)
        ax.text(2.55, 8.05, "superfície", fontsize=6.5, color=SUAVE, ha="right", va="bottom")
        ax.plot([-2.6, 2.6], [9.0, 9.0], color="#d7ccc8", lw=5, solid_capstyle="butt")
        ax.text(-2.55, 9.25, "escalpo", fontsize=6.5, color=SUAVE)
        piramidal(ax, 0, 1.6, s=0.62, apical=8.5, cor="#9fa8da", tufo=True)
        cor_sin = EXC if exc else INIB
        y_sin = 6.2 if apical else 1.9
        x_sin = 0.42 if apical else 0.75
        ax.plot([x_sin + 1.3, x_sin + 0.12], [y_sin + 0.7, y_sin], color=cor_sin, lw=1.2)
        ax.add_patch(Circle((x_sin, y_sin), 0.2, fc=cor_sin, ec=cor_sin, zorder=6))
        # sinal superficial: exc apical (−), exc soma (+), inib apical (+), inib soma (−)
        sup_neg = (exc and apical) or (not exc and not apical)
        s_sup, s_prof = ("−", "+") if sup_neg else ("+", "−")
        carga(ax, -0.85, 6.4, s_sup, r=0.27, fs=10)
        carga(ax, -0.95, 1.7, s_prof, r=0.27, fs=10)
        de, ate = ((1.6, 6.0), (1.6, 2.4)) if sup_neg else ((1.6, 2.4), (1.6, 6.0))
        seta(ax, de, ate, cor=TINTA, lw=1.8, ms=11)
        ax.text(1.85, 4.2, "q", fontsize=9, fontweight="bold", color=TINTA)
        cor_res = SUMIDOURO if sup_neg else FONTE
        ax.add_patch(Circle((0, 9.0), 0.45, fc="white", ec=cor_res, lw=1.6, zorder=6))
        ax.text(0, 8.98, "−" if sup_neg else "+", ha="center", va="center", fontsize=13, color=cor_res,
                fontweight="bold", zorder=7)
        ax.text(0, 10.1, tit, ha="center", fontsize=8.5, fontweight="bold", color=cor_sin)
        ax.text(0, -0.55, f"escalpo: {'NEGATIVO' if sup_neg else 'POSITIVO'}", ha="center", fontsize=8,
                color=cor_res, fontweight="bold")
        ax.text(0, -1.25, ("corrente entra" if exc else "corrente sai") + (" no dendrito apical" if apical else " perto do soma"),
                ha="center", fontsize=6.8, color=TINTA)
    fig.suptitle("A mesma polaridade no escalpo pode ter causas opostas", fontsize=9.5, y=1.0)
    salvar(fig, "polaridade_sinapses")


def fig_ei_aperiodico():
    """Razão E/I e inclinação do espectro (modelo de correntes sinápticas, cf. Gao et al., 2017)."""
    from scipy import signal as sg
    fs, dur = 1000.0, 120.0
    n = int(fs * dur)
    tk = np.arange(0, 0.2, 1 / fs) * 1e3
    kE, kI = _dupla_exp(tk, 0.1, 2.0), _dupla_exp(tk, 0.5, 10.0)
    rng = np.random.default_rng(7)
    sE = rng.poisson(8000 * 2.0 / fs, n).astype(float)
    sI = rng.poisson(2000 * 5.0 / fs, n).astype(float)
    gE = np.convolve(sE, kE)[:n]
    gI0 = np.convolve(sI, kI)[:n]
    V, EE, EI = -65.0, 0.0, -80.0
    razoes = [2, 3, 4, 5, 6]
    cores = plt.cm.viridis(np.linspace(0.1, 0.85, len(razoes)))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.5), gridspec_kw=dict(width_ratios=[1.5, 1]))
    inclinacoes = []
    for r, cor in zip(razoes, cores):
        gI = gI0 * (gE.mean() * r / gI0.mean())
        lfp = gE * (V - EE) + gI * (V - EI)
        f, P = sg.welch(lfp - lfp.mean(), fs, nperseg=2048)
        m = (f >= 30) & (f <= 50)
        b = np.polyfit(np.log10(f[m]), np.log10(P[m]), 1)[0]
        inclinacoes.append(b)
        sel = (f >= 1) & (f <= 200)
        a1.loglog(f[sel], P[sel] / P[sel][0], color=cor, lw=1.4, label=f"E:I = 1:{r}")
    a1.axvspan(30, 50, color="#eeeeee", zorder=0)
    a1.text(38.7, 0.05, "ajuste\n30–50 Hz", ha="center", fontsize=7, color=SUAVE, transform=a1.get_xaxis_transform())
    a1.set_xlabel("frequência (Hz)")
    a1.set_ylabel("potência (normalizada em 1 Hz)")
    a1.set_title("Mais inibição → espectro mais inclinado")
    a1.legend(fontsize=7, frameon=False, loc="lower left")
    letra(a1, "A")
    a2.plot([f"1:{r}" for r in razoes], inclinacoes, "o-", color=TINTA)
    a2.set_xlabel("razão E:I (condutâncias médias)")
    a2.set_ylabel("inclinação 30–50 Hz (log-log)")
    a2.set_title("Inclinação × E/I")
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "ei_aperiodico")
    print("    inclinações:", [round(x, 2) for x in inclinacoes])


# ======================================================== origem do sinal
def fig_area_sincronia():
    """Amplitude no escalpo × área de córtex síncrono (lâmina de dipolos radiais, meio homogêneo)."""
    A = np.linspace(0.05, 40, 400)          # cm²
    R = np.sqrt(A / np.pi)
    rel = lambda d: 1 - d / np.sqrt(R ** 2 + d ** 2)   # fração do potencial de uma lâmina infinita
    esc, eco = rel(1.5), rel(0.1)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 3.4))
    a1.plot(A, eco, color=COR["theta"], lw=2, label="ECoG (eletrodo a ~1 mm)")
    a1.plot(A, esc, color=EXC, lw=2, label="escalpo (~15 mm da fonte)")
    for a in (6, 10):
        a1.axvline(a, color=SUAVE, ls=":", lw=0.9)
    a1.text(6.3, 0.04, "6 cm²\n(Cooper)", fontsize=7, color=SUAVE)
    a1.text(10.3, 0.2, "10 cm²\n(Tao)", fontsize=7, color=SUAVE)
    a1.set_xlabel("área de córtex síncrono (cm²)")
    a1.set_ylabel("amplitude relativa ao máximo")
    a1.set_title("O escalpo precisa de áreas grandes")
    a1.legend(fontsize=7.5, frameon=False, loc="lower right")
    letra(a1, "A")
    a2.plot(A, eco / esc, color=TINTA, lw=2)
    a2.set_yscale("log")
    a2.set_xlabel("área de córtex síncrono (cm²)")
    a2.set_ylabel("ECoG / escalpo")
    a2.set_title("Atenuação ECoG → escalpo")
    a2.axhspan(10, 20, color="#fff3e0", lw=0)
    a2.text(25, 13, "10–20×", fontsize=7.5, color="#e65100", ha="center", va="center")
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "area_sincronia")


def fig_sincronia_soma():
    """Soma coerente (∝ N) × incoerente (∝ √N) de fontes oscilatórias."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 3.4), gridspec_kw=dict(width_ratios=[1, 1.3]))
    N = np.logspace(0, 6, 100)
    a1.loglog(N, N, color=EXC, lw=2, label="em fase: ∝ N")
    a1.loglog(N, 0.1 * N + np.sqrt(0.9 * N), color=COR["alpha"], lw=2, ls="--", label="10 % em fase")
    a1.loglog(N, np.sqrt(N), color=INIB, lw=2, label="fases aleatórias: ∝ √N")
    a1.annotate("", xy=(1e6, 1e3), xytext=(1e6, 1e6), arrowprops=dict(arrowstyle="<->", color=SUAVE))
    a1.text(2.5e5, 3e4, "1000×", fontsize=8, color=SUAVE, ha="right")
    a1.set_xlabel("número de fontes N")
    a1.set_ylabel("amplitude da soma (unid. de 1 fonte)")
    a1.set_title("Sincronia pesa mais que quantidade")
    a1.legend(fontsize=7.5, frameon=False, loc="upper left")
    letra(a1, "A")
    t = np.linspace(0, 0.5, 1000)
    n = 1000
    rng = np.random.default_rng(3)
    for fases, cor, rot in ((rng.normal(0, 0.35, n), EXC, "fases agrupadas (σ = 20°)"),
                            (rng.uniform(0, 2 * np.pi, n), INIB, "fases aleatórias")):
        soma = np.sin(2 * np.pi * 10 * t[:, None] + fases[None, :]).sum(1) / n
        a2.plot(t * 1000, soma, color=cor, lw=1.6, label=rot)
    a2.set_xlabel("tempo (ms)")
    a2.set_ylabel("soma / N")
    a2.set_title("1000 osciladores de 10 Hz")
    a2.legend(fontsize=7.5, frameon=False, loc="upper right")
    a2.set_ylim(-1.15, 1.35)
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "sincronia_soma")


def fig_conducao_volume():
    """Camadas da cabeça e espalhamento do potencial com a profundidade da fonte."""
    fig = plt.figure(figsize=(10, 3.9))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.25], wspace=0.22)
    ax = fig.add_subplot(gs[0])
    tela(None, (0, 10), (-0.9, 6.4), ax=ax)
    camadas = [("couro cabeludo", "0,33", 1.0, "#ffccbc"), ("crânio", "0,004–0,013", 1.3, "#e0e0e0"),
               ("LCR", "1,79", 0.6, "#bbdefb"), ("córtex (substância cinzenta)", "0,33", 1.3, "#d1c4e9"),
               ("substância branca", "0,14", 1.5, "#f5f5f5")]
    y = 6.0
    for nome, sig, h, cor in camadas:
        ax.add_patch(Rectangle((0, y - h), 10, h, fc=cor, ec="#bdbdbd", lw=0.6))
        ax.text(0.25, y - h / 2, nome, va="center", fontsize=8, color=TINTA, fontweight="bold")
        ax.text(9.75, y - h / 2, f"σ = {sig} S/m", va="center", ha="right", fontsize=8, color=TINTA)
        y -= h
    seta(ax, (5.0, 2.15), (5.0, 2.95), cor=EXC, lw=2.2, ms=10)
    ax.text(5.25, 2.55, "fonte", fontsize=7, color=EXC, va="center")
    ax.text(5, -0.55, "o crânio conduz 25–80× menos que o cérebro:\natenua e espalha o potencial", ha="center",
            fontsize=7.5, color=TINTA)
    ax.set_title("Camadas e condutividades", fontsize=9.5, fontweight="bold")
    a2 = fig.add_subplot(gs[1])
    x = np.linspace(-10, 10, 800)
    for d, cor in ((1.5, EXC), (3.0, COR["theta"]), (5.0, COR["alpha"])):
        V = d / (x ** 2 + d ** 2) ** 1.5
        V0 = 1.5 / 1.5 ** 3
        meia = 2 * d * np.sqrt(2 ** (2 / 3) - 1)
        a2.plot(x, V / V0, color=cor, lw=2, label=f"{d:g} cm: pico {V.max() / V0:.2f} · largura {meia:.1f} cm".replace(".", ","))
    a2.set_xlabel("posição no escalpo (cm)")
    a2.set_ylabel("potencial relativo")
    a2.set_title("Fontes profundas: sinal menor e mais espalhado")
    a2.legend(fontsize=7, frameon=False, loc="upper right", title="profundidade da fonte", title_fontsize=7)
    salvar(fig, "conducao_volume")


def fig_problema_inverso():
    """Dimensões do problema direto/inverso: poucas medidas, muitas incógnitas."""
    fig, ax = tela((9.6, 3.4), (-0.5, 16.5), (-1.6, 4.4))
    caixa(ax, 0, 0.3, 0.6, 3.0, "", cor="#e3f2fd", borda=FONTE)
    ax.text(0.3, 3.55, "v", ha="center", fontsize=12, fontweight="bold", color=FONTE)
    ax.text(0.3, -0.05, "64 × 1", ha="center", va="top", fontsize=7.5)
    ax.text(0.3, -0.5, "eletrodos", ha="center", va="top", fontsize=7, color=SUAVE)
    ax.text(1.2, 1.8, "=", fontsize=16, ha="center", va="center")
    caixa(ax, 1.8, 0.3, 9.0, 3.0, "", cor="#ede7f6", borda="#7e57c2")
    for i in range(1, 30):
        ax.plot([1.8 + i * 0.3] * 2, [0.3, 3.3], color="#d1c4e9", lw=0.4)
    ax.text(6.3, 3.55, "L  (campo-guia, depende do modelo de cabeça)", ha="center", fontsize=9, fontweight="bold", color="#7e57c2")
    ax.text(6.3, -0.05, "64 × 15 000", ha="center", va="top", fontsize=7.5)
    ax.text(11.25, 1.8, "·", fontsize=22, ha="center", va="center")
    caixa(ax, 11.7, -1.3, 0.6, 5.2, "", cor="#fff3e0", borda="#ef6c00")
    ax.text(12.0, 4.1, "q", ha="center", fontsize=12, fontweight="bold", color="#ef6c00")
    ax.text(12.6, -1.3, "15 000 × 1\n(5000 fontes\n× 3 orientações)", va="bottom", fontsize=7.5)
    ax.text(13.2, 1.8, "+  n", fontsize=12, va="center")
    seta(ax, (14.6, 3.0), (14.6, 0.9), cor=TINTA, lw=1.4, ms=10)
    ax.text(14.9, 2.6, "direto: q → v\nsolução única", fontsize=7.5, va="center")
    ax.text(14.9, 1.3, "inverso: v → q\n64 equações,\n15 000 incógnitas:\ninfinitas soluções", fontsize=7.5, va="top")
    salvar(fig, "problema_inverso")


def fig_modalidades():
    """Resolução espacial × temporal das técnicas de neuroimagem (valores da tabela da página)."""
    from matplotlib.patches import Rectangle as R
    dados = [  # nome, (esp. min, max) mm, (temp. min, max) s, cor
        ("EEG", (20, 30), (1e-3, 2e-3), EXC), ("MEG", (5, 10), (1e-3, 2e-3), "#5c6bc0"),
        ("ECoG", (1, 5), (1e-3, 2e-3), INIB), ("SEEG / LFP", (0.3, 1.5), (2e-4, 1e-3), "#c62828", "abaixo"),
        ("fMRI (BOLD)", (1, 3), (1, 6), COR["theta"]), ("fNIRS", (10, 30), (0.1, 1), "#26a69a"),
        ("PET", (4, 5), (60, 600), COR["alpha"]),
    ]
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    for nome, (e0, e1), (t0, t1), cor, *pos in dados:
        ax.add_patch(R((e0, t0), e1 - e0, t1 - t0, fc=cor, ec=cor, alpha=0.35, lw=1.2))
        if pos:
            ax.text(np.sqrt(e0 * e1), t0 / 1.35, nome, ha="center", va="top", fontsize=8, fontweight="bold", color=cor)
        else:
            ax.text(np.sqrt(e0 * e1), t1 * 1.35, nome, ha="center", va="bottom", fontsize=8, fontweight="bold", color=cor)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.1, 100)
    ax.set_ylim(5e-5, 5e3)
    ax.set_xlabel("resolução espacial (mm)")
    ax.set_ylabel("resolução temporal (s)")
    ax.set_xticks([0.1, 1, 10, 100]); ax.set_xticklabels(["0,1", "1", "10", "100"])
    ax.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100, 1000])
    ax.set_yticklabels(["0,1 ms", "1 ms", "10 ms", "100 ms", "1 s", "10 s", "100 s", "1000 s"])
    ax.text(20, 7e-5, "← mais detalhe espacial", fontsize=7, color=SUAVE)
    ax.text(0.12, 2.5e3, "invasivas: ECoG, SEEG · PET usa radiação ionizante", fontsize=7, color=SUAVE, va="top")
    ax.set_title("Onde cada técnica enxerga bem")
    ax.grid(True, which="major", color="#eeeeee", lw=0.6)
    salvar(fig, "modalidades")


# ===================================================== anatomia cortical
def fig_lobos_1020():
    """Eletrodos 10-20 coloridos pelo lobo subjacente (geometria idealizada)."""
    from figuras.desenho import SISTEMA_1020, cabeca, eletrodo, posicoes_1010
    xy = posicoes_1010()
    lobo = lambda n: ("pré-frontal" if n.startswith("Fp") else "temporal" if n in ("F7", "F8", "T7", "T8", "P7", "P8")  # noqa: E731
                      else "frontal" if n.startswith("F") else "central" if n.startswith("C")
                      else "parietal" if n.startswith("P") else "occipital")
    cores = {"pré-frontal": "#8e24aa", "frontal": "#3f51b5", "central": "#00897b", "temporal": "#ef6c00",
             "parietal": "#e15759", "occipital": "#6d4c41"}
    funcoes = {"pré-frontal": "funções executivas; artefatos oculares", "frontal": "planejamento motor; Fmθ",
               "central": "sensório-motor: ritmo μ, beta rolândico", "temporal": "audição, linguagem, memória",
               "parietal": "integração e atenção: P3b em Pz", "occipital": "visão: ritmo alfa posterior"}
    fig = plt.figure(figsize=(9.6, 4.9))
    ax = fig.add_axes([0.0, 0.02, 0.5, 0.96])
    axl = fig.add_axes([0.53, 0.05, 0.46, 0.9])
    tela(None, (-1.2, 1.2), (-1.1, 1.22), ax=ax)
    cabeca(ax)
    for n, (x, y) in xy.items():
        if n not in SISTEMA_1020:
            ax.add_patch(Circle((x, y), 0.022, fc="#cfd8dc", ec="none", zorder=2))
    for n in SISTEMA_1020:
        eletrodo(ax, *xy[n], n, cor=cores[lobo(n)], r=0.088, fs=6.6)
    ax.text(0, 1.14, "nariz", ha="center", va="bottom", fontsize=7, color=SUAVE)
    ax.text(-1.15, -0.3, "E", ha="center", fontsize=9, color=SUAVE, fontweight="bold")
    ax.text(1.15, -0.3, "D", ha="center", fontsize=9, color=SUAVE, fontweight="bold")
    axl.axis("off")
    for i, (nome, c) in enumerate(cores.items()):
        y = 0.95 - i * 0.145
        axl.add_patch(Circle((0.03, y), 0.022, fc=c, ec="none", transform=axl.transAxes))
        axl.text(0.08, y + 0.008, nome.capitalize(), fontsize=9.5, fontweight="bold", color=c, va="bottom",
                 transform=axl.transAxes)
        axl.text(0.08, y - 0.006, funcoes[nome], fontsize=8, color=TINTA, va="top", transform=axl.transAxes)
    axl.add_patch(Circle((0.03, 0.08), 0.012, fc="#cfd8dc", ec="none", transform=axl.transAxes))
    axl.text(0.08, 0.08, "demais posições do sistema 10-10", fontsize=7.5, color=SUAVE, va="center",
             transform=axl.transAxes)
    axl.text(0.0, 0.0, "Posições idealizadas numa cabeça esférica. Os limites entre lobos são aproximados.",
             fontsize=7, color=SUAVE, transform=axl.transAxes)
    salvar(fig, "lobos_1020")


def fig_camadas_corticais():
    """As seis camadas do neocórtex: células em cada camada, entradas e saídas."""
    fig, ax = tela((10.8, 6.4), (-4.6, 16.9), (-1.4, 10.6))
    camadas = [("I", "molecular", 10.0, 9.0), ("II", "granular externa", 9.0, 8.3),
               ("III", "piramidal externa", 8.3, 6.5), ("IV", "granular interna", 6.5, 5.3),
               ("V", "piramidal interna", 5.3, 2.9), ("VI", "multiforme", 2.9, 0.8)]
    X0, X1 = 0.0, 9.0
    for i, (num, nome, y1, y0) in enumerate(camadas):
        ax.add_patch(Rectangle((X0, y0), X1 - X0, y1 - y0, fc="#f4f5f7" if i % 2 else "#e9ebef", ec="none", zorder=0))
        ax.text(-4.4, (y0 + y1) / 2, num, ha="left", va="center", fontsize=9.5, fontweight="bold", color=TINTA)
        ax.text(-0.2, (y0 + y1) / 2, nome, ha="right", va="center", fontsize=6.4, color=SUAVE)
    ax.add_patch(Rectangle((X0, -0.4), X1 - X0, 1.2, fc="white", ec="#e0e0e0", lw=0.6, ls="--", zorder=0))
    ax.text(-0.2, 0.2, "substância branca", ha="right", va="center", fontsize=6.6, color=SUAVE)
    ax.text(4.5, 10.25, "superfície (pia-máter)", ha="center", fontsize=6.6, color=SUAVE)
    # células
    for x in (1.6, 2.9):
        piramidal(ax, x, 7.1, s=0.33, apical=5.6, cor="#7986cb", lw=1.4, axonio=False)
    estrelado(ax, 5.0, 5.9, s=0.3, cor="#26a69a")
    estrelado(ax, 6.3, 5.9, s=0.3, cor="#26a69a")
    piramidal(ax, 4.0, 3.9, s=0.55, apical=8.7, cor="#283593", lw=2.6)
    ax.text(4.9, 3.1, "piramidal da\ncamada V", fontsize=6.6, color="#283593", va="top")
    piramidal(ax, 7.3, 1.6, s=0.33, apical=9.0, cor="#9fa8da", lw=1.3, tufo=False, axonio=False)
    interneuronio(ax, 7.6, 7.4, s=0.35)
    interneuronio(ax, 1.4, 4.1, s=0.35)
    # entradas (←) e saídas (→), todas na altura da camada
    ENT, SAI = "#00897b", "#3949ab"
    fluxos = [(9.5, "entra", "tálamo (matriz) e retroalimentação\ncortical → camada I", True),
              (7.4, "sai", "II/III → outras áreas corticais\n(associativas, calosas)", False),
              (5.9, "entra", "tálamo (núcleos relé) → camada IV", False),
              (4.1, "sai", "V → tronco, medula, estriado\n(saída subcortical)", False),
              (1.85, "sai", "VI → tálamo (cortico-talâmica)", False)]
    for y, tipo, txt, tracejado in fluxos:
        cor = ENT if tipo == "entra" else SAI
        a, b = ((11.1, y), (9.15, y)) if tipo == "entra" else ((9.15, y), (11.1, y))
        seta(ax, a, b, cor=cor, lw=1.6, ms=10, ls="--" if tracejado else "-")
        ax.text(11.3, y, txt, fontsize=7, color=cor, va="center")
    ax.text(9.2, 10.25, "← entrada", fontsize=7.5, color=ENT, fontweight="bold")
    ax.text(11.3, 10.25, "saída →", fontsize=7.5, color=SAI, fontweight="bold")
    # legenda das células
    itens = [("#283593", "piramidais (excitatórios)"), ("#26a69a", "estrelados espinhosos"),
             (INIB, "interneurônios (inibitórios)")]
    for k, (cor, rot) in enumerate(itens):
        x = 0.2 + 4.4 * k
        ax.add_patch(Circle((x, -1.05), 0.16, fc=cor, ec="none"))
        ax.text(x + 0.3, -1.05, rot, fontsize=6.8, va="center", color=TINTA)
    salvar(fig, "camadas_corticais")


def fig_giro_sulco():
    """Geometria cortical: dipolos radiais no giro, tangenciais no sulco e cancelamento."""
    fig, ax = tela((9.0, 4.4), (-0.3, 12.3), (-3.3, 4.6))
    x = np.linspace(0, 12, 1200)
    y = 1.25 + 2.0 * np.cos(2 * np.pi * x / 6.0) - 1.25
    ax.fill_between(x, y - 0.75, y, color="#d1c4e9", lw=0)
    ax.plot(x, y, color="#7e57c2", lw=1.2)
    ax.plot([-0.3, 12.3], [3.9, 3.9], color="#d7ccc8", lw=6, solid_capstyle="butt")
    ax.text(0.0, 4.2, "escalpo", fontsize=7, color=SUAVE)
    dy = np.gradient(y, x)
    for xi in np.arange(0.25, 12, 0.5):
        k = np.argmin(abs(x - xi))
        nx, ny = -dy[k], 1.0
        nn = np.hypot(nx, ny)
        nx, ny = nx / nn, ny / nn
        x0, y0 = x[k] - 0.38 * nx, y[k] - 0.38 * ny
        radial = abs(ny) > 0.9
        cor = EXC if radial else (COR["alpha"] if abs(ny) < 0.5 else "#9fa8da")
        seta(ax, (x0 - 0.3 * nx, y0 - 0.3 * ny), (x0 + 0.3 * nx, y0 + 0.3 * ny), cor=cor, lw=1.6, ms=7)
    ax.text(6.0, 2.75, "giro (crista): dipolo radial, perto do escalpo", fontsize=7.5, color=EXC, ha="center")
    ax.text(3.0, -2.9, "fundo do sulco: radial, porém mais longe", fontsize=7.5, color="#7986cb", ha="center")
    ax.text(9.0, -0.2, "paredes do sulco:\ndipolos tangenciais em\nsentidos opostos\n→ cancelam-se", fontsize=7.5,
            color=COR["alpha"], ha="center", va="center")
    salvar(fig, "giro_sulco")


def fig_laco_talamocortical():
    """Laço tálamo-cortical: TC, TRN e camada VI; modos tônico e de salvas."""
    fig, ax = tela((8.6, 5.5), (0, 13), (-1.7, 6.6))
    caixa(ax, 0.4, 4.4, 5.2, 1.8, "Córtex\n(camadas IV e VI)", cor="#e8eaf6", borda=EXC, fs=8.5, peso="bold")
    caixa(ax, 0.4, 0.4, 2.3, 1.7, "Tálamo-cortical\n(TC, glutamato)", cor="#e0f2f1", borda="#00897b", fs=7.5, peso="bold")
    caixa(ax, 3.3, 0.4, 2.3, 1.7, "Reticular\n(TRN, GABA)", cor="#ffebee", borda=INIB, fs=7.5, peso="bold")
    seta(ax, (1.2, 2.15), (1.2, 4.35), cor="#00897b", lw=1.8, ms=11)
    ax.text(1.05, 3.25, "excita\n(camada IV)", fontsize=6.8, color="#00897b", ha="right", va="center")
    seta(ax, (4.8, 4.35), (4.8, 2.15), cor=EXC, lw=1.8, ms=11)
    ax.text(4.95, 3.25, "camada VI\nexcita TRN", fontsize=6.8, color=EXC, va="center")
    seta(ax, (2.0, 4.35), (2.0, 2.15), cor=EXC, lw=1.2, ms=9, ls="--")
    ax.text(2.15, 2.6, "VI → TC", fontsize=6.5, color=EXC)
    seta(ax, (2.75, 1.6), (3.25, 1.6), cor="#00897b", lw=1.4, ms=9)
    seta(ax, (3.25, 0.9), (2.75, 0.9), cor=INIB, lw=1.6, estilo="-[,widthB=0.3,lengthB=0", ms=9)
    ax.text(3.0, 0.05, "TRN inibe TC", fontsize=6.8, color=INIB, ha="center")
    caixa(ax, 0.4, -1.6, 5.2, 1.05, "Tronco encefálico (ACh, NA, 5-HT)\ndespolariza TC e TRN: suprime as salvas (vigília)",
          cor="#fff3e0", borda="#ef6c00", fs=7)
    seta(ax, (0.9, -0.52), (0.9, 0.36), cor="#ef6c00", lw=1.3, ms=9, ls="--")
    seta(ax, (5.1, -0.52), (5.1, 0.36), cor="#ef6c00", lw=1.3, ms=9, ls="--")
    # modos de disparo
    t = np.linspace(0, 1, 600)
    def trem(x0, y0, burst):
        xs = x0 + t * 5.6
        v = np.zeros_like(t)
        if burst:
            for c in (0.15, 0.5, 0.85):
                for k in range(4):
                    v += np.exp(-((t - c - k * 0.012) / 0.003) ** 2)
        else:
            for c in np.arange(0.05, 1, 0.07):
                v += np.exp(-((t - c) / 0.003) ** 2)
        ax.plot(xs, y0 + 0.7 * v, color=TINTA, lw=0.8)
    ax.text(6.8, 6.1, "Modos dos neurônios TC", fontsize=8.5, fontweight="bold", color=TINTA)
    trem(6.8, 4.7, False)
    ax.text(6.8, 4.45, "Despolarizado (vigília, ACh/NA): tônico → relé fiel", fontsize=7, va="top", color="#00897b")
    trem(6.8, 2.2, True)
    ax.text(6.8, 1.95, "Hiperpolarizado (sono, TRN): salvas de Ca²⁺ T\n→ fusos (11–16 Hz), delta talâmico,\nespícula-onda de 3 Hz (patológico)",
            fontsize=7, va="top", color="#6d4c41")
    salvar(fig, "laco_talamocortical")


# ============================================================== oscilações
def _ping(tauI=8.0, gEI=2.0, gIE=1.5, gII=0.3, tauE=2.0, T=1000.0, dt=0.1, seed=1, drive=8.0):
    """Rede PING: 200 neurônios E (Izhikevich RS) e 50 I (FS), sinapses em campo médio."""
    rng = np.random.default_rng(seed)
    Ne, Ni = 200, 50
    n = int(T / dt)
    a = np.r_[np.full(Ne, .02), np.full(Ni, .1)]
    b = np.full(Ne + Ni, .2)
    c = np.full(Ne + Ni, -65.)
    d = np.r_[np.full(Ne, 8.), np.full(Ni, 2.)]
    v = -65 + 5 * rng.standard_normal(Ne + Ni)
    u = b * v
    Iext = np.r_[drive + 1.5 * rng.standard_normal(Ne), np.zeros(Ni)]
    sE = sI = 0.0
    spk, lfp = [], np.empty(n)
    for k in range(n):
        I = Iext + 2.0 * rng.standard_normal(Ne + Ni)
        I[:Ne] += gIE * sI * (-80 - v[:Ne])
        I[Ne:] += gEI * sE * (0 - v[Ne:]) + gII * sI * (-80 - v[Ne:])
        lfp[k] = np.mean(gIE * sI * (-80 - v[:Ne]))
        v += dt * (0.04 * v * v + 5 * v + 140 - u + I)
        u += dt * a * (b * v - u)
        f = v >= 30
        if f.any():
            spk += [(k * dt, i) for i in np.where(f)[0]]
            sE += f[:Ne].sum() / Ne
            sI += f[Ne:].sum() / Ni
            v[f] = c[f]
            u[f] += d[f]
        sE -= dt * sE / tauE
        sI -= dt * sI / tauI
    return np.array(spk), lfp, dt


def fig_ping_rede():
    """Gama emergente numa rede E-I (PING); τ do GABA-A define a frequência."""
    from scipy import signal as sg
    fig = plt.figure(figsize=(10, 4.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.7, 1], height_ratios=[1.6, 1], hspace=0.12, wspace=0.28)
    a_r = fig.add_subplot(gs[0, 0])
    a_l = fig.add_subplot(gs[1, 0], sharex=a_r)
    a_p = fig.add_subplot(gs[:, 1])
    spk, lfp, dt = _ping(tauI=5.0)
    t0, t1 = 600, 800
    m = (spk[:, 0] >= t0) & (spk[:, 0] < t1)
    e = m & (spk[:, 1] < 200)
    i = m & (spk[:, 1] >= 200)
    a_r.scatter(spk[e, 0], spk[e, 1], s=1.2, color=EXC, lw=0)
    a_r.scatter(spk[i, 0], spk[i, 1], s=1.6, color=INIB, lw=0)
    a_r.set_ylabel("neurônio")
    a_r.text(t1 + 2, 100, "E\n(piramidais)", color=EXC, fontsize=7.5, va="center")
    a_r.text(t1 + 2, 225, "I (PV⁺)", color=INIB, fontsize=7.5, va="center")
    a_r.set_title("Raster: os interneurônios disparam logo após cada onda de excitação", fontsize=8.5, loc="left")
    plt.setp(a_r.get_xticklabels(), visible=False)
    letra(a_r, "A")
    t = np.arange(lfp.size) * dt
    sel = (t >= t0) & (t < t1)
    a_l.plot(t[sel], lfp[sel], color=TINTA, lw=1)
    a_l.set_ylabel("corrente\ninibitória (u.a.)")
    a_l.set_xlabel("tempo (ms)")
    a_l.set_xlim(t0, t1)
    for tau, cor in ((5.0, COR["gamma"]), (8.0, COR["beta"])):
        _, lf, _ = _ping(tauI=tau)
        f, P = sg.welch(lf[2000:] - lf[2000:].mean(), 1000 / dt, nperseg=4096)
        mm = (f > 5) & (f < 100)
        pico = f[mm][P[mm].argmax()]
        a_p.plot(f[mm], P[mm] / P[mm].max(), color=cor, lw=1.8,
                 label=f"τ GABA-A = {tau:g} ms → {pico:.0f} Hz")
    a_p.set_xlabel("frequência (Hz)")
    a_p.set_ylabel("potência normalizada")
    a_p.set_title("GABA-A mais lento,\ngama mais lento", fontsize=9)
    a_p.legend(fontsize=7, frameon=False, loc="upper right")
    letra(a_p, "B")
    salvar(fig, "ping_rede")


def fig_salvas_beta():
    """Beta em salvas transitórias: ensaios individuais × média."""
    from scipy import signal as sg
    fs = 500
    t = np.arange(-1.0, 2.0, 1 / fs)
    rng = np.random.default_rng(11)
    b, a = sg.butter(4, [15, 29], btype="band", fs=fs)

    def ensaio():
        x = 0.4 * rng.standard_normal(t.size)
        # taxa de salvas: cai durante o movimento (0–0,5 s) e sobe depois (rebote, 0,7–1,3 s)
        taxa = np.where((t > 0) & (t < 0.5), 0.3, np.where((t > 0.7) & (t < 1.3), 2.8, 1.2))
        for k in np.where(rng.random(t.size) < taxa / fs)[0]:
            dur = rng.uniform(0.05, 0.15)
            env = np.exp(-((t - t[k]) / (dur / 2.5)) ** 2)
            x += 2.2 * env * np.sin(2 * np.pi * rng.uniform(17, 24) * t + rng.uniform(0, 2 * np.pi))
        return np.abs(sg.hilbert(sg.filtfilt(b, a, x)))
    envs = np.array([ensaio() for _ in range(150)])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.6, 4.4), sharex=True, gridspec_kw=dict(height_ratios=[1.4, 1]))
    for k in range(5):
        a1.plot(t, envs[k] + 2.4 * k, color=COR["beta"], lw=0.9)
    a1.set_yticks([])
    a1.set_ylabel("5 ensaios\n(envelope beta)")
    a1.set_title("Cada ensaio tem salvas breves (50–150 ms)…", loc="left", fontsize=9)
    m = envs.mean(0)
    a2.plot(t, m, color=TINTA, lw=1.8)
    a2.axvspan(0, 0.5, color="#e3f2fd", lw=0)
    a2.axvspan(0.7, 1.3, color="#fbe9e7", lw=0)
    a2.text(0.25, m.max() * 0.98, "movimento:\nmenos salvas (ERD)", ha="center", va="top", fontsize=7, color=FONTE)
    a2.text(1.0, m.min() * 1.02, "rebote beta:\nmais salvas (ERS)", ha="center", va="bottom", fontsize=7, color="#e64a19")
    a2.set_ylabel("média de 150")
    a2.set_xlabel("tempo em relação ao início do movimento (s)")
    a2.set_title("…mas a média parece uma oscilação contínua que sobe e desce", loc="left", fontsize=9)
    fig.tight_layout()
    salvar(fig, "salvas_beta")


def fig_pac_teta_gama():
    """Acoplamento fase-amplitude: fase do teta modula a amplitude do gama."""
    from scipy import signal as sg
    fs = 1000
    t = np.arange(0, 10, 1 / fs)
    rng = np.random.default_rng(5)
    fase_t = 2 * np.pi * 6 * t
    teta = np.sin(fase_t)
    env = 0.15 + 0.85 * (1 + np.sin(fase_t)) / 2          # gama máximo no pico do teta (fase 0)
    gama = env * np.sin(2 * np.pi * 60 * t) * 0.35
    x = teta + gama + 0.25 * rng.standard_normal(t.size)
    bt = sg.butter(3, [4, 8], btype="band", fs=fs, output="sos")
    bg = sg.butter(3, [45, 75], btype="band", fs=fs, output="sos")
    ft = np.angle(sg.hilbert(sg.sosfiltfilt(bt, x)))
    ag = np.abs(sg.hilbert(sg.sosfiltfilt(bg, x)))
    fig = plt.figure(figsize=(10, 3.8))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.8, 1], hspace=0.15, wspace=0.3)
    sel = (t >= 2) & (t < 2.6)
    tt = (t[sel] - 2) * 1000
    ax0 = fig.add_subplot(gs[0, 0])
    ax0.plot(tt, x[sel], color=TINTA, lw=0.7)
    ax0.set_ylabel("sinal", fontsize=8)
    ax1 = fig.add_subplot(gs[1, 0], sharex=ax0)
    ax1.plot(tt, sg.sosfiltfilt(bt, x)[sel], color=COR["theta"], lw=1.4)
    ax1.set_ylabel("teta\n4–8 Hz", fontsize=8)
    ax2 = fig.add_subplot(gs[2, 0], sharex=ax0)
    ax2.plot(tt, sg.sosfiltfilt(bg, x)[sel], color=COR["gamma"], lw=0.7)
    ax2.plot(tt, ag[sel], color=COR["gamma"], lw=1.6)
    ax2.set_ylabel("gama\n45–75 Hz", fontsize=8)
    ax2.set_xlabel("tempo (ms)")
    for a in (ax0, ax1):
        plt.setp(a.get_xticklabels(), visible=False)
    for a in (ax0, ax1, ax2):
        a.set_yticks([])
    ax0.set_title("O envelope do gama cresce nos picos do teta", loc="left", fontsize=9)
    letra(ax0, "A")
    axh = fig.add_subplot(gs[:, 1])
    bins = np.linspace(-np.pi, np.pi, 19)
    idx = np.digitize(ft, bins) - 1
    amp = np.array([ag[idx == k].mean() for k in range(18)])
    p = amp / amp.sum()
    mi = (np.log(18) + (p * np.log(p)).sum()) / np.log(18)
    centros = np.rad2deg((bins[:-1] + bins[1:]) / 2)
    axh.bar(np.r_[centros, centros + 360], np.r_[p, p], width=18, color=COR["gamma"], alpha=0.8)
    for xv in (0, 360):
        axh.axvline(xv, color=COR["theta"], lw=1, ls="--")
    axh.text(10, p.max() * 1.04, "pico do teta", fontsize=7, color=COR["theta"])
    axh.set_ylim(0, p.max() * 1.15)
    axh.set_xticks([-180, 0, 180, 360, 540])
    axh.set_xlabel("fase do teta (graus)")
    axh.set_ylabel("amplitude média do gama (fração)")
    axh.set_title(f"Histograma fase-amplitude\n(Modulation Index = {mi:.3f})".replace(".", ","), fontsize=9)
    letra(axh, "B")
    salvar(fig, "pac_teta_gama")


# =================================================== faixas de frequência
def fig_alfa_reatividade():
    """Alfa posterior: bloqueio ao abrir os olhos (traçado e espectro)."""
    from scipy import signal as sg
    fs = 250
    t = np.arange(0, 12, 1 / fs)
    rng = np.random.default_rng(21)
    fundo = 6 * ruido_rosa_local(t.size, fs, rng)
    env = np.where(t < 6, 1.0, 0.18) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.35 * t) ** 2)
    env = np.convolve(env, np.ones(int(0.25 * fs)) / int(0.25 * fs), mode="same")
    alfa = 40 * env * np.sin(2 * np.pi * 10 * t + 0.4 * np.sin(2 * np.pi * 0.2 * t))
    x = fundo + alfa
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.2), gridspec_kw=dict(width_ratios=[2, 1]))
    a1.plot(t, x, color=TINTA, lw=0.6)
    a1.axvline(6, color=INIB, lw=1.2, ls="--")
    a1.text(5.9, 70, "olhos fechados", ha="right", fontsize=8, color=COR["alpha"], fontweight="bold")
    a1.text(6.1, 70, "abre os olhos", ha="left", fontsize=8, color=INIB, fontweight="bold")
    a1.set_ylim(-80, 85)
    a1.set_xlabel("tempo (s)")
    a1.set_ylabel("O1 (µV)")
    a1.set_title("Reatividade: o alfa posterior atenua com a abertura ocular", loc="left", fontsize=9)
    letra(a1, "A")
    for sl, cor, rot in ((t < 6, COR["alpha"], "olhos fechados"), (t >= 6, INIB, "olhos abertos")):
        f, P = sg.welch(x[sl], fs, nperseg=2 * fs)
        a2.semilogy(f, P, color=cor, lw=1.6, label=rot)
    a2.axvspan(8, 13, color="#fff3e0", lw=0)
    a2.set_xlim(1, 30)
    a2.set_xlabel("frequência (Hz)")
    a2.set_ylabel("µV²/Hz")
    a2.set_title("Espectro", fontsize=9)
    a2.legend(fontsize=7.5, frameon=False)
    letra(a2, "B")
    fig.tight_layout()
    salvar(fig, "alfa_reatividade")


def ruido_rosa_local(n, fs, rng, expoente=1.0):
    f = np.fft.rfftfreq(n, 1 / fs)
    f[0] = f[1]
    esp = (rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size)) / f ** (expoente / 2)
    x = np.fft.irfft(esp, n)
    return x / x.std()


def fig_mu_ritmo():
    """Ritmo mu: forma em arco (não senoidal) e bloqueio pelo movimento contralateral."""
    from scipy import signal as sg
    fs = 250
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10.5, 3.0), gridspec_kw=dict(width_ratios=[1, 1.6, 0.9]))
    t = np.arange(0, 0.5, 1 / fs)
    w = 2 * np.pi * 10 * t
    mu = np.sin(w) - 0.45 * np.cos(2 * w) * 0 + 0.42 * np.sin(2 * w + np.pi / 2)
    mu = (mu - mu.mean()) / np.abs(mu).max()
    a1.plot(t * 1000, -mu + 1.4, color=COR["theta"], lw=1.6, label="μ (arco)")
    a1.plot(t * 1000, np.sin(w) - 1.2, color=COR["alpha"], lw=1.6, label="alfa (senoidal)")
    a1.text(250, 2.75, "μ: picos agudos de um lado,\nfase arredondada do outro", ha="center", fontsize=7, color=COR["theta"])
    a1.text(250, -2.6, "alfa: aproximadamente senoidal", ha="center", fontsize=7, color=COR["alpha"])
    a1.set_ylim(-2.9, 3.2)
    a1.set_yticks([])
    a1.set_xlabel("tempo (ms)")
    a1.set_title("Morfologia (negativo para cima)", fontsize=9)
    letra(a1, "A")
    tt = np.arange(0, 6, 1 / fs)
    rng = np.random.default_rng(4)
    w2 = 2 * np.pi * 10.5 * tt
    onda = np.sin(w2) + 0.42 * np.sin(2 * w2 + np.pi / 2)
    env = np.where((tt > 2.5) & (tt < 4.2), 0.15, 1.0)
    env = np.convolve(env, np.ones(fs // 5) / (fs // 5), mode="same")
    c3 = 30 * env * onda + 5 * ruido_rosa_local(tt.size, fs, rng)
    a2.plot(tt, c3, color=TINTA, lw=0.6)
    a2.axvspan(2.5, 4.2, color="#e3f2fd", lw=0)
    a2.text(3.35, 52, "fecha a mão direita", ha="center", fontsize=7.5, color=FONTE, fontweight="bold")
    a2.set_ylim(-60, 62)
    a2.set_xlabel("tempo (s)")
    a2.set_ylabel("C3 (µV)")
    a2.set_title("Bloqueio pelo movimento contralateral (ERD)", fontsize=9)
    letra(a2, "B")
    f, P = sg.welch(30 * onda + 5 * ruido_rosa_local(tt.size, fs, rng), fs, nperseg=2 * fs)
    a3.semilogy(f, P, color=COR["theta"], lw=1.5)
    a3.set_xlim(1, 35)
    for fx, rot in ((10.5, "10,5 Hz"), (21, "harmônico\n21 Hz")):
        a3.annotate(rot, xy=(fx, P[np.argmin(abs(f - fx))]), xytext=(fx + 4, P[np.argmin(abs(f - fx))] / 3),
                    fontsize=6.8, arrowprops=dict(arrowstyle="-", color=SUAVE, lw=0.7))
    a3.set_xlabel("frequência (Hz)")
    a3.set_title("Espectro do μ", fontsize=9)
    letra(a3, "C")
    fig.tight_layout()
    salvar(fig, "mu_ritmo")


def fig_hfo():
    """Oscilações de alta frequência: ripple (80–250 Hz) e fast ripple (250–500 Hz)."""
    from scipy import signal as sg
    fs = 2000
    t = np.arange(-0.15, 0.15, 1 / fs)
    rng = np.random.default_rng(8)
    fig, axs = plt.subplots(2, 2, figsize=(9.4, 3.8), sharex=True)
    casos = [("Ripple (~120 Hz): fisiológico ou patológico", 120, (80, 250), COR["azul"]),
             ("Fast ripple (~350 Hz): marcador de tecido epileptogênico", 350, (250, 500), INIB)]
    for col, (tit, f0, banda, cor) in enumerate(casos):
        env = np.exp(-(t / 0.012) ** 2)
        x = 40 * ruido_rosa_local(t.size, fs, rng, expoente=2.0) + 1.0 * rng.standard_normal(t.size) \
            + (32 if f0 < 250 else 14) * env * np.sin(2 * np.pi * f0 * t)
        x += 60 * np.exp(-((t + 0.02) / 0.05) ** 2) * (col == 0)
        sos = sg.butter(4, banda, btype="band", fs=fs, output="sos")
        xf = sg.sosfiltfilt(sos, x)
        axs[0, col].plot(t * 1000, x, color=TINTA, lw=0.7)
        axs[0, col].set_title(tit, fontsize=8.5, loc="left")
        axs[1, col].plot(t * 1000, xf, color=cor, lw=0.8)
        axs[1, col].set_xlabel("tempo (ms)")
        axs[0, col].set_yticks([])
        axs[1, col].set_yticks([])
    axs[0, 0].set_ylabel("bruto\n(intracraniano)")
    axs[1, 0].set_ylabel("filtrado\nna banda")
    fig.suptitle("HFOs ficam escondidos no sinal bruto e aparecem após filtragem (fs = 2 kHz)", fontsize=9, y=1.0)
    fig.tight_layout()
    salvar(fig, "hfo")


# ================================================================= sono
def fig_interruptor_sono():
    """Interruptor sono-vigília (flip-flop): sistemas de alerta × VLPO, estabilizado pela orexina."""
    fig, ax = tela((10.4, 5.4), (0, 14.0), (0, 7.4))
    VERDE, ROXO = "#00897b", "#6a1b9a"
    # grupo de vigília
    caixa(ax, 0.2, 2.3, 6.6, 3.3, "", cor="#f1f8e9", borda=VERDE, lw=1.2, raio=0.2)
    ax.text(3.5, 5.3, "Sistemas promotores de vigília", ha="center", fontsize=8.5, fontweight="bold", color=VERDE)
    nucleos = [(0.4, 3.95, "Locus coeruleus\n(noradrenalina)"), (2.55, 3.95, "Rafe dorsal\n(serotonina)"),
               (4.7, 3.95, "Tuberomamilar\n(histamina)"),
               (0.4, 2.5, "PPT/LDT\n(acetilcolina)"), (2.55, 2.5, "Prosencéfalo basal\n(ACh, GABA)")]
    for x, y, txt in nucleos:
        caixa(ax, x, y, 1.95, 1.05, txt, cor="white", borda=VERDE, fs=6.8)
    ax.text(5.68, 3.02, "monoaminas (acima)\nacetilcolina (abaixo)", ha="center", va="center",
            fontsize=6.2, color=SUAVE)
    # orexina
    caixa(ax, 1.4, 6.25, 4.2, 0.9, "Hipotálamo lateral (orexina)", cor="#fff3e0", borda="#ef6c00", fs=7.8, peso="bold")
    seta(ax, (3.5, 6.22), (3.5, 5.65), cor="#ef6c00", lw=1.6, ms=10)
    ax.text(3.65, 5.9, "excita e estabiliza", fontsize=6.8, color="#ef6c00", va="center")
    # VLPO
    caixa(ax, 10.0, 3.25, 3.6, 1.4, "VLPO / MnPO\n(GABA, galanina)", cor="#f3e5f5", borda=ROXO, fs=8, peso="bold")
    inib = "-[,widthB=0.45,lengthB=0"
    seta(ax, (9.95, 4.35), (6.88, 4.35), cor=INIB, lw=1.8, estilo=inib, ms=10)
    seta(ax, (6.88, 3.55), (9.95, 3.55), cor=INIB, lw=1.8, estilo=inib, ms=10)
    ax.text(8.4, 4.45, "VLPO inibe", ha="center", va="bottom", fontsize=7, color=INIB)
    ax.text(8.4, 3.45, "monoaminas\ninibem o VLPO", ha="center", va="top", fontsize=7, color=INIB)
    ax.text(8.4, 2.35, "inibição mútua: só um lado\nfica ativo, e a transição é rápida", ha="center", va="top",
            fontsize=6.6, color=TINTA, style="italic")
    # entradas do VLPO
    caixa(ax, 10.0, 5.9, 3.6, 1.0, "adenosina (processo S)\nrelógio circadiano (processo C)", cor="white",
          borda=SUAVE, fs=6.8, cor_texto=TINTA)
    seta(ax, (11.8, 5.88), (11.8, 4.7), cor=SUAVE, lw=1.3, ms=9, ls="--")
    # saídas
    caixa(ax, 0.2, 0.25, 6.6, 1.25, "Tálamo e córtex despolarizados\n→ EEG dessincronizado (vigília)",
          cor="#e8f5e9", borda=VERDE, fs=7.8)
    seta(ax, (3.5, 2.27), (3.5, 1.55), cor=VERDE, lw=1.8, ms=11)
    caixa(ax, 9.6, 0.25, 4.4, 1.25, "Sono NREM\n→ fusos, delta, oscilação lenta", cor="#f3e5f5", borda=ROXO, fs=7.8)
    seta(ax, (11.8, 3.2), (11.8, 1.55), cor=ROXO, lw=1.8, ms=11)
    salvar(fig, "interruptor_sono")


def _ruido_espectro(n, fs, rng, forma):
    """Ruído gaussiano com densidade espectral |forma(f)|² (normalizado para dp 1)."""
    f = np.fft.rfftfreq(n, 1 / fs)
    f[0] = f[1]
    esp = (rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size)) * np.sqrt(forma(f))
    x = np.fft.irfft(esp, n)
    return x / x.std()


def _borbely(dias=4.0, dt=1 / 60, acordado_extra=None):
    """Modelo de dois processos (Daan, Beersma e Borbély, 1984).

    S sobe na vigília para 1 com τ = 18,2 h e cai no sono para 0 com τ = 4,2 h.
    Os limiares superior (H) e inferior (L) são modulados pelo processo C
    (senoide de 24 h): dorme-se quando S atinge H e acorda-se quando cai até L.
    `acordado_extra`: intervalo (h0, h1) em que a pessoa é mantida acordada.
    """
    t = np.arange(0, 24 * dias, dt)
    # fase de C escolhida para dormir ~23 h e acordar ~7 h (t = 0 é 7 h da manhã)
    c = np.cos(2 * np.pi * (t + 7 - 16.0) / 24)
    H = 0.62 + 0.10 * c
    L = 0.17 + 0.10 * c
    S = np.empty_like(t)
    dorme = np.zeros(t.size, bool)
    s, sono = 0.22, False
    for k, tk in enumerate(t):
        forcado = acordado_extra is not None and acordado_extra[0] <= tk < acordado_extra[1]
        if sono:
            s = s * np.exp(-dt / 4.2)
            if s <= L[k]:
                sono = False
        else:
            s = 1 - (1 - s) * np.exp(-dt / 18.2)
            if s >= H[k] and not forcado:
                sono = True
        S[k], dorme[k] = s, sono
    return t, S, H, L, dorme


def fig_dois_processos():
    """Modelo de dois processos: pressão homeostática (S) e limiares circadianos (C)."""
    fig, axs = plt.subplots(2, 1, figsize=(9.6, 5.0), sharex=True)
    casos = [(None, "Noites normais: dorme quando S toca o limiar superior e acorda quando cai até o inferior"),
             ((12.0, 40.0), "Privação: uma noite em claro leva S mais alto, e o sono de recuperação começa com mais ondas lentas")]
    for ax, (extra, tit), rot in zip(axs, casos, "AB"):
        t, S, H, L, dorme = _borbely(acordado_extra=extra)
        ax.fill_between(t, 0, 1, where=dorme, color="#e8eaf6", lw=0, step="mid")
        ax.plot(t, H, color=COR["alpha"], lw=1.1, ls="--")
        ax.plot(t, L, color=COR["alpha"], lw=1.1, ls="--")
        ax.plot(t, S, color=EXC, lw=1.8)
        if extra:
            ax.axvspan(*extra, color="#fbe9e7", lw=0, zorder=0)
            ax.text(np.mean(extra), 0.97, "mantido acordado", ha="center", va="top", fontsize=7.5, color="#e64a19")
            k = np.argmax(t >= extra[1])
            ax.annotate("S máximo → mais SWA\nno sono de recuperação", xy=(t[k], S[k]), xytext=(t[k] + 6, 0.93),
                        fontsize=7, va="top", color=EXC, arrowprops=dict(arrowstyle="-", color=SUAVE, lw=0.7))
        ax.set_ylim(0, 1)
        ax.set_ylabel("pressão de sono (u.a.)")
        ax.set_title(tit, loc="left", fontsize=8.5)
        letra(ax, rot)
    axs[0].text(1.0, 0.95, "S (homeostático,\nadenosina)", va="top", color=EXC, fontsize=7.5, fontweight="bold")
    axs[0].text(52, 0.75, "limiares modulados\npelo processo C (circadiano)", color=COR["alpha"], fontsize=7.5)
    axs[0].text(20.0, 0.95, "sono", ha="center", va="top", fontsize=7.5, color=SUAVE)
    horas = np.arange(0, 97, 12)
    axs[1].set_xticks(horas)
    axs[1].set_xticklabels([f"{(h + 7) % 24:02d}h" for h in horas])
    axs[1].set_xlabel("hora do dia (4 dias)")
    axs[1].set_xlim(0, 96)
    fig.tight_layout()
    salvar(fig, "dois_processos")


def fig_psg_estagios():
    """Trechos sintéticos de polissonografia (EEG, EOG, EMG) por estágio AASM."""
    from scipy import signal as sg
    fs, dur = 200, 10.0
    t = np.arange(0, dur, 1 / fs)
    n = t.size
    rng = np.random.default_rng(5)
    g = lambda c, s: np.exp(-((t - c) / s) ** 2)  # noqa: E731
    emg_b = sg.butter(4, [20, 90], btype="band", fs=fs, output="sos")
    emg = lambda a: a * sg.sosfiltfilt(emg_b, rng.standard_normal(n))  # noqa: E731
    fundo = lambda a, e=1.0: a * ruido_rosa_local(n, fs, rng, e)  # noqa: E731

    def teta(a):
        return a * _ruido_espectro(n, fs, rng, lambda f: np.exp(-((f - 5.5) / 1.5) ** 2) + 0.15 / f)

    # vigília (olhos fechados): alfa occipital, piscadas raras, EMG alto
    w_eeg = fundo(6) + 22 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.3 * t)) * np.sin(2 * np.pi * 10 * t)
    w_eog = fundo(4, 1.5) + 60 * g(3.2, 0.12) + 55 * g(7.6, 0.12)
    # N1: teta de baixa amplitude, onda do vértex, movimentos oculares lentos
    n1_eeg = teta(12) + fundo(4) - 55 * g(6.0, 0.07) + 20 * g(6.18, 0.1)
    n1_eog = fundo(4, 1.5) + 70 * np.sin(2 * np.pi * 0.25 * t + 0.6)
    # N2: fusos e complexo K
    n2_eeg = teta(10) + fundo(4)
    for c in (2.3, 7.8):
        n2_eeg += 32 * g(c, 0.35) * np.sin(2 * np.pi * 13 * t)
    n2_eeg += -95 * g(5.0, 0.13) + 45 * g(5.45, 0.22)
    n2_eog = fundo(4, 1.5) - 20 * g(5.0, 0.13)
    # N3: ondas lentas > 75 µV (aparecem também no EOG frontal)
    lenta = _ruido_espectro(n, fs, rng, lambda f: np.exp(-((f - 1.0) / 0.45) ** 2) + 0.01 / f)
    n3_eeg = 38 * lenta + fundo(6)
    n3_eog = 18 * lenta + fundo(4, 1.5)
    # REM: baixa voltagem, dentes de serra, movimentos oculares rápidos, atonia
    r_eeg = teta(10) + fundo(5)
    serra = sg.sawtooth(2 * np.pi * 3.5 * t, width=0.85)
    r_eeg += 22 * (g(3.0, 0.5) + g(3.6, 0.3)) * serra
    r_eog = fundo(4, 1.5)
    for c, a in ((3.9, 90), (4.4, -75), (4.75, 80), (7.2, -85), (7.5, 70)):
        r_eog += a * (np.tanh((t - c) / 0.03) + 1) / 2 * np.exp(-np.clip(t - c, 0, None) / 0.6)
    estagios = [
        ("W", "vigília, olhos fechados", COR["alpha"], w_eeg, w_eog, emg(14)),
        ("N1", "sonolência", COR["theta"], n1_eeg, n1_eog, emg(8)),
        ("N2", "sono leve", COR["delta"], n2_eeg, n2_eog, emg(5)),
        ("N3", "sono de ondas lentas", "#283593", n3_eeg, n3_eog, emg(3.5)),
        ("R", "sono REM", COR["beta"], r_eeg, r_eog,
         emg(1.2) + emg(9) * (g(6.0, 0.08) > 0.2)),
    ]
    fig, axs = plt.subplots(3, 5, figsize=(11.5, 4.8), sharex=True, sharey="row",
                            gridspec_kw=dict(height_ratios=[1.6, 1.2, 0.7], hspace=0.08, wspace=0.05))
    lim = [(-130, 130), (-110, 110), (-45, 45)]
    canais = ["EEG\nC4-M1", "EOG\nE1-M2", "EMG\nqueixo"]
    marcas = {
        "N1": [(0, 6.0, -75, "onda do\nvértex"), (1, 2.6, 85, "movimento\nocular lento")],
        "N2": [(0, 2.3, 62, "fuso"), (0, 5.15, -112, "complexo K")],
        "N3": [(0, 5.0, 122, "ondas lentas > 75 µV")],
        "R": [(0, 3.3, 55, "dentes de serra"), (1, 4.4, 95, "REMs"), (2, 6.0, 38, "abalo")],
        "W": [(0, 5.0, 70, "alfa 10 Hz"), (1, 3.2, 90, "piscada")],
    }
    for j, (nome, desc, cor, eeg, eog, m) in enumerate(estagios):
        for i, x in enumerate((eeg, eog, m)):
            a = axs[i, j]
            a.plot(t, x, color=cor if i == 0 else TINTA, lw=0.55)
            a.set_ylim(*lim[i])
            a.set_yticks([])
            for lado in ("left", "bottom"):
                a.spines[lado].set_visible(False)
            a.tick_params(bottom=False, labelbottom=False)
        axs[0, j].set_title(f"{nome}", fontsize=10, fontweight="bold", color=cor, pad=12)
        axs[0, j].text(0.5, 1.02, desc, transform=axs[0, j].transAxes, ha="center", fontsize=7, color=SUAVE)
        for i, x0, y0, txt in marcas.get(nome, []):
            axs[i, j].text(x0, y0, txt, ha="center", va="center", fontsize=6.5, color=TINTA,
                           bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.5))
    for i, c in enumerate(canais):
        axs[i, 0].set_ylabel(c, fontsize=7.5, rotation=0, ha="right", va="center", labelpad=8)
    # barras de escala
    a = axs[0, 0]
    a.plot([0.2, 0.2], [-100, -50], color=TINTA, lw=1.2)
    a.plot([0.2, 1.2], [-100, -100], color=TINTA, lw=1.2)
    a.text(0.35, -75, "50 µV", fontsize=6.5, va="center")
    a.text(0.7, -108, "1 s", fontsize=6.5, ha="center", va="top")
    salvar(fig, "psg_estagios")


def fig_oscilacao_lenta():
    """Oscilação lenta: estados up/down do neurônio, EEG de superfície e fusos aninhados."""
    from scipy import signal as sg
    fs = 1000
    t = np.arange(0, 6, 1 / fs)
    rng = np.random.default_rng(3)
    # alternância up/down (~0,8 Hz): durações sorteadas
    up = np.zeros(t.size, bool)
    s, inicio_up = 0.15, []
    while s < t[-1]:
        d_down, d_up = rng.uniform(0.3, 0.5), rng.uniform(0.6, 0.9)
        a, b = s + d_down, s + d_down + d_up
        up[(t >= a) & (t < b)] = True
        inicio_up.append(a)
        s = b
    suave = np.convolve(up.astype(float), np.ones(40) / 40, mode="same")
    vm = -76 + 14 * suave + 1.2 * ruido_rosa_local(t.size, fs, rng) * suave
    taxa = 25 * up
    picos = np.where(rng.random(t.size) < taxa / fs)[0]
    for k in picos:
        vm[k:k + 2] = 20
    # EEG de superfície: negativo no estado down (silêncio), positivo no up (convenção: positivo para cima)
    lento = sg.sosfiltfilt(sg.butter(2, 1.5, fs=fs, output="sos"), suave - suave.mean())
    eeg = 110 * lento + 6 * ruido_rosa_local(t.size, fs, rng)
    fuso = np.zeros_like(t)
    for a in inicio_up:
        c = a + 0.25
        fuso += np.exp(-((t - c) / 0.22) ** 2) * np.sin(2 * np.pi * 13 * (t - c))
    eeg += 14 * fuso
    sos = sg.butter(4, [11, 16], btype="band", fs=fs, output="sos")
    sigma = sg.sosfiltfilt(sos, eeg)
    fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(9.4, 5.2), sharex=True,
                                     gridspec_kw=dict(height_ratios=[1.3, 1.1, 0.8], hspace=0.32))
    for ax in (a1, a2, a3):
        borda = np.flatnonzero(np.diff(up.astype(int)))
        lims = np.r_[0, borda, t.size - 1]
        for i in range(len(lims) - 1):
            if not up[lims[i] + 1]:
                ax.axvspan(t[lims[i]], t[lims[i + 1]], color="#eceff1", lw=0, zorder=0)
    a1.plot(t, vm, color=EXC, lw=0.7)
    a1.set_ylim(-82, 25)
    a1.set_ylabel("Vm (mV)\npiramidal")
    a1.set_title("Neurônio cortical: estados up (despolarizado, dispara) e down (hiperpolarizado, silêncio)",
                 loc="left", fontsize=8.5)
    a1.text(inicio_up[1] - 0.2, -80, "down", ha="center", fontsize=7, color=SUAVE)
    a1.text(inicio_up[1] + 0.35, -71, "up", ha="center", fontsize=7, color=EXC, fontweight="bold")
    letra(a1, "A")
    a2.plot(t, eeg, color=TINTA, lw=0.7)
    a2.set_ylabel("EEG (µV)\nsuperfície")
    a2.set_title("EEG: o estado down aparece como onda negativa (como no complexo K); o up, positiva",
                 loc="left", fontsize=8.5)
    letra(a2, "B")
    a3.plot(t, sigma, color=COR["alpha"], lw=0.8)
    a3.set_ylabel("11–16 Hz")
    a3.set_xlabel("tempo (s)")
    a3.set_title("Fusos aninhados: surgem logo após a transição down → up", loc="left", fontsize=8.5)
    letra(a3, "C")
    for ax in (a2, a3):
        ax.set_yticks([])
    a3.set_xlim(0, 6)
    salvar(fig, "oscilacao_lenta")


def fig_anestesia_espectros():
    """Assinaturas espectrais da anestesia geral (sintéticas, segundo Purdon et al., 2015)."""
    from scipy import signal as sg
    fs = 100
    rng = np.random.default_rng(9)

    def pico(f, f0, larg, a):
        return a * np.exp(-((f - f0) / larg) ** 2)

    def espectro(estado, f):
        ap = 1 / f ** 1.6
        if estado == "acordado":
            return ap + pico(f, 20, 6, 0.004) + pico(f, 35, 10, 0.0012)
        if estado == "excitação":
            return ap + pico(f, 17, 5, 0.03)
        if estado == "propofol":
            return 4 * ap + pico(f, 0.8, 0.5, 6) + pico(f, 10.5, 1.8, 0.25)
        if estado == "cetamina":
            return ap + pico(f, 33, 8, 0.012) + pico(f, 4.5, 2, 0.02)
        if estado == "dexmedetomidina":
            return 3 * ap + pico(f, 0.9, 0.6, 4) + pico(f, 13, 1.3, 0.12)
        if estado == "sevoflurano":
            return 4 * ap + pico(f, 0.8, 0.5, 6) + pico(f, 10, 1.8, 0.22) + pico(f, 6, 1.0, 0.15)
        raise ValueError(estado)

    # linha do tempo de indução e emergência com propofol (minutos)
    roteiro = [("acordado", 0, 6), ("excitação", 6, 9), ("propofol", 9, 22), ("surto", 22, 27),
               ("propofol", 27, 34), ("excitação", 34, 37), ("acordado", 37, 42)]
    seg = 4.0
    pedacos = []
    for estado, m0, m1 in roteiro:
        nseg = int((m1 - m0) * 60 / seg)
        for _ in range(nseg):
            n = int(seg * fs)
            if estado == "surto":
                x = 2.2 * _ruido_espectro(n, fs, rng, lambda f: espectro("propofol", f))
                env = np.zeros(n)
                k = rng.integers(0, n // 2)
                env[k:k + int(rng.uniform(0.8, 1.6) * fs)] = 1
                x = x * np.convolve(env, np.ones(10) / 10, mode="same") + 0.03 * rng.standard_normal(n)
            else:
                ganho = {"acordado": 0.6, "excitação": 0.9, "propofol": 2.2}[estado]
                x = ganho * _ruido_espectro(n, fs, rng, lambda f, e=estado: espectro(e, f))
            pedacos.append(x)
    x = np.concatenate(pedacos) * 20
    f, tt, Sxx = sg.spectrogram(x, fs, nperseg=4 * fs, noverlap=3 * fs)
    Sxx = np.apply_along_axis(lambda v: np.convolve(v, np.ones(9) / 9, mode="same"), 1, Sxx)
    fig = plt.figure(figsize=(10.4, 4.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.75, 1], wspace=0.38)
    a1 = fig.add_subplot(gs[0])
    a2 = fig.add_subplot(gs[1])
    m = f <= 40
    db = 10 * np.log10(Sxx[m] + 1e-6)
    im = a1.pcolormesh(tt / 60, f[m], db, shading="auto", cmap="magma",
                       vmin=np.percentile(db, 10), vmax=np.percentile(db, 99.7), rasterized=True)
    for estado, m0, m1 in roteiro:
        rot = {"acordado": "acordado", "excitação": "β", "propofol": "alfa + lenta",
               "surto": "surto-\nsupressão"}[estado]
        a1.text((m0 + m1) / 2, 41, rot, ha="center", va="bottom", fontsize=6.6, color=TINTA)
        a1.axvline(m0, color="white", lw=0.6, ls=":")
    a1.set_xlabel("tempo (min)")
    a1.set_ylabel("frequência (Hz) · Fz")
    a1.set_ylim(0, 40)
    a1.set_title("Indução e emergência com propofol", loc="left", fontsize=9, pad=26)
    cb = fig.colorbar(im, ax=a1, pad=0.01, fraction=0.04)
    cb.set_label("potência (dB)", fontsize=7)
    letra(a1, "A", y=1.13)
    fq = np.linspace(0.3, 45, 400)
    for estado, cor in (("acordado", COR["cinza"]), ("propofol", COR["alpha"]), ("sevoflurano", COR["gamma"]),
                        ("dexmedetomidina", COR["delta"]), ("cetamina", COR["beta"])):
        a2.semilogy(fq, espectro(estado, fq), color=cor, lw=1.6, label=estado)
    a2.set_xlabel("frequência (Hz)")
    a2.set_ylabel("potência (u.a.)")
    a2.set_ylim(1e-3, 30)
    a2.set_title("Espectros esquemáticos por agente", fontsize=9, pad=26, loc="left")
    a2.legend(fontsize=7, frameon=False, loc="upper right")
    letra(a2, "B", y=1.13)
    salvar(fig, "anestesia_espectros")


def fig_coma_padroes():
    """Fundo do EEG no coma pós-anóxia: de contínuo a suprimido (categorias de Westhall et al., 2016)."""
    fs, dur = 200, 20.0
    t = np.arange(0, dur, 1 / fs)
    n = t.size
    rng = np.random.default_rng(14)

    def fundo(a):
        return a * _ruido_espectro(n, fs, rng, lambda f: 1 / f ** 1.2 + 0.4 * np.exp(-((f - 6) / 3) ** 2))

    def com_surtos(base, centros, larguras, molde=None):
        env = np.zeros(n)
        x = 0.6 * rng.standard_normal(n) + 1.5 * ruido_rosa_local(n, fs, rng)
        for c, w in zip(centros, larguras):
            sel = (t >= c) & (t < c + w)
            env[sel] = 1
        env = np.convolve(env, np.ones(16) / 16, mode="same")
        if molde is None:
            return x + env * base
        for c in centros:
            k = int(c * fs)
            x[k:k + molde.size] += molde[: n - k]
        return x

    contin = fundo(18)
    descont = com_surtos(fundo(22), np.arange(0.3, 20, 2.1) + rng.uniform(0, 0.3, 10),
                         rng.uniform(1.0, 1.4, 10))
    cs = np.cumsum(rng.uniform(2.0, 4.5, 8))
    bs = com_surtos(fundo(35), cs - cs[0] + 0.5, rng.uniform(0.6, 1.2, 8))
    tm = np.arange(0, 0.9, 1 / fs)
    molde = 90 * np.exp(-((tm - 0.15) / 0.06) ** 2) - 60 * np.exp(-((tm - 0.35) / 0.1) ** 2) \
        + 25 * np.sin(2 * np.pi * 7 * tm) * np.exp(-((tm - 0.5) / 0.15) ** 2)
    bs_id = com_surtos(None, np.arange(0.6, 19.5, 3.1), [0.9] * 7, molde=molde)
    supr = 0.5 * rng.standard_normal(n) + 1.2 * ruido_rosa_local(n, fs, rng)

    def pct_supressao(x):
        """% do tempo com |x| < 10 µV numa janela móvel de 0,25 s."""
        from scipy.ndimage import maximum_filter1d
        return 100 * np.mean(maximum_filter1d(np.abs(x), int(0.25 * fs)) < 10)

    linhas = [
        ("Contínuo", "benigno", COR["theta"], contin),
        ("Descontínuo (supressão em 10–49 %)", "maligno", COR["alpha"], descont),
        ("Surto-supressão (supressão em 50–99 %)", "altamente maligno", COR["beta"], bs),
        ("Surto-supressão com surtos idênticos", "altamente maligno", COR["beta"], bs_id),
        ("Supressão (< 10 µV em todo o traçado)", "altamente maligno", COR["beta"], supr),
    ]
    fig, axs = plt.subplots(len(linhas), 1, figsize=(10, 6.0), sharex=True, gridspec_kw=dict(hspace=0.45))
    for ax, (nome, cat, cor, x) in zip(axs, linhas):
        ax.axhspan(-10, 10, color="#eceff1", lw=0, zorder=0)
        ax.plot(t, x, color=TINTA, lw=0.55)
        ax.set_ylim(-110, 110)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(f"{nome}", loc="left", fontsize=8.5, pad=2)
        ax.text(1.0, 1.02, f"{cat} · supressão ≈ {pct_supressao(x):.0f} %", transform=ax.transAxes,
                ha="right", va="bottom", fontsize=7.5, color=cor, fontweight="bold")
    a = axs[0]
    a.plot([-0.4, -0.4], [-50, 50], color=TINTA, lw=1.2, clip_on=False)
    a.text(-0.55, 0, "100 µV", rotation=90, ha="right", va="center", fontsize=6.5)
    axs[-1].text(19.8, 14, "faixa de ±10 µV", ha="right", fontsize=6.5, color=SUAVE)
    axs[-1].set_xlabel("tempo (s)")
    axs[-1].set_xlim(0, dur)
    salvar(fig, "coma_padroes")


# ================================================================== ERP
def _gauss(t, c, s, a):
    return a * np.exp(-((t - c) / s) ** 2 / 2)


def _p3(t):
    """ERP sintético de alvo em Pz (µV, positivo para cima): P1, N1, P2, N2 e P3b."""
    return (_gauss(t, .10, .015, 2.0) + _gauss(t, .17, .02, -3.5) + _gauss(t, .23, .025, 2.5)
            + _gauss(t, .28, .03, -2.0) + _gauss(t, .38, .07, 8.0))


def fig_promediacao_snr():
    """Promediação: o ERP emerge do EEG de fundo e a SNR cresce com √N."""
    fs = 250
    t = np.arange(-0.2, 0.8, 1 / fs)
    rng = np.random.default_rng(31)
    N = 400
    s = _p3(t)
    ensaios = s + 15 * np.array([ruido_rosa_local(t.size, fs, rng, 1.2) for _ in range(N)])
    fig = plt.figure(figsize=(10.2, 4.0))
    gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 1.05], wspace=0.32, hspace=0.45)
    ms = t * 1000
    a0 = fig.add_subplot(gs[:, 0])
    for k in range(6):
        a0.plot(ms, ensaios[k] - 45 * k, color=TINTA, lw=0.6)
    a0.set_yticks([])
    a0.spines["left"].set_visible(False)
    a0.axvline(0, color=INIB, lw=0.8, ls="--")
    a0.set_title("Ensaios isolados (Pz)", fontsize=9, loc="left")
    a0.set_xlabel("tempo (ms)")
    a0.plot([700, 700], [-250, -200], color=TINTA, lw=1.2)
    a0.text(690, -225, "50 µV", ha="right", va="center", fontsize=6.5)
    letra(a0, "A")
    pos = [(0, 1), (1, 1)]
    axm = [fig.add_subplot(gs[r, c]) for r, c in pos]
    for a, grupo in zip(axm, ((1, 10), (40, 160))):
        for n, cor in zip(grupo, (SUAVE, COR["beta"]) if grupo[0] == 1 else (COR["alpha"], EXC)):
            a.plot(ms, ensaios[:n].mean(0), color=cor, lw=1.1 if n < 100 else 1.6, label=f"N = {n}")
        a.plot(ms, s, color=TINTA, lw=0.8, ls=":")
        a.axvline(0, color=INIB, lw=0.8, ls="--")
        a.legend(fontsize=7, frameon=False, loc="upper left")
        a.set_ylabel("µV")
    axm[0].set_title("Médias de N ensaios", fontsize=9, loc="left")
    axm[0].tick_params(labelbottom=False)
    axm[1].set_xlabel("tempo (ms)")
    axm[1].set_ylim(-8, 12)
    letra(axm[0], "B")
    # SNR medida: pico do sinal / RMS do ruído residual na média, com 200 repetições
    # independentes (ruído novo a cada repetição) para cada N
    a3 = fig.add_subplot(gs[:, 2])
    ns = np.array([1, 2, 4, 8, 16, 32, 64, 128, 256])
    snr = []
    for n in ns:
        var = []
        for _ in range(200):
            ruido = 15 * np.array([ruido_rosa_local(t.size, fs, rng, 1.2) for _ in range(n)]).mean(0)
            var.append(ruido.var())
        snr.append(s.max() / np.sqrt(np.mean(var)))
    snr = np.array(snr)
    a3.loglog(ns, snr, "o", color=EXC, ms=5, label="simulação")
    a3.loglog(ns, snr[0] * np.sqrt(ns), color=COR["alpha"], lw=1.4, label="SNR₁ · √N")
    a3.set_xlabel("número de ensaios N")
    a3.set_ylabel("SNR (pico do P3 / RMS do ruído)")
    a3.set_title("A SNR cresce com √N", fontsize=9, loc="left")
    from matplotlib.ticker import NullFormatter, ScalarFormatter
    a3.yaxis.set_major_formatter(ScalarFormatter())
    a3.yaxis.set_minor_formatter(NullFormatter())
    a3.set_yticks([0.5, 1, 2, 4, 8])
    a3.set_yticklabels(["0,5", "1", "2", "4", "8"])
    a3.legend(fontsize=7.5, frameon=False)
    letra(a3, "C")
    salvar(fig, "promediacao_snr")
    return snr


def fig_erp_limitacoes():
    """Limites da média: jitter de latência e atividade induzida (não fase-travada)."""
    from scipy import signal as sg
    fs = 250
    t = np.arange(-0.8, 1.4, 1 / fs)
    ms = t * 1000
    rng = np.random.default_rng(12)
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.2), gridspec_kw=dict(wspace=0.35))
    # A: jitter
    a = axs[0]
    for dp, cor in ((0, TINTA), (0.03, COR["alpha"]), (0.08, COR["beta"])):
        lat = 0.38 + dp * rng.standard_normal(500)
        m = np.mean([_gauss(t, c, .05, 8.0) for c in lat], axis=0)
        a.plot(ms, m, color=cor, lw=1.6, label="sem jitter" if dp == 0 else f"jitter dp = {dp * 1000:.0f} ms")
    a.set_xlim(-100, 900)
    a.set_xlabel("tempo (ms)")
    a.set_ylabel("média (µV)")
    a.set_ylim(-0.3, 9.5)
    a.set_title("Jitter de latência achata e alarga", fontsize=9, loc="left")
    a.legend(fontsize=7, frameon=False)
    letra(a, "A")
    # B e C: atividade evocada (fase-travada) × induzida (ERD alfa não fase-travada)
    N = 300
    tr = []
    for _ in range(N):
        x = 4 * ruido_rosa_local(t.size, fs, rng, 1.0)
        x += _gauss(t, 0.1, 0.025, 9.0) - _gauss(t, 0.17, 0.03, 8.0)
        env = 1 - 0.55 * np.clip((t - 0.2) / 0.15, 0, 1) * np.clip((0.8 - t) / 0.15, 0, 1)
        x += 9 * env * np.sin(2 * np.pi * 10 * t + rng.uniform(0, 2 * np.pi))
        tr.append(x)
    tr = np.array(tr)
    b = axs[1]
    for k in range(3):
        b.plot(ms, tr[k] + 40 * (k + 1), color=SUAVE, lw=0.5)
    b.plot(ms, tr.mean(0), color=EXC, lw=1.6)
    b.text(950, 12, "média de 300: só o evocado", fontsize=7, color=EXC, ha="right", va="bottom")
    b.set_xlim(-350, 950)
    b.axvline(0, color=INIB, lw=0.8, ls="--")
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_xlabel("tempo (ms)")
    b.set_title("A média cancela o induzido", fontsize=9, loc="left")
    letra(b, "B")
    c = axs[2]
    sos = sg.butter(4, [8, 12], btype="band", fs=fs, output="sos")
    pot_ensaios = (np.abs(sg.hilbert(sg.sosfiltfilt(sos, tr, axis=1), axis=1)) ** 2).mean(0)
    pot_media = np.abs(sg.hilbert(sg.sosfiltfilt(sos, tr.mean(0)))) ** 2
    ref = pot_ensaios[(t > -0.35) & (t < -0.05)].mean()
    c.plot(ms, 100 * (pot_ensaios / ref - 1), color=COR["alpha"], lw=1.6, label="potência por ensaio, depois média")
    c.plot(ms, 100 * (pot_media / ref - 1), color=EXC, lw=1.4, ls="--", label="potência da média (ERP)")
    c.axhline(0, color=SUAVE, lw=0.6)
    c.axvline(0, color=INIB, lw=0.8, ls="--")
    c.set_xlim(-350, 950)
    c.set_xlabel("tempo (ms)")
    c.set_ylabel("alfa 8–12 Hz (% vs. baseline)")
    c.set_title("ERD só aparece na potência por ensaio", fontsize=9, loc="left")
    c.legend(fontsize=6.8, frameon=False, loc="upper right")
    c.set_ylim(-105, 60)
    letra(c, "C")
    salvar(fig, "erp_limitacoes")


def fig_componentes_sobrepostos():
    """Picos ≠ componentes: a forma observada é a soma de componentes latentes sobrepostos."""
    t = np.arange(0, 0.8, 0.002)
    ms = t * 1000
    c1 = _gauss(t, 0.20, 0.035, 4.0)
    c2 = _gauss(t, 0.30, 0.06, -5.0)
    c3a, c3b = _gauss(t, 0.42, 0.09, 6.0), _gauss(t, 0.42, 0.09, 10.0)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.2), sharey=True, gridspec_kw=dict(wspace=0.12))
    for a, c3, tit in ((a1, c3a, "Condição 1"), (a2, c3b, "Condição 2: só o componente 3 aumenta")):
        for c, cor, nome in ((c1, COR["theta"], "1"), (c2, COR["delta"], "2"), (c3, COR["gamma"], "3")):
            a.fill_between(ms, c, color=cor, alpha=0.18, lw=0)
            a.plot(ms, c, color=cor, lw=1.0, ls="--")
            k = np.argmax(np.abs(c))
            a.text(ms[k], c[k] + (0.6 if c[k] > 0 else -1.2), f"comp. {nome}\n{ms[k]:.0f} ms",
                   ha="center", fontsize=6.5, color=cor)
        soma = c1 + c2 + c3
        a.plot(ms, soma, color=TINTA, lw=2.0)
        kp = np.argmax(soma)
        kn = np.argmin(soma[: int(0.4 / 0.002)])
        a.plot(ms[[kp, kn]], soma[[kp, kn]], "o", color=TINTA, ms=4)
        a.annotate(f"pico positivo\n{ms[kp]:.0f} ms", xy=(ms[kp], soma[kp]), xytext=(ms[kp] + 120, soma[kp] + 1.5),
                   fontsize=7, arrowprops=dict(arrowstyle="-", color=SUAVE, lw=0.7))
        a.annotate(f"pico negativo\n{ms[kn]:.0f} ms", xy=(ms[kn], soma[kn]), xytext=(ms[kn] - 230, soma[kn] - 3.6),
                   fontsize=7, arrowprops=dict(arrowstyle="-", color=SUAVE, lw=0.7))
        a.axhline(0, color=SUAVE, lw=0.6)
        a.set_title(tit, fontsize=9, loc="left")
        a.set_xlabel("tempo (ms)")
    a1.set_ylabel("µV")
    a1.set_ylim(-8, 13)
    a1.text(780, 11.5, "linha cheia: ERP registrado\ntracejado: componentes", fontsize=7, ha="right", va="top", color=TINTA)
    salvar(fig, "componentes_sobrepostos")


def fig_pe_sensoriais():
    """Formas esquemáticas dos potenciais evocados sensoriais clínicos (latências da tabela)."""
    fig, axs = plt.subplots(1, 3, figsize=(10.6, 3.2), gridspec_kw=dict(wspace=0.28))
    # VEP de reversão de padrão (Oz): N75, P100, N135 (positivo para cima)
    t = np.linspace(0, 300, 1500)
    def vep(atraso=0.0, ganho=1.0):
        tt = t - atraso
        return ganho * (_gauss(tt, 75, 9, -4.0) + _gauss(tt, 100, 10, 9.0) + _gauss(tt, 140, 16, -6.0))
    a = axs[0]
    a.plot(t, vep(), color=EXC, lw=1.8, label="normal")
    a.plot(t, vep(28, 0.8), color=INIB, lw=1.5, ls="--", label="neurite óptica")
    for nome, x, y in (("N75", 75, -5.2), ("P100", 100, 9.8), ("N135", 140, -7.2)):
        a.text(x, y, nome, ha="center", fontsize=7, fontweight="bold", color=EXC)
    a.text(128, 7.6, "P100 a ~128 ms", fontsize=6.8, color=INIB)
    a.set_xlabel("tempo (ms)")
    a.set_ylabel("Oz (µV)")
    a.set_title("VEP de reversão de padrão", fontsize=9, loc="left")
    a.legend(fontsize=7, frameon=False, loc="lower right")
    a.set_ylim(-9, 12)
    letra(a, "A")
    # BAEP: ondas I–V em 10 ms (vértex positivo para cima)
    t = np.linspace(0, 10, 2000)
    lat = {"I": 1.7, "II": 2.8, "III": 3.9, "IV": 5.0, "V": 5.7}
    amp = {"I": 0.30, "II": 0.15, "III": 0.28, "IV": 0.22, "V": 0.42}
    b = axs[1]
    x = sum(_gauss(t, lat[k], 0.17, amp[k]) for k in lat) - _gauss(t, 6.6, 0.45, 0.25)
    b.plot(t, x, color=COR["gamma"], lw=1.6)
    for k in ("I", "III", "V"):
        b.text(lat[k], amp[k] + 0.04, k, ha="center", fontsize=8, fontweight="bold", color=COR["gamma"])
    for k in ("II", "IV"):
        b.text(lat[k], amp[k] + 0.03, k, ha="center", fontsize=6.5, color=SUAVE)
    b.annotate("", xy=(lat["V"], -0.32), xytext=(lat["I"], -0.32),
               arrowprops=dict(arrowstyle="<->", color=TINTA, lw=0.9))
    b.text((lat["I"] + lat["V"]) / 2, -0.37, "intervalo I–V ≈ 4,0 ms", ha="center", va="top", fontsize=7)
    b.set_ylim(-0.5, 0.6)
    b.set_xlabel("tempo após o clique (ms)")
    b.set_ylabel("µV")
    b.set_title("BAEP: nervo VIII → tronco", fontsize=9, loc="left")
    letra(b, "B")
    # SEP do mediano: estações da via (cada traçado num ponto de registro)
    c = axs[2]
    t = np.linspace(0, 40, 2000)
    vias = [("Erb (plexo)", "N9", 9.5, -1.0), ("C5 (medula)", "N13", 13.3, -0.9),
            ("couro cabeludo\n(lemnisco)", "P14", 14.5, 0.6), ("CP3 (córtex S1)", "N20", 19.5, -1.6)]
    for i, (onde, nome, l, a_) in enumerate(vias):
        y0 = -2.9 * i
        if nome == "N20":
            w = _gauss(t, l, 1.4, a_) + _gauss(t, 24.5, 2.2, 1.3)
        else:
            w = _gauss(t, l, 0.9, a_)
        c.plot(t, y0 - w, color=COR["theta"], lw=1.5)  # negativo para cima, convenção de PE somatossensorial
        k = np.argmax(np.abs(w))
        dx, ha = (-1.2, "right") if nome == "P14" else (1.2, "left")
        c.text(t[k] + dx, y0 - w[k], nome, fontsize=7.5, fontweight="bold", color=COR["theta"], va="center", ha=ha)
        c.text(39.5, y0 + 0.35, onde, fontsize=6.5, ha="right", va="bottom", color=SUAVE)
    c.set_yticks([])
    c.spines["left"].set_visible(False)
    c.set_xlabel("tempo após o estímulo no punho (ms)")
    c.set_title("SEP do mediano (negativo para cima)", fontsize=9, loc="left")
    letra(c, "C")
    salvar(fig, "pe_sensoriais")


def fig_ssvep_espectro():
    """SSVEP: resposta periódica a um flicker de 15 Hz e seus harmônicos no espectro."""
    fs, dur, f0 = 250, 40.0, 15.0
    t = np.arange(0, dur, 1 / fs)
    rng = np.random.default_rng(17)
    fundo = 8 * ruido_rosa_local(t.size, fs, rng, 1.0)
    fundo += 5 * _ruido_espectro(t.size, fs, rng, lambda f: np.exp(-((f - 10) / 1.0) ** 2))
    resp = 2.5 * np.sin(2 * np.pi * f0 * t) + 1.2 * np.sin(2 * np.pi * 2 * f0 * t + 1) + 0.6 * np.sin(2 * np.pi * 3 * f0 * t + 2)
    x = fundo + resp
    f = np.fft.rfftfreq(t.size, 1 / fs)
    A = 2 * np.abs(np.fft.rfft(x * np.hanning(t.size))) / np.hanning(t.size).sum()
    # SNR por bin: amplitude / média dos 10 bins vizinhos (excluindo os adjacentes)
    snr = np.ones_like(A)
    for k in range(12, A.size - 12):
        viz = np.r_[A[k - 11:k - 1], A[k + 2:k + 12]]
        snr[k] = A[k] / viz.mean()
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10.6, 3.0), gridspec_kw=dict(width_ratios=[1.1, 1.2, 1.2], wspace=0.35))
    sl = t < 1
    a1.plot(t[sl] * 1000, x[sl], color=TINTA, lw=0.7)
    for k in np.arange(0, 1000, 1000 / f0):
        a1.axvline(k, color=COR["alpha"], lw=0.5, alpha=0.6)
    a1.set_xlabel("tempo (ms)")
    a1.set_ylabel("Oz (µV)")
    a1.set_title("1 s de sinal (linhas: flashes)", fontsize=9, loc="left")
    letra(a1, "A")
    m = (f > 2) & (f < 50)
    a2.plot(f[m], A[m], color=TINTA, lw=0.8)
    a2.set_xlabel("frequência (Hz)")
    a2.set_ylabel("amplitude (µV)")
    a2.set_title("Espectro de amplitude (40 s)", fontsize=9, loc="left")
    a2.text(8.5, A[m].max() * 0.75, "alfa\n(espontâneo)", ha="right", fontsize=7, color=COR["alpha"])
    a2.set_ylim(0, A[m].max() * 1.12)
    letra(a2, "B")
    a3.plot(f[m], snr[m], color=EXC, lw=0.9)
    for h in (1, 2, 3):
        k = np.argmin(abs(f - h * f0))
        a3.text(h * f0 + 1, snr[k] + 0.6, f"{h * f0:.0f} Hz", ha="center", fontsize=7, color=EXC, fontweight="bold")
    a3.axhline(1, color=SUAVE, lw=0.6)
    a3.set_xlabel("frequência (Hz)")
    a3.set_ylabel("SNR (vs. bins vizinhos)")
    a3.set_title("SNR por frequência", fontsize=9, loc="left")
    letra(a3, "C")
    salvar(fig, "ssvep_espectro")


# ======================================================= desenvolvimento
def fig_maturacao_pdr():
    """Frequência do ritmo posterior dominante (PDR) ao longo da vida, com traçados ilustrativos."""
    fig = plt.figure(figsize=(10.2, 3.8))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.5, 1], hspace=0.5, wspace=0.18)
    a = fig.add_subplot(gs[:, 0])
    # valores da tabela da página (faixas) e do envelhecimento (−0,5 a −1 Hz entre 20 e 80 anos)
    idade = np.array([0.3, 1, 3, 6.5, 12.5, 20, 50, 80])
    lo = np.array([3, 5, 7.5, 8, 9.5, 9.5, 9.2, 8.7])
    hi = np.array([4, 6, 8.5, 9, 10.5, 10.5, 10.2, 9.8])
    a.fill_between(idade, lo, hi, color=COR["alpha"], alpha=0.25, lw=0)
    a.plot(idade, (lo + hi) / 2, "o-", color=COR["alpha"], lw=1.8, ms=4)
    a.fill_between([3, 100], 2.5, 8, color="#ffebee", lw=0, zorder=0)
    a.plot([3, 100], [8, 8], color=INIB, lw=0.9, ls="--")
    a.text(95, 7.8, "a partir dos 3 anos, PDR < 8 Hz\né anormal, inclusive no idoso", ha="right", va="top",
           fontsize=7, color=INIB)
    a.set_xscale("log")
    a.set_xticks([0.25, 1, 3, 10, 20, 50, 90])
    a.set_xticklabels(["3 m", "1 a", "3 a", "10 a", "20 a", "50 a", "90 a"])
    a.set_xlim(0.22, 100)
    a.set_ylim(2.5, 11.5)
    a.set_xlabel("idade (escala log)")
    a.set_ylabel("frequência do PDR (Hz)")
    a.set_title("Frequência do ritmo posterior dominante ao longo da vida", fontsize=8.5, loc="left")
    letra(a, "A")
    rng = np.random.default_rng(6)
    fs = 200
    t = np.arange(0, 2, 1 / fs)
    for i, (rot, f0, amp) in enumerate((("4 meses: ~3,5 Hz", 3.5, 60), ("3 anos: ~8 Hz", 8, 55), ("adulto: ~10 Hz", 10, 35))):
        b = fig.add_subplot(gs[i, 1])
        x = amp * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * t)) * np.sin(2 * np.pi * f0 * t) + 8 * ruido_rosa_local(t.size, fs, rng)
        b.plot(t, x, color=COR["alpha"], lw=0.8)
        b.set_ylim(-90, 90)
        b.set_yticks([])
        b.spines["left"].set_visible(False)
        b.set_title(rot, fontsize=7.5, loc="left", pad=1)
        if i < 2:
            b.tick_params(labelbottom=False)
        else:
            b.set_xlabel("tempo (s)")
        if i == 0:
            letra(b, "B", y=1.1)
    salvar(fig, "maturacao_pdr")


# ============================================================ epilepsia
def fig_pds_espicula():
    """Despolarização paroxística (PDS) no neurônio e o complexo espícula-onda lenta no EEG."""
    dt = 0.0005
    t = np.arange(-0.2, 0.8, dt)
    rng = np.random.default_rng(10)
    base = -68.0
    pds = 28 * (1 / (1 + np.exp(-(t - 0.0) / 0.004))) * np.exp(-np.clip(t, 0, None) / 0.09)
    hiper = -14 * (1 / (1 + np.exp(-(t - 0.12) / 0.02))) * np.exp(-np.clip(t - 0.12, 0, None) / 0.22)
    vm = base + pds + hiper + 0.4 * rng.standard_normal(t.size)
    for c in (0.004, 0.012, 0.021, 0.032, 0.046, 0.063):
        k = int((c + 0.2) / dt)
        vm[k:k + 2] = 25
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.8, 4.6), sharex=True,
                                 gridspec_kw=dict(height_ratios=[1.2, 1], hspace=0.25))
    a1.axvspan(0, 0.12, color="#fff3e0", lw=0)
    a1.axvspan(0.12, 0.6, color="#e3f2fd", lw=0)
    a1.plot(t * 1000, vm, color=EXC, lw=0.9)
    a1.axhline(base, color=SUAVE, lw=0.6, ls=":")
    a1.set_ylim(-82, 30)
    a1.set_ylabel("Vm (mV)")
    a1.text(60, 10, "PDS: despolarização de 20–40 mV\ncom salva de potenciais de ação", fontsize=7.5, color="#e65100")
    a1.text(330, -60, "hiperpolarização (GABA-B, K⁺ dependente de Ca²⁺)", ha="center", fontsize=7.5, color=FONTE)
    a1.set_title("Um neurônio da zona epileptogênica (registro intracelular)", fontsize=9, loc="left")
    letra(a1, "A")
    # EEG de escalpo: soma de muitos PDS síncronos (convenção clínica: negativo para cima)
    eeg = -55 * np.exp(-((t - 0.035) / 0.022) ** 2) + 18 * np.exp(-((t - 0.09) / 0.03) ** 2) \
        - 30 * np.exp(-((t - 0.3) / 0.11) ** 2) + 3 * ruido_rosa_local(t.size, int(1 / dt), rng)
    a2.axvspan(0, 0.12, color="#fff3e0", lw=0)
    a2.axvspan(0.12, 0.6, color="#e3f2fd", lw=0)
    a2.plot(t * 1000, -eeg, color=TINTA, lw=1.2)
    a2.text(40, 58, "espícula ≈ PDS síncronos", fontsize=7.5, color="#e65100", ha="left", va="center")
    a2.text(300, 42, "onda lenta ≈ hiperpolarização síncrona", fontsize=7.5, color=FONTE, ha="center")
    a2.set_ylim(-30, 70)
    a2.set_ylabel("EEG (µV)\nnegativo para cima")
    a2.set_xlabel("tempo (ms)")
    a2.set_title("No escalpo: o complexo espícula-onda lenta", fontsize=9, loc="left")
    letra(a2, "B")
    a2.set_xlim(-200, 800)
    salvar(fig, "pds_espicula")


# ================================================== variantes normais
def fig_criterios_ifcn():
    """Os 6 critérios IFCN aplicados a uma descarga epileptiforme e a uma variante benigna (wicket)."""
    fs = 500
    t = np.arange(-0.6, 0.9, 1 / fs)
    rng = np.random.default_rng(13)
    fundo = 7 * ruido_rosa_local(t.size, fs, rng, 1.0) + 9 * np.sin(2 * np.pi * 9.5 * t + 1)
    # descarga: subida íngreme, descida lenta, onda lenta, fundo perturbado depois
    sub = np.where(t < 0, np.exp(-(t / 0.012) ** 2), np.exp(-(t / 0.035) ** 2))
    ied = -70 * sub + 22 * np.exp(-((t - 0.06) / 0.02) ** 2) - 35 * np.exp(-((t - 0.24) / 0.08) ** 2)
    perturba = np.where((t > 0.0) & (t < 0.5), 0.25, 1.0)
    perturba = np.convolve(perturba, np.ones(40) / 40, mode="same")
    x1 = fundo * perturba + ied
    # wicket: trem de ondas arciformes simétricas no meio do fundo, sem onda lenta
    w = 2 * np.pi * 8 * t
    arco = np.sin(w) + 0.35 * np.sin(2 * w + np.pi / 2)
    env = np.exp(-(t / 0.22) ** 4)
    x2 = 7 * ruido_rosa_local(t.size, fs, rng, 1.0) + 9 * np.sin(2 * np.pi * 9.5 * t) * (1 - env) + 32 * env * arco
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 3.6), sharey=True, gridspec_kw=dict(wspace=0.06))
    a1.plot(t * 1000, -x1, color=TINTA, lw=0.9)
    a2.plot(t * 1000, -x2, color=TINTA, lw=0.9)
    for a in (a1, a2):
        a.set_ylim(-64, 95)
        a.set_xlabel("tempo (ms)")
        a.set_xlim(-600, 900)
    a1.set_ylabel("µV (negativo para cima)")
    marcas = [((2, 66), (-560, 86), "1  aguda, di ou trifásica"),
              ((22, 25), (-560, 68), "2  duração diferente das ondas do fundo"),
              ((-6, 40), (-560, 50), "3  assimétrica: sobe rápido, desce devagar"),
              ((240, 34), (330, 72), "4  seguida de onda lenta"),
              ((470, 4), (330, -42), "5  fundo atenuado")]
    for xy, xyt, txt in marcas:
        a1.annotate(txt, xy=xy, xytext=xyt, fontsize=6.8, color=INIB, va="center",
                    arrowprops=dict(arrowstyle="-", color=INIB, lw=0.6, alpha=0.7),
                    bbox=dict(fc="white", ec="none", alpha=0.9, pad=0.5))
    a1.text(-590, -60, "6  campo fisiológico: aparece, graduada, em eletrodos vizinhos (não visível num canal só)",
            fontsize=6.4, color=SUAVE, va="bottom")
    a1.set_title("Descarga epileptiforme: preenche ≥ 4 de 6 critérios", fontsize=9, loc="left", color=INIB)
    letra(a1, "A")
    a2.text(0, 75, "ondas arciformes em trem (6–11 Hz),\nsimétricas, sem onda lenta,\nfundo preservado",
            fontsize=7, color=FONTE, ha="center", va="center")
    a2.set_title("Wicket (variante benigna): preenche 1–2", fontsize=9, loc="left", color=FONTE)
    letra(a2, "B")
    salvar(fig, "criterios_ifcn")


FIGURAS = {
    "neuronio_anatomia": fig_neuronio_anatomia,
    "neuronios_corticais": fig_neuronios_corticais,
    "ions_equilibrio": fig_ions_equilibrio,
    "ghk_potassio": fig_ghk_potassio,
    "circuito_membrana": fig_circuito_membrana,
    "cabo_dendritico": fig_cabo_dendritico,
    "padroes_disparo": fig_padroes_disparo,
    "pa_vs_psp": fig_pa_vs_psp,
    "sinapse_quimica": fig_sinapse_quimica,
    "receptores_cinetica": fig_receptores_cinetica,
    "shunting": fig_shunting,
    "polaridade_sinapses": fig_polaridade_sinapses,
    "ei_aperiodico": fig_ei_aperiodico,
    "area_sincronia": fig_area_sincronia,
    "sincronia_soma": fig_sincronia_soma,
    "conducao_volume": fig_conducao_volume,
    "problema_inverso": fig_problema_inverso,
    "modalidades": fig_modalidades,
    "lobos_1020": fig_lobos_1020,
    "camadas_corticais": fig_camadas_corticais,
    "giro_sulco": fig_giro_sulco,
    "laco_talamocortical": fig_laco_talamocortical,
    "ping_rede": fig_ping_rede,
    "salvas_beta": fig_salvas_beta,
    "pac_teta_gama": fig_pac_teta_gama,
    "alfa_reatividade": fig_alfa_reatividade,
    "mu_ritmo": fig_mu_ritmo,
    "hfo": fig_hfo,
    "interruptor_sono": fig_interruptor_sono,
    "dois_processos": fig_dois_processos,
    "psg_estagios": fig_psg_estagios,
    "oscilacao_lenta": fig_oscilacao_lenta,
    "anestesia_espectros": fig_anestesia_espectros,
    "coma_padroes": fig_coma_padroes,
    "promediacao_snr": fig_promediacao_snr,
    "erp_limitacoes": fig_erp_limitacoes,
    "componentes_sobrepostos": fig_componentes_sobrepostos,
    "pe_sensoriais": fig_pe_sensoriais,
    "ssvep_espectro": fig_ssvep_espectro,
    "maturacao_pdr": fig_maturacao_pdr,
    "pds_espicula": fig_pds_espicula,
    "criterios_ifcn": fig_criterios_ifcn,
}
