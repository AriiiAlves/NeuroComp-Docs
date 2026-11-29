# Rejeição e correção de artefatos

!!! abstract "Resumo"
    Estratégias, da mais simples à mais elaborada: **(1)** **limiares** de amplitude pico a pico ou planos (`reject`/`flat`); **(2)** **anotação automática** de trechos (`annotate_amplitude`, `annotate_muscle_zscore`, `annotate_break`); **(3)** **autoreject**: limiares **por canal** estimados por validação cruzada, com **reparo por interpolação** e rejeição só do que não dá para salvar; **(4)** **ASR** (*Artifact Subspace Reconstruction*), que reconstrói subespaços com explosões de variância em dados contínuos (ideal para EEG móvel); **(5)** **correção** por ICA, regressão de EOG ou SSP. Combine: ICA para artefatos estereotipados (olho, coração) e rejeição/reparo para o que sobra.

## Comparação

| Método | Tipo | Dados | Vantagens | Limitações |
|---|---|---|---|---|
| Limiar pico a pico | Rejeição | Epochs | Simples, transparente | Valor arbitrário; perde ensaios inteiros por 1 canal |
| `annotate_*` | Marcação | Contínuo | Exclui trechos de cálculos posteriores | Parâmetros a ajustar |
| **autoreject (local)** | Reparo + rejeição | Epochs | Limiar por canal ótimo; interpola canais ruins **por epoch** | Custo computacional; exige muitos ensaios |
| autoreject global | Rejeição | Epochs | Limiar único data-driven | Menos fino |
| **ASR** | Reconstrução | Contínuo | Funciona em tempo real; artefatos de movimento | Pode remover sinal cerebral com corte agressivo; precisa de dados de calibração limpos |
| ICA | Correção | Contínuo/epochs | Ótima para olho/coração | Treino e classificação cuidadosos |
| Regressão de EOG | Correção | Contínuo | Simples com canais de EOG | Também remove atividade frontal correlata |
| SSP | Correção (projeção) | Qualquer | Rápido, reversível | Remove uma subdimensão inteira |

## 1. Limiares simples

```python
import mne
import numpy as np

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.set_montage("standard_1005", match_case=False, on_missing="warn")
raw.resample(128).filter(0.1, 30.0).set_eeg_reference("average")
events, event_id = mne.events_from_annotations(raw)
stim_id = {k: v for k, v in event_id.items() if k.startswith("stimulus")}

epochs = mne.Epochs(raw, events, stim_id, tmin=-0.2, tmax=0.8, baseline=(-0.2, 0), picks=["eeg", "eog"],
                    reject=None, preload=True)
ep_lim = epochs.copy().drop_bad(reject=dict(eeg=100e-6, eog=200e-6), flat=dict(eeg=1e-6))
print(f"Limiar fixo: {len(ep_lim)}/{len(epochs)} epochs mantidas")
```

## 2. Anotações automáticas no contínuo

```python
ann_pausas = mne.preprocessing.annotate_break(raw, min_break_duration=10.0, t_start_after_previous=2.0,
                                              t_stop_before_next=2.0)
ann_amp, _ = mne.preprocessing.annotate_amplitude(raw, peak=dict(eeg=300e-6), min_duration=0.05)
raw.set_annotations(raw.annotations + ann_pausas + ann_amp)
print("Trechos BAD:", sum(d.startswith("BAD") for d in raw.annotations.description))
```

`annotate_break` marca pausas entre blocos (sem eventos), que costumam conter movimento e conversa.

## 3. autoreject

```python
from autoreject import AutoReject

ep_eeg = epochs.copy().pick("eeg")
ar = AutoReject(n_interpolate=[1, 4, 8], consensus=np.linspace(0.2, 0.8, 4), cv=5,
                random_state=42, n_jobs=1, verbose=False)
ep_limpo, log = ar.fit_transform(ep_eeg, return_log=True)
print(f"autoreject: {len(ep_limpo)}/{len(ep_eeg)} epochs mantidas")
print("Limiares por canal (µV), 5 primeiros:", {k: round(v * 1e6) for k, v in list(ar.threshes_.items())[:5]})
log.plot("horizontal")            # mapa: canais interpolados (azul) e epochs rejeitadas (vermelho)
```

