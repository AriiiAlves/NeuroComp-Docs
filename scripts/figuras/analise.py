"""Figuras da seção 5 (Análise) do Guia Técnico em EEG."""
from __future__ import annotations

import numpy as np

from figuras.base import COR, plt, salvar
from figuras.desenho import EXC, FONTE, INIB, SUAVE, TINTA, caixa, letra, seta, tela


def _tag(ax, x, y, texto, w=1.9):
    caixa(ax, x, y, w, 0.5, texto, cor="#f5f5f5", borda="#9e9e9e", fs=6.6, raio=0.22, lw=0.8, style="italic")


def fig_ecossistema():
    """Arquitetura do ecossistema Python para EEG: dados → MNE → ML, com as extensões."""
    fig, ax = tela((10.6, 5.6), (0, 15.2), (-0.9, 7.6))
    VERDE, ROXO, CINZA = "#00897b", "#5e35b1", "#607d8b"
    # dados
    ax.text(1.6, 7.25, "Dados", ha="center", fontsize=9, fontweight="bold", color=CINZA)
    caixa(ax, 0.1, 5.5, 3.0, 1.2, "Arquivos\n(EDF, BDF, BrainVision, FIF…)", cor="#eceff1", borda=CINZA, fs=7)
    caixa(ax, 0.1, 3.6, 3.0, 1.2, "Datasets BIDS\n(OpenNeuro, NEMAR)", cor="#eceff1", borda=CINZA, fs=7)
    caixa(ax, 0.1, 0.9, 3.0, 1.2, "EEGDash / MOABB", cor="#eceff1", borda=CINZA, fs=7)
    # núcleo MNE
    caixa(ax, 3.9, 0.1, 6.4, 7.35, "", cor="#f3f4fb", borda=EXC, lw=1.2, raio=0.2, z=0)
    ax.text(7.1, 7.0, "MNE-Python", ha="center", fontsize=9, fontweight="bold", color=EXC)
    no = dict(cor="white", borda=EXC, fs=8, peso="bold")
    caixa(ax, 4.6, 5.3, 2.0, 0.9, "Raw", **no)
    caixa(ax, 4.6, 3.1, 2.0, 0.9, "Epochs", **no)
    caixa(ax, 4.6, 0.8, 2.0, 0.9, "Evoked", **no)
    caixa(ax, 7.6, 5.3, 2.3, 0.9, "Spectrum / TFR", **no)
    caixa(ax, 7.6, 0.8, 2.3, 0.9, "SourceEstimate", **no)
    seta(ax, (5.6, 5.25), (5.6, 4.05), cor=EXC)
    seta(ax, (5.6, 3.05), (5.6, 1.75), cor=EXC)
    seta(ax, (6.65, 1.25), (7.55, 1.25), cor=EXC)
    seta(ax, (6.65, 5.75), (7.55, 5.75), cor=EXC)
    seta(ax, (6.65, 3.85), (8.2, 5.25), cor=EXC)
    # extensões (etiquetas presas ao objeto em que atuam)
    _tag(ax, 4.0, 6.3, "YASA (sono)", w=1.5)
    _tag(ax, 5.65, 6.3, "PyPREP · mne-icalabel", w=2.55)
    _tag(ax, 8.3, 6.3, "specparam (FOOOF)", w=1.9)
    for x0, x1 in ((4.75, 5.2), (6.9, 6.2)):
        ax.plot([x0, x1], [6.3, 6.2], color="#9e9e9e", lw=0.8)
    ax.plot([9.2, 8.9], [6.3, 6.2], color="#9e9e9e", lw=0.8)
    _tag(ax, 6.9, 1.95, "autoreject · mne-connectivity", w=2.85)
    ax.plot([6.5, 7.0], [3.1, 2.45], color="#9e9e9e", lw=0.8)
    # entradas
    seta(ax, (3.15, 6.1), (4.55, 5.8), cor=CINZA)
    seta(ax, (3.15, 4.2), (4.55, 5.5), cor=CINZA)
    caixa(ax, 3.05, 4.55, 1.05, 0.42, "MNE-BIDS", cor="#f5f5f5", borda="#9e9e9e", fs=5.8, raio=0.18, lw=0.8, z=5)
    # ML
    ax.text(12.6, 7.25, "Aprendizado de máquina", ha="center", fontsize=9, fontweight="bold", color=ROXO)
    caixa(ax, 11.0, 4.0, 3.2, 1.1, "scikit-learn / pyRiemann\n(features, CSP, Riemann)", cor="#ede7f6", borda=ROXO, fs=7)
    caixa(ax, 11.0, 1.9, 3.2, 1.1, "Braindecode (PyTorch)\n(deep learning)", cor="#ede7f6", borda=ROXO, fs=7)
    seta(ax, (6.65, 3.65), (10.95, 4.5), cor=ROXO)
    seta(ax, (6.65, 3.35), (10.95, 2.6), cor=ROXO)
    # EEGDash/MOABB direto para o Braindecode, por baixo do núcleo
    ax.plot([1.6, 1.6, 12.6], [0.85, -0.5, -0.5], color=ROXO, lw=1.3, ls="--")
    seta(ax, (12.6, -0.5), (12.6, 1.85), cor=ROXO, ls="--")
    ax.text(7.1, -0.75, "datasets prontos para janelamento (EEGDashDataset, MOABBDataset)", ha="center",
            fontsize=6.6, color=ROXO, va="top")
    salvar(fig, "ecossistema")


