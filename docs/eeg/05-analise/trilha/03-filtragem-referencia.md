# 03 · Filtragem e referência

!!! abstract "Objetivo"
    Aplicar e **verificar** filtros (passa-alta, passa-baixa, notch), entender o que cada um faz ao sinal (inclusive **distorções**) e escolher/alterar a **referência** (média, mastoides, bipolar, CSD). Teoria completa em [Filtragem digital](../../06-preprocessamento/filtragem.md) e [Re-referenciamento](../../06-preprocessamento/referenciamento.md).

## 1. Dados

```python
import mne
import numpy as np
import matplotlib.pyplot as plt

f = mne.datasets.eegbci.load_data(subjects=1, runs=[1], update_path=True)[0]
raw = mne.io.read_raw_edf(f, preload=True)
mne.datasets.eegbci.standardize(raw)
raw.set_montage("standard_1005")
raw.info["line_freq"] = 60
```

## 2. Inspecionar o filtro antes de aplicar

```python
filt = mne.filter.create_filter(raw.get_data(), raw.info["sfreq"], l_freq=1.0, h_freq=40.0,
                                method="fir", fir_design="firwin", phase="zero")
mne.viz.plot_filter(filt, raw.info["sfreq"], freq=None, gain=None, flim=(0.1, 80))
print("Comprimento do FIR:", len(filt), "amostras =", len(filt) / raw.info["sfreq"], "s")
```

O MNE escolhe automaticamente a **banda de transição** e o comprimento (regra prática: `l_trans_bandwidth = min(max(0.25·l_freq, 2), l_freq)` e `h_trans_bandwidth = min(max(0.25·h_freq, 2), fs/2 − h_freq)`), e imprime um resumo detalhado (com `verbose=True`).

## 3. Aplicar

```python
raw_f = raw.copy().filter(l_freq=1.0, h_freq=40.0, fir_design="firwin")   # passa-banda 1–40 Hz
raw_notch = raw.copy().notch_filter(freqs=[60], picks="eeg")              # apenas notch em 60 Hz

for nome, r in [("original", raw), ("1–40 Hz", raw_f), ("notch 60", raw_notch)]:
    p, fr = r.compute_psd(fmin=0.5, fmax=79, picks="eeg").get_data(return_freqs=True)
    plt.semilogy(fr, p.mean(0) * 1e12, label=nome)
plt.xlabel("Hz"); plt.ylabel("µV²/Hz"); plt.legend(); plt.title("Efeito dos filtros no espectro")
```

| Objetivo | Configuração típica |
|---|---|
| Leitura clínica | 0,5–70 Hz (+ notch se necessário) |
| ERP | 0,1–30 (ou 40) Hz; **passa-alta ≤ 0,1 Hz** |
| Oscilações/espectro | 0,5 ou 1–45 Hz |
| ICA (cópia para treinar a ICA) | **1** (ou 2) Hz passa-alta |
| Sono | 0,3–35 Hz (EEG) |
| Gama/alta frequência | sem passa-baixa abaixo de 100 Hz; sinal amostrado ≥ 500 Hz |

## 4. Ver a distorção de um passa-alta agressivo

```python
sfreq = 250
t = np.arange(-1, 2, 1 / sfreq)
erp = 8e-6 * np.exp(-((t - 0.4) ** 2) / (2 * 0.1 ** 2))      # componente lento sintético (8 µV)
info = mne.create_info(["sim"], sfreq, "eeg")
sim = mne.io.RawArray(np.tile(erp, 5)[None, :], info)
for lf in [0.1, 0.5, 2.0]:
    y = sim.copy().filter(lf, None, verbose=False).get_data()[0, : t.size]
    plt.plot(t, y * 1e6, label=f"passa-alta {lf} Hz")
plt.plot(t, erp * 1e6, "k", lw=2, label="original"); plt.legend(); plt.xlabel("s"); plt.ylabel("µV")
```

