# 10 · Estatística para EEG

!!! abstract "Objetivo"
    EEG gera **milhares de testes simultâneos** (canais × tempos × frequências). Sem correção, falsos positivos são garantidos. Vamos aplicar: **(A)** teste de grupo **pareado** (10 sujeitos, alfa de olhos fechados × abertos) com **FDR**, **t-máximo por permutação** e **cluster espacial**; e **(B)** teste **intra-sujeito** entre ensaios (ERN: erro × acerto) com **cluster espaço-temporal**. Também discutimos o que cada método permite concluir.

## Panorama dos métodos

| Método | Controla | Vantagem | Limitação |
|---|---|---|---|
| Bonferroni | FWER | Simples | Muito conservador (testes correlacionados) |
| **FDR** (Benjamini-Hochberg) | Taxa de falsas descobertas | Mais poder | Permite uma fração de falsos positivos |
| **t-máximo por permutação** | FWER | Exato, sem pressupostos paramétricos fortes | Conservador para efeitos difusos |
| **Cluster por permutação** | FWER **sobre o conjunto** | Explora a correlação espaço-temporal; muito poder | **Não** permite afirmar onde/quando exatamente o efeito começa ([Sassenhagen & Draschkow, 2019](https://doi.org/10.1111/psyp.13335)) |
| **TFCE** | FWER (por ponto) | Sem limiar arbitrário de formação de clusters | Computacionalmente caro |
| Janela/ROI *a priori* | — | Máximo poder, simples | Exige hipótese prévia (evita *double dipping*) |
| Modelos mistos (LMM) | — | Modela sujeitos e itens; desbalanceamento | Requer cuidado na especificação |

## A. Teste de grupo pareado: alfa OF × OA em 10 sujeitos

```python
import mne
import numpy as np
from scipy import stats

def potencia_alfa_db(sujeito, run):
    f = mne.datasets.eegbci.load_data(subjects=sujeito, runs=[run], update_path=True)[0]
    raw = mne.io.read_raw_edf(f, preload=True)
    mne.datasets.eegbci.standardize(raw)
    raw.set_montage("standard_1005")
    raw.filter(1.0, 40.0).set_eeg_reference("average")
    p, fr = raw.compute_psd(fmin=1, fmax=40, n_fft=640).get_data(return_freqs=True)
    return 10 * np.log10(p[:, (fr >= 8) & (fr < 13)].mean(axis=1)), raw.info

sujeitos = range(1, 11)
of, oa = [], []
for s in sujeitos:
    a, info = potencia_alfa_db(s, 2); of.append(a)
    b, _ = potencia_alfa_db(s, 1); oa.append(b)
dif = np.array(of) - np.array(oa)                   # (n_sujeitos, n_canais), dB
print("Diferença média OF−OA (dB):", dif.mean().round(2))
```

### A1. t pareado por canal + FDR

```python
t, p = stats.ttest_1samp(dif, 0, axis=0)
rejeita_fdr, p_fdr = mne.stats.fdr_correction(p, alpha=0.05)
rejeita_bonf, p_bonf = mne.stats.bonferroni_correction(p, alpha=0.05)
print(f"Canais significativos: sem correção {np.sum(p < 0.05)}, FDR {rejeita_fdr.sum()}, Bonferroni {rejeita_bonf.sum()} (de {len(p)})")
```

### A2. t-máximo por permutação (inversão de sinais)

```python
T_obs, p_tmax, H0 = mne.stats.permutation_t_test(dif, n_permutations=5000, tail=0, seed=0)
print("Canais significativos (t-máximo):", np.sum(p_tmax < 0.05))
```

No teste pareado, sob H₀ o sinal de cada diferença é intercambiável: a permutação inverte aleatoriamente os sinais por sujeito e guarda o **t máximo** entre canais, o que controla o erro familiar ([Nichols & Holmes, 2002](https://doi.org/10.1002/hbm.1058)).

### A3. Cluster espacial

```python
adjacencia, nomes = mne.channels.find_ch_adjacency(info, ch_type="eeg")
limiar_t = stats.t.ppf(1 - 0.001 / 2, df=len(sujeitos) - 1)     # limiar de formação de cluster: p < 0,001
T_obs, clusters, p_clusters, H0 = mne.stats.permutation_cluster_1samp_test(
    dif, threshold=limiar_t, n_permutations=5000, adjacency=adjacencia, tail=0, seed=0, out_type="mask")
for c, pc in zip(clusters, p_clusters):
    if pc < 0.05:
        print(f"Cluster com {c.sum()} canais, p = {pc:.4f}:", [info.ch_names[i] for i in np.where(c)[0]][:12], "...")

mascara = np.any([c for c, pc in zip(clusters, p_clusters) if pc < 0.05], axis=0) if np.any(p_clusters < 0.05) else None
mne.viz.plot_topomap(T_obs, info, mask=mascara, cmap="RdBu_r", contours=6,
                     mask_params=dict(marker="o", markerfacecolor="w", markersize=5))
```

## B. Teste intra-sujeito: ERN (erro × acerto), cluster espaço-temporal

```python
caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.resample(128).filter(0.1, 20.0).set_eeg_reference(["P9", "P10"])
raw.set_montage("standard_1005", match_case=False, on_missing="warn")
events, event_id = mne.events_from_annotations(raw)
inv = {v: k for k, v in event_id.items()}
stim = [v for k, v in event_id.items() if k.startswith("stimulus")]
linhas = []
for i, (amostra, _, cod) in enumerate(events):
    if inv[cod].startswith("response"):
        ant = events[:i][np.isin(events[:i, 2], stim)]
        if len(ant):
            linhas.append([amostra, 0, 1 if inv[cod].endswith(inv[ant[-1, 2]].split("_")[-1]) else 2])
epochs = mne.Epochs(raw, np.array(linhas), {"correta": 1, "erro": 2}, tmin=-0.2, tmax=0.5,
                    baseline=(-0.2, 0), picks="eeg", reject=dict(eeg=150e-6), preload=True)
X = [epochs[c].get_data().transpose(0, 2, 1) for c in ["erro", "correta"]]   # (ensaios, tempos, canais)
print("Ensaios:", [x.shape[0] for x in X])

adj, _ = mne.channels.find_ch_adjacency(epochs.info, ch_type="eeg")
F_obs, clusters, p_clusters, H0 = mne.stats.spatio_temporal_cluster_test(
    X, n_permutations=1000, adjacency=adj, tail=1, threshold=None, seed=0, out_type="mask")
signif = np.where(p_clusters < 0.05)[0]
for k in signif:
    tt, cc = np.where(clusters[k])
    print(f"Cluster {k}: p = {p_clusters[k]:.3f}, {epochs.times[tt.min()]*1000:.0f}–{epochs.times[tt.max()]*1000:.0f} ms, "
          f"canais: {sorted(set(epochs.ch_names[c] for c in cc))[:10]}")
```

!!! warning "Como relatar um resultado de cluster"
    **Correto:** "houve diferença significativa entre erro e acerto (cluster p = 0,002), sustentada por um cluster frontocentral entre ~0 e 150 ms".
    **Incorreto:** "a diferença começa exatamente em 12 ms em FCz". O teste de cluster não controla o erro sobre a **latência de início** nem sobre **canais individuais** ([Sassenhagen & Draschkow, 2019](https://doi.org/10.1111/psyp.13335); [Maris & Oostenveld, 2007](https://doi.org/10.1016/j.jneumeth.2007.03.024)).

## Tamanho de efeito e poder

```python
d = dif.mean(axis=0) / dif.std(axis=0, ddof=1)                    # d de Cohen pareado por canal
print("d de Cohen (Oz):", d[info.ch_names.index("Oz")].round(2))
```

Relate **tamanhos de efeito com IC** (bootstrap: `mne.stats.bootstrap_confidence_interval`). ERPs típicos exigem dezenas de participantes para efeitos médios. Planeje o tamanho amostral com simulações ou dados piloto ([Boudewyn et al., 2018](https://doi.org/10.1111/psyp.13049)).

## Exercícios

1. Repita A3 com **TFCE** (`threshold=dict(start=0, step=0.2)`) e compare os canais significativos.
2. Em B, troque `tail=1` por `tail=0` e explique a diferença (F é sempre positivo).
3. Analise a diferença OF−OA em **beta** (13–30 Hz). Há efeito?

## Referências

1. Maris E, Oostenveld R. Nonparametric statistical testing of EEG- and MEG-data. *J Neurosci Methods*. 2007;164(1):177–190. [doi:10.1016/j.jneumeth.2007.03.024](https://doi.org/10.1016/j.jneumeth.2007.03.024)
2. Nichols TE, Holmes AP. Nonparametric permutation tests for functional neuroimaging: a primer with examples. *Hum Brain Mapp*. 2002;15(1):1–25. [doi:10.1002/hbm.1058](https://doi.org/10.1002/hbm.1058)
3. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. *J R Stat Soc B*. 1995;57(1):289–300. [doi:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
4. Smith SM, Nichols TE. Threshold-free cluster enhancement. *NeuroImage*. 2009;44(1):83–98. [doi:10.1016/j.neuroimage.2008.03.061](https://doi.org/10.1016/j.neuroimage.2008.03.061)
5. Sassenhagen J, Draschkow D. Cluster-based permutation tests of MEG/EEG data do not establish significance of effect latency or location. *Psychophysiology*. 2019;56(6):e13335. [doi:10.1111/psyp.13335](https://doi.org/10.1111/psyp.13335)
6. Groppe DM, Urbach TP, Kutas M. Mass univariate analysis of event-related brain potentials/fields I: a critical tutorial review. *Psychophysiology*. 2011;48(12):1711–1725. [doi:10.1111/j.1469-8986.2011.01273.x](https://doi.org/10.1111/j.1469-8986.2011.01273.x)
7. Kilner JM. Bias in a common EEG and MEG statistical analysis and how to avoid it. *Clin Neurophysiol*. 2013;124(10):2062–2063. [doi:10.1016/j.clinph.2013.03.024](https://doi.org/10.1016/j.clinph.2013.03.024)
8. Boudewyn MA, Luck SJ, Farrens JL, Kappenman ES. How many trials does it take to get a significant ERP effect? It depends. *Psychophysiology*. 2018;55(6):e13049. [doi:10.1111/psyp.13049](https://doi.org/10.1111/psyp.13049)