def fig_morlet_resolucao():
    """Compromisso tempo-frequência das wavelets de Morlet: n_cycles e frequência."""
    fs = 1000
    t = np.arange(-0.6, 0.6, 1 / fs)
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.1), gridspec_kw=dict(wspace=0.32))
    f0 = 10.0
    for n, cor in ((3, COR["beta"]), (7, EXC)):
        st = n / (2 * np.pi * f0)
        w = np.exp(-t ** 2 / (2 * st ** 2)) * np.cos(2 * np.pi * f0 * t)
        axs[0].plot(t * 1000, w + (1.2 if n == 3 else -1.2), color=cor, lw=1.2)
        axs[0].text(-590, (1.2 if n == 3 else -1.2) + 0.55, f"n_cycles = {n}: σ_t = {st * 1000:.0f} ms",
                    fontsize=7, color=cor)
        f = np.linspace(0, 25, 500)
        sf = 1 / (2 * np.pi * st)
        axs[1].plot(f, np.exp(-(f - f0) ** 2 / (2 * sf ** 2)), color=cor, lw=1.6,
                    label=f"n_cycles = {n}: σ_f = {sf:.1f} Hz".replace(".", ","))
    axs[0].set_yticks([])
    axs[0].spines["left"].set_visible(False)
    axs[0].set_xlabel("tempo (ms)")
    axs[0].set_title("Wavelets de 10 Hz no tempo", fontsize=9, loc="left")
    letra(axs[0], "A")
    axs[1].set_xlabel("frequência (Hz)")
    axs[1].set_ylabel("resposta (normalizada)")
    axs[1].set_title("…e na frequência", fontsize=9, loc="left")
    axs[1].legend(fontsize=6.6, frameon=False, loc="upper left", bbox_to_anchor=(0.52, 1.0))
    letra(axs[1], "B")
    fq = np.linspace(2, 45, 200)
    for rot, nc, cor in (("n_cycles = 7 (fixo)", 7 * np.ones_like(fq), EXC),
                         ("n_cycles = freqs / 2", fq / 2, COR["theta"])):
        st = nc / (2 * np.pi * fq)
        axs[2].plot(fq, 2 * st * 1000, color=cor, lw=1.6, label=rot)
    axs[2].set_xlabel("frequência (Hz)")
    axs[2].set_ylabel("largura no tempo, 2σ_t (ms)")
    axs[2].set_title("Duração efetiva da wavelet", fontsize=9, loc="left")
    axs[2].legend(fontsize=6.8, frameon=False)
    letra(axs[2], "C")
    salvar(fig, "morlet_resolucao")


