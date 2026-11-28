# Reamostragem

!!! abstract "Resumo"
    Reduzir a taxa de amostragem (*downsampling*) economiza memória e tempo. Mas, sem **filtro anti-aliasing**, frequências acima da nova Nyquist **dobram** para dentro da banda e contaminam o sinal. `raw.resample()` (FFT ou polifásico) inclui o filtro. `decim=` em `Epochs`/`compute_tfr` apenas descarta amostras, então **exige** um passa-baixa prévio abaixo de `nova_fs/3`. Reamostrar dados contínuos com eventos pode introduzir **jitter** de até 1 amostra: prefira **epocar antes** e decimar, ou reamostrar eventos junto.

## Teoria

Nova taxa \(f_s' = f_s / D\). A nova frequência de Nyquist é \(f_s'/2\). Para evitar aliasing, todo conteúdo acima de \(f_s'/2\) precisa ser removido **antes** de descartar amostras:

\[
x'[n] = (h * x)[nD],\qquad H(f) \approx 0\ \text{para}\ |f| > f_s'/2
\]

Regra prática do MNE para `decim`: passa-baixa ≤ \(f_s'/3\) (margem para a banda de transição).

| Método | Função | Observação |
|---|---|---|
| FFT (padrão) | `raw.resample(sfreq, method="fft")` | Janela no domínio da frequência; pode criar *ringing* nas bordas |
| Polifásico | `raw.resample(sfreq, method="polyphase")` | Filtro FIR + decimação (scipy `resample_poly`); bom para razões inteiras |
| Decimação | `mne.Epochs(..., decim=4)`, `epochs.decimate(4)` | **Sem** filtro: filtre antes |

## Prática

```python
import mne
import numpy as np

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)          # 1024 Hz
events, event_id = mne.events_from_annotations(raw)

# Opção A: reamostrar o contínuo E os eventos juntos (o MNE ajusta os índices)
raw_256, events_256 = raw.copy().filter(0.1, 40).resample(256, events=events)
print(raw_256.info["sfreq"], events[:3, 0], "→", events_256[:3, 0])

# Opção B (preferível para ERPs com latências precisas): epocar no original e decimar
raw_f = raw.copy().filter(0.1, 40)                    # passa-baixa 40 Hz < 256/3 ≈ 85 Hz
stim = {k: v for k, v in event_id.items() if k.startswith("stimulus")}
ep = mne.Epochs(raw_f, events, stim, tmin=-0.2, tmax=0.8, decim=4, preload=True)   # 1024/4 = 256 Hz
print(ep.info["sfreq"])

# Aviso do MNE se o passa-baixa não for suficiente para o decim
ep_ruim = mne.Epochs(raw, events, stim, tmin=-0.2, tmax=0.8, decim=8, preload=False)  # sem filtro: emite aviso
```

!!! warning "Boas práticas"
    - **Não** reamostre abaixo de ~3× a maior frequência de interesse.
    - Se for reamostrar o contínuo, faça-o **depois** de detectar eventos (ou passe `events=`).
    - Para ICA, reamostrar uma cópia (ex.: 250 Hz) acelera o treino sem prejuízo.
    - Ao combinar datasets com taxas diferentes (deep learning), reamostre todos para a mesma taxa **antes** do janelamento.

## Referências

1. Oppenheim AV, Schafer RW. *Discrete-Time Signal Processing*. 3rd ed. Pearson; 2010. ISBN 978-0-13-198842-2.
2. MNE-Python. *Filtering and resampling data*. [mne.tools/stable/auto_tutorials/preprocessing/30_filtering_resampling.html](https://mne.tools/stable/auto_tutorials/preprocessing/30_filtering_resampling.html)
3. Shannon CE. Communication in the presence of noise. *Proc IRE*. 1949;37(1):10–21. [doi:10.1109/JRPROC.1949.232969](https://doi.org/10.1109/JRPROC.1949.232969)
