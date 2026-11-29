# Canais ruins e interpolação

!!! abstract "Resumo"
    Um **canal ruim** tem qualidade comprometida (eletrodo solto, ponte de gel, ruído, plano) durante todo ou grande parte do registro. Detecte com **inspeção visual** + **critérios automáticos** (PREP/PyPREP: desvio, correlação, ruído de alta frequência, plano, RANSAC; LOF do MNE), marque em `raw.info["bads"]` (ou `status=bad` no BIDS) e **interpole** por ***spherical splines*** ([Perrin et al., 1989](https://doi.org/10.1016/0013-4694(89)90180-6)) depois de etapas que precisam excluí-lo (referência média, ICA). Limite prático: interpolar mais de ~10–15 % dos canais, ou vários vizinhos, compromete a topografia.

## Critérios do PREP (Bigdely-Shamlo et al., 2015)

| Critério | Lógica | Pega |
|---|---|---|
| **NaN / plano** | Valores ausentes; MAD ou desvio padrão ~ 0 | Eletrodo desconectado |
| **Desvio (*deviation*)** | z-score robusto da amplitude (IQR) > 5 | Canal muito ruidoso ou com amplitude anômala |
| **Correlação** | Correlação máxima com os outros canais < 0,4 em > 1 % das janelas de 1 s | Canal desacoplado |
| **Ruído de alta frequência** | Razão de amplitude > 50 Hz / < 50 Hz com z robusto > 5 | EMG, mau contato |
| **RANSAC** | Prevê o canal por interpolação de subconjuntos aleatórios; correlação predita × real < 0,75 em > 40 % do tempo | Ruído sutil e localizado |
| **SNR** (PyPREP) | Ruim por correlação **e** por ruído de alta frequência | — |
| **Dropout** (PyPREP) | Trechos planos intermitentes | Contato intermitente |
| **PSD** (PyPREP) | Espectro anômalo | Ver alerta abaixo |

## Detecção na prática

```python
import mne
import numpy as np
from pyprep.find_noisy_channels import NoisyChannels

arquivo = mne.datasets.eegbci.load_data(subjects=1, runs=[1], update_path=True)[0]   # olhos abertos
raw = mne.io.read_raw_edf(arquivo, preload=True)
mne.datasets.eegbci.standardize(raw)
raw.set_montage("standard_1005")

nc = NoisyChannels(raw.copy(), random_state=42)
nc.find_all_bads(ransac=True, channel_wise=False)
ruins = nc.get_bads(as_dict=True)
print({k: v for k, v in ruins.items() if v})

# Alternativa do MNE: Local Outlier Factor
bads_lof, scores = mne.preprocessing.find_bad_channels_lof(raw.copy().filter(1, 40), n_neighbors=20,
                                                          return_scores=True)
print("LOF:", bads_lof)
```

!!! danger "Revise sempre"
    Na [Trilha 02](../05-analise/trilha/02-analise-exploratoria.md#5-detectar-canais-ruins-automaticamente-pyprep), o mesmo algoritmo marcou **O1/O2/Oz** como ruins num registro de olhos fechados, por causa do **alfa fisiológico**. Detecção automática é **triagem**: confirme no traçado e no espectro.

## Interpolação por *spherical splines*

O potencial no couro cabeludo é modelado por uma função na esfera:

\[
V(\mathbf{r}) = c_0 + \sum_{j=1}^{M} c_j\, g(\cos\theta_{j}),\qquad
g(x) = \frac{1}{4\pi}\sum_{n=1}^{\infty}\frac{2n+1}{(n(n+1))^m}P_n(x)
\]

onde \(P_n\) são polinômios de Legendre, \(\theta_j\) o ângulo até o eletrodo \(j\) e \(m\) (tipicamente 4) controla a suavidade. Os coeficientes \(c_j\) são ajustados aos canais bons, e a função é avaliada na posição do canal ruim ([Perrin et al., 1989](https://doi.org/10.1016/0013-4694(89)90180-6)). Requer **posições** (montagem).

```python
raw.info["bads"] = ["T10"]                                  # exemplo
raw_interp = raw.copy().interpolate_bads(reset_bads=True, mode="accurate")
print("Bads após interpolar:", raw_interp.info["bads"])

# Comparar o canal interpolado com o original
orig = raw.get_data(picks="T10")[0]; interp = raw_interp.get_data(picks="T10")[0]
print("Correlação original × interpolado (T10):", np.corrcoef(orig, interp)[0, 1].round(2))
```

## Pontes de gel

```python
bridged_idx, ed_matrix = mne.preprocessing.compute_bridged_electrodes(raw)
print("Pares em ponte:", [(raw.ch_names[i], raw.ch_names[j]) for i, j in bridged_idx])
# mne.preprocessing.interpolate_bridged_electrodes(raw, bridged_idx) reconstrói um "canal virtual" entre os pares
```

## Referências

1. Bigdely-Shamlo N, Mullen T, Kothe C, Su KM, Robbins KA. The PREP pipeline: standardized preprocessing for large-scale EEG analysis. *Front Neuroinform*. 2015;9:16. [doi:10.3389/fninf.2015.00016](https://doi.org/10.3389/fninf.2015.00016)
2. Appelhoff S, Hurst AJ, Lawrence A, et al. PyPREP: a Python implementation of the preprocessing pipeline (PREP) for EEG data. *Zenodo*. 2022. [doi:10.5281/zenodo.6363576](https://doi.org/10.5281/zenodo.6363576)
3. Perrin F, Pernier J, Bertrand O, Echallier JF. Spherical splines for scalp potential and current density mapping. *Electroencephalogr Clin Neurophysiol*. 1989;72(2):184–187. [doi:10.1016/0013-4694(89)90180-6](https://doi.org/10.1016/0013-4694(89)90180-6)
4. Kumaravel VP, Buiatti M, Parise E, Farella E. Adaptable and robust EEG bad channel detection using local outlier factor (LOF). *Sensors*. 2022;22(19):7314. [doi:10.3390/s22197314](https://doi.org/10.3390/s22197314)
5. Jas M, Engemann DA, Bekhti Y, Raimondo F, Gramfort A. Autoreject: automated artifact rejection for MEG and EEG data. *NeuroImage*. 2017;159:417–429. [doi:10.1016/j.neuroimage.2017.06.030](https://doi.org/10.1016/j.neuroimage.2017.06.030)
6. Alschuler DM, Tenke CE, Bruder GE, Kayser J. Identifying electrode bridging from electrical distance distributions: a survey of publicly-available EEG data using a new method. *Clin Neurophysiol*. 2014;125(3):484–490. [doi:10.1016/j.clinph.2013.08.024](https://doi.org/10.1016/j.clinph.2013.08.024)
