# Neurônio e potenciais elétricos

!!! abstract "Resumo"
    - A membrana neuronal é um **capacitor** (~1 µF/cm²) em paralelo com **condutâncias iônicas** seletivas. Os gradientes de concentração mantidos pela Na⁺/K⁺-ATPase geram **potenciais de equilíbrio** (Nernst) para cada íon.
    - O **potencial de repouso** (~−65 a −70 mV) é a média ponderada desses equilíbrios pelas permeabilidades relativas (equação de **Goldman-Hodgkin-Katz**).
    - O **potencial de ação** é um evento regenerativo de ~1 ms, explicado pelo modelo de **Hodgkin-Huxley**: ativação rápida de Na⁺, inativação de Na⁺ e ativação tardia de K⁺.
    - Para o EEG, o que importa são as **correntes lentas e somáveis** (pós-sinápticas, dendríticas, de Ca²⁺), não os potenciais de ação. Veja [A origem do sinal EEG](origem-do-sinal.md).

## Anatomia funcional do neurônio

| Compartimento | Função elétrica | Relevância para o EEG |
|---|---|---|
| **Dendritos** (apicais e basais) | Recebem ~10⁴ sinapses; integram correntes pós-sinápticas; podem gerar espículas dendríticas de Na⁺, Ca²⁺ e NMDA | **Principal fonte**: correntes ao longo do dendrito apical longo das células piramidais formam dipolos |
| **Soma** | Integra correntes e sustenta a maior parte da capacitância | Fecha o circuito da corrente (fonte/sumidouro oposto ao dendrito) |
| **Segmento inicial do axônio** (AIS) | Maior densidade de canais Na_v1.6, onde o potencial de ação é disparado | Indireta |
| **Axônio mielinizado** | Condução saltatória (1–100 m/s) | Desprezível no EEG: campo quadrupolar, breve e assíncrono |
| **Terminal pré-sináptico** | Libera neurotransmissor em resposta ao influxo de Ca²⁺ | Indireta |

