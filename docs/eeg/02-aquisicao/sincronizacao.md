# Sincronização e marcadores

!!! abstract "Resumo"
    Em experimentos e em vídeo-EEG, cada amostra precisa ser associada **com precisão de milissegundos** aos eventos externos: estímulos, respostas, vídeo, outros sensores. Isso é feito por **marcadores (triggers)**, que podem ser **pulsos TTL em hardware** (porta paralela, USB/serial, caixas de trigger) ou **marcas de tempo em software** (**Lab Streaming Layer, LSL**). Todo sistema tem **latência** (atraso fixo) e ***jitter*** (variabilidade). A latência fixa pode ser corrigida; o *jitter* borra ERPs e deve ser minimizado. **Meça sempre** com fotodiodo e microfone.

## Arquiteturas de sincronização

```mermaid
flowchart LR
    subgraph PC["Computador de estímulos"]
      PS["Software de estímulos<br/>(PsychoPy, Psychtoolbox, Presentation, E-Prime)"]
    end
    PS -- "TTL (porta paralela / USB-TTL)" --> AMP["Amplificador EEG<br/>(canal de trigger)"]
    PS -- "vídeo" --> MON["Monitor"]
    MON -- "luz" --> PD["Fotodiodo"] --> AMP
    PS -- "LSL marker stream" --> LR["LabRecorder"]
    AMP -- "LSL EEG stream" --> LR
    ET["Eye tracker"] -- "LSL" --> LR
    LR --> XDF["Arquivo .xdf<br/>(todos os fluxos com timestamps)"]
```

| Método | Latência típica | *Jitter* típico | Observações |
|---|---|---|---|
| **Porta paralela (LPT)** | < 1 ms | < 0,1 ms | Padrão-ouro histórico; raro em PCs modernos (placas PCIe) |
| **Caixa USB→TTL dedicada** (ex.: Brain Products TriggerBox, Cedrus StimTracker, Black Box ToolKit) | ~1 ms | < 1 ms | Recomendado hoje |
| **Serial/USB genérico** | 1–10 ms | 1–4 ms | Varia com driver/SO |
| **LSL (software)** | variável | sub-ms após correção de relógio | Sincroniza fluxos com estimativa de *offset* de relógio; depende do *timestamping* do driver |
| **Fotodiodo no monitor** | **mede** o *onset* real do estímulo visual | — | Detecta atraso do monitor (frames de 8–17 ms, *input lag*, posição na tela) |
| **Microfone/linha de áudio** | mede o *onset* real do som | — | Placas de som têm latências de 5–50 ms |

## Fontes de atraso que você precisa medir

1. **Monitor**: atualização a 60 Hz = 16,7 ms por quadro. O topo da tela é desenhado antes da base. Monitores LCD têm *input lag* e tempos de resposta de pixel. **Fotodiodo** num canto da tela (com um quadrado que pisca junto ao estímulo) resolve.
2. **Áudio**: buffers de áudio no SO. Use drivers de baixa latência (ASIO, PsychPortAudio) e meça com microfone ou cabo direto para um canal auxiliar.
3. **Software**: garbage collection, outros processos. Use prioridade alta e evite carregar arquivos durante os ensaios.
4. **Amplificador**: filtros de decimação dos ADCs sigma-delta introduzem atraso de grupo (documentado pelo fabricante).
5. **Relógios diferentes**: dispositivos independentes **derivam** (ppm). LSL corrige continuamente; com TTL, o relógio é o do amplificador.

!!! example "Teste de sincronização recomendado (antes de cada estudo)"
    1. Coloque um fotodiodo no canto do monitor e ligue-o a um canal auxiliar do amplificador.
    2. Rode o experimento real com um quadrado branco que aparece junto a cada estímulo.
    3. Calcule, para cada ensaio, \(\Delta t = t_{fotodiodo} - t_{trigger}\).
    4. Reporte média (latência) e desvio padrão (*jitter*). Corrija a latência média nos eventos. Se o *jitter* for > 1–2 ms, investigue.