Como funciona ([Jas et al., 2017](https://doi.org/10.1016/j.neuroimage.2017.06.030)): **(a)** para cada canal, escolhe o limiar pico a pico que minimiza o erro entre dados de validação e a mediana do treino (validação cruzada); **(b)** em cada epoch, canais acima do limiar são marcados; **(c)** se poucos canais estão ruins (≤ `n_interpolate`), eles são **interpolados** naquela epoch; se muitos (≥ `consensus`), a epoch é **rejeitada**. Os hiperparâmetros são escolhidos por validação cruzada.

## 4. ASR (*Artifact Subspace Reconstruction*)

```python
from braindecode.preprocessing import RemoveBursts      # requer: pip install "braindecode[eegprep]"

# ASR deve vir ANTES da referência média (que deixa os dados com posto deficiente) e após um passa-alta
raw_pre = mne.io.read_raw(caminho, preload=True).pick("eeg").resample(128).filter(1.0, 30.0)
raw_asr = raw_pre.copy()
RemoveBursts(cutoff=20).apply(raw_asr)                  # cutoff em desvios padrão (5–100; 20–30 é conservador)
d0, d1 = raw_pre.get_data(), raw_asr.get_data()
mudou = np.abs(d0 - d1) > 5e-6                          # alterações maiores que 5 µV
print(f"ASR alterou > 5 µV em {mudou.mean() * 100:.1f} % das amostras; "
      f"variância total reduzida em {100 * (1 - d1.var() / d0.var()):.0f} %")
```

!!! warning "Posto dos dados"
    ASR (assim como ICA e covariâncias) exige dados de **posto completo**. Aplicado depois da referência média, o algoritmo pode falhar numericamente (no teste deste guia, a saída "explodiu"). Rode-o **antes** de re-referenciar ou remova um canal.

ASR (Kothe & Makeig; [Mullen et al., 2015](https://doi.org/10.1109/TBME.2015.2481482)): **(1)** encontra trechos "limpos" para calibração; **(2)** em janelas deslizantes, faz PCA e identifica componentes cuja variância excede `cutoff` × a da calibração; **(3)** reconstrói esses componentes a partir do resto. Cortes baixos (≤ 10) são agressivos. [Chang et al. (2020)](https://doi.org/10.1109/TBME.2019.2930186) recomendam **20–30**.

## 5. Correção por projeção (SSP) e regressão

```python
# SSP: projetores a partir de epochs centradas em piscadas
projs_eog, eventos_eog = mne.preprocessing.compute_proj_eog(raw, n_eeg=1, ch_name="VEOG_lower",
                                                            reject=None, no_proj=True)
raw_ssp = raw.copy().add_proj(projs_eog).apply_proj()

# Regressão de EOG (ver Trilha 05)
modelo = mne.preprocessing.EOGRegression(picks="eeg", picks_artifact="eog").fit(raw)
raw_reg = modelo.apply(raw)
```

## Quanto rejeitar?

- Relate o **número de epochs** por condição e por sujeito **após** a rejeição. Exclua participantes com dados insuficientes por critério **definido a priori** (por exemplo, < 50 % de epochs mantidas, ou < N mínimo por condição).
- Verifique se a rejeição é **balanceada entre condições** e grupos: rejeição diferencial gera viés.
- Rejeite **menos** quando a ICA já corrigiu os artefatos estereotipados.

## Referências

1. Jas M, Engemann DA, Bekhti Y, Raimondo F, Gramfort A. Autoreject: automated artifact rejection for MEG and EEG data. *NeuroImage*. 2017;159:417–429. [doi:10.1016/j.neuroimage.2017.06.030](https://doi.org/10.1016/j.neuroimage.2017.06.030)
2. Mullen TR, Kothe CAE, Chi YM, et al. Real-time neuroimaging and cognitive monitoring using wearable dry EEG. *IEEE Trans Biomed Eng*. 2015;62(11):2553–2567. [doi:10.1109/TBME.2015.2481482](https://doi.org/10.1109/TBME.2015.2481482)
3. Chang CY, Hsu SH, Pion-Tonachini L, Jung TP. Evaluation of artifact subspace reconstruction for automatic artifact components removal in multi-channel EEG recordings. *IEEE Trans Biomed Eng*. 2020;67(4):1114–1121. [doi:10.1109/TBME.2019.2930186](https://doi.org/10.1109/TBME.2019.2930186)
4. Uusitalo MA, Ilmoniemi RJ. Signal-space projection method for separating MEG or EEG into components. *Med Biol Eng Comput*. 1997;35(2):135–140. [doi:10.1007/BF02534144](https://doi.org/10.1007/BF02534144)
5. Gratton G, Coles MGH, Donchin E. A new method for off-line removal of ocular artifact. *Electroencephalogr Clin Neurophysiol*. 1983;55(4):468–484. [doi:10.1016/0013-4694(83)90135-9](https://doi.org/10.1016/0013-4694(83)90135-9)
6. Urigüen JA, Garcia-Zapirain B. EEG artifact removal—state-of-the-art and guidelines. *J Neural Eng*. 2015;12(3):031001. [doi:10.1088/1741-2560/12/3/031001](https://doi.org/10.1088/1741-2560/12/3/031001)
