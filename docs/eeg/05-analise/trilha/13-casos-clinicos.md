# 13 · Casos clínicos

!!! abstract "Objetivo"
    Aplicar o que foi visto a **problemas clínicos reais**: **(A)** estagiamento automático do sono em polissonografia (Sleep-EDF) com features espectrais e *random forest*, avaliado **entre pacientes**; **(B)** tendências quantitativas de **EEG contínuo** no estilo de UTI (espectrograma comprimido, razão alfa/delta, índice de assimetria); **(C)** **resumo quantitativo de um EEG de repouso** para apoiar o laudo (ritmo posterior, reatividade, simetria, lentificação); **(D)** fluxos com Braindecode para **EEG anormal** (TUH) e **crises epilépticas** (CHB-MIT).

!!! danger "Uso clínico"
    Ferramentas desta página são **educacionais**. Algoritmos de qEEG e IA **não substituem** a leitura por neurofisiologista e não são dispositivos médicos certificados. Em qualquer uso assistencial, siga a regulamentação (ANVISA, FDA, CE/MDR) e valide localmente.

## A. Estagiamento do sono (Sleep-EDF)

### A1. Carregar PSG e hipnograma

```python
import mne
import numpy as np
import pandas as pd
from mne.datasets.sleep_physionet.age import fetch_data

arquivos = fetch_data(subjects=[0, 1], recording=[1])        # 2 pacientes, 1ª noite
mapa_estagios = {"Sleep stage W": 1, "Sleep stage 1": 2, "Sleep stage 2": 3,
                 "Sleep stage 3": 4, "Sleep stage 4": 4, "Sleep stage R": 5}
event_id = {"W": 1, "N1": 2, "N2": 3, "N3": 4, "REM": 5}

def epocas_sono(psg, hyp):
    raw = mne.io.read_raw_edf(psg, stim_channel="Event marker", infer_types=True, preload=True)
    ann = mne.read_annotations(hyp)
    ann.crop(ann[1]["onset"] - 30 * 60, ann[-2]["onset"] + 30 * 60)   # 30 min de vigília antes/depois
    raw.set_annotations(ann, emit_warning=False)
    eventos, _ = mne.events_from_annotations(raw, event_id=mapa_estagios, chunk_duration=30.0)
    presentes = {k: v for k, v in event_id.items() if v in eventos[:, 2]}
    return mne.Epochs(raw, eventos, presentes, tmin=0.0, tmax=30.0 - 1 / raw.info["sfreq"],
                      baseline=None, picks="eeg", preload=True)

ep_treino = epocas_sono(*arquivos[0])
ep_teste = epocas_sono(*arquivos[1])
print(ep_treino.ch_names, "| fs =", ep_treino.info["sfreq"], "Hz")
print("Épocas de 30 s por estágio (treino):", {k: len(ep_treino[k]) for k in ep_treino.event_id})
```

AASM (2007+) une os estágios 3 e 4 de Rechtschaffen-Kales em **N3**. O Sleep-EDF tem 2 canais de EEG: **Fpz-Cz** e **Pz-Oz**.

### A2. Features espectrais e classificador

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score, confusion_matrix, classification_report

BANDAS_SONO = {"delta": (0.5, 4.5), "teta": (4.5, 8.5), "alfa": (8.5, 11.5), "sigma": (11.5, 15.5), "beta": (15.5, 30)}

def features(epochs):
    spec = epochs.compute_psd(method="welch", fmin=0.5, fmax=30.0, n_fft=512)
    psd, f = spec.get_data(return_freqs=True)                 # (épocas, canais, freqs)
    psd /= psd.sum(axis=-1, keepdims=True)                     # potência relativa
    X = [psd[:, :, (f >= a) & (f < b)].sum(axis=-1) for a, b in BANDAS_SONO.values()]
    return np.concatenate(X, axis=1)                           # (épocas, canais × bandas)

X_tr, y_tr = features(ep_treino), ep_treino.events[:, 2]
X_te, y_te = features(ep_teste), ep_teste.events[:, 2]
rf = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42).fit(X_tr, y_tr)
y_pred = rf.predict(X_te)
print(f"Paciente novo: acurácia balanceada = {balanced_accuracy_score(y_te, y_pred):.3f}, "
      f"kappa = {cohen_kappa_score(y_te, y_pred):.3f}")
