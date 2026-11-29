# Geração de oscilações

!!! abstract "Resumo"
    Oscilações cerebrais surgem de três mecanismos combinados: **(1) propriedades intrínsecas** de membrana (marca-passos com correntes T, h e de K⁺ lentas), **(2) circuitos de retroalimentação** excitação-inibição (PING, ING) e **(3) laços tálamo-corticais e cortico-corticais** com atrasos de condução. A frequência de uma oscilação depende das **constantes de tempo sinápticas** (por exemplo, a cinética do GABA-A define o gama) e do **tamanho da rede**: ritmos mais lentos recrutam áreas maiores ([Buzsáki & Draguhn, 2004](https://doi.org/10.1126/science.1099745)). O espectro do EEG combina **picos oscilatórios** sobre uma **componente aperiódica 1/f^χ**.

## Por que o cérebro oscila

- **Comunicação seletiva**: grupos neuronais que oscilam em fase trocam informação com mais eficiência (*communication through coherence*; [Fries, 2015](https://doi.org/10.1016/j.neuron.2015.09.034)).
- **Janelas temporais de excitabilidade**: a fase de uma oscilação lenta modula a amplitude de uma rápida (acoplamento fase-amplitude), o que organiza a codificação (*theta-gamma code*; [Lisman & Jensen, 2013](https://doi.org/10.1016/j.neuron.2013.03.007)).
- **Inibição funcional**: o alfa reflete **inibição pulsada** de regiões irrelevantes à tarefa (*gating by inhibition*; [Jensen & Mazaheri, 2010](https://doi.org/10.3389/fnhum.2010.00186); [Klimesch et al., 2007](https://doi.org/10.1016/j.brainresrev.2006.06.003)).
- **Manutenção do estado**: o beta sinaliza "status quo", isto é, manutenção do estado sensório-motor e cognitivo atual ([Engel & Fries, 2010](https://doi.org/10.1016/j.conb.2010.02.015)).
- **Consolidação de memória no sono**: acoplamento entre ondas lentas, fusos e *ripples* hipocampais.

## Mecanismos por faixa

| Ritmo | Gerador principal | Mecanismo | Constante de tempo dominante |
|---|---|---|---|
| **Oscilação lenta** (< 1 Hz) | Neocórtex (camada V) | Alternância *up/down* intrínseca à rede cortical | Adaptação (K_Ca, K_Na) |
| **Delta talâmica** (1–4 Hz) | Neurônios TC hiperpolarizados | Interação I_T (Ca²⁺ tipo T) × I_h | I_h (~100s ms) |
| **Delta cortical** (polimórfico) | Córtex desaferentado | Lesões de substância branca/tálamo | — |
| **Fusos** (11–16 Hz) | TRN ↔ TC | Salvas do TRN inibem TC, cujo rebote de Ca²⁺ realimenta o TRN | GABA-A/B no TC |
| **Alfa posterior** (8–13 Hz) | Tálamo (pulvinar, LGN, células HTC) + córtex (camadas profundas) | Salvas de alto limiar em TC + ressonância cortico-talâmica | — |
| **Teta hipocampal** (4–10 Hz) | Septo medial (marca-passo) + CA1/CA3 | Interneurônios septais GABAérgicos e colinérgicos | — |
| **Teta frontal (Fmθ)** | Córtex cingulado anterior / pré-frontal medial | Rede de controle cognitivo | — |
| **Beta** (13–30 Hz) | Córtex sensório-motor (camadas V/VI), núcleos da base | Salvas (*bursts*) transitórias, interneurônios LTS/SST, laço cortico-basal | GABA-A mais lento, K_M |
| **Gama** (30–80 Hz) | Interneurônios PV+ ↔ piramidais (camadas II/III) | **PING** / **ING** | **GABA-A (~5–10 ms) ⇒ ~40 Hz** |
| **HFO / ripples** (80–250 Hz) | Hipocampo (CA1), córtex | Disparo sincronizado de interneurônios + piramidais | — |
| **Fast ripples** (250–500 Hz) | Tecido epileptogênico | Agrupamentos de piramidais disparando fora de fase | — |

### PING e ING: o modelo canônico do gama

```mermaid
flowchart LR
    E["Piramidais (E)"] -- "AMPA (rápido)" --> I["Interneurônios PV+ (I)"]
    I -- "GABA-A (~5–10 ms)" --> E
    I -- "GABA-A + gap junctions" --> I
```

- **PING** (*pyramidal-interneuron network gamma*): E dispara, excita I, e I inibe E por ~ τ_GABA. Quando a inibição decai, E dispara de novo. O período ≈ 20–25 ms resulta em ~40–50 Hz.
- **ING** (*interneuron network gamma*): apenas interneurônios mutuamente inibidos, acoplados por *gap junctions*.
- Evidência causal: estimulação optogenética de PV+ em ~40 Hz gera gama e melhora o processamento sensorial ([Cardin et al., 2009](https://doi.org/10.1038/nature08002); [Sohal et al., 2009](https://doi.org/10.1038/nature07991)).
- **Implicação clínica:** fármacos que prolongam GABA-A (benzodiazepínicos) **baixam a frequência** do gama e **aumentam beta**. Disfunção de PV+ e NMDA na esquizofrenia reduz a sincronização gama evocada.

![Gama emergente numa rede de piramidais e interneurônios (PING)](../assets/figuras/ping_rede.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Simulação de uma rede PING com 200 piramidais (modelo de Izhikevich, tipo RS) e 50 interneurônios PV⁺ (tipo FS), com entrada excitatória constante e ruidosa. (A) Cada onda de disparos excitatórios recruta os interneurônios, cuja inibição silencia a rede até decair; nenhum neurônio é um marca-passo, o ritmo emerge da interação. (B) A frequência é ditada pela constante de tempo do GABA-A: 42 Hz com 5 ms e 34 Hz com 8 ms. É o mecanismo pelo qual benzodiazepínicos, que prolongam o GABA-A, baixam a frequência do gama.
///

### O laço tálamo-cortical

![Laço tálamo-cortical](../assets/figuras/laco_talamocortical.svg){ .fig loading=lazy }
/// caption
**Figura 2.** O laço tálamo-cortical. Os neurônios TC excitam o córtex e, por colaterais, o núcleo reticular (TRN); o TRN, GABAérgico, hiperpolariza os TC; a camada VI do córtex excita ambos. Hiperpolarizados, os TC respondem com salvas de Ca²⁺ tipo T (rebote de baixo limiar). O tronco encefálico (ACh, NA, 5-HT) despolariza TC e TRN na vigília, suprime as salvas e dessincroniza o EEG.
///

- **Vigília** (ACh/NA alto): TC despolarizado, em modo tônico. O tálamo transmite fielmente e o EEG fica dessincronizado (baixa voltagem, rápido).
- **Sono NREM** (ACh/NA baixos): TC hiperpolarizado, em modo de salvas. Surgem **fusos** (TRN como marca-passo) e depois **delta** e **oscilação lenta**.
- **Ausências**: o mesmo circuito, sequestrado num ritmo patológico de ~3 Hz (GABA-B no TC + I_T). Veja [Epilepsia](epilepsia.md).

## Oscilações transitórias × sustentadas

Muitas "oscilações" vistas em médias são, em ensaios individuais, **salvas transitórias** (*bursts*) de 50–150 ms. É o caso do beta sensório-motor ([Sherman et al., 2016](https://doi.org/10.1073/pnas.1604135113); [Shin et al., 2017](https://doi.org/10.7554/eLife.29086)). Isso tem implicações:

- A **potência média** pode mudar porque muda a **taxa de salvas**, e não a amplitude de uma oscilação contínua.
- Métodos de detecção de salvas (limiar de amplitude, *cycle-by-cycle*; [Cole & Voytek, 2019](https://doi.org/10.1152/jn.00273.2019)) complementam a análise espectral.

![Salvas transitórias de beta e sua média](../assets/figuras/salvas_beta.svg){ .fig loading=lazy }
/// caption
**Figura 3.** Simulação de 150 ensaios em que o beta ocorre apenas como salvas breves, em momentos aleatórios. Nenhum ensaio tem uma oscilação contínua, mas a média do envelope parece uma oscilação sustentada que cai durante o movimento (ERD) e sobe depois (rebote, ERS). Aqui, a única coisa que muda é a **taxa** de salvas, não a amplitude delas.
///

## Componente aperiódica (1/f)

O espectro de potência do EEG segue aproximadamente

\[
P(f) = 10^{b}\cdot\frac{1}{k + f^{\chi}}
\]

onde \(\chi\) é o **expoente** (inclinação em log-log), \(b\) o *offset* e \(k\) o "joelho" (*knee*). Os picos oscilatórios se sobrepõem a essa curva.

![Espectro 1/f](../assets/figuras/espectro_1f.svg){ .fig loading=lazy }
/// caption
**Figura 4.** Espectro sintético de adulto em vigília com olhos fechados. Em log-log, a componente aperiódica é aproximadamente uma reta (inclinação −χ) e os picos (alfa ≈ 10 Hz, beta ≈ 20 Hz) aparecem acima dela.
///

!!! warning "Por que isso importa na prática"
    Medir "potência alfa" como área sob a curva entre 8 e 13 Hz mistura **oscilação** e **aperiódico**. Diferenças de grupo em "potência de banda" podem refletir mudanças no **expoente** (idade, medicação, estado) sem nenhuma mudança oscilatória real. Use parametrização espectral (*specparam*, antigo FOOOF; [Donoghue et al., 2020](https://doi.org/10.1038/s41593-020-00744-x)). Veja [Análise espectral](../05-analise/trilha/06-espectral.md).

| Fator | Efeito no expoente aperiódico |
|---|---|
| Envelhecimento | Espectro mais plano (expoente ↓) ([Voytek et al., 2015](https://doi.org/10.1523/JNEUROSCI.2332-14.2015)) |
| Sono N3 / anestesia com propofol | Espectro mais íngreme (expoente ↑), mais inibição |
| Cetamina | Mais plano |
| Desenvolvimento infantil | Expoente ↓ com a idade |
| EMG | Achata as altas frequências (falso "↓ expoente") |

## Dessincronização e sincronização relacionadas a eventos (ERD/ERS)

[Pfurtscheller e Lopes da Silva (1999)](https://doi.org/10.1016/S1388-2457(99)00141-8) definiram:

\[
\text{ERD/ERS}\,(\%) = \frac{P_{\text{evento}} - P_{\text{baseline}}}{P_{\text{baseline}}}\times 100
\]

- **ERD** (queda de potência) em μ/beta no córtex sensório-motor **contralateral** durante movimento, real ou imaginado.
- **ERS / rebote beta** (*post-movement beta rebound*) 0,5–1 s após o fim do movimento.
- **ERD alfa** occipital com atenção visual. **ERS alfa** em regiões que devem ser inibidas.

Esses fenômenos são a base das **interfaces cérebro-computador (BCI)** de imagética motora. Veja [Tempo-frequência](../05-analise/trilha/07-tempo-frequencia.md).

![ERD/ERS](../assets/figuras/tfr_erd_ers.svg){ .fig loading=lazy }

## Acoplamento entre frequências (*cross-frequency coupling*)

| Tipo | Descrição | Exemplo |
|---|---|---|
| **Fase-amplitude (PAC)** | A fase de uma oscilação lenta modula a amplitude de uma rápida | Teta-gama no hipocampo; delta-HFO em tecido epileptogênico |
| Fase-fase | Relação n:m de fases | Alfa-gama |
| Amplitude-amplitude | Correlação de envelopes | — |

Medidas comuns: *Modulation Index* de [Tort et al. (2010)](https://doi.org/10.1152/jn.00106.2010), PLV entre fase lenta e envelope rápido. **Cuidado:** formas de onda não senoidais (como o μ, em forma de arco) geram falso PAC ([Aru et al., 2015](https://doi.org/10.1016/j.conb.2014.08.002)).

![Acoplamento fase-amplitude teta-gama](../assets/figuras/pac_teta_gama.svg){ .fig loading=lazy }
/// caption
**Figura 5.** Acoplamento fase-amplitude sintético. (A) O sinal bruto é separado em teta (4–8 Hz) e gama (45–75 Hz); o envelope do gama (linha grossa) cresce a cada pico do teta. (B) A amplitude média do gama por fase do teta (dois ciclos mostrados) tem máximo em 0°, o pico do teta. O *Modulation Index* de [Tort et al. (2010)](https://doi.org/10.1152/jn.00106.2010) mede quanto essa distribuição se afasta de uma distribuição uniforme.
///

## Referências

1. Buzsáki G, Draguhn A. Neuronal oscillations in cortical networks. *Science*. 2004;304:1926–1929. [doi:10.1126/science.1099745](https://doi.org/10.1126/science.1099745)
2. Buzsáki G. *Rhythms of the Brain*. Oxford University Press; 2006. ISBN 978-0-19-530106-9.
3. Fries P. Rhythms for cognition: communication through coherence. *Neuron*. 2015;88(1):220–235. [doi:10.1016/j.neuron.2015.09.034](https://doi.org/10.1016/j.neuron.2015.09.034)
4. Lisman JE, Jensen O. The theta-gamma neural code. *Neuron*. 2013;77(6):1002–1016. [doi:10.1016/j.neuron.2013.03.007](https://doi.org/10.1016/j.neuron.2013.03.007)
5. Jensen O, Mazaheri A. Shaping functional architecture by oscillatory alpha activity: gating by inhibition. *Front Hum Neurosci*. 2010;4:186. [doi:10.3389/fnhum.2010.00186](https://doi.org/10.3389/fnhum.2010.00186)
6. Klimesch W, Sauseng P, Hanslmayr S. EEG alpha oscillations: the inhibition-timing hypothesis. *Brain Res Rev*. 2007;53(1):63–88. [doi:10.1016/j.brainresrev.2006.06.003](https://doi.org/10.1016/j.brainresrev.2006.06.003)
7. Engel AK, Fries P. Beta-band oscillations — signalling the status quo? *Curr Opin Neurobiol*. 2010;20(2):156–165. [doi:10.1016/j.conb.2010.02.015](https://doi.org/10.1016/j.conb.2010.02.015)
8. Whittington MA, Traub RD, Kopell N, Ermentrout B, Buhl EH. Inhibition-based rhythms: experimental and mathematical observations on network dynamics. *Int J Psychophysiol*. 2000;38(3):315–336. [doi:10.1016/S0167-8760(00)00173-2](https://doi.org/10.1016/S0167-8760(00)00173-2)
9. Cardin JA, Carlén M, Meletis K, et al. Driving fast-spiking cells induces gamma rhythm and controls sensory responses. *Nature*. 2009;459:663–667. [doi:10.1038/nature08002](https://doi.org/10.1038/nature08002)
10. Sohal VS, Zhang F, Yizhar O, Deisseroth K. Parvalbumin neurons and gamma rhythms enhance cortical circuit performance. *Nature*. 2009;459:698–702. [doi:10.1038/nature07991](https://doi.org/10.1038/nature07991)
11. Steriade M, McCormick DA, Sejnowski TJ. Thalamocortical oscillations in the sleeping and aroused brain. *Science*. 1993;262:679–685. [doi:10.1126/science.8235588](https://doi.org/10.1126/science.8235588)
12. Pfurtscheller G, Lopes da Silva FH. Event-related EEG/MEG synchronization and desynchronization: basic principles. *Clin Neurophysiol*. 1999;110(11):1842–1857. [doi:10.1016/S1388-2457(99)00141-8](https://doi.org/10.1016/S1388-2457(99)00141-8)
13. Donoghue T, Haller M, Peterson EJ, et al. Parameterizing neural power spectra into periodic and aperiodic components. *Nat Neurosci*. 2020;23:1655–1665. [doi:10.1038/s41593-020-00744-x](https://doi.org/10.1038/s41593-020-00744-x)
14. Voytek B, Kramer MA, Case J, et al. Age-related changes in 1/f neural electrophysiological noise. *J Neurosci*. 2015;35(38):13257–13265. [doi:10.1523/JNEUROSCI.2332-14.2015](https://doi.org/10.1523/JNEUROSCI.2332-14.2015)
15. Sherman MA, Lee S, Law R, et al. Neural mechanisms of transient neocortical beta rhythms. *PNAS*. 2016;113(33):E4885–E4894. [doi:10.1073/pnas.1604135113](https://doi.org/10.1073/pnas.1604135113)
16. Shin H, Law R, Tsutsui S, Moore CI, Jones SR. The rate of transient beta frequency events predicts behavior across tasks and species. *eLife*. 2017;6:e29086. [doi:10.7554/eLife.29086](https://doi.org/10.7554/eLife.29086)
17. Cole S, Voytek B. Cycle-by-cycle analysis of neural oscillations. *J Neurophysiol*. 2019;122(2):849–861. [doi:10.1152/jn.00273.2019](https://doi.org/10.1152/jn.00273.2019)
18. Tort ABL, Komorowski R, Eichenbaum H, Kopell N. Measuring phase-amplitude coupling between neuronal oscillations of different frequencies. *J Neurophysiol*. 2010;104(2):1195–1210. [doi:10.1152/jn.00106.2010](https://doi.org/10.1152/jn.00106.2010)
19. Aru J, Aru J, Priesemann V, et al. Untangling cross-frequency coupling in neuroscience. *Curr Opin Neurobiol*. 2015;31:51–61. [doi:10.1016/j.conb.2014.08.002](https://doi.org/10.1016/j.conb.2014.08.002)
20. Huguenard JR, McCormick DA. Thalamic synchrony and dynamic regulation of global forebrain oscillations. *Trends Neurosci*. 2007;30(7):350–356. [doi:10.1016/j.tins.2007.05.007](https://doi.org/10.1016/j.tins.2007.05.007)
