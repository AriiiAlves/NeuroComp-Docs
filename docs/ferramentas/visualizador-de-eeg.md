# Visualizador de EEG no navegador

!!! abstract "Sobre esta ferramenta"
    Visualizador interativo escrito em JavaScript puro (`docs/assets/js/eeg-viewer.js`). **Abra um arquivo `.edf` ou `.bdf` do seu computador**: ele é lido **localmente pelo navegador e nada é enviado para a internet**. Também há um **sinal de demonstração sintético** (com alfa posterior, piscadas, uma espícula temporal e ruído de linha) e um **exemplo real** da PhysioNet. Recursos: montagens **referencial, média comum, bipolar longitudinal ("dupla banana") e transversal**; filtros de exibição **passa-alta, passa-baixa e notch** (Butterworth de 2ª ordem, fase zero); sensibilidade e janela de tempo ajustáveis; polaridade clínica (negativo para cima); lista de **anotações EDF+**; **espectro de potência** (Welch) do canal selecionado e de **todos os canais**, cada um com a cor da sua posição na cabeça (como no `raw.compute_psd().plot()` do MNE-Python, usado também pelo Braindecode).

<div id="eeg-viewer" data-exemplo="../assets/dados/exemplo_S001R03.edf">
  <div class="toolbar">
    <label>Arquivo <input type="file" id="eeg-file" accept=".edf,.EDF,.bdf,.BDF"></label>
    <button id="eeg-demo" class="sec" type="button">Demo sintético</button>
    <button id="eeg-real" class="sec" type="button">Exemplo real (PhysioNet)</button>
    <label>Montagem
      <select id="eeg-montage">
        <option value="original">Referencial (original)</option>
        <option value="media">Referência média comum</option>
        <option value="bip_long">Bipolar longitudinal (dupla banana)</option>
        <option value="bip_trans">Bipolar transversal</option>
      </select>
    </label>
    <label>Janela
      <select id="eeg-window">
        <option value="5">5 s</option>
        <option value="10" selected>10 s</option>
        <option value="20">20 s</option>
        <option value="30">30 s</option>
        <option value="60">60 s</option>
      </select>
    </label>
    <label>Sensibilidade
      <select id="eeg-sens">
        <option value="10">10 µV</option>
        <option value="20">20 µV</option>
        <option value="35">35 µV</option>
        <option value="50" selected>50 µV</option>
        <option value="75">75 µV</option>
        <option value="100">100 µV</option>
        <option value="200">200 µV</option>
      </select>
    </label>
    <label>Passa-alta
      <select id="eeg-hp">
        <option value="0">desligado</option>
        <option value="0.1">0,1 Hz</option>
        <option value="0.5" selected>0,5 Hz</option>
        <option value="1">1 Hz</option>
        <option value="2">2 Hz</option>
      </select>
    </label>
    <label>Passa-baixa
      <select id="eeg-lp">
        <option value="0">desligado</option>
        <option value="15">15 Hz</option>
        <option value="30">30 Hz</option>
        <option value="40">40 Hz</option>
        <option value="70" selected>70 Hz</option>
      </select>
    </label>
    <label>Notch
      <select id="eeg-notch">
        <option value="0" selected>desligado</option>
        <option value="50">50 Hz</option>
        <option value="60">60 Hz</option>
      </select>
    </label>
    <label><input type="checkbox" id="eeg-neg-up" checked> Negativo para cima</label>
  </div>
  <div class="toolbar">
    <button id="eeg-prev" type="button">◀ Anterior</button>
    <input type="range" id="eeg-pos" min="0" max="0" step="0.1" value="0" style="flex:1; min-width:200px">
    <button id="eeg-next" type="button">Próxima ▶</button>
    <select id="eeg-ann"><option value="">— ir para anotação —</option></select>
  </div>
  <canvas id="eeg-canvas"></canvas>
  <canvas id="eeg-psd"></canvas>
  <canvas id="eeg-psd-todos"></canvas>
  <div id="eeg-status">Carregando…</div>
</div>

## Como usar

| Ação | Como |
|---|---|
| Abrir arquivo | Botão **Arquivo** (EDF, EDF+, BDF). Arquivos grandes (> 300 MB) podem ficar lentos |
| Navegar | Botões **Anterior/Próxima**, barra deslizante, ou setas ++arrow-left++ ++arrow-right++ (com ++shift++: página inteira) |
| Selecionar canal para o espectro | **Clique** sobre o traço; ele fica vermelho e o espectro abaixo é atualizado |
| Comparar o espectro de todos os canais | Gráfico inferior: cada curva tem a cor da posição do eletrodo, mostrada na cabeça em miniatura (canto superior direito). **Clique num ponto da cabeça** para destacar aquele canal. Em montagens bipolares, a cor é a do ponto médio entre os dois eletrodos |
| Ir para um evento | Lista **"ir para anotação"** (EDF+ e o exemplo real têm anotações T0/T1/T2) |
| Montagens bipolares | Exigem nomes de canais 10-20 (o visualizador normaliza `EEG Fp1-REF`, `FP1`, `T3`→`T7`, `T5`→`P7` etc.) |

