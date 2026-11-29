# 08 · Conectividade funcional

!!! abstract "Objetivo"
    Estimar a **conectividade funcional** (dependência estatística entre sinais de diferentes regiões) no EEG de repouso: **coerência**, **coerência imaginária**, **PLV**, **wPLI** e **correlação de envelope ortogonalizada**. Vamos mostrar na prática como a **condução de volume** infla medidas sensíveis a lag zero e como medidas robustas (wPLI, imCoh) e o **Laplaciano (CSD)** a reduzem. Também calcularemos métricas simples de rede e um teste com **dados substitutos**.

![Condução de volume e medidas de conectividade](../../assets/figuras/conducao_conectividade.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Simulação com 120 épocas de 2 s, banda alfa. Com **condução de volume** (uma única fonte vista pelos dois eletrodos, sem interação), coerência (0,66) e PLV (0,56) ficam altas, mas a coerência imaginária (0,03) e o wPLI (0,09) ficam no nível do controle com fontes independentes (~0,1). Com uma **interação real** em que a segunda fonte repete a primeira 12 ms depois, todas as medidas sobem, inclusive imCoh (0,49) e wPLI (0,85). Medidas que ignoram a defasagem zero são cegas à mistura instantânea, mas também a interações reais de atraso zero.
///

## 1. Dados: repouso de olhos fechados, 19 canais 10-20

```python
import mne
import numpy as np
import matplotlib.pyplot as plt
from mne_connectivity import spectral_connectivity_epochs, envelope_correlation, degree
from mne_connectivity.viz import plot_connectivity_circle

f = mne.datasets.eegbci.load_data(subjects=1, runs=[2], update_path=True)[0]
raw = mne.io.read_raw_edf(f, preload=True)
mne.datasets.eegbci.standardize(raw)
raw.set_montage("standard_1005")
canais = "Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2".split()
raw.pick(canais).filter(1.0, 40.0).set_eeg_reference("average")
epochs = mne.make_fixed_length_epochs(raw, duration=2.0, preload=True)
print(epochs)
```

## 2. Coerência, imCoh, PLV e wPLI na banda alfa

```python
metodos = ["coh", "imcoh", "plv", "wpli"]
con = spectral_connectivity_epochs(epochs, method=metodos, mode="multitaper",
                                   fmin=8.0, fmax=13.0, faverage=True, verbose=False)
matrizes = {m: np.abs(c.get_data(output="dense")[:, :, 0]) for m, c in zip(metodos, con)}

fig, axes = plt.subplots(1, 4, figsize=(14, 3.6))
for ax, m in zip(axes, metodos):
    M = matrizes[m] + matrizes[m].T            # matriz simétrica (a saída é triangular inferior)
    im = ax.imshow(M, vmin=0, vmax=1, cmap="viridis")
    ax.set_title(m); ax.set_xticks(range(len(canais))); ax.set_xticklabels(canais, rotation=90, fontsize=6)
    ax.set_yticks(range(len(canais))); ax.set_yticklabels(canais, fontsize=6)
fig.colorbar(im, ax=axes, shrink=0.7)
```

## 3. Condução de volume: conectividade × distância entre eletrodos

```python
pos = np.array([epochs.info["chs"][epochs.ch_names.index(c)]["loc"][:3] for c in canais])
dist = np.linalg.norm(pos[:, None] - pos[None], axis=-1) * 100       # cm
iu = np.tril_indices(len(canais), k=-1)
for m in metodos:
    r = np.corrcoef(dist[iu], matrizes[m][iu])[0, 1]
    print(f"{m:6s}: correlação com a distância = {r:+.2f} | média = {matrizes[m][iu].mean():.2f}")
```

??? example "Resultado obtido (sujeito 1, olhos fechados)"
    | Medida | Média entre pares | Correlação com a distância |
    |---|---:|---:|
    | coh | 0,57 | +0,03 |
    | imcoh | 0,08 | +0,10 |
    | plv | 0,76 | +0,11 |
    | wpli | 0,39 | +0,13 |

**Interpretação.** Coerência e PLV são **altas em quase todos os pares**, inclusive entre eletrodos distantes. Neste registro, o alfa de olhos fechados é amplo e síncrono e, somado à **referência média** (que espalha a atividade de todos os canais), produz dependência de lag zero em toda a cabeça. Por isso a relação com a distância some. Medidas que descartam a parte instantânea (**imCoh**, **wPLI**) têm valores muito menores e capturam apenas interações **com atraso de fase**, menos contaminadas por fontes comuns ([Nolte et al., 2004](https://doi.org/10.1016/j.clinph.2004.04.029); [Vinck et al., 2011](https://doi.org/10.1016/j.neuroimage.2011.01.055)). A comparação mostra por que coh/PLV no escalpo **não devem** ser interpretadas diretamente como comunicação entre regiões.

## 4. O efeito do Laplaciano (CSD)

```python
epochs_csd = mne.preprocessing.compute_current_source_density(epochs)
con_csd = spectral_connectivity_epochs(epochs_csd, method="coh", mode="multitaper",
                                       fmin=8.0, fmax=13.0, faverage=True, verbose=False)
M_csd = np.abs(con_csd.get_data(output="dense")[:, :, 0])
print("Coerência média: referência média =", matrizes["coh"][iu].mean().round(2),
      "| CSD =", M_csd[iu].mean().round(2))
```

## 5. Gráfico circular das conexões mais fortes (wPLI)

```python
M = matrizes["wpli"]
plot_connectivity_circle(M, canais, n_lines=20, title="wPLI alfa (20 conexões mais fortes)",
                         facecolor="white", textcolor="black", colormap="viridis", show=False)
```

## 6. Correlação de envelope ortogonalizada (alfa)

```python
ep_alfa = epochs.copy().filter(8, 13)
data_analitico = ep_alfa.copy().apply_hilbert().get_data()     # complexo
env_corr = envelope_correlation(data_analitico, names=canais, orthogonalize="pairwise")
E = env_corr.combine().get_data(output="dense")[:, :, 0]       # média entre epochs
print("Correlação de envelope média (ortogonalizada):", np.round(E[iu].mean(), 3))
```

## 7. Métricas de rede e teste com dados substitutos

```python
limiar = np.percentile(matrizes["wpli"][iu], 80)               # mantém as 20 % conexões mais fortes
grau = degree(matrizes["wpli"] + matrizes["wpli"].T, threshold_prop=0.2)
print("Grau (nº de conexões fortes) por canal:", dict(zip(canais, grau)))

# Substitutos: embaralhar as epochs de forma independente por canal destrói o acoplamento real
rng = np.random.default_rng(0)
dados = epochs.get_data()
nulos = []
for _ in range(20):
    emb = np.stack([dados[rng.permutation(len(dados)), c] for c in range(dados.shape[1])], axis=1)
    c_nulo = spectral_connectivity_epochs(emb, method="wpli", sfreq=epochs.info["sfreq"], mode="multitaper",
                                          fmin=8.0, fmax=13.0, faverage=True, verbose=False)
    nulos.append(np.abs(c_nulo.get_data(output="dense")[:, :, 0])[iu].max())
p = (np.sum(np.array(nulos) >= matrizes["wpli"][iu].max()) + 1) / (len(nulos) + 1)
print(f"wPLI máximo observado = {matrizes['wpli'][iu].max():.2f}; p (máximo vs nulo) ≈ {p:.3f}")
```

Com 20 substitutos o menor *p* possível é 1/21 ≈ 0,048, o valor obtido aqui. Em análises reais use **≥ 1000** permutações. Comparar com o **máximo** da distribuição nula controla o erro do tipo I para todos os pares ao mesmo tempo.

!!! warning "Boas práticas em conectividade"
    - Prefira **medidas robustas à condução de volume** ou análise em **espaço de fontes** (com vazamento de fontes corrigido).
    - Iguale o **número de epochs** entre grupos/condições (PLV e coerência são enviesados por N; use PPC ou `wpli2_debiased`).
    - Diferenças de **potência** alteram estimativas de fase (SNR). Controle a potência.
    - Use **substitutos** e correção para comparações múltiplas (há \(n(n-1)/2\) pares).
    - Interprete "conectividade" como **dependência estatística**, não como conexão anatômica ou causal.

## Exercícios

1. Repita para olhos abertos (run 1) e compare a wPLI alfa média.
2. Calcule a conectividade em teta (4–8 Hz) e beta (13–30 Hz).
3. Faça a análise com `spectral_connectivity_time` (por epoch) e compare a variabilidade.

## Referências

1. Bastos AM, Schoffelen JM. A tutorial review of functional connectivity analysis methods and their interpretational pitfalls. *Front Syst Neurosci*. 2016;9:175. [doi:10.3389/fnsys.2015.00175](https://doi.org/10.3389/fnsys.2015.00175)
2. Nolte G, Bai O, Wheaton L, et al. Identifying true brain interaction from EEG data using the imaginary part of coherency. *Clin Neurophysiol*. 2004;115(10):2292–2307. [doi:10.1016/j.clinph.2004.04.029](https://doi.org/10.1016/j.clinph.2004.04.029)
3. Vinck M, Oostenveld R, van Wingerden M, Battaglia F, Pennartz CMA. An improved index of phase-synchronization for electrophysiological data in the presence of volume-conduction, noise and sample-size bias. *NeuroImage*. 2011;55(4):1548–1565. [doi:10.1016/j.neuroimage.2011.01.055](https://doi.org/10.1016/j.neuroimage.2011.01.055)
4. Lachaux JP, Rodriguez E, Martinerie J, Varela FJ. Measuring phase synchrony in brain signals. *Hum Brain Mapp*. 1999;8(4):194–208. [doi:10.1002/(SICI)1097-0193(1999)8:4<194::AID-HBM4>3.0.CO;2-C](https://doi.org/10.1002/(SICI)1097-0193(1999)8:4%3C194::AID-HBM4%3E3.0.CO;2-C)
5. Hipp JF, Hawellek DJ, Corbetta M, Siegel M, Engel AK. Large-scale cortical correlation structure of spontaneous oscillatory activity. *Nat Neurosci*. 2012;15:884–890. [doi:10.1038/nn.3101](https://doi.org/10.1038/nn.3101)
6. Srinivasan R, Winter WR, Ding J, Nunez PL. EEG and MEG coherence: measures of functional connectivity at distinct spatial scales of neocortical dynamics. *J Neurosci Methods*. 2007;166(1):41–52. [doi:10.1016/j.jneumeth.2007.06.026](https://doi.org/10.1016/j.jneumeth.2007.06.026)
7. Rubinov M, Sporns O. Complex network measures of brain connectivity: uses and interpretations. *NeuroImage*. 2010;52(3):1059–1069. [doi:10.1016/j.neuroimage.2009.10.003](https://doi.org/10.1016/j.neuroimage.2009.10.003)