![Anatomia funcional do neurônio piramidal](../assets/figuras/neuronio_anatomia.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Anatomia funcional de um neurônio piramidal. Numa sinapse excitatória do dendrito apical, a corrente positiva **entra** na célula (sumidouro, −); ela percorre o dendrito por dentro e **sai** perto do soma (fonte, +), fechando o circuito pelo meio extracelular. Esse par sumidouro-fonte é um **dipolo de corrente**, e a soma de milhares deles, alinhados, é o que o EEG registra. O potencial de ação nasce no segmento inicial do axônio, mas contribui pouco para o sinal de escalpo.
///

### Tipos de neurônios corticais

- **Piramidais** (~70–80 %): excitatórios (glutamatérgicos), com dendrito apical longo e orientado perpendicularmente à superfície cortical. Projetam-se para longe (outras áreas, tálamo, medula). São **os geradores primários do EEG** pela geometria em "paliçada" (open field).
- **Estrelados espinhosos** (camada IV): excitatórios, recebem aferências talâmicas. Têm dendritos radialmente simétricos (closed field), então contribuem pouco para o EEG.
- **Interneurônios GABAérgicos** (~20–30 %): inibitórios, com axônio local. Subtipos principais ([Markram et al., 2004](https://doi.org/10.1038/nrn1519); [Tremblay et al., 2016](https://doi.org/10.1016/j.neuron.2016.06.033)):
    - **Parvalbumina (PV+)**, células em cesto e candelabro: disparo rápido (*fast-spiking*), inervam soma e AIS, essenciais para **ritmos gama**.
    - **Somatostatina (SST+)**, células de Martinotti: inervam dendritos distais e modulam integração dendrítica e ritmos beta/teta.
    - **VIP+** e **5-HT3aR+**: inibem outros interneurônios (desinibição) e são alvo de modulação colinérgica.

![Campo aberto, campo fechado e alvos dos interneurônios](../assets/figuras/neuronios_corticais.svg){ .fig loading=lazy }
/// caption
**Figura 2.** (A) Células piramidais têm dendritos apicais paralelos: os dipolos de muitas células apontam na mesma direção e se somam (*open field*). (B) Nas células estreladas, os dendritos irradiam em todas as direções; as correntes se cancelam e o campo fica confinado (*closed field*). (C) Onde cada classe de interneurônio inibe a célula piramidal: PV⁺ no soma e no segmento inicial do axônio, SST⁺ nos dendritos distais; as VIP⁺ inibem as SST⁺ e, assim, desinibem a piramidal.
///

## Bases físico-químicas do potencial de membrana

### Concentrações iônicas típicas (neurônio de mamífero)

| Íon | [Intracelular] (mM) | [Extracelular] (mM) | Potencial de equilíbrio (37 °C) |
|---|---:|---:|---:|
| K⁺ | 140 | 4–5 | ≈ −90 mV |
| Na⁺ | 10–15 | 145 | ≈ +60 mV |
| Cl⁻ | 4–10 | 110–120 | ≈ −65 a −80 mV |
| Ca²⁺ | 0,0001 (100 nM) | 1,2–2 | ≈ +125 mV |

![Gradientes iônicos e potenciais de equilíbrio](../assets/figuras/ions_equilibrio.svg){ .fig loading=lazy }
/// caption
**Figura 3.** Gradientes iônicos através da membrana (concentrações da tabela acima). Canais de vazamento deixam o K⁺ sair a favor do gradiente; a bomba Na⁺/K⁺-ATPase troca 3 Na⁺ por 2 K⁺ à custa de ATP e mantém os gradientes. À direita, os potenciais de equilíbrio calculados pela equação de Nernst a 37 °C e o potencial de repouso calculado pela equação de GHK: ele fica perto de \(E_K\) porque, no repouso, a membrana é muito mais permeável ao K⁺.
///

### Equação de Nernst

O potencial de equilíbrio \(E_X\) de um íon \(X\) de valência \(z\) é aquele em que o fluxo por difusão é exatamente compensado pela força elétrica:

\[
E_X = \frac{RT}{zF}\,\ln\frac{[X]_o}{[X]_i} \;\approx\; \frac{61{,}5\ \text{mV}}{z}\,\log_{10}\frac{[X]_o}{[X]_i}\quad(37\,^\circ\mathrm{C})
\]

onde \(R\) = 8,314 J·mol⁻¹·K⁻¹, \(T\) é a temperatura absoluta e \(F\) = 96.485 C·mol⁻¹.

!!! example "Exemplo numérico: K⁺"
    \(E_K = 61{,}5 \log_{10}(5/140) = 61{,}5 \times (-1{,}447) \approx -89\ \text{mV}\).

    **Consequência clínica:** na **hipercalemia**, \([K^+]_o\) sobe, \(E_K\) fica menos negativo, a membrana despolariza e aumenta a excitabilidade, até que a inativação de canais de Na⁺ a reduza. Distúrbios eletrolíticos alteram o EEG (lentificação, ondas trifásicas em encefalopatias metabólicas).

### Equação de Goldman-Hodgkin-Katz (GHK)

Com vários íons permeantes, o potencial de repouso é:

\[
V_m = \frac{RT}{F}\,\ln\frac{P_K[K^+]_o + P_{Na}[Na^+]_o + P_{Cl}[Cl^-]_i}{P_K[K^+]_i + P_{Na}[Na^+]_i + P_{Cl}[Cl^-]_o}
\]

No repouso, \(P_K : P_{Na} : P_{Cl} \approx 1 : 0{,}04 : 0{,}45\), o que leva \(V_m\) a ≈ −65 a −70 mV, próximo de \(E_K\). No pico do potencial de ação, \(P_{Na}\) aumenta ~500× e \(V_m\) se aproxima de \(E_{Na}\) ([Goldman, 1943](https://doi.org/10.1085/jgp.27.1.37); [Hodgkin & Katz, 1949](https://doi.org/10.1113/jphysiol.1949.sp004310)).

![Potencial de repouso em função do potássio extracelular](../assets/figuras/ghk_potassio.svg){ .fig loading=lazy }
/// caption
**Figura 4.** Potencial de repouso (equação de GHK, permeabilidades 1 : 0,04 : 0,45) e \(E_K\) (Nernst) em função do K⁺ extracelular. Na **hipercalemia**, a membrana despolariza e se aproxima do limiar, o que aumenta a excitabilidade até que a inativação dos canais de Na⁺ a reduza. Com K⁺ baixo, o repouso se afasta de \(E_K\): as permeabilidades ao Na⁺ e ao Cl⁻ passam a pesar mais.
///

### A bomba Na⁺/K⁺-ATPase

Troca **3 Na⁺ (para fora) por 2 K⁺ (para dentro)** por ATP. É **eletrogênica** (contribui com alguns mV de hiperpolarização) e consome **~50 % da energia do cérebro**. Por isso a **hipóxia/isquemia** colapsa os gradientes em segundos a minutos, e o EEG fica isoelétrico em ~10–20 s de parada circulatória, muito antes de haver morte celular.

### Circuito equivalente da membrana

![Circuito equivalente da membrana](../assets/figuras/circuito_membrana.svg){ .fig loading=lazy }
/// caption
**Figura 5.** Circuito equivalente da membrana por unidade de área. A bicamada lipídica é um capacitor (\(C_m \approx 1\ \mu F/cm^2\)); cada tipo de canal é uma condutância (\(g_{Na}\), \(g_K\) variáveis com a voltagem; \(g_L\) de vazamento constante) em série com uma bateria igual ao seu potencial de equilíbrio (\(E_{Na}\), \(E_K\), \(E_L\)). \(I_{ext}\) é uma corrente injetada (por exemplo, sináptica ou por eletrodo).
///

A equação de corrente da membrana (lei de Kirchhoff) é:

\[
C_m\frac{dV}{dt} = -\sum_{X} g_X\,(V - E_X) + I_{\text{ext}}
\]

A **constante de tempo** \(\tau_m = R_m C_m\) (tipicamente 10–30 ms) define quanto tempo uma perturbação persiste. Ela explica por que **potenciais pós-sinápticos duram dezenas de ms** e somam-se no tempo, ao contrário dos potenciais de ação.

## Teoria do cabo: propagação passiva nos dendritos

Num dendrito cilíndrico com resistência de membrana \(r_m\) (Ω·cm) e axial \(r_a\) (Ω/cm):

\[
\lambda^2 \frac{\partial^2 V}{\partial x^2} = \tau_m\frac{\partial V}{\partial t} + V,
\qquad \lambda = \sqrt{r_m / r_a}
\]

- **Constante de espaço** \(\lambda\): distância em que um sinal estacionário decai a 37 %. Vale tipicamente 0,2–1 mm em dendritos corticais.
- Sinais **rápidos** atenuam mais (filtro passa-baixa dendrítico). A corrente que entra numa sinapse apical **flui longitudinalmente** pelo dendrito e **sai** pela membrana ao longo do soma: esse **fluxo intracelular axial** forma o dipolo de corrente que o EEG mede.
- Dendritos ativos (canais de Na⁺, Ca²⁺, NMDA, HCN/Ih) produzem **espículas dendríticas** e platôs. Correntes de Ca²⁺ no tufo apical (camada 1) duram dezenas de ms e geram dipolos grandes, que contribuem para o EEG ([Larkum, 2013](https://doi.org/10.1016/j.tins.2012.11.006); [Suzuki & Larkum, 2017](https://doi.org/10.1038/s41467-017-00282-4)).

![Teoria do cabo: decaimento espacial e filtragem](../assets/figuras/cabo_dendritico.svg){ .fig loading=lazy }
/// caption
**Figura 6.** Teoria do cabo num dendrito passivo. (A) Um sinal estacionário decai exponencialmente com a distância; em \(x = \lambda\), resta 37 %. (B) Sinais rápidos atenuam mais: a distância que ainda preserva os potenciais pós-sinápticos lentos (faixa do EEG) praticamente elimina componentes na faixa das espículas. Curvas calculadas para um cabo infinito com λ = 0,5 mm e τ = 20 ms.
///

## Potencial de ação: o modelo de Hodgkin-Huxley

[Hodgkin e Huxley (1952)](https://doi.org/10.1113/jphysiol.1952.sp004764) descreveram, no axônio gigante de lula, a corrente iônica como:

\[
C_m\frac{dV}{dt} = I_{\text{ext}} - \bar g_{Na}\,m^3h\,(V-E_{Na}) - \bar g_{K}\,n^4\,(V-E_K) - g_L\,(V-E_L)
\]

com variáveis de comporta \(x \in \{m, h, n\}\) obedecendo a cinéticas de primeira ordem:

\[
\frac{dx}{dt} = \alpha_x(V)\,(1-x) - \beta_x(V)\,x
\]

![Simulação de Hodgkin-Huxley](../assets/figuras/hh_potencial_acao.svg){ .fig loading=lazy }
/// caption
**Figura 7.** Simulação do modelo de Hodgkin-Huxley com parâmetros clássicos (gerada por `scripts/gerar_figuras.py`). Um estímulo supralimiar dispara um potencial de ação "tudo-ou-nada"; um estímulo sublimiar produz apenas uma resposta graduada. Note a sequência: **m** (ativação de Na⁺) é rápida; **h** (inativação de Na⁺) e **n** (ativação de K⁺) são lentas e encerram o pico, produzindo a pós-hiperpolarização.
///

### Fases do potencial de ação

| Fase | Mecanismo | Duração |
|---|---|---|
| Despolarização até o limiar (~−55 mV) | Somatória de EPSPs | variável |
| Ascensão | Abertura regenerativa de Na_v (realimentação positiva) | ~0,2–0,5 ms |
| Pico (+30 a +40 mV) | Aproximação de \(E_{Na}\), início da inativação (h ↓) | — |
| Repolarização | Inativação de Na_v + abertura de K_v (n ↑) | ~0,5 ms |
| Pós-hiperpolarização (AHP) | K⁺ ainda aberto; canais K_Ca (SK, BK) | 1–100 ms |
| Período refratário absoluto / relativo | Na_v inativado / K⁺ residual | ~1 ms / ~2–5 ms |

### Padrões de disparo

- **Regular spiking (RS)**: piramidais, com adaptação de frequência.
- **Intrinsically bursting (IB) / chattering**: piramidais da camada 5 e células "chattering" da camada 2/3, que disparam em **salvas** e podem contribuir para ritmos gama e beta.
- **Fast spiking (FS)**: interneurônios PV+, até 200–400 Hz sem adaptação.
- **Low-threshold spiking (LTS)**: interneurônios SST+.
- **Neurônios tálamo-corticais**: alternam entre modo **tônico** (vigília) e modo de **salvas** mediado por canais de Ca²⁺ tipo T (sono, ausências). É a base celular de fusos, ondas delta talâmicas e espícula-onda de 3 Hz.

![Padrões de disparo simulados com o modelo de Izhikevich](../assets/figuras/padroes_disparo.svg){ .fig loading=lazy }
/// caption
**Figura 8.** Padrões de disparo simulados com o modelo de [Izhikevich (2003)](https://doi.org/10.1109/TNN.2003.820440), usando os parâmetros publicados para cada classe. Todos recebem o mesmo degrau de corrente, exceto o tálamo-cortical (TC): despolarizado, ele dispara de forma tônica; liberado de uma hiperpolarização, dispara uma **salva de rebote** mediada por canais de Ca²⁺ tipo T, o mecanismo celular dos fusos do sono e da espícula-onda das ausências.
///

## Por que potenciais de ação quase não aparecem no EEG

1. **Duração curta** (~1 ms): a superposição temporal entre neurônios é pequena, e só disparos altamente síncronos somam.
2. **Geometria quadrupolar**: a frente de despolarização e a de repolarização caminham juntas no axônio. O campo resultante decai com \(1/r^3\), contra \(1/r^2\) do dipolo.
3. **Orientações axonais variadas**: os campos se cancelam.
4. **Filtragem espectral**: a atividade de espículas tem energia acima de ~300 Hz, onde o EEG de escalpo praticamente não tem sinal.

![Por que potenciais de ação quase não aparecem no EEG](../assets/figuras/pa_vs_psp.svg){ .fig loading=lazy }
/// caption
**Figura 9.** (A) Correntes sinápticas formam dipolos, cujo potencial cai com 1/r²; o potencial de ação forma um quadrupolo (despolarização e repolarização caminhando juntas), que cai com 1/r³. (B) Simulação de 1000 neurônios ativados com dispersão temporal gaussiana (σ = 5 ms): os PSPs, longos, se sobrepõem e a soma mantém cerca de 85 % da amplitude máxima; os potenciais de ação, com ~1 ms e orientações axonais variadas, se cancelam e somam só 1–2 %.
///

**Exceção:** atividade de disparo **massivamente sincronizada** (por exemplo, potenciais evocados do tronco encefálico e componentes de alta frequência de SEP a ~600 Hz) pode ser registrada com promediação de milhares de repetições.

## Glia e potenciais lentos

- **Astrócitos** são acoplados por *gap junctions* e tamponam o K⁺ extracelular (*spatial buffering*), gerando **correntes lentas** que contribuem para potenciais DC e infra-lentos (<0,1 Hz).
- A **barreira hematoencefálica** gera potenciais DC sensíveis a CO₂ e pH. É uma fonte de deriva em registros DC-EEG.
- **Depressão alastrante** (*spreading depolarization*), presente na aura migranosa, no AVC e no TCE, é uma onda de despolarização maciça (~3–5 mm/min) visível em DC-EEG ou ECoG como deflexão negativa lenta de vários mV.

## Aplicação clínica

| Situação | Mecanismo de membrana | Efeito no EEG |
|---|---|---|
| Hiponatremia aguda | Edema celular, alteração de excitabilidade | Lentificação difusa; crises se Na < ~115–120 mEq/L |
| Hipocalcemia | Menor bloqueio de Na_v pela superfície (aumento de excitabilidade) | Crises, espículas |
| Hipoglicemia | Falha da Na⁺/K⁺-ATPase | Lentificação → supressão; crises |
| Canalopatias (SCN1A, KCNQ2, CACNA1A…) | Disfunção de canais específicos | Síndromes epilépticas (Dravet, encefalopatias neonatais) |
| Bloqueadores de canal de Na⁺ (carbamazepina, lamotrigina) | Estabilizam o estado inativado | Reduzem descargas; pouco efeito no fundo |

## Referências

1. Hodgkin AL, Huxley AF. A quantitative description of membrane current and its application to conduction and excitation in nerve. *J Physiol*. 1952;117(4):500–544. [doi:10.1113/jphysiol.1952.sp004764](https://doi.org/10.1113/jphysiol.1952.sp004764)
2. Goldman DE. Potential, impedance, and rectification in membranes. *J Gen Physiol*. 1943;27(1):37–60. [doi:10.1085/jgp.27.1.37](https://doi.org/10.1085/jgp.27.1.37)
3. Hodgkin AL, Katz B. The effect of sodium ions on the electrical activity of the giant axon of the squid. *J Physiol*. 1949;108(1):37–77. [doi:10.1113/jphysiol.1949.sp004310](https://doi.org/10.1113/jphysiol.1949.sp004310)
4. Hille B. *Ion Channels of Excitable Membranes*. 3rd ed. Sinauer; 2001. ISBN 978-0-87893-321-1.
5. Kandel ER, Koester JD, Mack SH, Siegelbaum SA (eds). *Principles of Neural Science*. 6th ed. McGraw-Hill; 2021. ISBN 978-1-259-64223-4.
6. Markram H, Toledo-Rodriguez M, Wang Y, et al. Interneurons of the neocortical inhibitory system. *Nat Rev Neurosci*. 2004;5:793–807. [doi:10.1038/nrn1519](https://doi.org/10.1038/nrn1519)
7. Tremblay R, Lee S, Rudy B. GABAergic interneurons in the neocortex: from cellular properties to circuits. *Neuron*. 2016;91(2):260–292. [doi:10.1016/j.neuron.2016.06.033](https://doi.org/10.1016/j.neuron.2016.06.033)
8. Larkum M. A cellular mechanism for cortical associations: an organizing principle for the cerebral cortex. *Trends Neurosci*. 2013;36(3):141–151. [doi:10.1016/j.tins.2012.11.006](https://doi.org/10.1016/j.tins.2012.11.006)
9. Suzuki M, Larkum ME. Dendritic calcium spikes are clearly detectable at the cortical surface. *Nat Commun*. 2017;8:276. [doi:10.1038/s41467-017-00282-4](https://doi.org/10.1038/s41467-017-00282-4)
10. Kole MHP, Stuart GJ. Signal processing in the axon initial segment. *Neuron*. 2012;73(2):235–247. [doi:10.1016/j.neuron.2012.01.007](https://doi.org/10.1016/j.neuron.2012.01.007)
11. Buzsáki G, Anastassiou CA, Koch C. The origin of extracellular fields and currents — EEG, ECoG, LFP and spikes. *Nat Rev Neurosci*. 2012;13:407–420. [doi:10.1038/nrn3241](https://doi.org/10.1038/nrn3241)
12. Dreier JP. The role of spreading depression, spreading depolarization and spreading ischemia in neurological disease. *Nat Med*. 2011;17:439–447. [doi:10.1038/nm.2333](https://doi.org/10.1038/nm.2333)
13. Dayan P, Abbott LF. *Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems*. MIT Press; 2001. ISBN 978-0-262-04199-7.
14. Izhikevich EM. Simple model of spiking neurons. *IEEE Trans Neural Netw*. 2003;14(6):1569–1572. [doi:10.1109/TNN.2003.820440](https://doi.org/10.1109/TNN.2003.820440)
15. Rall W. Theory of physiological properties of dendrites. *Ann N Y Acad Sci*. 1962;96:1071–1092. [doi:10.1111/j.1749-6632.1962.tb54120.x](https://doi.org/10.1111/j.1749-6632.1962.tb54120.x)