!!! tip "Experimente com o demo sintético"
    1. Na janela de **40–50 s**, com **montagem bipolar longitudinal**, observe a **espícula em T7/P7**: há **inversão de fase** nas derivações F7–T7 e T7–P7 (veja [Montagens](../eeg/02-aquisicao/montagens.md#montagem-bipolar-inversao-de-fase)).
    2. Compare **20–30 s** (olhos abertos) com **0–20 s** (olhos fechados): o **alfa posterior** some. Clique em O1 e veja o pico de 10 Hz desaparecer no espectro.
    3. Selecione **T8** e veja o pico de **60 Hz** no espectro. Ative o **notch de 60 Hz** e observe o efeito.
    4. Mude o passa-alta para **2 Hz** e veja como as **piscadas** (Fp1/Fp2) mudam de forma: filtros alteram a morfologia.

!!! warning "Limitações"
    Ferramenta **educacional**: sem certificação para uso diagnóstico. Canais com taxas de amostragem diferentes da maioria (ex.: anotações, canais auxiliares de baixa taxa) não são exibidos. Os filtros são de exibição e não substituem o pré-processamento.

## Sobre o exemplo real

Registro **S001R03** (movimento real de punhos, 64 canais, 160 Hz, 2 min) do *EEG Motor Movement/Imagery Dataset* (PhysioNet; [Schalk et al., 2004](https://doi.org/10.1109/TBME.2004.827072); [Goldberger et al., 2000](https://doi.org/10.1161/01.CIR.101.23.e215)), distribuído sob a licença **Open Data Commons Attribution (ODC-By) 1.0**. Anotações: **T0** = repouso, **T1** = movimento do punho esquerdo, **T2** = do direito.

## Como funciona (para quem quer editar)

```mermaid
flowchart LR
    F["Arquivo .edf/.bdf"] -->|"FileReader → ArrayBuffer"| P["parseEDF()<br/>cabeçalho + data records<br/>int16/int24 → µV"]
    P --> M["buildMontage()<br/>derivações (+/−)"]
    M --> S["segmento()<br/>janela + margem de 3 s"]
    S --> FI["filtrar()<br/>biquads RBJ, filtfilt"]
    FI --> R["render()<br/>canvas"]
    FI --> W["welch()<br/>FFT radix-2, Hann, 50%"]
    W --> RP["renderPSD()<br/>canal selecionado"]
    W --> RT["renderPSDTodos()<br/>todos os canais + cabeça"]
```

- A conversão digital→física segue a especificação EDF: \(x_{fís} = (x_{dig} - d_{min})\,\frac{p_{max}-p_{min}}{d_{max}-d_{min}} + p_{min}\), com unidades convertidas para µV. A leitura foi verificada **amostra por amostra** contra `mne.io.read_raw_edf`.
- Para adicionar uma montagem, edite as listas `BIPOLAR_LONG` / `BIPOLAR_TRANS` ou crie um novo `case` em `buildMontage()`.
- O JavaScript exporta `window.EEGViewer` (funções `parseEDF`, `welch`, `filtrar`…) para uso em testes e no console do navegador.

## Referências

1. Kemp B, Olivan J. European data format 'plus' (EDF+), an EDF alike standard format for the exchange of physiological data. *Clin Neurophysiol*. 2003;114(9):1755–1761. [doi:10.1016/S1388-2457(03)00123-8](https://doi.org/10.1016/S1388-2457(03)00123-8)
2. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
3. Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. *Circulation*. 2000;101(23):e215–e220. [doi:10.1161/01.CIR.101.23.e215](https://doi.org/10.1161/01.CIR.101.23.e215)
4. Bristow-Johnson R. *Cookbook formulae for audio EQ biquad filter coefficients* (RBJ Audio EQ Cookbook). [w3.org/TR/audio-eq-cookbook](https://www.w3.org/TR/audio-eq-cookbook/)
5. Welch PD. The use of fast Fourier transform for the estimation of power spectra: a method based on time averaging over short, modified periodograms. *IEEE Trans Audio Electroacoust*. 1967;15(2):70–73. [doi:10.1109/TAU.1967.1161901](https://doi.org/10.1109/TAU.1967.1161901)
