# MNE: espectro e tempo-frequência

!!! abstract "Resumo"
    - **Espectro** (`compute_psd`): **Welch** (média de periodogramas janelados; robusto e padrão) ou **multitaper** (tapers DPSS; menor variância e resolução controlada por *bandwidth*). Resultado: objeto `Spectrum` (canais × frequências), em V²/Hz.
    - **Tempo-frequência** (`compute_tfr`): **Morlet** (wavelets complexas; `n_cycles` controla o compromisso tempo × frequência), **multitaper** e **Stockwell**. Resultado: `EpochsTFR`/`AverageTFR` (canais × freqs × tempos), com potência, fase ou complexo, e **ITC** (coerência inter-ensaio).
    - Sempre aplique **linha de base** à potência em TFR (dB, %, z-score, razão).

## Fundamentos

**Transformada de Fourier discreta** de \(x[n]\), \(n = 0..N-1\), amostrada a \(f_s\):

\[
X[k] = \sum_{n=0}^{N-1} x[n]\,w[n]\,e^{-j2\pi kn/N},\qquad f_k = k\,\frac{f_s}{N}
\]

**Resolução em frequência**: \(\Delta f = f_s/N = 1/T\) (T = duração da janela). 2 s de janela dão 0,5 Hz.

**PSD (densidade espectral de potência)**, unilateral:

\[
\hat P(f_k) = \frac{2\,|X[k]|^2}{f_s\sum_n w[n]^2}
\]

### Welch