def fig_cluster_permutacao():
    """Teste de permutação por clusters (mne.stats.permutation_cluster_1samp_test) em dados simulados."""
    import mne
    from scipy import stats
    mne.set_log_level("ERROR")
    rng = np.random.default_rng(4)
    tempos = np.arange(-100, 800, 4)
    n_suj = 20
    efeito = 1.6 * np.exp(-((tempos - 400) / 70.0) ** 2)
    ruido = np.array([np.convolve(rng.standard_normal(tempos.size + 40), np.ones(12) / np.sqrt(12), "same")[20:-20]
                      for _ in range(n_suj)]) * 1.6
    X = efeito + ruido
    limiar = stats.t.ppf(1 - 0.025, n_suj - 1)
    T, clusters, pvals, H0 = mne.stats.permutation_cluster_1samp_test(X, threshold=limiar, n_permutations=2000,
                                                                     tail=0, seed=1)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 3.4), gridspec_kw=dict(width_ratios=[1.6, 1], wspace=0.28))
    a1.plot(tempos, T, color=TINTA, lw=1.4)
    for lim in (limiar, -limiar):
        a1.axhline(lim, color=SUAVE, lw=0.8, ls="--")
    a1.text(-95, 7.0, f"- - limiar de formação: |t| > {limiar:.2f} (p < 0,05)".replace(".", ","), fontsize=7,
            color=SUAVE, ha="left")
    massas = []
    for idx, p in zip(clusters, pvals):
        c = np.zeros(T.size, bool)
        c[idx[0]] = True
        massa = T[c].sum()
        massas.append(massa)
        cor = INIB if p < 0.05 else "#b0bec5"
        a1.fill_between(tempos, 0, T, where=c, color=cor, alpha=0.45, lw=0)
        k = np.flatnonzero(c)
        if p < 0.05:
            a1.text(tempos[k].max() + 15, T[c].max() * 0.8, f"massa = {massa:.0f}\np = {p:.4f}".replace(".", ","),
                    ha="left", fontsize=7.5, color=cor)
    a1.axhline(0, color=SUAVE, lw=0.5)
    a1.set_xlabel("tempo (ms)")
    a1.set_ylabel("t (diferença pareada, 20 sujeitos)")
    a1.set_title("1. t em cada ponto; 2. clusters de pontos acima do limiar", fontsize=9, loc="left")
    letra(a1, "A")
    H0 = np.abs(H0)
    a2.hist(H0, bins=40, color="#b0bec5")
    q95 = np.percentile(H0, 95)
    a2.axvline(q95, color=SUAVE, ls="--", lw=1)
    a2.text(q95, a2.get_ylim()[1] * 0.9, " 95 %", fontsize=7, color=SUAVE)
    mobs = max(massas, key=abs) if massas else 0
    a2.axvline(abs(mobs), color=INIB, lw=1.8)
    a2.text(abs(mobs), a2.get_ylim()[1] * 0.6, " cluster\n observado", fontsize=7, color=INIB)
    a2.set_xlabel("|maior massa de cluster| por permutação")
    a2.set_yticks([])
    a2.spines["left"].set_visible(False)
    a2.set_title("3. distribuição nula (2000 trocas de sinal)", fontsize=9, loc="left")
    letra(a2, "B")
    salvar(fig, "cluster_permutacao")
    return limiar, massas, pvals


def _conect(x, y, fs, banda=(8, 12)):
    """Coerência, |imCoh|, PLV e wPLI a partir de espectros cruzados por época (x, y: épocas × tempo)."""
    X = np.fft.rfft(x * np.hanning(x.shape[1]), axis=1)
    Y = np.fft.rfft(y * np.hanning(y.shape[1]), axis=1)
    f = np.fft.rfftfreq(x.shape[1], 1 / fs)
    m = (f >= banda[0]) & (f <= banda[1])
    S = (X * np.conj(Y))[:, m]
    Sxx = (np.abs(X) ** 2)[:, m].mean(0)
    Syy = (np.abs(Y) ** 2)[:, m].mean(0)
    coh = np.abs(S.mean(0)) / np.sqrt(Sxx * Syy)
    icoh = np.abs(S.mean(0).imag) / np.sqrt(Sxx * Syy)
    plv = np.abs((S / np.abs(S)).mean(0))
    wpli = np.abs(S.imag.mean(0)) / np.abs(S.imag).mean(0)
    return [v.mean() for v in (coh, icoh, plv, wpli)]


