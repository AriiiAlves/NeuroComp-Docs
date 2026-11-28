#!/usr/bin/env python
"""
Gera figuras com DADOS REAIS usando o MNE-Python (galeria de visualização).

Dados: EEG Motor Movement/Imagery Dataset (PhysioNet; Schalk et al., 2004),
baixado automaticamente por mne.datasets.eegbci (~2 MB por run).

Uso:
    python scripts/gerar_figuras_mne.py

As figuras são salvas em docs/eeg/assets/figuras/mne/.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import mne  # noqa: E402
import numpy as np  # noqa: E402

mne.set_log_level("ERROR")
RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "docs" / "eeg" / "assets" / "figuras" / "mne"
SAIDA.mkdir(parents=True, exist_ok=True)
PREVIA = os.environ.get("EEG_FIG_PREVIA")


def salvar(fig, nome):
    fig.savefig(SAIDA / f"{nome}.svg", facecolor="white", bbox_inches="tight")
    if PREVIA:
        Path(PREVIA).mkdir(parents=True, exist_ok=True)
        fig.savefig(Path(PREVIA) / f"mne_{nome}.png", facecolor="white", dpi=70, bbox_inches="tight")
    plt.close(fig)
    print(f"  ✓ mne/{nome}.svg")


def carregar(runs, sujeito=1):
    arquivos = mne.datasets.eegbci.load_data(subjects=sujeito, runs=runs, update_path=True)
    raw = mne.concatenate_raws([mne.io.read_raw_edf(f, preload=True) for f in arquivos])
    mne.datasets.eegbci.standardize(raw)               # nomes 10-10 padrão
    raw.set_montage("standard_1005")
    return raw


def main():
    # Repouso: olhos abertos (run 1) e fechados (run 2)
    raw_oa, raw_of = carregar([1]), carregar([2])
    raw_of.filter(1.0, 40.0)

    # 1. Traçado estilo "navegador" (desenhado com matplotlib para controle total do visual)
    picks = ["Fp1", "Fp2", "F7", "F3", "Fz", "F4", "F8", "T7", "C3", "Cz", "C4", "T8",
             "P7", "P3", "Pz", "P4", "P8", "O1", "Oz", "O2"]
    dados, tempos = raw_of.get_data(picks=picks, tmin=10, tmax=15, return_times=True)
    fig, ax = plt.subplots(figsize=(10, 6.5))
    escala = 60e-6
    for i, (ch, x) in enumerate(zip(picks, dados)):
        ax.plot(tempos, (x - x.mean()) / escala - 3 * i, color="#1f3b73", lw=.6)
    ax.set_yticks([-3 * i for i in range(len(picks))]); ax.set_yticklabels(picks)
    ax.set_xlabel("tempo (s)"); ax.set_xlim(tempos[0], tempos[-1])
    ax.plot([tempos[-1] - .05] * 2, [0.5, 1.5], color="#e15759", lw=2)
    ax.text(tempos[-1] - .1, 1.0, "60 µV", ha="right", va="center", color="#e15759", fontsize=8)
    ax.set_title("Olhos fechados, filtro 1–40 Hz, referência original (PhysioNet EEGBCI, sujeito 1): note o alfa posterior")
    for sp in ("left", "top", "right"):
        ax.spines[sp].set_visible(False)
    salvar(fig, "raw_traco")

    # 2. PSD olhos abertos × fechados
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for raw, rot, cor in ((raw_oa, "olhos abertos", "#4e79a7"), (raw_of, "olhos fechados", "#e15759")):
        psd = raw.compute_psd(method="welch", fmin=1, fmax=40, picks=["O1", "Oz", "O2"], n_fft=512)
        p, f = psd.get_data(return_freqs=True)
        ax.semilogy(f, p.mean(0) * 1e12, label=rot, color=cor, lw=1.8)
    ax.axvspan(8, 13, color="#f28e2b", alpha=.15, label="banda alfa")
    ax.set_xlabel("frequência (Hz)"); ax.set_ylabel("PSD (µV²/Hz)"); ax.legend(frameon=False)
    ax.set_title("Bloqueio alfa: PSD occipital (O1, Oz, O2), dados reais")
    salvar(fig, "psd_oa_of")

    # 3. PSD por canal (plot nativo)
    fig = raw_of.compute_psd(fmin=1, fmax=40).plot(show=False, average=False, amplitude=False)
    fig.set_size_inches(8, 3.6)
    salvar(fig, "psd_canais")

    # 4. Topografias de bandas
    psd = raw_of.compute_psd(fmin=1, fmax=40)
    fig = psd.plot_topomap(bands={"Delta (1-4 Hz)": (1, 4), "Teta (4-8 Hz)": (4, 8),
                                  "Alfa (8-13 Hz)": (8, 13), "Beta (13-30 Hz)": (13, 30)},
                           normalize=True, show=False)
    fig.set_size_inches(10, 3)
    salvar(fig, "topomap_bandas")

    # 5. Sensores
    fig = mne.viz.plot_sensors(raw_of.info, show_names=True, show=False)
    fig.set_size_inches(5.5, 5.5)
    salvar(fig, "sensores")

    # 6. Imagética motora: epochs, ERD, imagem
    raw_mi = mne.concatenate_raws([carregar([6, 10, 14], sujeito=k) for k in range(1, 8)])  # 7 sujeitos
    raw_mi.filter(1.0, 40.0)
    events, _ = mne.events_from_annotations(raw_mi, event_id=dict(T1=2, T2=3))
    epochs = mne.Epochs(raw_mi, events, dict(maos=2, pes=3), tmin=-1.0, tmax=4.0,
                        baseline=None, preload=True)
    fig = epochs["maos"].plot_image(picks=["C3"], show=False, title="C3, imagética das mãos")[0]
    salvar(fig, "epochs_image")

    freqs = np.arange(6, 36, 1.0)
    tfr = epochs["maos"].compute_tfr("morlet", freqs=freqs, n_cycles=freqs / 2, picks=["C3", "Cz", "C4"],
                                     return_itc=False, average=True)
    tfr.apply_baseline((-1.0, -0.1), mode="percent")
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.2), sharey=True)
    for ax, ch in zip(axes, ["C3", "Cz", "C4"]):
        tfr.plot(picks=[ch], axes=ax, show=False, colorbar=False, vlim=(-0.6, 0.6), cmap="RdBu_r")
        ax.set_title(ch); ax.axvline(0, color="k", lw=.8)
    fig.suptitle("ERD/ERS durante imagética motora das mãos (7 sujeitos; % relativo ao baseline)", fontsize=10, y=1.04)
    salvar(fig, "tfr_mi")

    # 7. "ERP" de movimento real (run 3): evoked joint
    raw_mv = carregar([3, 7, 11]); raw_mv.filter(0.5, 30.0)
    raw_mv.set_eeg_reference("average")
    ev, _ = mne.events_from_annotations(raw_mv, event_id=dict(T1=2, T2=3))
    # limiar frouxo: este sujeito tem muitas piscadas (sem ICA neste exemplo)
    ep = mne.Epochs(raw_mv, ev, dict(esquerda=2, direita=3), tmin=-0.5, tmax=1.5,
                    baseline=(-0.5, 0), reject=dict(eeg=500e-6), preload=True)
    evk = ep.average()
    fig = evk.plot_joint(times=[0.15, 0.35, 0.6], show=False, title="Média (todas as condições), referência média")
    salvar(fig, "evoked_joint")
    fig = mne.viz.plot_compare_evokeds({"esquerda": ep["esquerda"].average(), "direita": ep["direita"].average()},
                                       picks="Cz", show=False, ci=0.95)[0]
    salvar(fig, "compare_evokeds")


if __name__ == "__main__":
    main()
