# Eventos, anotações e epochs

!!! abstract "Resumo"
    - **Evento** (MNE `events`): marca **pontual** em uma amostra, guardada como matriz inteira `(n, 3)` = `[amostra, valor_anterior, código]`, com um dicionário `event_id` (`{"deviant": 2}`). Vem de **canais de trigger** (`find_events`) ou de anotações (`events_from_annotations`).
    - **Anotação** (MNE `Annotations`): intervalo com **`onset` (s), `duration` (s), `description` (texto)** e, opcionalmente, canais específicos. Serve para eventos de tarefa **e** para marcar **artefatos** (`BAD_*`), estados (sono, olhos fechados), crises e bordas de segmentos (`EDGE`). É o que o EDF+/BrainVision/BIDS armazenam.
    - **Epoch**: recorte do sinal contínuo em janelas fixas **relativas a eventos** (`tmin` a `tmax`), com correção de linha de base e rejeição. Objetos `Epochs` (3D: épocas × canais × tempos) são a base de ERPs, análises por ensaio e aprendizado de máquina. Também existem **epochs de comprimento fixo** (sem eventos) para EEG de repouso e sono.

## Relação entre os conceitos

```mermaid
flowchart LR
    TRIG["Canal de trigger<br/>(STI, Status)"] -- "mne.find_events" --> EV["events<br/>(n, 3) amostras"]
    FILE["Arquivo: EDF+ / .vmrk / BIDS _events.tsv"] -- "leitura" --> ANN["raw.annotations<br/>onset, duration, description"]
    ANN -- "mne.events_from_annotations" --> EV
    EV -- "mne.annotations_from_events" --> ANN
    EV --> EPO["mne.Epochs<br/>(n_epochs, n_ch, n_times)"]
    ANN -- "BAD_* → reject_by_annotation" --> EPO
    RAW["Raw contínuo"] --> EPO
    RAW -- "make_fixed_length_epochs" --> EPO2["Epochs de duração fixa<br/>(repouso, sono)"]
    EPO -- ".average()" --> EVK["Evoked (ERP)"]
    EPO -- ".get_data()" --> NP["NumPy (ML)"]
```

## Eventos

```python
import mne

# 1) A partir de um canal de trigger (ex.: BioSemi "Status", Neuromag "STI 014")
events = mne.find_events(raw, stim_channel="STI 014", shortest_event=1)

# 2) A partir de anotações (EDF+, BrainVision, BIDS)
events, event_id = mne.events_from_annotations(raw)
print(event_id)              # {'Stimulus/S  1': 1, 'Stimulus/S  2': 2, ...}

# Renomear para algo legível
event_id = {"standard": 1, "deviant": 2}

# Visualizar a sequência
mne.viz.plot_events(events, sfreq=raw.info["sfreq"], first_samp=raw.first_samp, event_id=event_id)
```

| Coluna de `events` | Significado |
|---|---|
| 0 | **Índice da amostra** do onset (inclui `raw.first_samp`!) |
| 1 | Valor do canal de trigger **antes** do evento (geralmente 0) |
| 2 | **Código** do evento |

!!! warning "`first_samp`"
    Arquivos FIF (e alguns outros) podem começar numa amostra diferente de 0 (`raw.first_samp`). Os índices em `events` são absolutos. Para converter em segundos relativos ao início: `(events[:, 0] - raw.first_samp) / raw.info["sfreq"]`.

## Anotações

```python
# Criar anotações manualmente (em segundos relativos ao início do arquivo)
ann = mne.Annotations(onset=[12.3, 45.0], duration=[1.5, 3.0],
                      description=["BAD_movimento", "olhos_fechados"])
raw.set_annotations(raw.annotations + ann)   # somar às existentes

# Anotar automaticamente
ann_musc, scores = mne.preprocessing.annotate_muscle_zscore(raw, threshold=4, ch_type="eeg")
ann_amp, bads = mne.preprocessing.annotate_amplitude(raw, peak=dict(eeg=150e-6), flat=dict(eeg=1e-6))
raw.set_annotations(raw.annotations + ann_musc + ann_amp)

# Inspecionar como DataFrame
df = raw.annotations.to_data_frame()

# Interativo: no navegador (raw.plot()), tecle "a" para o modo de anotação
raw.plot()
```

**Convenções importantes:**

- Descrições que começam com **`BAD`** ou **`bad`** são tratadas como **segmentos ruins**: excluídas de epochs (`reject_by_annotation=True`), de `compute_psd`, de ICA (`reject_by_annotation`) e de filtros com `skip_by_annotation`.
- **`EDGE`** marca descontinuidades (concatenação de arquivos, EDF+D). Filtros param e recomeçam nas bordas.
- Anotações podem ser **específicas de canais** (`ch_names=[["T7"], []]`).
- `orig_time`: referência temporal absoluta (data/hora de início). Se `None`, os onsets são relativos ao início dos dados.

## Epochs

