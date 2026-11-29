# Análise de componentes independentes (ICA)

!!! abstract "Resumo"
    A ICA decompõe o EEG multicanal em **componentes estatisticamente independentes**, cada um com uma **série temporal** e uma **topografia fixa**. Artefatos com fonte física distinta (**piscadas, movimentos oculares, ECG, EMG, ruído de eletrodo**) costumam ser isolados em poucos componentes, que podem ser **removidos** antes de reconstruir o sinal. Regras práticas: treine a ICA numa cópia com **passa-alta de 1 Hz** (ou 2 Hz), com dados suficientes (≥ ~20·N² amostras, ou ~30·N² para bons resultados, com N = número de canais), **sem segmentos grosseiramente ruins**; classifique os componentes com **ICLabel**, correlação com **EOG/ECG** e inspeção visual; aplique a remoção ao dado com o filtro final (ex.: 0,1 Hz).

## Teoria

### Modelo

\[
\mathbf{x}(t) = \mathbf{A}\,\mathbf{s}(t),\qquad \hat{\mathbf{s}}(t) = \mathbf{W}\,\mathbf{x}(t),\quad \mathbf{W}\approx\mathbf{A}^{-1}
\]

- \(\mathbf{x}\): canais (M); \(\mathbf{s}\): fontes (componentes); \(\mathbf{A}\): **matriz de mistura** (colunas = **topografias** dos componentes); \(\mathbf{W}\): matriz de separação.
- Hipóteses: mistura **linear e instantânea** (válida para condução de volume), fontes **independentes** e **não gaussianas** (no máximo uma gaussiana), número de fontes ≤ número de canais, **estacionariedade** espacial (as fontes não mudam de lugar).
- Ambiguidades: **ordem**, **sinal** e **escala** dos componentes são arbitrários.