def fig_conducao_conectividade():
    """Condução de volume infla medidas de lag zero; imCoh e wPLI só respondem a interações com atraso."""
    from scipy import signal as sg
    fs, n_ep, dur = 250, 120, 2.0
    n = int(fs * dur)
    rng = np.random.default_rng(8)
    sos = sg.butter(4, [8, 12], btype="band", fs=fs, output="sos")

    def alfa(k):
        return sg.sosfiltfilt(sos, rng.standard_normal((k, n + 200)), axis=1)[:, 100:-100]

    def ruido():
        return 0.5 * alfa(n_ep) + 0.3 * rng.standard_normal((n_ep, n))
    # caso 1: uma fonte vista pelos dois eletrodos (mistura instantânea), sem interação
    a = alfa(n_ep)
    c1 = _conect(a + ruido(), 0.8 * a + ruido(), fs)
    # caso 2: duas fontes distintas; a segunda repete a primeira com 12 ms de atraso
    atraso = int(0.012 * fs)
    a2 = alfa(n_ep)
    b2 = np.roll(a2, atraso, axis=1)
    c2 = _conect(a2 + ruido(), b2 + ruido(), fs)
    # caso 3: duas fontes independentes (controle)
    c3 = _conect(alfa(n_ep) + ruido(), alfa(n_ep) + ruido(), fs)
    fig = plt.figure(figsize=(10.4, 3.6))
    ax = fig.add_axes([0.0, 0.05, 0.36, 0.9])
    tela(None, (0, 10), (0, 8.2), ax=ax)
    for y0, titulo, cor in ((5.0, "Condução de volume", COR["beta"]), (0.3, "Interação com atraso", EXC)):
        ax.text(0.2, y0 + 2.75, titulo, fontsize=8.5, fontweight="bold", color=cor)
        ax.plot([0.6, 9.4], [y0 + 2.2, y0 + 2.2], color=SUAVE, lw=1.2)
        for xe, nome in ((2.5, "E1"), (7.5, "E2")):
            ax.plot(xe, y0 + 2.2, "o", ms=9, color=TINTA)
            ax.text(xe, y0 + 2.55, nome, ha="center", fontsize=7.5)
    ax.add_patch(plt.Circle((5, 5.6), 0.35, color=COR["beta"]))
    for xe in (2.5, 7.5):
        seta(ax, (5, 5.95), (xe, 7.05), cor=COR["beta"], lw=1, ms=7)
    ax.text(5, 5.1, "uma fonte, vista pelos dois\nao mesmo tempo (lag zero)", ha="center", fontsize=6.8, color=COR["beta"],
            va="top")
    ax.add_patch(plt.Circle((2.5, 1.0), 0.35, color=EXC))
    ax.add_patch(plt.Circle((7.5, 1.0), 0.35, color=EXC))
    seta(ax, (2.9, 1.0), (7.1, 1.0), cor=EXC, lw=1.2, ms=8)
    ax.text(5, 1.25, "12 ms", ha="center", fontsize=6.8, color=EXC)
    for xe in (2.5, 7.5):
        seta(ax, (xe, 1.38), (xe, 2.35), cor=EXC, lw=1, ms=7)
    ax2 = fig.add_axes([0.44, 0.17, 0.54, 0.72])
    nomes = ["coerência", "|imCoh|", "PLV", "wPLI"]
    xx = np.arange(4)
    for i, (vals, cor, rot) in enumerate(((c1, COR["beta"], "condução de volume (sem interação)"),
                                          (c2, EXC, "interação real com atraso de 12 ms"),
                                          (c3, "#b0bec5", "fontes independentes (controle)"))):
        ax2.bar(xx + (i - 1) * 0.26, vals, 0.26, color=cor, label=rot)
    ax2.set_xticks(xx)
    ax2.set_xticklabels(nomes)
    ax2.set_ylim(0, 1.05)
    ax2.set_ylabel("conectividade alfa (8–12 Hz)")
    ax2.legend(fontsize=7, frameon=False, loc="upper right", bbox_to_anchor=(1.0, 1.12))
    salvar(fig, "conducao_conectividade")
    return c1, c2, c3


