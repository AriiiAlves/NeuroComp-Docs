"""Primitivas de desenho para diagramas esquemáticos (matplotlib puro).

Todas as funções recebem um `ax` e coordenadas de dados. Use `tela()` para
criar um eixo sem moldura, com proporção 1:1, onde (x, y) são "unidades de
desenho" arbitrárias.
"""
from __future__ import annotations

import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

from figuras.base import plt

TINTA = "#263238"      # traço e texto principal
SUAVE = "#78909c"      # texto secundário
FUNDO_IN = "#fff8e1"   # meio intracelular
FUNDO_OUT = "#e3f2fd"  # meio extracelular
EXC = "#3f51b5"        # neurônio/sinapse excitatória
INIB = "#e15759"       # inibitória
SUMIDOURO = "#e15759"  # corrente entrando na célula (extracelular negativo)
FONTE = "#4e79a7"      # corrente saindo da célula (extracelular positivo)
ION = {"K": "#4e79a7", "Na": "#e15759", "Cl": "#59a14f", "Ca": "#b07aa1"}


def tela(figsize, xlim, ylim, ax=None):
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def caixa(ax, x, y, w, h, texto="", cor="#e8eaf6", borda=EXC, fs=8, peso="normal",
          cor_texto=TINTA, raio=0.12, lw=1.0, z=2, ha="center", **kw):
    """Retângulo arredondado com canto inferior esquerdo em (x, y)."""
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={raio}",
                       fc=cor, ec=borda, lw=lw, zorder=z)
    ax.add_patch(p)
    if texto:
        tx = x + w / 2 if ha == "center" else x + 0.08 * w
        ax.text(tx, y + h / 2, texto, ha=ha, va="center", fontsize=fs, fontweight=peso,
                color=cor_texto, zorder=z + 1, **kw)
    return p