nomes = [k for k, v in sorted(event_id.items(), key=lambda kv: kv[1]) if v in np.unique(y_te)]
print(classification_report(y_te, y_pred, target_names=nomes, zero_division=0))
print(confusion_matrix(y_te, y_pred))
```

??? example "Resultado obtido (treino em 1 paciente, teste em outro)"
    Acurácia balanceada **0,59**, kappa **0,50**. Desempenho por estágio (F1): W 0,64 · N1 0,16 · N2 0,81 · N3 0,85 · REM 0,27. Com **um único paciente** de treino e só 2 canais, o modelo acerta N2/N3, mas confunde **N1 e REM** (ambos de baixa voltagem e frequência mista; o REM é definido sobretudo por EOG e EMG, que não usamos). Com mais pacientes, mais canais (EOG, EMG) e contexto temporal (épocas vizinhas), o desempenho sobe bastante ([Vallat & Walker, 2021](https://doi.org/10.7554/eLife.70092)).

O **kappa** entre especialistas humanos no estagiamento é ~0,76 ([Rosenberg & Van Hout, 2013](https://doi.org/10.5664/jcsm.2350)). O **N1** é o estágio com pior concordância (humana e automática).

### A3. Hipnograma verdadeiro × previsto

```python
import matplotlib.pyplot as plt
ordem = {1: 5, 5: 4, 2: 3, 3: 2, 4: 1}                         # W, REM, N1, N2, N3 (de cima para baixo)
horas = np.arange(len(y_te)) * 30 / 3600
fig, ax = plt.subplots(figsize=(10, 3))
ax.step(horas, [ordem[v] for v in y_te], where="post", label="especialista")
ax.step(horas, [ordem[v] + 0.1 for v in y_pred], where="post", alpha=0.7, label="modelo")
ax.set_yticks([5, 4, 3, 2, 1]); ax.set_yticklabels(["W", "REM", "N1", "N2", "N3"]); ax.set_xlabel("horas")
ax.legend(); ax.set_title("Hipnograma (paciente de teste)")
```

### A4. Versão com deep learning (Braindecode)

```python
# nao-executar (treino longo; GPU recomendada)
from braindecode.datasets import SleepPhysionet
from braindecode.preprocessing import create_windows_from_events, preprocess, Preprocessor, Filter
from braindecode.models import SleepStagerChambon2018, USleep
ds = SleepPhysionet(subject_ids=range(20), recording_ids=[1], crop_wake_mins=30)
preprocess(ds, [Preprocessor(lambda x: x * 1e6), Filter(l_freq=None, h_freq=30)])
win = create_windows_from_events(ds, window_size_samples=3000, window_stride_samples=3000, preload=True,
                                 mapping={"Sleep stage W": 0, "Sleep stage 1": 1, "Sleep stage 2": 2,
                                          "Sleep stage 3": 3, "Sleep stage 4": 3, "Sleep stage R": 4})
splits = win.split("subject")      # divida por sujeito (ex.: 15 treino, 5 teste)
model = SleepStagerChambon2018(n_chans=2, sfreq=100, n_outputs=5)
```

Modelos sequenciais (USleep, AttnSleep, DeepSleepNet) que olham várias épocas vizinhas chegam a kappa ~0,75–0,80 em bases grandes ([Perslev et al., 2021](https://doi.org/10.1038/s41746-021-00440-5)).

## B. Tendências de EEG contínuo (estilo UTI)

```python
raw_noite = mne.io.read_raw_edf(arquivos[1][0], infer_types=True, preload=True).pick("eeg")
sf = raw_noite.info["sfreq"]
seg = int(30 * sf)
n_seg = raw_noite.n_times // seg
x = raw_noite.get_data()[:, : n_seg * seg].reshape(len(raw_noite.ch_names), n_seg, seg)   # (canais, segmentos, amostras)
psd, f = mne.time_frequency.psd_array_welch(x, sf, fmin=0.5, fmax=30, n_fft=512, verbose=False)
t_h = np.arange(n_seg) * 30 / 3600

# Espectrograma comprimido (CSA) do canal Fpz-Cz
fig, ax = plt.subplots(2, 1, figsize=(11, 5), sharex=True)
ax[0].pcolormesh(t_h, f, 10 * np.log10(psd[0].T * 1e12), shading="auto", cmap="magma", vmin=-10, vmax=25)
ax[0].set_ylabel("Hz"); ax[0].set_title("Espectrograma comprimido (Fpz-Cz)")

