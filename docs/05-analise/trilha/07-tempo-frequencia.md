# 07 · Tempo-frequência: ERD/ERS na imagética motora

!!! abstract "Objetivo"
    Mapear como a potência oscilatória muda no tempo em resposta a um evento. Vamos usar **imagética motora** (imaginar abrir e fechar a mão esquerda ou direita) para observar a **dessincronização relacionada a evento (ERD)** dos ritmos **μ (8–13 Hz)** e **beta (13–30 Hz)** no córtex sensório-motor **contralateral**, a base das interfaces cérebro-computador. Calcularemos TFR por wavelets de Morlet, linha de base em %, topografias, lateralização, ITC (fase) e envelope por Hilbert.

## 1. Dados: imagética das mãos (vários sujeitos)

```python
import mne
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def epochs_imagetica(sujeito):
    arquivos = mne.datasets.eegbci.load_data(subjects=sujeito, runs=[4, 8, 12], update_path=True)
    raw = mne.concatenate_raws([mne.io.read_raw_edf(f, preload=True) for f in arquivos])
    mne.datasets.eegbci.standardize(raw)
    raw.set_montage("standard_1005")
    raw.filter(1.0, 40.0).set_eeg_reference("average")
    events, _ = mne.events_from_annotations(raw, event_id={"T1": 2, "T2": 3})
    return mne.Epochs(raw, events, {"esquerda": 2, "direita": 3}, tmin=-1.5, tmax=4.0,
                      baseline=None, preload=True, reject=dict(eeg=400e-6))

epochs = mne.concatenate_epochs([epochs_imagetica(s) for s in [1, 2, 3, 4, 5]])
print(epochs)
```

Usamos `tmin=-1.5` (1 s de linha de base + margem) e `tmax=4.0` (o alvo dura ~4 s): as **margens** evitam efeitos de borda das wavelets.

## 2. TFR com wavelets de Morlet

```python
freqs = np.arange(6, 36, 1.0)
n_cycles = freqs / 2.0                               # janela ≈ 0,5 s em todas as frequências
print("Largura temporal (FWHM) a 10 Hz:", round(mne.time_frequency.fwhm(10, 5) * 1000), "ms")

tfr = {cond: epochs[cond].compute_tfr("morlet", freqs=freqs, n_cycles=n_cycles, picks=["C3", "Cz", "C4"],
                                      average=True, return_itc=False, decim=2)
       for cond in ["esquerda", "direita"]}
for t in tfr.values():
    t.apply_baseline((-1.0, -0.2), mode="percent")   # ERD/ERS em % do baseline
    t.crop(-1.0, 3.5)                                 # descarta as bordas

fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True, sharey=True)
for i, cond in enumerate(["esquerda", "direita"]):
    for j, ch in enumerate(["C3", "Cz", "C4"]):
        tfr[cond].plot(picks=[ch], axes=axes[i, j], vlim=(-0.5, 0.5), cmap="RdBu_r", colorbar=False, show=False)
        axes[i, j].set_title(f"{cond} · {ch}"); axes[i, j].axvline(0, color="k", lw=0.8)
fig.suptitle("ERD (azul) / ERS (vermelho), % relativo ao baseline")
```

Espera-se **ERD μ/β mais forte em C4 para a mão esquerda** e **em C3 para a mão direita** (contralateral), além de ERD bilateral menor e **rebote beta** (ERS) após o fim da imagética.

## 3. Quantificar o ERD e a lateralização

```python
def erd(tfr_cond, canal, f1, f2, t1=0.5, t2=2.5):
    return tfr_cond.copy().pick([canal]).crop(t1, t2, f1, f2).data.mean() * 100   # %

linhas = []
for cond in ["esquerda", "direita"]:
    for banda, (f1, f2) in {"mu": (8, 13), "beta": (13, 30)}.items():
        linhas.append({"condicao": cond, "banda": banda,
                       "ERD_C3_%": erd(tfr[cond], "C3", f1, f2), "ERD_C4_%": erd(tfr[cond], "C4", f1, f2)})
tabela = pd.DataFrame(linhas)
tabela["lateralizacao_C3-C4"] = tabela["ERD_C3_%"] - tabela["ERD_C4_%"]
print(tabela.round(1))
```

