# Navegador de sinais do MNE (`raw.plot()`)

!!! abstract "Resumo"
    `raw.plot()` abre um **navegador interativo** do EEG contínuo: rolagem no tempo e entre canais, ajuste de escala, clique para marcar **canais ruins**, **modo de anotação** (tecla ++a++) para marcar segmentos (`BAD_*`, eventos), filtros de exibição, projeções SSP e visão geral (*overview bar*) com qualidade do sinal. O backend recomendado é o **Qt** (`mne-qt-browser`), rápido mesmo com centenas de canais e horas de dados. As marcações feitas na janela **voltam para o objeto** (`raw.info["bads"]`, `raw.annotations`) ao fechar.

## Instalação e backend

```bash
pip install mne mne-qt-browser   # ou: pip install "mne[full]"
```

```python
import mne
mne.viz.set_browser_backend("qt")          # "qt" (recomendado) ou "matplotlib"
# Em Jupyter: %matplotlib qt  (ou %gui qt) antes de chamar raw.plot()
```

!!! tip "Onde roda"
    O navegador Qt precisa de ambiente gráfico (desktop). Em servidores ou notebooks remotos, use o backend `"matplotlib"` com `%matplotlib widget` (ipympl), ou gere figuras estáticas.

## Uso típico

```python
raw = mne.io.read_raw_edf("exame.edf", preload=True)
raw.plot(
    duration=10.0,                 # segundos por página (10 s ≈ 30 mm/s clínico)
    n_channels=25,                 # canais visíveis
    scalings=dict(eeg=50e-6),      # 50 µV por divisão (meia distância entre traços)
    highpass=0.5, lowpass=70.0,    # filtros SÓ de exibição
    events=None,                   # ou matriz de eventos
    group_by="position",           # "type", "original", "position", "selection"
    butterfly=False,
    show_scrollbars=True,
    time_format="clock",           # mostra hora do dia, se houver meas_date
    block=True,                    # em scripts: aguarda fechar a janela
)
print(raw.info["bads"])            # canais marcados com clique
print(raw.annotations)             # anotações criadas no modo de anotação
```

### Parâmetros mais úteis

| Parâmetro | Efeito |
|---|---|
| `duration`, `start` | Janela de tempo (s) e início |
| `n_channels` | Quantos canais por página |
| `scalings` | Escala por tipo (`dict(eeg=20e-6, eog=150e-6, ecg=5e-4)`) ou `"auto"` |
| `highpass`, `lowpass`, `filtorder` | Filtro **de exibição** (não altera os dados) |
| `remove_dc` | Remove a média de cada canal na tela (padrão `True`) |
| `clipping` | Limita traços que invadem vizinhos (`3` = 3× a escala) |
| `group_by="selection"` | Agrupa por região (esquerda/direita, frontal…) com seletor lateral |
| `order` | Ordem personalizada dos canais (ex.: cadeias da dupla banana) |
| `butterfly=True` | Todos os canais sobrepostos (visão de conjunto) |
| `events`, `event_id`, `event_color` | Mostra linhas verticais nos eventos |
| `proj` | Aplica projeções SSP (ex.: referência média como projetor) |
| `overview_mode` | Barra de visão geral: `"channels"`, `"empty"`, `"zscore"` (Qt) |
| `use_opengl` | Aceleração para muitos canais (Qt) |
| `theme` | `"auto"`, `"light"`, `"dark"` (Qt) |

## Atalhos de teclado (backend Qt)

| Tecla | Ação |
|---|---|
| ++arrow-left++ / ++arrow-right++ | Volta/avança no tempo (com ++shift++: página inteira) |
| ++arrow-up++ / ++arrow-down++ | Rola canais (página inteira) |
| ++plus++ (ou ++equal++) / ++minus++ | Aumenta/diminui a escala (amplitude) |
| ++page-up++ / ++page-down++ | Mais/menos canais visíveis (com ++shift++: de 10 em 10) |
| ++home++ / ++end++ | Diminui/aumenta a duração da janela |
| ++a++ | **Ferramenta de anotação** (criar/editar segmentos) |
| ++b++ | Alterna modo *butterfly* |
| ++d++ | Liga/desliga correção de DC |
| ++e++ | Mostra/oculta eventos |
| ++h++ | Histograma de amplitudes pico a pico (somente epochs) |
| ++j++ | Figura de projeções (SSP) |
| ++l++ | Antialiasing |
| ++o++ | Mostra/oculta a barra de visão geral |
| ++s++ | Barras de escala |
| ++t++ | Formato do tempo (segundos / relógio) |
| ++w++ | Branqueamento (requer `noise_cov`) |
| ++x++ | Mira (*crosshair*) para ler tempo e amplitude |
| ++z++ | Modo "zen" (esconde barras e eixos) |
| ++f11++ | Tela cheia |
| ++question++ | Ajuda com todos os atalhos |
| ++escape++ | Fecha |
| Clique no traço ou no nome | Marca/desmarca canal como **ruim** (fica cinza) |
| Clique na barra de visão geral | Salta para aquele instante |

Fonte: dicionário `keyboard_shortcuts` do `mne-qt-browser` 0.7.

## Modo de anotação

1. Tecle ++a++. Um painel permite criar **descrições** (ex.: `BAD_movimento`, `olhos_fechados`, `crise`).
2. **Clique e arraste** no traço para criar um segmento com a descrição selecionada.
3. Arraste as bordas para ajustar e clique com o botão direito para remover.
4. Anotações `BAD_*` são **excluídas automaticamente** de epochs, PSD, ICA e outros cálculos.
5. Ao fechar, `raw.annotations` contém tudo. Salve com `raw.annotations.save("anotacoes.csv")` ou grave em BIDS (`_events.tsv`).

```python
# Recarregar anotações salvas
ann = mne.read_annotations("anotacoes.csv")
raw.set_annotations(ann)
```

## Navegando epochs e componentes ICA

```python
epochs.plot(n_epochs=10, events=True)   # clique numa epoch para marcá-la como ruim
ica.plot_sources(raw)                    # séries temporais dos componentes (clique para excluir)
ica.plot_components(inst=raw)            # topografias; clique abre plot_properties
```

## Exemplo de visualização (estática)

![Traçado](../assets/figuras/mne/raw_traco.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Dados reais (PhysioNet EEGBCI, sujeito 1, olhos fechados, filtro 1–40 Hz) num layout de navegador. O ritmo alfa domina os canais posteriores (P, O).
///

## Referências

1. MNE-Python. *Built-in plotting methods for Raw objects* (tutorial). [mne.tools/stable/auto_tutorials/raw/40_visualize_raw.html](https://mne.tools/stable/auto_tutorials/raw/40_visualize_raw.html)
2. mne-qt-browser. [github.com/mne-tools/mne-qt-browser](https://github.com/mne-tools/mne-qt-browser)
3. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
4. Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet. *Circulation*. 2000;101(23):e215–e220. [doi:10.1161/01.CIR.101.23.e215](https://doi.org/10.1161/01.CIR.101.23.e215)
