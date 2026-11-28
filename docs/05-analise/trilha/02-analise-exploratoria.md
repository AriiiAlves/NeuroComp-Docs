# 02 · Análise exploratória e controle de qualidade

!!! abstract "Objetivo"
    Antes de qualquer análise, **avaliar a qualidade** do registro: amplitude por canal, canais planos ou ruidosos, ruído de linha, artefatos, espectro geral, correlação entre canais (pontes de gel) e trechos ruins. Produzir um **relatório de qualidade** reprodutível. É o equivalente a "ler o traçado" antes de interpretar.

## 1. Carregar

```python
import mne
import numpy as np
import pandas as pd

arquivos = mne.datasets.eegbci.load_data(subjects=1, runs=[1, 2], update_path=True)
raws = [mne.io.read_raw_edf(f, preload=True) for f in arquivos]
for r in raws:
    mne.datasets.eegbci.standardize(r)
    r.set_montage("standard_1005")
raw_oa, raw_of = raws            # olhos abertos, olhos fechados
raw = raw_of.copy()
```

## 2. Estatísticas por canal

```python
x = raw.get_data(units="uV")
qc = pd.DataFrame({
    "canal": raw.ch_names,
    "media_uV": x.mean(axis=1),
    "dp_uV": x.std(axis=1),
    "pico_a_pico_uV": np.ptp(x, axis=1),
    "curtose": pd.DataFrame(x.T).kurt().values,
}).set_index("canal")
print(qc.describe().round(1))

# Canais suspeitos: desvio padrão muito baixo (plano) ou muito alto (ruído), robusto (mediana ± k·MAD)
dp = qc["dp_uV"]
mad = np.median(np.abs(dp - dp.median()))
z_robusto = (dp - dp.median()) / (1.4826 * mad)
print("Suspeitos (|z| > 3):", list(qc.index[np.abs(z_robusto) > 3]))
```

## 3. Espectro de todos os canais

```python
spectrum = raw.compute_psd(fmin=0.5, fmax=79)
spectrum.plot(average=False, amplitude=False)     # um traço por canal, em dB
psd, freqs = spectrum.get_data(return_freqs=True)

# Potência relativa no ruído de linha (60 Hz) por canal
linha = (freqs > 58) & (freqs < 62)
viz = ((freqs > 50) & (freqs < 57)) | ((freqs > 63) & (freqs < 70))
razao_linha_db = 10 * np.log10(psd[:, linha].mean(1) / psd[:, viz].mean(1))
print("Excesso de 60 Hz (dB) - 5 piores:",
      sorted(zip(np.round(razao_linha_db, 1), raw.ch_names), reverse=True)[:5])
```

!!! note "Como ler o espectro"
    - Um **pico em 10 Hz** nos canais posteriores é o alfa (esperado de olhos fechados).
    - **Picos estreitos em 50/60 Hz** e harmônicos são ruído de linha.
    - Canal com espectro muito acima dos demais em altas frequências indica **EMG** ou mau contato. Muito abaixo de todos indica canal **plano**.
    - Espectro "sem 1/f" em um canal sugere eletrodo desconectado.

## 4. Correlação entre canais e pontes de gel

```python
corr = np.corrcoef(raw.get_data())
np.fill_diagonal(corr, 0)
i, j = np.unravel_index(np.argmax(corr), corr.shape)
print(f"Par mais correlacionado: {raw.ch_names[i]}–{raw.ch_names[j]} (r = {corr[i, j]:.3f})")

# Detector de pontes de eletrólito (distância elétrica)
bridged_idx, ed_matrix = mne.preprocessing.compute_bridged_electrodes(raw)
print("Pares possivelmente em ponte:", [(raw.ch_names[a], raw.ch_names[b]) for a, b in bridged_idx])
```

## 5. Detectar canais ruins automaticamente (PyPREP)

```python
from pyprep.find_noisy_channels import NoisyChannels

nc = NoisyChannels(raw.copy(), random_state=42)
nc.find_all_bads(ransac=True)
print("Ruins (PREP):", nc.get_bads(as_dict=True))
```

O PREP combina critérios: **amplitude** (desvio robusto), **correlação** com vizinhos, **ruído de alta frequência**, **canais planos/NaN** e **RANSAC** (previsibilidade pelo resto da montagem). Veja [Canais ruins e interpolação](../../06-preprocessamento/canais-ruins.md).