![ICA](../assets/figuras/ica_conceito.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Três fontes (alfa, piscada, ruído) misturadas em três canais e recuperadas pela FastICA. A ordem e a escala diferem das originais.
///

### Algoritmos

| Algoritmo | Princípio | No MNE | Observações |
|---|---|---|---|
| **Infomax** / **extended Infomax** | Maximiza a informação mútua entre entrada e saída (≡ máxima verossimilhança); *extended* lida com fontes sub-gaussianas (ex.: ruído de linha) | `method="infomax", fit_params=dict(extended=True)` | Padrão do EEGLAB (`runica`); **recomendado para ICLabel** |
| **FastICA** | Maximiza a não-gaussianidade (negentropia) por iteração de ponto fixo | `method="fastica"` | Rápido; resultados podem variar com a semente |
| **Picard** | Infomax/FastICA otimizados com pré-condicionamento por Hessiana (L-BFGS) | `method="picard", fit_params=dict(ortho=False, extended=True)` | **Converge mais rápido** e de forma mais confiável; equivalente ao Infomax estendido |
| AMICA | Mistura adaptativa de modelos ICA | (EEGLAB) | Considerado o de melhor separação ([Delorme et al., 2012](https://doi.org/10.1371/journal.pone.0030135)), mas lento |
| SOBI | Estatísticas de 2ª ordem (diagonalização conjunta de covariâncias defasadas) | — | Usa estrutura temporal |

### Por que filtrar em 1 Hz para treinar

Derivas lentas são grandes e **não estacionárias**: violam as hipóteses e dominam a decomposição. Um passa-alta de 1–2 Hz melhora muito a separação e a classificação dos componentes ([Winkler et al., 2015](https://doi.org/10.1109/EMBC.2015.7319296); [Klug & Gramann, 2021](https://doi.org/10.1111/ejn.14992)). A matriz \(\mathbf{W}\) aprendida pode então ser **aplicada ao dado filtrado em 0,1 Hz** (para ERPs).

## Prática completa (dados reais do ERP CORE)

```python
import mne
import numpy as np
from mne.preprocessing import ICA
from mne_icalabel import label_components

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.set_montage("standard_1005", match_case=False, on_missing="warn")
raw.resample(256)

raw_final = raw.copy().filter(0.1, 40.0).set_eeg_reference("average")     # dado que será analisado
raw_ica = raw.copy().filter(1.0, 100.0).set_eeg_reference("average")      # cópia para treinar a ICA
```

### 1. Treinar

```python
n_comp = 0.999999                                    # variância explicada (o posto é tratado automaticamente)
ica = ICA(n_components=n_comp, method="picard", fit_params=dict(ortho=False, extended=True),
          max_iter="auto", random_state=97)
ica.fit(raw_ica, picks="eeg", reject_by_annotation=True)
print(ica)                                          # nº de componentes, tempo de ajuste
var5 = ica.get_explained_variance_ratio(raw_ica, components=range(5), ch_type="eeg")["eeg"]
print(f"Variância explicada (conjunta) pelos 5 primeiros componentes: {var5:.2f}")
```

### 2. Classificar componentes

```python
# a) ICLabel: 7 classes (cérebro, músculo, olho, coração, ruído de linha, ruído de canal, outro)
rotulos = label_components(raw_ica, ica, method="iclabel")
for i, (lab, p) in enumerate(zip(rotulos["labels"], rotulos["y_pred_proba"])):
    if i < 12:
        print(f"IC{i:02d}: {lab:16s} p = {p:.2f}")

# b) Correlação com os canais de EOG
eog_inds, eog_scores = ica.find_bads_eog(raw_ica, ch_name=["VEOG_lower", "HEOG_left", "HEOG_right"])
print("Componentes oculares (EOG):", eog_inds)

# c) Visualizar
ica.plot_components(inst=raw_ica, picks=range(min(15, ica.n_components_)))
ica.plot_scores(eog_scores)
if eog_inds:
    ica.plot_properties(raw_ica, picks=eog_inds[:2])
```

!!! tip "Assinaturas típicas dos componentes"
    | Tipo | Topografia | Série temporal | Espectro |
    |---|---|---|---|
    | **Piscada** | Frontal bipolar simétrica (máx. Fp1/Fp2) | Picos grandes esparsos | Energia baixa (< 5 Hz) |
    | **Sacada horizontal** | Frontal lateral com polaridades opostas (F7 × F8) | Degraus | Baixa frequência |
    | **ECG** | Gradiente amplo (esquerda-direita / ântero-posterior) | QRS periódico | Picos harmônicos ~1 Hz |
    | **EMG** | Focal na periferia (temporal) | Ruído rápido | Plano ou crescente > 20 Hz |
    | **Canal ruim** | Um único eletrodo | Ruído/saltos | — |
    | **Cerebral** | Dipolar suave | Oscilatória (ex.: alfa) | Pico em 10 Hz, decaimento 1/f |

### 3. Escolher e remover

```python
olho_iclabel = {i for i, (lab, p) in enumerate(zip(rotulos["labels"], rotulos["y_pred_proba"]))
                if lab == "eye blink" and p > 0.5}
coracao_iclabel = {i for i, (lab, p) in enumerate(zip(rotulos["labels"], rotulos["y_pred_proba"]))
                   if lab == "heart beat" and p > 0.8}
excluir = sorted(set(int(i) for i in eog_inds) | olho_iclabel | coracao_iclabel)
print("Componentes excluídos:", excluir)
ica.exclude = excluir
ica.plot_overlay(raw_final, exclude=excluir, picks="eeg")      # antes × depois
raw_limpo = ica.apply(raw_final.copy())                          # aplica ao dado de 0,1 Hz
```

### 4. Verificar o efeito

```python
piscadas = mne.preprocessing.find_eog_events(raw_final, ch_name="VEOG_lower")   # detectadas no canal de EOG
def amplitude_piscada(r):
    ep = mne.Epochs(r, piscadas, tmin=-0.5, tmax=0.5, baseline=(-0.5, -0.2), picks="eeg", preload=True)
    return np.ptp(ep.average().copy().pick("FP1").data) * 1e6
print(f"{len(piscadas)} piscadas | amplitude média em FP1: antes {amplitude_piscada(raw_final):.0f} µV "
      f"→ depois {amplitude_piscada(raw_limpo):.0f} µV")
ica.save("sub-001_flankers-ica.fif", overwrite=True)
```

??? example "Resultado obtido (execução de teste)"
    - 29 componentes (posto 30 − 1 pela referência média).
    - ICLabel: IC00, IC01, IC03 e IC08 rotulados "eye blink"; vários "muscle artifact" (IC02, IC04, IC07…).
    - `find_bads_eog` encontrou **apenas IC01 e IC08**.
    - Amplitude média da piscada em FP1: **61 µV** antes; **44 µV** removendo só IC01+IC08; **≈ 8 µV** removendo os 4 componentes oculares.

    **Lição:** a correlação com o EOG sozinha **subestimou** os componentes oculares. Combine critérios (ICLabel, EOG, inspeção de topografia e série temporal) e **verifique o resultado** com a média das piscadas antes e depois.

## Armadilhas e boas práticas

!!! warning "Cuidados"
    - **Dados insuficientes**: com poucos minutos e muitos canais a decomposição fica instável. Reduza `n_components` (PCA) se necessário.
    - **Posto**: após referência média ou interpolação, o posto cai. O MNE ajusta automaticamente; não force `n_components` igual ao nº de canais.
    - **Não remova demais**: componentes "mistos" carregam sinal cerebral. Seja conservador fora de olho/coração/ruído claro.
    - **Movimento intenso e EMG generalizado** não são bem separados (não estacionários); prefira rejeição ou ASR.
    - **Reprodutibilidade**: fixe `random_state` e salve o objeto ICA e a lista de componentes excluídos.
    - **Dados de bebês e crianças**: menos canais e mais artefatos. Considere pipelines específicos (HAPPE, MADE).
    - **Relate** o algoritmo, filtro de treino, nº de componentes, critérios e nº de componentes removidos por sujeito.

## Referências

1. Makeig S, Bell AJ, Jung TP, Sejnowski TJ. Independent component analysis of electroencephalographic data. *Adv Neural Inf Process Syst*. 1996;8:145–151. [papers.nips.cc](https://papers.nips.cc/paper/1995/hash/754dda4b1ba34c6fa89716b85d68532b-Abstract.html)
2. Bell AJ, Sejnowski TJ. An information-maximization approach to blind separation and blind deconvolution. *Neural Comput*. 1995;7(6):1129–1159. [doi:10.1162/neco.1995.7.6.1129](https://doi.org/10.1162/neco.1995.7.6.1129)
3. Lee TW, Girolami M, Sejnowski TJ. Independent component analysis using an extended infomax algorithm for mixed subgaussian and supergaussian sources. *Neural Comput*. 1999;11(2):417–441. [doi:10.1162/089976699300016719](https://doi.org/10.1162/089976699300016719)
4. Hyvärinen A, Oja E. Independent component analysis: algorithms and applications. *Neural Netw*. 2000;13(4-5):411–430. [doi:10.1016/S0893-6080(00)00026-5](https://doi.org/10.1016/S0893-6080(00)00026-5)
5. Ablin P, Cardoso JF, Gramfort A. Faster independent component analysis by preconditioning with Hessian approximations. *IEEE Trans Signal Process*. 2018;66(15):4040–4049. [doi:10.1109/TSP.2018.2844203](https://doi.org/10.1109/TSP.2018.2844203)
6. Jung TP, Makeig S, Humphries C, et al. Removing electroencephalographic artifacts by blind source separation. *Psychophysiology*. 2000;37(2):163–178. [doi:10.1111/1469-8986.3720163](https://doi.org/10.1111/1469-8986.3720163)
7. Delorme A, Palmer J, Onton J, Oostenveld R, Makeig S. Independent EEG sources are dipolar. *PLoS One*. 2012;7(2):e30135. [doi:10.1371/journal.pone.0030135](https://doi.org/10.1371/journal.pone.0030135)
8. Pion-Tonachini L, Kreutz-Delgado K, Makeig S. ICLabel: an automated electroencephalographic independent component classifier, dataset, and website. *NeuroImage*. 2019;198:181–197. [doi:10.1016/j.neuroimage.2019.05.026](https://doi.org/10.1016/j.neuroimage.2019.05.026)
9. Li A, Feitelberg J, Saini AP, Höchenberger R, Scheltienne M. MNE-ICALabel: automatically annotating ICA components with ICLabel in Python. *J Open Source Softw*. 2022;7(76):4484. [doi:10.21105/joss.04484](https://doi.org/10.21105/joss.04484)
10. Winkler I, Debener S, Müller KR, Tangermann M. On the influence of high-pass filtering on ICA-based artifact reduction in EEG-ERP. *Conf Proc IEEE Eng Med Biol Soc*. 2015:4101–4105. [doi:10.1109/EMBC.2015.7319296](https://doi.org/10.1109/EMBC.2015.7319296)
11. Klug M, Gramann K. Identifying key factors for improving ICA-based decomposition of EEG data in mobile and stationary experiments. *Eur J Neurosci*. 2021;54(12):8406–8420. [doi:10.1111/ejn.14992](https://doi.org/10.1111/ejn.14992)
12. Dimigen O. Optimizing the ICA-based removal of ocular EEG artifacts from free viewing experiments. *NeuroImage*. 2020;207:116117. [doi:10.1016/j.neuroimage.2019.116117](https://doi.org/10.1016/j.neuroimage.2019.116117)