Passa-altas acima de ~0,3 Hz **atenuam** componentes lentos (P3, N400) e **criam deflexões opostas** antes e depois deles ([Tanner et al., 2015](https://doi.org/10.1111/psyp.12437)). Veja a [figura](../../06-preprocessamento/filtragem.md).

## 5. Referência

```python
print("Referência atual: a do registro (este dataset vem sem informação explícita de referência)")

raw_avg = raw_f.copy().set_eeg_reference("average")                 # média comum
raw_mast = raw_f.copy().set_eeg_reference(["T9", "T10"])            # T9/T10: o mais próximo das mastoides neste arranjo
raw_csd = mne.preprocessing.compute_current_source_density(raw_f)   # Laplaciano (independe da referência)

raw_bip = mne.set_bipolar_reference(raw_f.copy(), anode=["Fp1", "F7", "T7", "P7"],
                                    cathode=["F7", "T7", "P7", "O1"], drop_refs=False)
print([c for c in raw_bip.ch_names if "-" in c])

# Comparar a topografia do alfa com cada referência
fig, axes = plt.subplots(1, 3, figsize=(9, 3))
for ax, (nome, r) in zip(axes, [("média", raw_avg), ("T9/T10", raw_mast), ("CSD", raw_csd)]):
    sp = r.compute_psd(fmin=8, fmax=13)
    sp.plot_topomap(bands={nome: (8, 13)}, axes=ax, show=False)
```

!!! warning "Antes de re-referenciar pela média"
    1. **Marque canais ruins** (`raw.info["bads"]`): eles são excluídos da média. Um canal ruim contamina **todos** os outros na média comum.
    2. Inclua **apenas canais de EEG** (o MNE faz isso por padrão).
    3. Com poucos canais (< 32) ou cobertura parcial, a média **não** se aproxima de uma referência neutra.
    4. Depois da referência média, os dados ficam com **posto reduzido em 1**: informe isso à ICA (`n_components` < nº de canais) ou use o cálculo de posto automático do MNE.

## 6. Referência como projetor (reversível)

```python
raw_proj = raw_f.copy().set_eeg_reference("average", projection=True)   # adiciona projetor SSP
print(raw_proj.info["projs"])
raw_proj.apply_proj()                                                  # aplica de fato
```

Útil para fluxos de **localização de fontes**, nos quais o MNE exige referência média como projetor.

## Exercícios

1. Filtre com IIR Butterworth de 4ª ordem (`method="iir"`) e compare com o FIR no domínio do tempo usando um degrau sintético.
2. Calcule a correlação média entre canais vizinhos antes e depois do CSD. O que acontece? Por quê?
3. Faça uma montagem "dupla banana" completa com `set_bipolar_reference` e visualize com `raw.plot()`.

## Referências

1. Widmann A, Schröger E, Maess B. Digital filter design for electrophysiological data – a practical approach. *J Neurosci Methods*. 2015;250:34–46. [doi:10.1016/j.jneumeth.2014.08.002](https://doi.org/10.1016/j.jneumeth.2014.08.002)
2. de Cheveigné A, Nelken I. Filters: when, why, and how (not) to use them. *Neuron*. 2019;102(2):280–293. [doi:10.1016/j.neuron.2019.02.039](https://doi.org/10.1016/j.neuron.2019.02.039)
3. Tanner D, Morgan-Short K, Luck SJ. How inappropriate high-pass filters can produce artifactual effects and incorrect conclusions in ERP studies of language and cognition. *Psychophysiology*. 2015;52(8):997–1009. [doi:10.1111/psyp.12437](https://doi.org/10.1111/psyp.12437)
4. Kayser J, Tenke CE. Issues and considerations for using the scalp surface Laplacian in EEG/ERP research: a tutorial review. *Int J Psychophysiol*. 2015;97(3):189–209. [doi:10.1016/j.ijpsycho.2015.04.012](https://doi.org/10.1016/j.ijpsycho.2015.04.012)
5. Dien J. Issues in the application of the average reference: review, critiques, and recommendations. *Behav Res Methods Instrum Comput*. 1998;30:34–43. [doi:10.3758/BF03209414](https://doi.org/10.3758/BF03209414)
