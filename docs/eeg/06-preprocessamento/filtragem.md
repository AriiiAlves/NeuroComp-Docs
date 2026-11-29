# Filtragem digital

!!! abstract "Resumo"
    Filtros atenuam frequências indesejadas, mas **sempre** alteram o sinal no tempo. Escolhas essenciais: **tipo** (FIR × IIR), **fase** (zero-fase/não causal × causal × fase mínima), **frequência de corte** e **largura da banda de transição** (que determinam comprimento/ordem), **janela** (Hamming, Blackman…). No MNE, o padrão é **FIR zero-fase, projeto *firwin*, janela de Hamming**, com bandas de transição automáticas: seguro para a maioria dos usos. Regras práticas: **passa-alta ≤ 0,1 Hz para ERPs**, 0,5–1 Hz para oscilações e **1 Hz (ou 2 Hz) para treinar a ICA**; filtre **dados contínuos** (não epochs curtas); prefira **não** usar notch se outras soluções forem possíveis.

## Conceitos

| Conceito | Definição |
|---|---|
| **Banda passante** | Frequências preservadas (ganho ≈ 1) |
| **Banda de rejeição** | Frequências atenuadas (ganho ≈ 0) |
| **Banda de transição** | Região entre as duas; mais estreita = filtro mais longo, mais *ringing* |
| **Frequência de corte** | No MNE (FIR): **borda da banda passante** (`l_freq`, `h_freq`); o ponto de −6 dB fica no meio da transição. Em IIR: ponto de −3 dB |
| **Atenuação** | Quanto a banda de rejeição é suprimida (dB) |
| **Ondulação (*ripple*)** | Variação do ganho na banda passante |
| **Resposta ao impulso** | Saída para um pulso unitário; sua **duração** indica quanto o filtro "espalha" eventos no tempo |
| **Atraso de grupo / fase** | Deslocamento temporal por frequência; zero-fase = sem deslocamento (mas não causal) |

## FIR × IIR