### Criação a partir de eventos

```python
epochs = mne.Epochs(
    raw, events, event_id=event_id,
    tmin=-0.2, tmax=0.8,             # janela relativa ao evento (s)
    baseline=(None, 0),              # média de tmin a 0 subtraída de cada canal
    reject=dict(eeg=150e-6),         # rejeita epochs com pico-a-pico > 150 µV
    flat=dict(eeg=1e-6),             # rejeita canais "mortos" (< 1 µV p-p)
    reject_by_annotation=True,       # descarta epochs que tocam BAD_*
    detrend=None,                    # 0 = remove média; 1 = remove tendência linear
    picks="eeg",
    preload=True,
    metadata=None,                   # DataFrame com uma linha por epoch (opcional)
)
print(epochs)                        # contagem por condição
epochs.plot_drop_log()               # por que cada epoch foi descartada
```

### Parâmetros-chave e decisões

| Parâmetro | Recomendação | Justificativa |
|---|---|---|
| `tmin`, `tmax` | Cobrir o componente de interesse + margem; para TFR, **margens extras** (≥ 3 ciclos da menor frequência) para evitar efeitos de borda | Wavelets precisam de dados antes e depois |
| `baseline` | `(-0.2, 0)` para ERPs; `None` se já houver passa-alta e baseline em TFR separado | Remove offset pré-estímulo. Evite baseline que contenha atividade antecipatória |
| `reject` | Pico a pico 100–200 µV em EEG; ajuste por dataset ou use **autoreject** | Remove artefatos grandes |
| `decim` | Reduz a taxa de amostragem das epochs (`decim=4` de 1000 → 250 Hz); **exige** passa-baixa adequado antes | Economiza memória |
| `event_repeated` | `"merge"` ou `"drop"` quando há eventos simultâneos | Evita erro |
| `metadata` | Use para condições complexas: `epochs["accuracy == 'correct' and rt < 0.8"]` | Seleção flexível |

### Seleção e manipulação

```python
epochs["deviant"]                          # por condição
epochs[["standard", "deviant"]]
epochs.equalize_event_counts(["standard", "deviant"])   # mesmo nº de ensaios (comparações justas)
data = epochs.get_data(picks="eeg", units="uV")         # array (n_epochs, n_ch, n_times)
evoked = epochs["deviant"].average()                    # ERP
evokeds = epochs.average(by_event_type=True)            # lista por condição
epochs.save("sub-01_task-oddball_epo.fif", overwrite=True)
```

### Epochs de comprimento fixo (repouso, sono)

```python
epochs_rest = mne.make_fixed_length_epochs(raw, duration=2.0, overlap=1.0,
                                           reject_by_annotation=True, preload=True)
# Sono: épocas de 30 s alinhadas ao hipnograma (anotações de estágio)
events_sono, ev_id = mne.events_from_annotations(raw, chunk_duration=30.0)
epochs_sono = mne.Epochs(raw, events_sono, ev_id, tmin=0, tmax=30 - 1/raw.info["sfreq"], baseline=None)
```

## Janelas para deep learning (Braindecode)

Em aprendizado profundo, epochs são chamadas de **janelas** (*windows*). O Braindecode cria janelas a partir de eventos (`create_windows_from_events`) ou de comprimento fixo (`create_fixed_length_windows`), com *stride* (sobreposição) configurável e alvos (*targets*) por janela. Veja [Braindecode: referência](../05-analise/braindecode-referencia.md).

## Linha de base: detalhes

\[
x^{bc}_{c}(t) = x_c(t) - \frac{1}{|B|}\sum_{\tau\in B} x_c(\tau)
\]

- Pequena demais: estimativa ruidosa. Grande demais: pode incluir eventos anteriores (SOA curto).
- Em análises tempo-frequência, a linha de base é aplicada **à potência** (razão, dB, percentual, z-score), não ao sinal. Veja [Tempo-frequência](../05-analise/trilha/07-tempo-frequencia.md).
- Alternativa moderna: **regressão de linha de base** (incluir a média do baseline como covariável) em vez de subtrair (Alday, 2019).

## Referências

1. MNE-Python. *The Epochs data structure* (tutorial). [mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html](https://mne.tools/stable/auto_tutorials/epochs/10_epochs_overview.html)
2. MNE-Python. *Annotating continuous data*. [mne.tools/stable/auto_tutorials/raw/30_annotate_raw.html](https://mne.tools/stable/auto_tutorials/raw/30_annotate_raw.html)
3. Luck SJ. *An Introduction to the Event-Related Potential Technique*. 2nd ed. MIT Press; 2014. ISBN 978-0-262-52585-5.
4. Alday PM. How much baseline correction do we need in ERP research? Extended GLM model can replace baseline correction while lifting its limits. *Psychophysiology*. 2019;56(12):e13451. [doi:10.1111/psyp.13451](https://doi.org/10.1111/psyp.13451)
5. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
6. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
