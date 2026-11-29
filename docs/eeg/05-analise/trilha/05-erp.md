# 05 · Potenciais evocados: tarefa Flanker (N2 e ERN)

!!! abstract "Objetivo"
    Realizar uma análise de ERP completa num dado real do **ERP CORE**: tarefa **Flanker** (Eriksen), em que o participante indica a direção de uma seta central cercada por setas **congruentes** (`<<<<<`) ou **incongruentes** (`<<><<`). Vamos (1) pré-processar, (2) corrigir piscadas por **regressão de EOG**, (3) construir **metadata** com acerto e tempo de reação, (4) extrair o **N2/P3 travados no estímulo** e (5) a **ERN** (*error-related negativity*) travada na resposta, (6) medir amplitudes e latências e (7) criar **ondas de diferença** e topografias.

Contexto fisiológico: [Potenciais relacionados a eventos](../../01-neurociencia/potenciais-evocados.md) (ERN: monitoramento de erros no cíngulo anterior, aumentada no TOC e na ansiedade).

## 1. Carregar e preparar

```python
import mne
import numpy as np
import pandas as pd

caminho = mne.datasets.erp_core.data_path() / "ERP-CORE_Subject-001_Task-Flankers_eeg.fif"
raw = mne.io.read_raw(caminho, preload=True)
print(raw.info["sfreq"], "Hz |", len(raw.ch_names), "canais")
print(sorted(set(raw.annotations.description)))

raw.set_channel_types({"HEOG_left": "eog", "HEOG_right": "eog", "VEOG_lower": "eog"})
raw.resample(256)                                  # 1024 → 256 Hz (suficiente para ERP; acelera)
raw.filter(0.1, 30.0, picks=["eeg", "eog"])        # ERP: passa-alta ≤ 0,1 Hz
raw.set_eeg_reference(["P9", "P10"])               # referência usada pelo ERP CORE para a ERN
```

## 2. Corrigir piscadas por regressão de EOG

```python
# Bipolares de EOG: vertical (Fp1 - VEOG inferior) e horizontal (esquerdo - direito)
raw_eog = mne.set_bipolar_reference(raw.copy(), anode=["FP1", "HEOG_left"], cathode=["VEOG_lower", "HEOG_right"],
                                    ch_name=["VEOG", "HEOG"], drop_refs=False)
raw_eog.set_channel_types({"VEOG": "eog", "HEOG": "eog"})

modelo_eog = mne.preprocessing.EOGRegression(picks="eeg", picks_artifact=["VEOG", "HEOG"]).fit(raw_eog)
raw_limpo = modelo_eog.apply(raw_eog)
print("Coeficientes de propagação (Fp2, Fz, Cz, Pz) a partir do VEOG:",
      np.round(modelo_eog.coef_[[raw_limpo.ch_names.index(c) for c in ["FP2", "Fz", "Cz", "Pz"]], 0], 3))
```