# Razão alfa/delta (ADR) e índice de assimetria entre canais (aqui, anterior × posterior)
alfa = psd[..., (f >= 8) & (f < 13)].mean(-1)
delta = psd[..., (f >= 1) & (f < 4)].mean(-1)
adr = alfa / delta
ax[1].plot(t_h, np.log10(adr[0]), label="log ADR Fpz-Cz"); ax[1].plot(t_h, np.log10(adr[1]), label="log ADR Pz-Oz")
ax[1].set_xlabel("horas"); ax[1].legend()
assimetria = (psd[0].sum(-1) - psd[1].sum(-1)) / (psd[0].sum(-1) + psd[1].sum(-1))
print("Índice de assimetria de potência (média, entre os 2 canais):", np.round(assimetria.mean(), 3))
```

Em UTI, os mesmos cálculos (por hemisfério) compõem o **índice de simetria cerebral (BSI)**, monitoram **vasoespasmo** após HSA (queda da ADR) e **crises** (aumento súbito de potência no CSA). Na polissonografia, o CSA mostra os **ciclos de sono** (delta alto em N3; alfa na vigília).

## C. Resumo quantitativo de um EEG de repouso

```python
def resumo_qeeg(raw_oa, raw_of):
    """Resumo quantitativo para apoiar o laudo (não substitui a leitura visual)."""
    occ = [c for c in ["O1", "Oz", "O2"] if c in raw_of.ch_names]
    sf = raw_of.info["sfreq"]
    p_of, f = raw_of.compute_psd(fmin=1, fmax=30, picks="eeg", n_fft=int(4 * sf)).get_data(return_freqs=True)
    p_oa, _ = raw_oa.compute_psd(fmin=1, fmax=30, picks="eeg", n_fft=int(4 * sf)).get_data(return_freqs=True)
    nomes = raw_of.copy().pick("eeg").ch_names
    idx = [nomes.index(c) for c in occ]
    banda = lambda p, a, b: p[..., (f >= a) & (f < b)].mean(-1)
    post = p_of[idx].mean(0)
    m = (f >= 6) & (f <= 14)
    pdr = f[m][np.argmax(post[m])]
    reat = 1 - banda(p_oa[idx], 8, 13).mean() / banda(p_of[idx], 8, 13).mean()
    pares = [("O1", "O2"), ("P3", "P4"), ("C3", "C4"), ("F3", "F4"), ("T7", "T8")]
    assim = {f"{a}/{b}": round(100 * (banda(p_of[nomes.index(a)], 8, 13) - banda(p_of[nomes.index(b)], 8, 13))
                              / (banda(p_of[nomes.index(a)], 8, 13) + banda(p_of[nomes.index(b)], 8, 13)), 1)
             for a, b in pares if a in nomes and b in nomes}
    lent = (banda(p_of, 1, 8) / banda(p_of, 8, 30)).mean()
    achados = []
    achados.append(f"Ritmo dominante posterior: {pdr:.1f} Hz " + ("(normal para adulto)" if pdr >= 8 else "(LENTO: < 8 Hz)"))
    achados.append(f"Reatividade à abertura ocular: {100 * reat:.0f} % " + ("(presente)" if reat > 0.5 else "(REDUZIDA)"))
    achados.append("Assimetria alfa (%): " + ", ".join(f"{k} {v:+.0f}" for k, v in assim.items()) +
                   (" (alguma > 50 %: revisar)" if any(abs(v) > 50 for v in assim.values()) else " (dentro de ±50 %)"))
    achados.append(f"Razão lento/rápido global (1–8 / 8–30 Hz): {lent:.2f}")
    return achados

def carregar(s, run):
    fpath = mne.datasets.eegbci.load_data(subjects=s, runs=[run], update_path=True)[0]
    r = mne.io.read_raw_edf(fpath, preload=True)
    mne.datasets.eegbci.standardize(r)
    return r.set_montage("standard_1005").filter(0.5, 40.0)

for linha in resumo_qeeg(carregar(1, 1), carregar(1, 2)):
    print("•", linha)
```

## D. EEG anormal (TUH) e crises (CHB-MIT) com Braindecode

```python
# nao-executar (TUH requer cadastro e download de dezenas de GB)
from braindecode.datasets import TUHAbnormal
from braindecode.preprocessing import preprocess, Preprocessor, Pick, Resample, create_fixed_length_windows
from braindecode.models import Deep4Net

tuab = TUHAbnormal(path="/dados/tuh_eeg_abnormal/v3.0.1/edf/", target_name="pathological",
                   recording_ids=range(200), preload=False)