!!! danger "Falso positivo real neste exemplo"
    Ao executar este código (sujeito 1, olhos fechados), o PREP marca **O1, Oz, O2 e PO8** como ruins por *desvio* e *PSD*. **Não são canais ruins**: é o **ritmo alfa fisiológico**, muito mais amplo nos occipitais com os olhos fechados. Já **T8/T10** (ruído de alta frequência, provável EMG temporal) são candidatos legítimos. Lição: **detecção automática exige revisão visual** e conhecimento fisiológico. Em repouso de olhos fechados, rode a detecção num trecho de olhos abertos ou num sinal filtrado acima do alfa, ou ajuste os limiares.

## 6. Anotar trechos ruins automaticamente

```python
# Picos de amplitude (> 200 µV pico) e trechos planos
ann_amp, bads_amp = mne.preprocessing.annotate_amplitude(raw, peak=dict(eeg=200e-6), flat=dict(eeg=0.5e-6),
                                                         bad_percent=5, min_duration=0.05)
print("Anotações de amplitude:", len(ann_amp), "| canais com >5% do tempo ruim:", bads_amp)

# EMG: envelope z-score de 110–140 Hz exige fs > 280 Hz; com 160 Hz usamos 60–75 Hz
ann_musc, scores = mne.preprocessing.annotate_muscle_zscore(raw, threshold=5, ch_type="eeg",
                                                            filter_freq=(60, 75), min_length_good=0.2)
print("Trechos com EMG:", len(ann_musc))
raw.set_annotations(raw.annotations + ann_amp + ann_musc)
```

## 7. Comparar condições: olhos abertos × fechados

```python
for nome, r in [("olhos abertos", raw_oa), ("olhos fechados", raw_of)]:
    p, f = r.compute_psd(fmin=1, fmax=40, picks=["O1", "Oz", "O2"]).get_data(return_freqs=True)
    alfa = p[:, (f >= 8) & (f <= 13)].mean() * 1e12
    print(f"{nome:15s} potência alfa occipital média: {alfa:7.2f} µV²/Hz")
```

Com olhos fechados a potência alfa occipital deve ser **várias vezes maior**: é a **reatividade** do ritmo posterior, um critério de normalidade clínica.

## 8. Relatório HTML de qualidade

```python
report = mne.Report(title="Controle de qualidade: sujeito 1")
report.add_raw(raw, title="Olhos fechados", psd=True, butterfly=True)
report.add_html(qc.round(2).to_html(), title="Estatísticas por canal")
report.save("qc_sujeito01.html", overwrite=True, open_browser=False)
```

## Checklist de qualidade

- [ ] Taxa de amostragem, duração e canais esperados
- [ ] Nomes de canais padronizados e montagem aplicada
- [ ] Nenhum canal plano; canais ruidosos identificados
- [ ] Ruído de linha avaliado (pico e canais afetados)
- [ ] Pontes de gel verificadas
- [ ] Trechos com artefatos grandes anotados (`BAD_*`)
- [ ] Ritmo posterior presente e reativo (repouso)
- [ ] Relatório salvo

## Exercícios

1. Repita para os sujeitos 2 a 5 e monte uma tabela com o nº de canais ruins por sujeito.
2. Varie o `threshold` do `annotate_muscle_zscore` (3, 5, 8) e observe quanto tempo é marcado.
3. Compare a curtose dos canais frontais com a dos occipitais. Qual a explicação fisiológica (piscadas)?

## Referências

1. Bigdely-Shamlo N, Mullen T, Kothe C, Su KM, Robbins KA. The PREP pipeline: standardized preprocessing for large-scale EEG analysis. *Front Neuroinform*. 2015;9:16. [doi:10.3389/fninf.2015.00016](https://doi.org/10.3389/fninf.2015.00016)
2. Tenke CE, Kayser J. A convenient method for detecting electrolyte bridges in multichannel electroencephalogram and event-related potential recordings. *Clin Neurophysiol*. 2001;112(3):545–550. [doi:10.1016/S1388-2457(00)00553-8](https://doi.org/10.1016/S1388-2457(00)00553-8)
3. Muthukumaraswamy SD. High-frequency brain activity and muscle artifacts in MEG/EEG: a review and recommendations. *Front Hum Neurosci*. 2013;7:138. [doi:10.3389/fnhum.2013.00138](https://doi.org/10.3389/fnhum.2013.00138)
4. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