def fig_vazamento_validacao():
    """Divisão por janela × por sujeito: vazamento de identidade infla a acurácia."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import GroupKFold, KFold, cross_val_score
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    rng = np.random.default_rng(5)
    n_suj, n_jan, n_feat = 40, 50, 30
    rotulo_suj = np.r_[np.zeros(n_suj // 2), np.ones(n_suj // 2)]
    assinatura = rng.standard_normal((n_suj, n_feat)) * 1.0       # "impressão digital" de cada sujeito
    efeito = np.zeros(n_feat)
    efeito[:3] = 0.25                                               # efeito real, pequeno, do grupo
    X, y, g = [], [], []
    for s in range(n_suj):
        X.append(assinatura[s] + rotulo_suj[s] * efeito + 0.8 * rng.standard_normal((n_jan, n_feat)))
        y += [rotulo_suj[s]] * n_jan
        g += [s] * n_jan
    X, y, g = np.vstack(X), np.array(y), np.array(g)
    clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    acc_jan = cross_val_score(clf, X, y, cv=KFold(5, shuffle=True, random_state=0)).mean()
    acc_suj = cross_val_score(clf, X, y, cv=GroupKFold(5), groups=g).mean()
    fig = plt.figure(figsize=(10.4, 3.4))
    for k, (tit, por_sujeito) in enumerate((("Divisão por janela (errado)", False), ("Divisão por sujeito (certo)", True))):
        ax = fig.add_axes([0.02 + 0.3 * k, 0.12, 0.27, 0.74])
        tela(None, (-1.6, 10.2), (-0.4, 6.2), ax=ax)
        for s in range(6):
            for j in range(10):
                teste = (s == 4) if por_sujeito else ((s * 7 + j * 3) % 5 == 0)
                ax.add_patch(plt.Rectangle((j, 5 - s), 0.85, 0.75, fc=INIB if teste else "#c5cae9", ec="none"))
            ax.text(-0.3, 5.37 - s, f"S{s + 1}", ha="right", va="center", fontsize=7)
        ax.set_title(tit, fontsize=8.5, loc="left", color=INIB if not por_sujeito else FONTE)
    axl = fig.add_axes([0.02, 0.0, 0.6, 0.1])
    axl.axis("off")
    axl.add_patch(plt.Rectangle((0.02, 0.3), 0.025, 0.5, fc="#c5cae9", transform=axl.transAxes))
    axl.text(0.055, 0.55, "janelas de treino", fontsize=7, va="center", transform=axl.transAxes)
    axl.add_patch(plt.Rectangle((0.25, 0.3), 0.025, 0.5, fc=INIB, transform=axl.transAxes))
    axl.text(0.285, 0.55, "janelas de teste", fontsize=7, va="center", transform=axl.transAxes)
    a3 = fig.add_axes([0.70, 0.2, 0.28, 0.62])
    barras = a3.bar([0, 1], [acc_jan, acc_suj], color=[INIB, FONTE], width=0.6)
    a3.axhline(0.5, color=SUAVE, ls="--", lw=0.8)
    a3.text(1.42, 0.505, "acaso", fontsize=7, color=SUAVE, va="bottom", ha="right")
    for b, v in zip(barras, (acc_jan, acc_suj)):
        a3.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{100 * v:.0f} %", ha="center", fontsize=8, fontweight="bold")
    a3.set_xticks([0, 1])
    a3.set_xticklabels(["por janela", "por sujeito"])
    a3.set_ylim(0, 1.1)
    a3.set_ylabel("acurácia (validação cruzada)")
    a3.set_title("Mesmos dados, dois esquemas", fontsize=8.5, loc="left")
    salvar(fig, "vazamento_validacao")
    return acc_jan, acc_suj


FIGURAS = {
    "ecossistema": fig_ecossistema,
    "morlet_resolucao": fig_morlet_resolucao,
    "cluster_permutacao": fig_cluster_permutacao,
    "conducao_conectividade": fig_conducao_conectividade,
    "vazamento_validacao": fig_vazamento_validacao,
}