canais = ["EEG FP1-REF", "EEG FP2-REF", "EEG F3-REF", "EEG F4-REF", "EEG C3-REF", "EEG C4-REF", "EEG P3-REF",
          "EEG P4-REF", "EEG O1-REF", "EEG O2-REF", "EEG F7-REF", "EEG F8-REF", "EEG T3-REF", "EEG T4-REF",
          "EEG T5-REF", "EEG T6-REF", "EEG A1-REF", "EEG A2-REF", "EEG FZ-REF", "EEG CZ-REF", "EEG PZ-REF"]
preprocess(tuab, [Pick(canais), Preprocessor(lambda x: np.clip(x * 1e6, -800, 800)), Resample(100)])
win = create_fixed_length_windows(tuab, window_size_samples=6000, window_stride_samples=6000,
                                  drop_last_window=True, targets_from="metadata")
splits = tuab.description["train"]       # o TUAB traz a divisão oficial treino/avaliação
model = Deep4Net(n_chans=21, n_outputs=2, n_times=6000)
# Referência: Deep4Net / ShallowFBCSPNet ~85–86 % de acurácia no TUAB (Gemein et al., 2020)
```

```python
# nao-executar (CHB-MIT: ~40 GB; crises em crianças, registros longos)
from braindecode.datasets import CHBMIT
ds = CHBMIT(subject_ids=[1])                 # anotações de crise viram alvos por janela
# Avaliação adequada para crises: sensibilidade por evento, falsos alarmes por hora (FA/h),
# latência de detecção. Métricas por janela superestimam o desempenho.
```

Para crises, use métricas **por evento** (sensibilidade e falsos alarmes/24 h; ex.: `braindecode.training.szcore_event_scores`) e validação **por paciente**. A escassez de crises exige cuidado com desbalanceamento.

## Referências

1. Kemp B, Zwinderman AH, Tuk B, Kamphuisen HAC, Oberyé JJL. Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE Trans Biomed Eng*. 2000;47(9):1185–1194. [doi:10.1109/10.867928](https://doi.org/10.1109/10.867928)
2. Rosenberg RS, Van Hout S. The American Academy of Sleep Medicine inter-scorer reliability program: sleep stage scoring. *J Clin Sleep Med*. 2013;9(1):81–87. [doi:10.5664/jcsm.2350](https://doi.org/10.5664/jcsm.2350)
3. Chambon S, Galtier MN, Arnal PJ, Wainrib G, Gramfort A. A deep learning architecture for temporal sleep stage classification using multivariate and multimodal time series. *IEEE Trans Neural Syst Rehabil Eng*. 2018;26(4):758–769. [doi:10.1109/TNSRE.2018.2813138](https://doi.org/10.1109/TNSRE.2018.2813138)
4. Perslev M, Darkner S, Kempfner L, et al. U-Sleep: resilient high-frequency sleep staging. *npj Digit Med*. 2021;4:72. [doi:10.1038/s41746-021-00440-5](https://doi.org/10.1038/s41746-021-00440-5)
5. Gemein LAW, Schirrmeister RT, Chrabąszcz P, et al. Machine-learning-based diagnostics of EEG pathology. *NeuroImage*. 2020;220:117021. [doi:10.1016/j.neuroimage.2020.117021](https://doi.org/10.1016/j.neuroimage.2020.117021)
6. Obeid I, Picone J. The Temple University Hospital EEG Data Corpus. *Front Neurosci*. 2016;10:196. [doi:10.3389/fnins.2016.00196](https://doi.org/10.3389/fnins.2016.00196)
7. Shoeb AH. *Application of Machine Learning to Epileptic Seizure Onset Detection and Treatment*. PhD Thesis, MIT; 2009. [hdl.handle.net/1721.1/54669](https://hdl.handle.net/1721.1/54669)
8. van Putten MJAM, Tavy DLJ. Continuous quantitative EEG monitoring in hemispheric stroke patients using the brain symmetry index. *Stroke*. 2004;35(11):2489–2492. [doi:10.1161/01.STR.0000144649.49861.1d](https://doi.org/10.1161/01.STR.0000144649.49861.1d)
9. Vallat R, Walker MP. An open-source, high-performance tool for automated sleep staging. *eLife*. 2021;10:e70092. [doi:10.7554/eLife.70092](https://doi.org/10.7554/eLife.70092)
10. Beniczky S, Ryvlin P. Standards for testing and clinical validation of seizure detection devices. *Epilepsia*. 2018;59(S1):9–13. [doi:10.1111/epi.14049](https://doi.org/10.1111/epi.14049)