def seta(ax, p0, p1, cor=TINTA, lw=1.3, estilo="-|>", ms=9, curva=0.0, ls="-", z=4, alpha=1.0):
    a = FancyArrowPatch(p0, p1, arrowstyle=estilo, mutation_scale=ms, color=cor, lw=lw,
                        connectionstyle=f"arc3,rad={curva}", linestyle=ls, zorder=z, alpha=alpha,
                        shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    return a


def rotulo(ax, ponto, xy_texto, titulo, detalhe=None, cor=TINTA, ha="left", fs=8, z=6):
    """Rótulo com linha de chamada: título em negrito e detalhe em cinza."""
    ax.annotate("", xy=ponto, xytext=xy_texto, zorder=z,
                arrowprops=dict(arrowstyle="-", color=SUAVE, lw=0.7, shrinkA=2, shrinkB=1))
    ax.plot(*ponto, "o", ms=2.6, color=SUAVE, zorder=z)
    ax.text(xy_texto[0], xy_texto[1], titulo, ha=ha, va="bottom" if detalhe else "center",
            fontsize=fs, fontweight="bold", color=cor, zorder=z)
    if detalhe:
        ax.text(xy_texto[0], xy_texto[1] - 0.05, detalhe, ha=ha, va="top", fontsize=fs - 1,
                color=SUAVE, zorder=z, linespacing=1.25)


def carga(ax, x, y, sinal, cor=None, r=0.17, fs=8, z=5):
    """Pequeno círculo com '+' ou '−' (fontes e sumidouros de corrente)."""
    cor = cor or (FONTE if sinal == "+" else SUMIDOURO)
    ax.add_patch(Circle((x, y), r, fc="white", ec=cor, lw=1.1, zorder=z))
    ax.text(x, y - 0.01, sinal, ha="center", va="center", fontsize=fs, color=cor,
            fontweight="bold", zorder=z + 1)


def letra(ax, texto, x=-0.09, y=1.02, fs=10):
    ax.text(x, y, texto, transform=ax.transAxes, fontsize=fs, fontweight="bold",
            va="bottom", ha="left", color=TINTA)


# ------------------------------------------------------------- circuitos
def resistor(ax, x, y0, y1, n=6, larg=0.14, cor=TINTA, lw=1.2, variavel=False):
    """Resistor em zigue-zague vertical entre y0 e y1 (com terminais retos)."""
    h = y1 - y0
    a, b = y0 + 0.2 * h, y1 - 0.2 * h
    ys = np.linspace(a, b, 2 * n + 1)
    xs = np.r_[x, [x + (larg if i % 2 else -larg) for i in range(1, 2 * n)], x]
    ax.plot([x, x], [y0, a], color=cor, lw=lw)
    ax.plot(xs, ys, color=cor, lw=lw)
    ax.plot([x, x], [b, y1], color=cor, lw=lw)
    if variavel:  # seta diagonal: condutância variável (canal dependente de voltagem)
        seta(ax, (x - 2.2 * larg, a), (x + 2.2 * larg, b), cor=cor, lw=0.9, ms=7)


def capacitor(ax, x, y0, y1, larg=0.3, gap=0.1, cor=TINTA, lw=1.2):
    m = (y0 + y1) / 2
    ax.plot([x, x], [y0, m - gap / 2], color=cor, lw=lw)
    ax.plot([x, x], [m + gap / 2, y1], color=cor, lw=lw)
    for yy in (m - gap / 2, m + gap / 2):
        ax.plot([x - larg / 2, x + larg / 2], [yy, yy], color=cor, lw=2.2)


def bateria(ax, x, y0, y1, positivo_acima=True, cor=TINTA, lw=1.2):
    """Bateria vertical: placa longa (+) e curta (−)."""
    m = (y0 + y1) / 2
    g = 0.07
    ax.plot([x, x], [y0, m - g], color=cor, lw=lw)
    ax.plot([x, x], [m + g, y1], color=cor, lw=lw)
    longa, curta = (m + g, m - g) if positivo_acima else (m - g, m + g)
    ax.plot([x - 0.2, x + 0.2], [longa, longa], color=cor, lw=1.6)
    ax.plot([x - 0.1, x + 0.1], [curta, curta], color=cor, lw=3.0)


# --------------------------------------------------------------- neurônios
def piramidal(ax, x, y, s=1.0, cor=EXC, lw=2.2, axonio=True, tufo=True, alpha=1.0, z=3,
              apical=5.0):
    """Neurônio piramidal estilizado com soma em (x, y). Retorna pontos-chave.

    s: escala; apical: comprimento do dendrito apical (em unidades × s).
    """
    kw = dict(color=cor, solid_capstyle="round", alpha=alpha, zorder=z)
    topo = y + 0.8 * s
    pice = topo + apical * s
    # dendrito apical afinando
    ys = np.linspace(topo, pice, 6)
    for i in range(5):
        ax.plot([x, x], [ys[i], ys[i + 1]], lw=lw * (1.0 - 0.13 * i), **kw)
    # oblíquos
    for f, d in ((0.35, -1), (0.55, 1)):
        yb = topo + f * apical * s
        ax.plot([x, x + d * 0.9 * s], [yb, yb + 0.6 * s], lw=lw * 0.45, **kw)
    if tufo:
        for dx, dy in ((-1.0, 1.0), (-0.3, 1.3), (0.5, 1.2), (1.1, 0.8)):
            ax.plot([x, x + dx * s], [pice, pice + dy * s], lw=lw * 0.4, **kw)
            ax.plot([x + dx * s, x + dx * 1.35 * s], [pice + dy * s, pice + dy * 1.25 * s],
                    lw=lw * 0.3, **kw)
    # dendritos basais
    for dx, dy in ((-1.3, -0.6), (-0.8, -1.1), (0.8, -1.1), (1.3, -0.6)):
        ax.plot([x + 0.25 * s * np.sign(dx), x + dx * s], [y - 0.35 * s, y - 0.35 * s + dy * s],
                lw=lw * 0.45, **kw)
    # soma (triângulo)
    ax.add_patch(Polygon([[x - 0.55 * s, y - 0.45 * s], [x + 0.55 * s, y - 0.45 * s], [x, topo]],
                         closed=True, fc=cor, ec=cor, alpha=alpha, zorder=z + 1))
    base_axonio = y - 0.45 * s
    if axonio:
        ax.plot([x, x], [base_axonio, base_axonio - 2.2 * s], lw=lw * 0.35, **kw)
    return {"soma": (x, y), "topo_soma": (x, topo), "apice": (x, pice),
            "base_axonio": (x, base_axonio)}


def estrelado(ax, x, y, s=1.0, cor=EXC, lw=1.8, alpha=1.0, z=3):
    kw = dict(color=cor, solid_capstyle="round", alpha=alpha, zorder=z)
    for ang in np.linspace(0, 2 * np.pi, 9)[:-1] + 0.2:
        x1, y1 = x + 1.3 * s * np.cos(ang), y + 1.3 * s * np.sin(ang)
        ax.plot([x, x1], [y, y1], lw=lw * 0.5, **kw)
        ax.plot([x1, x1 + 0.4 * s * np.cos(ang + 0.5)], [y1, y1 + 0.4 * s * np.sin(ang + 0.5)],
                lw=lw * 0.35, **kw)
    ax.add_patch(Circle((x, y), 0.42 * s, fc=cor, ec=cor, alpha=alpha, zorder=z + 1))


def interneuronio(ax, x, y, s=1.0, cor=INIB, lw=1.6, z=3):
    kw = dict(color=cor, solid_capstyle="round", zorder=z)
    for ang in (0.3, 1.4, 2.6, 3.7, 4.9):
        ax.plot([x, x + 0.9 * s * np.cos(ang)], [y, y + 0.9 * s * np.sin(ang)], lw=lw * 0.5, **kw)
    ax.add_patch(Circle((x, y), 0.32 * s, fc=cor, ec=cor, zorder=z + 1))


# ------------------------------------------------------- sistema 10-20/10-10
def _vetor(theta, phi):
    t, p = np.radians(theta), np.radians(phi)
    return np.array([np.sin(t) * np.sin(p), np.sin(t) * np.cos(p), np.cos(t)])


def _slerp(a, b, f):
    w = np.arccos(np.clip(a @ b, -1, 1))
    return a if w < 1e-9 else (np.sin((1 - f) * w) * a + np.sin(f * w) * b) / np.sin(w)


def posicoes_1010() -> dict:
    """Posições idealizadas do sistema 10-10 (72 eletrodos) projetadas no plano.

    Cabeça esférica: Cz no vértice; Fpz, T7, Oz e T8 a 72° do vértice (o anel
    a 10 % acima do equador násio-ínio); a série 9/10 e Iz no equador (90°).
    Os eletrodos de cada linha (F, FC, C, CP, P) ficam em intervalos iguais ao
    longo do arco entre o ponto da linha média e o ponto do anel. Projeção
    azimutal equidistante: raio = ângulo a partir de Cz / 90°, nariz para cima,
    direita do paciente à direita. Retorna {nome: (x, y)}.
    """
    pos = {}
    mid = {"Fp": (72, 0), "AF": (54, 0), "F": (36, 0), "FC": (18, 0), "C": (0, 0),
           "CP": (18, 180), "P": (36, 180), "PO": (54, 180), "O": (72, 180)}
    anel = {"Fp": 18, "AF": 36, "F": 54, "FC": 72, "C": 90, "CP": 108, "P": 126, "PO": 144, "O": 162}
    nome_anel = {"FC": "FT", "C": "T", "CP": "TP"}
    numeros = {"AF": [3], "F": [1, 3, 5], "FC": [1, 3, 5], "C": [1, 3, 5], "CP": [1, 3, 5],
               "P": [1, 3, 5], "PO": [3]}
    for linha, (tm, pm) in mid.items():
        pos[linha + "z"] = _vetor(tm, pm)
        for lado, sinal in ((0, -1), (1, 1)):
            r = _vetor(72, sinal * anel[linha])
            impar = linha in ("Fp", "O")
            num = 1 + lado if impar else 7 + lado
            pos[f"{nome_anel.get(linha, linha)}{num}"] = r
            for k in numeros.get(linha, []):
                pos[f"{linha}{k + lado}"] = _slerp(pos[linha + "z"], r, (k + 1) / 2 / 4)
            if linha in ("F", "FC", "C", "CP", "P"):
                pos[f"{nome_anel.get(linha, linha)}{9 + lado}"] = _vetor(90, sinal * anel[linha])
    pos["Iz"] = _vetor(90, 180)
    pos["Cz"] = pos.pop("Cz")
    xy = {}
    for n, v in pos.items():
        theta = np.degrees(np.arccos(np.clip(v[2], -1, 1)))
        phi = np.arctan2(v[0], v[1])
        xy[n] = (theta / 90 * np.sin(phi), theta / 90 * np.cos(phi))
    return xy


SISTEMA_1020 = ["Fp1", "Fpz", "Fp2", "F7", "F3", "Fz", "F4", "F8", "T7", "C3", "Cz", "C4", "T8",
                "P7", "P3", "Pz", "P4", "P8", "O1", "Oz", "O2"]


def cabeca(ax, R=1.0, orelhas=True, fc="#fafafa", lw=1.4):
    """Contorno da cabeça vista de cima (nariz para cima), com nariz e orelhas."""
    ax.add_patch(Circle((0, 0), R, fc=fc, ec=TINTA, lw=lw, zorder=1))
    a = np.radians(9)
    ax.plot([-R * np.sin(a), 0, R * np.sin(a)], [R * np.cos(a), R * 1.11, R * np.cos(a)],
            color=TINTA, lw=lw, zorder=1)
    if orelhas:
        for s in (-1, 1):
            yy = np.linspace(-0.2, 0.2, 50) * R
            xx = s * R * (np.sqrt(1 - (yy / R) ** 2) + 0.075 * np.cos(yy / (0.2 * R) * np.pi / 2))
            ax.fill_betweenx(yy, s * R * np.sqrt(1 - (yy / R) ** 2), xx, color=fc, zorder=0)
            ax.plot(xx, yy, color=TINTA, lw=lw * 0.85, zorder=1)


def eletrodo(ax, x, y, nome, cor=EXC, r=0.07, fs=6.0, cor_texto="white", borda="white", z=3):
    ax.add_patch(Circle((x, y), r, fc=cor, ec=borda, lw=0.9, zorder=z))
    ax.text(x, y - 0.003, nome, ha="center", va="center", fontsize=fs * (0.86 if len(nome) > 3 else 1),
            color=cor_texto, fontweight="bold", zorder=z + 1)