A regressão estima quanto do sinal ocular "vaza" para cada eletrodo (coeficiente maior nos frontais) e o subtrai ([Gratton et al., 1983](https://doi.org/10.1016/0013-4694(83)90135-9); [Croft & Barry, 2000](https://doi.org/10.1016/S0987-7053(00)00055-1)). A alternativa mais usada hoje é a **ICA** (ver [ICA](../../06-preprocessamento/ica.md)).

## 3. Eventos e metadata (acerto e tempo de reação)

```python
all_events, all_event_id = mne.events_from_annotations(raw_limpo)
metadata, events, event_id = mne.epochs.make_metadata(
    events=all_events, event_id=all_event_id,
    tmin=0.0, tmax=1.5, sfreq=raw_limpo.info["sfreq"],
    row_events=[k for k in all_event_id if k.startswith("stimulus")],
    keep_first="response",
)
# Acerto: lado da resposta == lado do alvo
metadata["lado_alvo"] = np.where(metadata["event_name"].str.endswith("left"), "left", "right")
metadata["acerto"] = metadata["first_response"] == metadata["lado_alvo"]
metadata["congruencia"] = np.where(metadata["event_name"].str.contains("incompatible"), "incongruente", "congruente")
metadata["tr"] = metadata["response"]                       # tempo de reação (s)
print(metadata[["event_name", "congruencia", "first_response", "acerto", "tr"]].head())
print(metadata.groupby("congruencia")[["acerto", "tr"]].mean().round(3))   # efeito de congruência
```

O comportamento já mostra o **efeito Flanker**: incongruentes são mais lentos e com mais erros.

## 4. ERP travado no estímulo (N2, P3)

```python
ep_stim = mne.Epochs(raw_limpo, events, event_id, tmin=-0.2, tmax=0.8, baseline=(-0.2, 0),
                     metadata=metadata, picks="eeg", reject=dict(eeg=150e-6), preload=True)
ep_stim = ep_stim["acerto"]                                  # apenas ensaios corretos
evk_con = ep_stim["congruencia == 'congruente'"].average()
evk_inc = ep_stim["congruencia == 'incongruente'"].average()
print("N ensaios:", evk_con.nave, evk_inc.nave)

mne.viz.plot_compare_evokeds({"congruente": evk_con, "incongruente": evk_inc}, picks="FCz",
                             title="Estímulo: FCz (N2)")
mne.viz.plot_compare_evokeds({"congruente": evk_con, "incongruente": evk_inc}, picks="Pz",
                             title="Estímulo: Pz (P3)")
```

## 5. ERP travado na resposta (ERN e Pe)

```python
resp_id = {k: v for k, v in all_event_id.items() if k.startswith("response")}
ev_resp = all_events[np.isin(all_events[:, 2], list(resp_id.values()))]

# Para cada resposta, descobrir se foi correta: usa a metadata do estímulo anterior
tempo_estimulos = events[:, 0]
acertos = []
for amostra in ev_resp[:, 0]:
    i = np.searchsorted(tempo_estimulos, amostra) - 1      # último estímulo antes da resposta
    acertos.append(bool(metadata["acerto"].iloc[i]) if i >= 0 else np.nan)
md_resp = pd.DataFrame({"acerto": acertos})

ep_resp = mne.Epochs(raw_limpo, ev_resp, resp_id, tmin=-0.4, tmax=0.6, baseline=(-0.4, -0.2),
                     metadata=md_resp, picks="eeg", reject=dict(eeg=150e-6), preload=True)
evk_certo = ep_resp["acerto == True"].average()
evk_erro = ep_resp["acerto == False"].average()
print("Respostas corretas:", evk_certo.nave, "| erros:", evk_erro.nave)

mne.viz.plot_compare_evokeds({"correta": evk_certo, "erro": evk_erro}, picks="FCz", title="Resposta: FCz (ERN)")
```

## 6. Medir amplitudes e latências

```python
def media_janela(evk, canal, t0, t1):
    """Amplitude média (µV) numa janela pré-definida: medida mais robusta que o pico."""
    return evk.copy().pick([canal]).crop(t0, t1).data.mean() * 1e6

print(f"N2 (FCz, 250–350 ms): congruente {media_janela(evk_con, 'FCz', .25, .35):.2f} µV | "
      f"incongruente {media_janela(evk_inc, 'FCz', .25, .35):.2f} µV")
print(f"ERN (FCz, 0–100 ms): correta {media_janela(evk_certo, 'FCz', 0, .1):.2f} µV | "
      f"erro {media_janela(evk_erro, 'FCz', 0, .1):.2f} µV")

ch, lat, amp = evk_erro.copy().pick("FCz").get_peak(tmin=-0.05, tmax=0.15, mode="neg", return_amplitude=True)
print(f"Pico da ERN: {lat * 1000:.0f} ms, {amp * 1e6:.2f} µV")
```

## 7. Ondas de diferença e topografias

```python
dif_n2 = mne.combine_evoked([evk_inc, evk_con], weights=[1, -1])     # incongruente − congruente
dif_ern = mne.combine_evoked([evk_erro, evk_certo], weights=[1, -1])  # erro − correta (ΔERN)
dif_ern.plot_joint(times=[0.05, 0.3], title="ΔERN (erro − correta)")
dif_n2.plot_topomap(times=[0.3], average=0.1)
```

A **ΔERN** deve ser negativa e frontocentral (FCz/Cz) logo após o erro. A **Pe** (positiva, centroparietal, ~200–400 ms) aparece em seguida.

!!! warning "Um sujeito não é um estudo"
    Com poucos erros (frequentemente < 20) a ERN de um indivíduo é ruidosa. Em estudos, recomenda-se **≥ 6–8 erros** por participante para a ERN e médias entre sujeitos (grand average) com estatística apropriada ([Trilha 10](10-estatistica.md)). Relate o número de ensaios por condição.

## Exercícios

1. Substitua a regressão de EOG por ICA (`find_bads_eog`) e compare a ERN.
2. Teste a referência média comum (`"average"`) em vez de P9/P10: o que muda na topografia da ERN?
3. Calcule a latência da área fracionária de 50 % do P3 em Pz para congruentes e incongruentes.

## Referências

1. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE: An open resource for human event-related potential research. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
2. Eriksen BA, Eriksen CW. Effects of noise letters upon the identification of a target letter in a nonsearch task. *Percept Psychophys*. 1974;16(1):143–149. [doi:10.3758/BF03203267](https://doi.org/10.3758/BF03203267)
3. Gehring WJ, Goss B, Coles MGH, Meyer DE, Donchin E. A neural system for error detection and compensation. *Psychol Sci*. 1993;4(6):385–390. [doi:10.1111/j.1467-9280.1993.tb00586.x](https://doi.org/10.1111/j.1467-9280.1993.tb00586.x)
4. Gratton G, Coles MGH, Donchin E. A new method for off-line removal of ocular artifact. *Electroencephalogr Clin Neurophysiol*. 1983;55(4):468–484. [doi:10.1016/0013-4694(83)90135-9](https://doi.org/10.1016/0013-4694(83)90135-9)
5. Croft RJ, Barry RJ. Removal of ocular artifact from the EEG: a review. *Neurophysiol Clin*. 2000;30(1):5–19. [doi:10.1016/S0987-7053(00)00055-1](https://doi.org/10.1016/S0987-7053(00)00055-1)
6. Luck SJ. *An Introduction to the Event-Related Potential Technique*. 2nd ed. MIT Press; 2014. ISBN 978-0-262-52585-5.
7. Olvet DM, Hajcak G. The stability of error-related brain activity with increasing trials. *Psychophysiology*. 2009;46(5):957–961. [doi:10.1111/j.1469-8986.2009.00848.x](https://doi.org/10.1111/j.1469-8986.2009.00848.x)
