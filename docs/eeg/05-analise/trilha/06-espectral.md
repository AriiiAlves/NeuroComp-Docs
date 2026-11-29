# 06 · Análise espectral e bandas de frequência

!!! abstract "Objetivo"
    Quantificar o EEG de repouso como um exame de **EEG quantitativo (qEEG)**: espectro de potência (Welch e multitaper), **potência absoluta e relativa por banda**, **topografias**, **frequência do pico alfa individual (IAF)**, **índice de reatividade alfa**, razões (teta/beta, delta/alfa) e **parametrização espectral** (*specparam*) para separar oscilações da componente aperiódica (1/f). Teoria em [Faixas de frequência](../../01-neurociencia/faixas-de-frequencia.md) e [Espectro e tempo-frequência](../mne-tempo-frequencia.md).

## 1. Dados: repouso de olhos abertos e fechados

```python
import mne
import numpy as np
import pandas as pd

def carregar(sujeito, run):
    f = mne.datasets.eegbci.load_data(subjects=sujeito, runs=[run], update_path=True)[0]
    raw = mne.io.read_raw_edf(f, preload=True)
    mne.datasets.eegbci.standardize(raw)
    raw.set_montage("standard_1005")
    raw.filter(0.5, 45.0).set_eeg_reference("average")
    return raw

raw_oa, raw_of = carregar(1, 1), carregar(1, 2)      # olhos abertos (run 1), fechados (run 2)
```

## 2. Espectro: Welch × multitaper

```python
sfreq = raw_of.info["sfreq"]
psd_w = raw_of.compute_psd(method="welch", fmin=1, fmax=45, n_fft=int(4 * sfreq), n_overlap=int(2 * sfreq))
psd_mt = raw_of.compute_psd(method="multitaper", fmin=1, fmax=45, bandwidth=1.0)
print("Resolução Welch:", np.diff(psd_w.freqs)[0], "Hz | multitaper:", np.round(np.diff(psd_mt.freqs)[0], 4), "Hz")
psd_w.plot(average=False, amplitude=False)
```

Janelas de **4 s** dão resolução de **0,25 Hz** (útil para localizar o pico alfa). O multitaper usa o registro inteiro, então a **grade** de frequências é muito fina (Δf = 1/duração ≈ 0,016 Hz), mas a **resolução efetiva** é definida pela `bandwidth` (aqui 1 Hz: suavização de ±0,5 Hz), com variância menor.

## 3. Potência por banda (absoluta e relativa)

```python
BANDAS = {"delta": (1, 4), "teta": (4, 8), "alfa": (8, 13), "beta": (13, 30), "gama": (30, 45)}

def potencia_bandas(spectrum):
    psd, freqs = spectrum.get_data(return_freqs=True)            # V²/Hz, (n_ch, n_freqs)
    df = freqs[1] - freqs[0]
    total = psd.sum(axis=1) * df
    linhas = {}
    for nome, (f1, f2) in BANDAS.items():
        m = (freqs >= f1) & (freqs < f2)
        abs_ = psd[:, m].sum(axis=1) * df                          # integral ≈ soma × Δf (V²)
        linhas[f"{nome}_abs_uV2"] = abs_ * 1e12
        linhas[f"{nome}_rel"] = abs_ / total
    return pd.DataFrame(linhas, index=spectrum.ch_names)

bandas_of = potencia_bandas(psd_w)
print(bandas_of.loc[["Fz", "Cz", "Pz", "O1", "O2"]].round(3))

# Topografias da potência relativa
psd_w.plot_topomap(bands={k: v for k, v in BANDAS.items()}, normalize=True)
```

!!! note "Absoluta × relativa × log"
    - **Absoluta** (µV²) depende de impedância, espessura do crânio e referência.
    - **Relativa** (fração do total) reduz diferenças individuais de amplitude, mas mudanças numa banda alteram todas as outras.
    - Para estatística, use **log** (dB) da potência: a distribuição fica mais próxima da normal.

## 4. Frequência do pico alfa individual (IAF)

```python
psd, freqs = psd_w.get_data(picks=["O1", "Oz", "O2", "PO7", "PO8"], return_freqs=True)
espectro_post = psd.mean(axis=0)
alfa = (freqs >= 7) & (freqs <= 14)

iaf_pico = freqs[alfa][np.argmax(espectro_post[alfa])]
iaf_cog = (freqs[alfa] * espectro_post[alfa]).sum() / espectro_post[alfa].sum()   # centro de gravidade
print(f"IAF (pico): {iaf_pico:.2f} Hz | IAF (centro de gravidade): {iaf_cog:.2f} Hz")
```

Valores normais no adulto: 8,5–11 Hz. Abaixo de 8 Hz sugere lentificação (encefalopatia, demência, fármacos). O **centro de gravidade** é mais robusto quando o pico é largo ou duplo.

## 5. Reatividade alfa e razões espectrais

```python
def potencia_media(raw, picks, f1, f2):
    p, f = raw.compute_psd(fmin=1, fmax=45, picks=picks, n_fft=int(4 * sfreq)).get_data(return_freqs=True)
    return p[:, (f >= f1) & (f < f2)].mean()

occ = ["O1", "Oz", "O2"]
reatividade = (potencia_media(raw_of, occ, 8, 13) - potencia_media(raw_oa, occ, 8, 13)) / potencia_media(raw_of, occ, 8, 13)
print(f"Índice de reatividade alfa: {reatividade:.2f} (fração de supressão ao abrir os olhos)")

tbr = potencia_media(raw_oa, ["Cz"], 4, 8) / potencia_media(raw_oa, ["Cz"], 13, 30)
dar = potencia_media(raw_of, "eeg", 1, 4) / potencia_media(raw_of, "eeg", 8, 13)
print(f"Razão teta/beta em Cz (olhos abertos): {tbr:.2f}  |  Razão delta/alfa global: {dar:.2f}")
```

