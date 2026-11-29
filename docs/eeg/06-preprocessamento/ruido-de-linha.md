# Ruído de linha (50/60 Hz)

!!! abstract "Resumo"
    O ruído de rede elétrica aparece como **pico estreito em 50 ou 60 Hz** (e harmônicos 100/120, 150/180 Hz…), às vezes com sub-harmônicos e modulações. **Prevenir** (impedância, terra, cabos, distância de fontes) é o principal. Se for preciso remover: **passa-baixa abaixo de 50 Hz** já resolve quando não se analisam frequências altas; **notch FIR** é simples, mas cria *ringing* e um "buraco" espectral; ***spectrum fit*** (CleanLine) remove senoides estimadas sem buraco; **ZapLine / ZapLine-plus** separa espacialmente a componente de linha e é muito eficaz em dados multicanal ([de Cheveigné, 2020](https://doi.org/10.1016/j.neuroimage.2019.116356); [Klug & Kloosterman, 2022](https://doi.org/10.1002/hbm.25832)).

## Comparação de métodos

| Método | Princípio | Prós | Contras | Ferramenta |
|---|---|---|---|---|
| Passa-baixa < 45 Hz | Remove tudo acima do corte | Simples, sem artefatos na banda de interesse | Perde beta alto e gama | `raw.filter(None, 40)` |
| **Notch FIR** | Rejeita-banda estreito | Simples | *Ringing*, buraco espectral, distorce transientes | `raw.notch_filter(60)` |
| Notch IIR | Idem, curto | Eficiente | Distorção de fase (use `filtfilt`) | `method="iir"` |
| **Spectrum fit / CleanLine** | Ajusta e subtrai senoides (multitaper, teste F) em janelas | Preserva o espectro vizinho | Falha com ruído não estacionário | `raw.notch_filter(60, method="spectrum_fit")` |
| **ZapLine** | DSS: encontra componentes espaciais dominadas pela linha, filtra só elas | Muito eficaz, preserva o resto | Precisa de vários canais; escolher `nremove` | `meegkit.dss.dss_line` |
| **ZapLine-plus** | ZapLine adaptativo e automático por segmentos | Automático, robusto | Mais lento | `meegkit.dss.dss_line_iter` / EEGLAB |
| Regressão de referência | Canal de referência da rede | — | Exige canal dedicado | — |

## Prática

```python
import mne
import numpy as np
import matplotlib.pyplot as plt

arquivo = mne.datasets.eegbci.load_data(subjects=1, runs=[1], update_path=True)[0]
raw = mne.io.read_raw_edf(arquivo, preload=True)
mne.datasets.eegbci.standardize(raw)

# Para demonstrar, adicionamos 60 Hz de amplitude variável (o registro original tem pouco ruído de linha)
t = raw.times
interferencia = 15e-6 * (1 + 0.5 * np.sin(2 * np.pi * 0.05 * t)) * np.sin(2 * np.pi * 60 * t)
pesos = np.linspace(0.3, 1.5, len(raw.ch_names))[:, None]          # diferente por canal
raw_ruido = raw.copy()
raw_ruido._data += pesos * interferencia
sf = raw.info["sfreq"]                                              # 160 Hz: Nyquist = 80 Hz (sem harmônicos)

# 1) Notch FIR
raw_notch = raw_ruido.copy().notch_filter(60, picks="eeg")
# 2) Spectrum fit (CleanLine)
raw_sfit = raw_ruido.copy().notch_filter(60, picks="eeg", method="spectrum_fit", filter_length="10s")
# 3) ZapLine (meegkit)
from meegkit.dss import dss_line
X = raw_ruido.get_data().T                                          # meegkit: (amostras, canais)
X_limpo, ruido_removido = dss_line(X, fline=60, sfreq=sf, nremove=2)   # nº de componentes de linha removidos
raw_zap = raw_ruido.copy(); raw_zap._data = X_limpo.T

for nome, r in [("original", raw), ("com 60 Hz", raw_ruido), ("notch", raw_notch),
                ("spectrum_fit", raw_sfit), ("ZapLine", raw_zap)]:
    p, f = r.compute_psd(fmin=40, fmax=79, n_fft=640).get_data(return_freqs=True)
    plt.semilogy(f, p.mean(0) * 1e12, label=nome)
    pico = p[:, (f > 59.5) & (f < 60.5)].mean() / p[:, ((f > 50) & (f < 57)) | ((f > 63) & (f < 70))].mean()
    print(f"{nome:13s}: razão de potência em 60 Hz / vizinhança = {pico:7.2f}")
plt.legend(); plt.xlabel("Hz"); plt.ylabel("µV²/Hz")
```

??? example "Resultado obtido (razão de potência 60 Hz / vizinhança; 1 = sem pico)"
    | Sinal | Razão |
    |---|---:|
    | original | 3,2 |
    | com 60 Hz adicionado | 150,9 |
    | notch FIR | 0,05 (**buraco** espectral) |
    | spectrum fit | 1,0 |
    | ZapLine, `nremove=1` | 24,9 |
    | **ZapLine, `nremove=2`** | **3,3** |

    O notch "cava" o espectro abaixo do nível vizinho. O *spectrum fit* e o ZapLine (com o número adequado de componentes) devolvem o espectro ao nível natural. Como a interferência tinha amplitude modulada, foram necessárias **2 componentes** no ZapLine: escolha `nremove` inspecionando o espectro, ou use o **ZapLine-plus** (`dss_line_iter`), que faz isso automaticamente.

!!! tip "Escolha prática"
    1. Se a análise vai até 40 Hz, um **passa-baixa** basta.
    2. Para análises de banda larga, prefira **ZapLine(-plus)** ou **spectrum fit**.
    3. Use notch como último recurso e **não** em dados para ERPs de alta resolução temporal sem verificar o *ringing*.
    4. Informe a frequência da rede no BIDS (`PowerLineFrequency`) e no MNE (`raw.info["line_freq"]`).

## Referências

1. de Cheveigné A. ZapLine: a simple and effective method to remove power line artifacts. *NeuroImage*. 2020;207:116356. [doi:10.1016/j.neuroimage.2019.116356](https://doi.org/10.1016/j.neuroimage.2019.116356)
2. Klug M, Kloosterman NA. Zapline-plus: a Zapline extension for automatic and adaptive removal of frequency-specific noise artifacts in M/EEG. *Hum Brain Mapp*. 2022;43(9):2743–2758. [doi:10.1002/hbm.25832](https://doi.org/10.1002/hbm.25832)
3. Mitra PP, Pesaran B. Analysis of dynamic brain imaging data. *Biophys J*. 1999;76(2):691–708. [doi:10.1016/S0006-3495(99)77236-X](https://doi.org/10.1016/S0006-3495(99)77236-X)
4. Mullen T. *CleanLine EEGLAB plugin*. NITRC; 2012. [nitrc.org/projects/cleanline](https://www.nitrc.org/projects/cleanline)
5. Bigdely-Shamlo N, Mullen T, Kothe C, Su KM, Robbins KA. The PREP pipeline: standardized preprocessing for large-scale EEG analysis. *Front Neuroinform*. 2015;9:16. [doi:10.3389/fninf.2015.00016](https://doi.org/10.3389/fninf.2015.00016)
6. meegkit: Denoising tools for M/EEG processing in Python. [github.com/nbara/python-meegkit](https://github.com/nbara/python-meegkit)