??? example "Resultado obtido com estes 5 sujeitos (execução de teste)"
    | condição | banda | ERD C3 (%) | ERD C4 (%) | C3 − C4 |
    |---|---|---:|---:|---:|
    | esquerda | μ | −22,8 | −5,4 | −17,4 |
    | esquerda | β | −11,6 | −7,5 | −4,0 |
    | direita | μ | −39,9 | −3,2 | −36,7 |
    | direita | β | −39,5 | −2,6 | −37,0 |

    **Interpretação honesta:** neste pequeno grupo, o ERD foi maior em **C3 nas duas condições** (predomínio do hemisfério esquerdo, comum em destros e na imagética de baixa qualidade). Mesmo assim, a **lateralização muda com a mão imaginada** (−37 % para a direita × −17 % para a esquerda), e é esse **contraste** que um classificador de BCI explora. Resultados de livro-texto ("ERD contralateral puro") nem sempre aparecem em sujeitos não treinados: até 15–30 % das pessoas apresentam desempenho fraco em BCI de imagética (*BCI inefficiency*).

## 4. Topografia do ERD μ

```python
tfr_all = epochs.compute_tfr("morlet", freqs=freqs, n_cycles=n_cycles, average=True, decim=2)
tfr_all.apply_baseline((-1.0, -0.2), mode="percent")
tfr_all.plot_topomap(tmin=0.5, tmax=2.5, fmin=8, fmax=13, vlim=(-0.4, 0.4), cmap="RdBu_r")
```

## 5. Atividade evocada × induzida e ITC

```python
power, itc = epochs.compute_tfr("morlet", freqs=freqs, n_cycles=n_cycles, picks=["Cz"],
                                average=True, return_itc=True, decim=2)
itc.plot(picks=["Cz"], vlim=(0, 0.4), cmap="viridis")        # fase consistente entre ensaios (evocada)

induzida = epochs.copy().subtract_evoked().compute_tfr("morlet", freqs=freqs, n_cycles=n_cycles,
                                                       picks=["Cz"], average=True, decim=2)
induzida.apply_baseline((-1.0, -0.2), mode="percent")
print("ITC máxima em Cz:", float(itc.data.max().round(2)))
```

O **ITC** é alto logo após o estímulo visual (resposta evocada) e próximo do valor de acaso no resto. O **ERD** sobrevive à subtração do ERP: é **induzido** (não fase-travado).

## 6. Alternativa: filtro + envelope de Hilbert

```python
ep_mu = epochs.copy().pick(["C3", "C4"]).filter(8, 13).apply_hilbert(envelope=True)
env = ep_mu.get_data()                                         # (ensaios, 2, tempos)
base = env[..., (ep_mu.times >= -1.0) & (ep_mu.times <= -0.2)].mean(axis=-1, keepdims=True)
erd_t = (env / base - 1).mean(axis=0) * 100
plt.figure(); plt.plot(ep_mu.times, erd_t.T); plt.legend(["C3", "C4"]); plt.axvline(0, color="k")
plt.ylabel("ERD/ERS (%)"); plt.xlabel("s"); plt.title("Envelope μ (8–13 Hz) por Hilbert")
```

## Exercícios

1. Use `n_cycles=7` fixo e compare a resolução temporal em 8 Hz e em 30 Hz.
2. Calcule o ERD por sujeito e faça um gráfico de pontos (C3 × C4) para cada mão.
3. Repita com os runs de **movimento real** (3, 7, 11). O ERD é maior ou menor que na imagética?

## Referências

1. Pfurtscheller G, Lopes da Silva FH. Event-related EEG/MEG synchronization and desynchronization: basic principles. *Clin Neurophysiol*. 1999;110(11):1842–1857. [doi:10.1016/S1388-2457(99)00141-8](https://doi.org/10.1016/S1388-2457(99)00141-8)
2. Pfurtscheller G, Neuper C. Motor imagery activates primary sensorimotor area in humans. *Neurosci Lett*. 1997;239(2-3):65–68. [doi:10.1016/S0304-3940(97)00889-6](https://doi.org/10.1016/S0304-3940(97)00889-6)
3. Cohen MX. *Analyzing Neural Time Series Data*. MIT Press; 2014. ISBN 978-0-262-01987-3.
4. Cohen MX. A better way to define and describe Morlet wavelets for time-frequency analysis. *NeuroImage*. 2019;199:81–86. [doi:10.1016/j.neuroimage.2019.05.048](https://doi.org/10.1016/j.neuroimage.2019.05.048)
5. Tallon-Baudry C, Bertrand O. Oscillatory gamma activity in humans and its role in object representation. *Trends Cogn Sci*. 1999;3(4):151–162. [doi:10.1016/S1364-6613(99)01299-1](https://doi.org/10.1016/S1364-6613(99)01299-1)
6. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
7. Blankertz B, Sannelli C, Halder S, et al. Neurophysiological predictor of SMR-based BCI performance. *NeuroImage*. 2010;51(4):1303–1309. [doi:10.1016/j.neuroimage.2010.03.022](https://doi.org/10.1016/j.neuroimage.2010.03.022)