!!! warning "Interprete razões com cautela"
    A **razão teta/beta** não é um teste diagnóstico de TDAH ([Neurodivergências](../../01-neurociencia/neurodivergencias.md)). A **razão delta/alfa (DAR)** tem valor prognóstico em AVC agudo em séries clínicas ([Finnigan & van Putten, 2013](https://doi.org/10.1016/j.clinph.2012.07.003)), mas depende de montagem, filtros e estado. Use valores normativos do **mesmo protocolo**.

## 6. Parametrização espectral (*specparam*, antigo FOOOF)

```python
from specparam import SpectralModel

modelo = SpectralModel(peak_width_limits=[1, 8], max_n_peaks=6, min_peak_height=0.1,
                       aperiodic_mode="fixed", verbose=False)
modelo.fit(freqs, espectro_post * 1e12, [2, 40])
offset, expoente = modelo.get_params("aperiodic")
picos = modelo.get_params("periodic")                    # linhas: [frequência central, potência, largura]
print(f"Aperiódico: offset = {offset:.2f}, expoente = {expoente:.2f}")
print("Picos (Hz, potência acima do 1/f, largura):")
print(np.round(picos, 2))
modelo.plot()
```

O modelo ajusta \(\log_{10}P(f) = b - \log_{10}(f^{\chi}) + \sum_k G_k(f)\). O **expoente** \(\chi\) reflete a inclinação 1/f (relacionada ao balanço E/I, à idade e ao estado) e os **picos** \(G_k\) são as oscilações verdadeiras, com potência medida **acima** do aperiódico ([Donoghue et al., 2020](https://doi.org/10.1038/s41593-020-00744-x)).

## 7. Vários sujeitos: tabela para estatística

```python
linhas = []
for s in [1, 2, 3, 4, 5]:
    r_oa, r_of = carregar(s, 1), carregar(s, 2)
    sp = r_of.compute_psd(fmin=1, fmax=45, n_fft=int(4 * sfreq), picks=occ)
    p, f = sp.get_data(return_freqs=True)
    m = (f >= 7) & (f <= 14)
    linhas.append({
        "sujeito": s,
        "IAF_Hz": f[m][np.argmax(p.mean(0)[m])],
        "alfa_OF_dB": 10 * np.log10(p[:, (f >= 8) & (f < 13)].mean() * 1e12),
        "reatividade": 1 - potencia_media(r_oa, occ, 8, 13) / potencia_media(r_of, occ, 8, 13),
    })
tabela = pd.DataFrame(linhas)
print(tabela.round(2))
print(tabela.describe().round(2))
```

## Exercícios

1. Repita a seção 3 com **multitaper** e compare as potências relativas.
2. Estime o IAF com o *specparam* (frequência do pico de maior potência entre 7 e 14 Hz) e compare com o método do pico.
3. Calcule o expoente aperiódico em **Fz** e em **Oz**. Há diferença topográfica?

## Referências

1. Welch PD. The use of fast Fourier transform for the estimation of power spectra. *IEEE Trans Audio Electroacoust*. 1967;15(2):70–73. [doi:10.1109/TAU.1967.1161901](https://doi.org/10.1109/TAU.1967.1161901)
2. Klimesch W. EEG alpha and theta oscillations reflect cognitive and memory performance: a review and analysis. *Brain Res Rev*. 1999;29(2-3):169–195. [doi:10.1016/S0165-0173(98)00056-3](https://doi.org/10.1016/S0165-0173(98)00056-3)
3. Corcoran AW, Alday PM, Schlesewsky M, Bornkessel-Schlesewsky I. Toward a reliable, automated method of individual alpha frequency (IAF) quantification. *Psychophysiology*. 2018;55(7):e13064. [doi:10.1111/psyp.13064](https://doi.org/10.1111/psyp.13064)
4. Donoghue T, Haller M, Peterson EJ, et al. Parameterizing neural power spectra into periodic and aperiodic components. *Nat Neurosci*. 2020;23:1655–1665. [doi:10.1038/s41593-020-00744-x](https://doi.org/10.1038/s41593-020-00744-x)
5. Finnigan S, van Putten MJAM. EEG in ischaemic stroke: quantitative EEG can uniquely inform (sub-)acute prognoses and clinical management. *Clin Neurophysiol*. 2013;124(1):10–19. [doi:10.1016/j.clinph.2012.07.003](https://doi.org/10.1016/j.clinph.2012.07.003)
6. Babiloni C, Barry RJ, Başar E, et al. International Federation of Clinical Neurophysiology (IFCN) – EEG research workgroup: recommendations on frequency and topographic analysis of resting state EEG rhythms. Part 1: applications in clinical research studies. *Clin Neurophysiol*. 2020;131(1):285–307. [doi:10.1016/j.clinph.2019.06.234](https://doi.org/10.1016/j.clinph.2019.06.234)
7. Nuwer MR. Assessment of digital EEG, quantitative EEG, and EEG brain mapping. *Neurology*. 1997;49(1):277–292. [doi:10.1212/WNL.49.1.277](https://doi.org/10.1212/WNL.49.1.277)