![FIR vs IIR](../assets/figuras/filtros_fir_iir.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Passa-alta de 1 Hz a 250 Hz: magnitude, resposta ao impulso do FIR (simétrica, zero-fase) e do IIR Butterworth de 4ª ordem, causal (assimétrica) e aplicada para frente e para trás (`filtfilt`). Gerada com `mne.filter.create_filter`.
///

| Característica | FIR (*finite impulse response*) | IIR (*infinite impulse response*) |
|---|---|---|
| Estabilidade | Sempre estável | Pode ser instável (use SOS) |
| Fase | Linear (simétrico) → zero-fase com compensação de atraso | Não linear; zero-fase com `filtfilt` (ordem dobra) |
| Comprimento/custo | Longo para transições estreitas em baixas frequências | Curto, eficiente |
| Uso típico em EEG | **Padrão** offline (MNE, EEGLAB `pop_eegfiltnew`) | Tempo real, sinais longos, filtros muito estreitos |
| Projeto no MNE | `method="fir", fir_design="firwin"` | `method="iir", iir_params=dict(order=4, ftype="butter", output="sos")` |

### Comprimento do FIR

Para janela de Hamming, o comprimento \(N\) se relaciona com a largura de transição \(\Delta f\):

\[
N \approx 3{,}3\,\frac{f_s}{\Delta f}
\]

Passa-alta de 0,1 Hz com \(\Delta f\) = 0,1 Hz a 500 Hz: \(N \approx\) 16.500 amostras (33 s), ou seja, o filtro "enxerga" 16 s antes e depois de cada ponto. Por isso **filtre o contínuo** e evite filtrar epochs curtas.

### Zero-fase × causal

- **Zero-fase (não causal)**: não desloca picos, mas espalha energia **para antes** do evento (pré-ringing). Um passa-alta pode criar **deflexões antes** de um ERP, e um passa-baixa pode antecipar o início aparente de um componente.
- **Causal (fase mínima)**: não afeta o que vem antes do evento (importante para **latências de início**, como em potenciais de prontidão e em estudos de tempo de reação), mas introduz atraso e distorção de fase. No MNE: `phase="minimum"` (FIR) ou IIR com `phase="forward"`.

## Distorções causadas por filtros

![Distorção](../assets/figuras/filtro_distorcao_erp.svg){ .fig loading=lazy }
/// caption
**Figura 2.** Um componente lento positivo (tipo P3) após passa-altas zero-fase de 0,1, 0,5 e 2 Hz. Cortes altos reduzem a amplitude e **criam ondas negativas antes e depois**, que podem ser confundidas com componentes reais ([Acunzo et al., 2012](https://doi.org/10.1016/j.jneumeth.2012.06.011); [Tanner et al., 2015](https://doi.org/10.1111/psyp.12437)).
///

| Problema | Causa | Prevenção |
|---|---|---|
| Componentes artificiais em ERPs | Passa-alta > 0,1–0,3 Hz | Use 0,01–0,1 Hz; ou detrend linear + baseline |
| *Ringing* (oscilações em torno de transientes) | Transição estreita, filtros longos (notch estreito, passa-baixa íngreme) | Transições mais largas; evitar notch se possível |
| Antecipação de latências | Zero-fase | Fase mínima/causal para análises de *onset* |
| "Espículas" a partir de EMG | Passa-baixa a 15–35 Hz em sinal com EMG | Cuidado na leitura clínica; preferir ICA/rejeição |
| Efeito de borda | Filtragem de segmentos curtos | Filtrar contínuo; *padding* (`pad="reflect_limited"`) |
| Distorção de fase em conectividade | Filtros diferentes entre canais | Mesmo filtro para todos |

## Prática no MNE

```python
import mne
arquivo = mne.datasets.eegbci.load_data(subjects=1, runs=[1], update_path=True)[0]   # dado de exemplo
raw = mne.io.read_raw_edf(arquivo, preload=True)

raw.copy().filter(l_freq=0.1, h_freq=40.0)                     # passa-banda FIR zero-fase (padrão)
raw.copy().filter(l_freq=1.0, h_freq=None)                     # só passa-alta
raw.copy().filter(l_freq=None, h_freq=30.0)                    # só passa-baixa
raw.copy().filter(l_freq=0.1, h_freq=None, l_trans_bandwidth=0.1)    # controla a transição
raw.copy().filter(1.0, 40.0, method="iir",
                  iir_params=dict(order=4, ftype="butter", output="sos"))   # IIR (aplicado com filtfilt)
raw.copy().filter(0.1, None, phase="minimum")                  # FIR de fase mínima (causal)

# Inspecione o filtro antes de usar
h = mne.filter.create_filter(raw.get_data(), raw.info["sfreq"], l_freq=0.1, h_freq=40.0)
mne.viz.plot_filter(h, raw.info["sfreq"])
```

`skip_by_annotation=("edge", "bad_acq_skip")` (padrão) faz o filtro reiniciar em descontinuidades (concatenação, EDF+D).

## Escolhas por objetivo

| Objetivo | Passa-alta | Passa-baixa | Observações |
|---|---|---|---|
| ERP (P3, N400, LPP, CNV) | **0,01–0,1 Hz** | 30–40 Hz | Ver ERP CORE ([Kappenman et al., 2021](https://doi.org/10.1016/j.neuroimage.2020.117465)) |
| ERP precoce (P1, N1, ABR) | 0,1 Hz | 40–100 Hz (ABR: 100–3000 Hz) | — |
| Espectro / oscilações de repouso | 0,5–1 Hz | 45 Hz (ou sem, se analisar gama) | — |
| **Treinar a ICA** | **1–2 Hz** | 100 Hz ou sem | Aplicar a ICA ao dado com o passa-alta final ([Winkler et al., 2015](https://doi.org/10.1109/EMBC.2015.7319296)) |
| BCI de imagética motora | 4–8 Hz | 30–40 Hz | Restrito a μ/β |
| Sono | 0,3 Hz | 35 Hz | AASM |
| Clínico (leitura) | 0,5–1 Hz | 70 Hz | Exibição |
| Deep learning (geral) | 0,5–4 Hz | 38–45 Hz | Depende do modelo/dataset |

## Referências

1. Widmann A, Schröger E, Maess B. Digital filter design for electrophysiological data – a practical approach. *J Neurosci Methods*. 2015;250:34–46. [doi:10.1016/j.jneumeth.2014.08.002](https://doi.org/10.1016/j.jneumeth.2014.08.002)
2. de Cheveigné A, Nelken I. Filters: when, why, and how (not) to use them. *Neuron*. 2019;102(2):280–293. [doi:10.1016/j.neuron.2019.02.039](https://doi.org/10.1016/j.neuron.2019.02.039)
3. Acunzo DJ, MacKenzie G, van Rossum MCW. Systematic biases in early ERP and ERF components as a result of high-pass filtering. *J Neurosci Methods*. 2012;209(1):212–218. [doi:10.1016/j.jneumeth.2012.06.011](https://doi.org/10.1016/j.jneumeth.2012.06.011)
4. Tanner D, Morgan-Short K, Luck SJ. How inappropriate high-pass filters can produce artifactual effects and incorrect conclusions in ERP studies of language and cognition. *Psychophysiology*. 2015;52(8):997–1009. [doi:10.1111/psyp.12437](https://doi.org/10.1111/psyp.12437)
5. Winkler I, Debener S, Müller KR, Tangermann M. On the influence of high-pass filtering on ICA-based artifact reduction in EEG-ERP. *Conf Proc IEEE Eng Med Biol Soc*. 2015:4101–4105. [doi:10.1109/EMBC.2015.7319296](https://doi.org/10.1109/EMBC.2015.7319296)
6. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE: An open resource for human event-related potential research. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
7. MNE-Python. *Background information on filtering*. [mne.tools/stable/auto_tutorials/preprocessing/25_background_filtering.html](https://mne.tools/stable/auto_tutorials/preprocessing/25_background_filtering.html)
8. Oppenheim AV, Schafer RW. *Discrete-Time Signal Processing*. 3rd ed. Pearson; 2010. ISBN 978-0-13-198842-2.