![Latência e jitter entre trigger e estímulo](../assets/figuras/latencias_estimulo.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Simulação do teste com fotodiodo. (A) Num ensaio, o trigger é registrado logo após o comando, mas o monitor só mostra o estímulo no próximo quadro, somado ao *input lag*. (B) Se o estímulo não é sincronizado à atualização da tela, a espera pelo quadro varia de 0 a 16,7 ms de um ensaio para outro: em 500 ensaios simulados, latência média de 18,3 ms e *jitter* de 4,9 ms. (C) Sincronizando o trigger ao *flip* do quadro, a latência continua existindo (17,9 ms), mas o *jitter* cai para 0,5 ms, e a média pode ser corrigida nos eventos.
///

## Lab Streaming Layer (LSL)

- Biblioteca aberta (SCCN/UCSD) para **transmitir e sincronizar fluxos** de séries temporais na rede local: EEG, marcadores, eye tracking, movimento, áudio.
- **LabRecorder** grava todos os fluxos num arquivo **XDF** com timestamps e informações de correção de relógio.
- Leitura em Python: `pyxdf.load_xdf()`. No MNE: `mne.io.read_raw_xdf` não existe no núcleo; use `pyxdf` ou o pacote `mnelab`/`mne-lsl`.
- **MNE-LSL**: biblioteca para aquisição e processamento **em tempo real** (BCI, neurofeedback) com objetos compatíveis com o MNE.

```python
import pyxdf
streams, header = pyxdf.load_xdf("sessao.xdf")
for s in streams:
    print(s["info"]["name"][0], s["info"]["type"][0], len(s["time_stamps"]))
```

## Vídeo-EEG

- A sincronização vídeo-EEG é crítica para a semiologia. Sistemas clínicos usam relógio comum ou marcas sincronizadas no vídeo.
- Verifique a deriva em gravações longas (horas a dias).

## Codificação de eventos

- **Valores TTL** (inteiros 1–255) codificam condições. Mantenha uma **tabela de códigos** documentada, que vira o `_events.json` no BIDS.
- Evite o código **0** (linha de repouso) e códigos que coincidam com sobreposição de bits.
- Envie pulsos de **duração suficiente** (≥ 2–10 ms, conforme a taxa de amostragem) e zere a linha depois.
- Reserve códigos para **início/fim de bloco**, **pausas** e **respostas**.
- Registre também os eventos no log do software de estímulos (redundância).

## Referências

1. Swartz Center for Computational Neuroscience (UCSD). *Lab Streaming Layer (LSL)*: documentação e código-fonte. [labstreaminglayer.readthedocs.io](https://labstreaminglayer.readthedocs.io) · [github.com/sccn/labstreaminglayer](https://github.com/sccn/labstreaminglayer)
2. Peirce J, Gray JR, Simpson S, et al. PsychoPy2: experiments in behavior made easy. *Behav Res Methods*. 2019;51(1):195–203. [doi:10.3758/s13428-018-01193-y](https://doi.org/10.3758/s13428-018-01193-y)
3. Brainard DH. The Psychophysics Toolbox. *Spat Vis*. 1997;10(4):433–436. [doi:10.1163/156856897X00357](https://doi.org/10.1163/156856897X00357)
4. Plant RR, Hammond N, Turner G. Self-validating presentation and response timing in cognitive paradigms: how and why? *Behav Res Methods Instrum Comput*. 2004;36(2):291–303. [doi:10.3758/BF03195575](https://doi.org/10.3758/BF03195575)
5. Bridges D, Pitiot A, MacAskill MR, Peirce JW. The timing mega-study: comparing a range of experiment generators, both lab-based and online. *PeerJ*. 2020;8:e9414. [doi:10.7717/peerj.9414](https://doi.org/10.7717/peerj.9414)
6. MNE-LSL. *Real-time framework integrated with MNE-Python for online neuroscience research through LSL-compatible devices* (documentação). [mne.tools/mne-lsl](https://mne.tools/mne-lsl/)
