# 01 · Primeiro contato com um arquivo de EEG

!!! abstract "Objetivo"
    Abrir um registro real, entender **o que há dentro dele** (canais, taxa de amostragem, duração, anotações, metadados), padronizar nomes de canais, associar **posições de eletrodos**, visualizar o sinal e exportar dados para NumPy/pandas e para FIF.

**Conceitos:** `Raw`, `info`, tipos de canal, montagem, unidades (V × µV), anotações. Ver [MNE: estruturas de dados](../mne-estruturas.md).

## 1. Baixar e abrir

```python
import mne
import numpy as np

# Baixa (uma única vez) os runs 1 (olhos abertos) e 2 (olhos fechados) do sujeito 1
arquivos = mne.datasets.eegbci.load_data(subjects=1, runs=[1, 2], update_path=True)
print(arquivos)

raw = mne.io.read_raw_edf(arquivos[1], preload=True)   # run 2: repouso de olhos fechados
print(raw)
```

`read_raw_edf` devolve um objeto `Raw`. Com `preload=True`, os dados vão para a memória (necessário para filtrar etc.).

## 2. O que há no arquivo

```python
print(raw.info)                       # metadados completos
sfreq = raw.info["sfreq"]
print(f"Taxa de amostragem: {sfreq} Hz")
print(f"Duração: {raw.times[-1]:.1f} s  ({raw.n_times} amostras)")
print(f"Nº de canais: {len(raw.ch_names)}")
print("Primeiros canais:", raw.ch_names[:10])
print("Tipos:", set(raw.get_channel_types()))
print("Filtros já aplicados: passa-alta", raw.info["highpass"], "Hz / passa-baixa", raw.info["lowpass"], "Hz")
print("Data do registro:", raw.info["meas_date"])
print(raw.annotations)                # eventos/segmentos anotados no EDF+
```

??? info "Interpretação"
    - 64 canais a **160 Hz**: banda útil até 80 Hz (Nyquist).
    - Os nomes vêm como `Fc5.`, `C3..`: pontos no fim, padrão desse dataset. É preciso padronizar.
    - A anotação `T0` marca repouso.

## 3. Padronizar nomes e posicionar eletrodos

```python
mne.datasets.eegbci.standardize(raw)        # 'Fc5.' -> 'FC5', 'Fp1.' -> 'Fp1' ...
print(raw.ch_names[:10])

montage = mne.channels.make_standard_montage("standard_1005")
raw.set_montage(montage)                     # agora cada canal tem coordenadas 3D
fig = raw.plot_sensors(show_names=True)      # mapa 2D dos eletrodos
```

!!! tip "Seus próprios arquivos"
    Em EDFs clínicos, use `rename_channels` com um dicionário (ex.: `{"EEG Fp1-REF": "Fp1"}`) e mapeie T3→T7, T4→T8, T5→P7, T6→P8 antes de `set_montage`. Veja [MNE: leitura e escrita](../mne-io.md#exemplo-edf-clinico-com-rotulos-sujos).

## 4. Olhar o sinal

```python
raw.plot(duration=10, n_channels=20, scalings=dict(eeg=50e-6), title="Olhos fechados")
```

No navegador interativo (backend Qt): use as setas para navegar, ++plus++/++minus++ para a escala e clique num canal para marcá-lo como ruim. Veja [Navegador do MNE](../../04-visualizacao/mne-browser.md).

## 5. Acessar os números

```python
dados = raw.get_data()                           # array (n_canais, n_amostras) em VOLTS
print(dados.shape, dados.dtype)

dados_uv = raw.get_data(picks=["O1", "Oz", "O2"], units="uV")   # em µV
print("Amplitude RMS em O1, Oz, O2 (µV):", np.sqrt((dados_uv ** 2).mean(axis=1)).round(1))

# Trecho específico: de 10 a 12 s
trecho, tempos = raw.get_data(picks="Cz", tmin=10, tmax=12, return_times=True, units="uV")
print(trecho.shape, tempos[:3])

# Estatística descritiva por canal
raw.describe()

# Para pandas (EEG em µV, uma coluna por canal)
df = raw.to_data_frame(picks=["Fz", "Cz", "Pz"])
print(df.head())
```

## 6. Salvar

```python
raw.save("sub-01_task-rest_eyesclosed_raw.fif", overwrite=True)    # formato nativo do MNE
raw_lido = mne.io.read_raw_fif("sub-01_task-rest_eyesclosed_raw.fif")
print(raw_lido)
```

Para organizar em **BIDS**, use `mne_bids.write_raw_bids` (ver [Conversão e validação](../../03-dados/conversao-validacao.md)).

## Armadilhas

!!! warning "Cuidados"
    - **Unidades**: o MNE usa **volts**. `150e-6` é 150 µV.
    - **Métodos no lugar**: `raw.filter(...)` altera `raw`. Use `raw.copy()` para preservar o original.
    - **`preload=False`** (padrão) é ótimo para arquivos grandes, mas operações de processamento exigem `raw.load_data()`.

## Exercícios

1. Abra o run 1 (olhos abertos) e compare as RMS de O1/Oz/O2 com as do run 2. Qual é maior? Por quê? (Dica: [bloqueio alfa](../../01-neurociencia/faixas-de-frequencia.md#alfa-813-hz))
2. Liste quantos canais têm nomes que começam com "P".
3. Exporte 30 s de Cz para CSV com `to_data_frame`.

## Referências

1. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
2. MNE-Python. *Overview of MEG/EEG analysis with MNE-Python*. [mne.tools/stable/auto_tutorials/intro/10_overview.html](https://mne.tools/stable/auto_tutorials/intro/10_overview.html)