Divide o sinal em segmentos (com sobreposição, tipicamente 50 %), aplica uma janela (Hamming no MNE), calcula o periodograma de cada um e **promedia**. Menor variância às custas de resolução ([Welch, 1967](https://doi.org/10.1109/TAU.1967.1161901)).

### Multitaper

Usa \(K \approx 2NW - 1\) janelas ortogonais (DPSS/Slepian) e promedia os espectros. Controle explícito da **largura de banda** \(W\) (suavização espectral ±W Hz). Ótimo para sinais curtos e para separar picos ([Thomson, 1982](https://doi.org/10.1109/PROC.1982.12433); [Prerau et al., 2017](https://doi.org/10.1152/physiol.00062.2015)).

### Wavelets de Morlet

\[
\psi(t) = A\,e^{-t^2/2\sigma_t^2}\,e^{j2\pi f t},\qquad \sigma_t = \frac{n_{ciclos}}{2\pi f},\qquad \sigma_f = \frac{1}{2\pi\sigma_t}
\]

`n_cycles` maior dá **melhor resolução em frequência** e pior no tempo. Escolha comum: `n_cycles = freqs / 2` (janela de ~0,5 s em todas as frequências) ou fixo em 7.

| Método | Resolução | Melhor para |
|---|---|---|
| Welch | Fixa (janela) | Repouso, sono, espectro médio |
| Multitaper | Controlada (W) | Sinais curtos, sono (espectrogramas), gama |
| Morlet | Varia com f (σ_t ∝ n_cycles/f) | ERD/ERS, oscilações induzidas, ITC |
| Stockwell | Varia com f | Alternativa ao Morlet |
| Hilbert (filtro + envelope) | Depende do filtro | Envelope de banda, PAC |

![Resolução tempo-frequência das wavelets de Morlet](../assets/figuras/morlet_resolucao.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Valores calculados com as fórmulas acima. (A) Wavelets de 10 Hz com 3 e 7 ciclos: \(\sigma_t\) de 48 e 111 ms. (B) As mesmas wavelets no domínio da frequência: \(\sigma_f\) de 3,3 e 1,4 Hz. Ganhar resolução num domínio custa resolução no outro. (C) Com `n_cycles` fixo, a wavelet encurta à medida que a frequência sobe; com `n_cycles = freqs / 2`, a duração fica constante (~160 ms de largura 2σ) em todas as frequências.
///

## API

### `compute_psd`

```python
spectrum = raw.compute_psd(method="welch", fmin=0.5, fmax=45, tmin=None, tmax=None,
                           picks="eeg", reject_by_annotation=True,
                           n_fft=1024, n_overlap=512, n_per_seg=None, window="hamming",
                           average="mean")                  # parâmetros do Welch
spectrum_mt = raw.compute_psd(method="multitaper", bandwidth=2.0, adaptive=False, normalization="length")

psds, freqs = spectrum.get_data(return_freqs=True)        # (n_ch, n_freqs), V²/Hz
spectrum.plot(average=False, dB=True)
spectrum.plot_topomap(bands={"Alfa": (8, 13)}, normalize=False, dB=True)
spectrum.to_data_frame()

ep_spec = epochs.compute_psd(method="multitaper", fmin=1, fmax=40)   # (n_epochs, n_ch, n_freqs)
ep_spec.average()
```

Funções para arrays: `mne.time_frequency.psd_array_welch(x, sfreq, ...)` e `psd_array_multitaper(...)`.

### `compute_tfr`

```python
import numpy as np
freqs = np.logspace(np.log10(4), np.log10(40), 25)
tfr = epochs.compute_tfr(method="morlet", freqs=freqs, n_cycles=freqs / 2,
                         use_fft=True, decim=2, average=True, return_itc=False,
                         output="power")                   # 'power', 'complex', 'phase'
power, itc = epochs.compute_tfr("morlet", freqs, n_cycles=freqs / 2, average=True, return_itc=True)

power.apply_baseline(baseline=(-0.5, -0.1), mode="logratio")   # 'mean','ratio','logratio','percent','zscore','zlogratio'
power.plot(picks=["C3"], cmap="RdBu_r")
power.plot_topomap(tmin=0.5, tmax=1.5, fmin=8, fmax=12)
power.plot_joint(timefreqs=[(0.6, 10), (1.2, 20)])
power.crop(tmin=-0.5, tmax=2.0)        # remova as bordas (efeito de borda das wavelets)
```

| Modo de `apply_baseline` | Fórmula |
|---|---|
| `"mean"` | \(P - \bar P_b\) |
| `"ratio"` | \(P / \bar P_b\) |
| `"logratio"` | \(\log_{10}(P/\bar P_b)\) (× 10 → dB) |
| `"percent"` | \((P - \bar P_b)/\bar P_b\) (ERD/ERS %) |
| `"zscore"` | \((P - \bar P_b)/\sigma_b\) |
| `"zlogratio"` | z-score do log |

### ITC (*inter-trial coherence* / *phase-locking*)

\[
\text{ITC}(f,t) = \left|\frac{1}{N}\sum_{k=1}^{N}\frac{F_k(f,t)}{|F_k(f,t)|}\right|
\]

Vai de 0 (fases aleatórias) a 1 (fase idêntica em todos os ensaios). Mede atividade **evocada** (fase-travada). Viés com poucos ensaios: o valor esperado sob o nulo é ≈ \(\sqrt{\pi/(4N)}\).

### Evocado × induzido

- **Potência total** = TFR de cada ensaio, depois média.
- **Evocada** = TFR do ERP médio.
- **Induzida** ≈ TFR de cada ensaio após **subtrair o ERP** (`epochs.copy().subtract_evoked()`), depois média.

### Funções para arrays e utilitários

| Função | Descrição |
|---|---|
| `mne.time_frequency.tfr_array_morlet(data, sfreq, freqs, n_cycles, output)` | TFR em NumPy `(n_epochs, n_ch, n_times)` |
| `tfr_array_multitaper`, `tfr_array_stockwell` | Idem |
| `mne.time_frequency.morlet(sfreq, freqs, n_cycles)` | As wavelets |
| `mne.time_frequency.fwhm(freq, n_cycles)` | Largura temporal (FWHM) da wavelet |
| `csd_morlet`, `csd_multitaper`, `csd_fourier` | Densidade espectral cruzada (beamformer DICS, conectividade) |
| `mne.time_frequency.stft`, `istft` | STFT |

## Armadilhas

!!! warning "Cuidados"
    1. **Efeitos de borda**: wavelets "veem" além da epoch. Crie epochs mais longas e recorte depois (`crop`).
    2. **Resolução**: com janela de 1 s não se separam picos distantes 0,5 Hz.
    3. **Linha de base em dB/%** é obrigatória para comparar frequências (o 1/f domina a potência bruta).
    4. **Potência de banda** mistura componente periódica e aperiódica: considere *specparam*. Veja [Trilha 06](trilha/06-espectral.md).
    5. **Picos harmônicos** e formas não senoidais (μ, ondas agudas) geram potência em múltiplos da frequência fundamental.

## Referências

1. Welch PD. The use of fast Fourier transform for the estimation of power spectra. *IEEE Trans Audio Electroacoust*. 1967;15(2):70–73. [doi:10.1109/TAU.1967.1161901](https://doi.org/10.1109/TAU.1967.1161901)
2. Thomson DJ. Spectrum estimation and harmonic analysis. *Proc IEEE*. 1982;70(9):1055–1096. [doi:10.1109/PROC.1982.12433](https://doi.org/10.1109/PROC.1982.12433)
3. Prerau MJ, Brown RE, Bianchi MT, Ellenbogen JM, Purdon PL. Sleep neurophysiological dynamics through the lens of multitaper spectral analysis. *Physiology*. 2017;32(1):60–92. [doi:10.1152/physiol.00062.2015](https://doi.org/10.1152/physiol.00062.2015)
4. Tallon-Baudry C, Bertrand O. Oscillatory gamma activity in humans and its role in object representation. *Trends Cogn Sci*. 1999;3(4):151–162. [doi:10.1016/S1364-6613(99)01299-1](https://doi.org/10.1016/S1364-6613(99)01299-1)
5. Cohen MX. *Analyzing Neural Time Series Data*. MIT Press; 2014. ISBN 978-0-262-01987-3.
6. Cohen MX. A better way to define and describe Morlet wavelets for time-frequency analysis. *NeuroImage*. 2019;199:81–86. [doi:10.1016/j.neuroimage.2019.05.048](https://doi.org/10.1016/j.neuroimage.2019.05.048)
7. Stockwell RG, Mansinha L, Lowe RP. Localization of the complex spectrum: the S transform. *IEEE Trans Signal Process*. 1996;44(4):998–1001. [doi:10.1109/78.492555](https://doi.org/10.1109/78.492555)
8. Pfurtscheller G, Lopes da Silva FH. Event-related EEG/MEG synchronization and desynchronization: basic principles. *Clin Neurophysiol*. 1999;110(11):1842–1857. [doi:10.1016/S1388-2457(99)00141-8](https://doi.org/10.1016/S1388-2457(99)00141-8)
