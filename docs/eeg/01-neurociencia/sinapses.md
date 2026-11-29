# Sinapses e neurotransmissão

!!! abstract "Resumo"
    - A **sinapse química** converte o potencial de ação pré-sináptico em liberação de neurotransmissor (influxo de Ca²⁺ → fusão vesicular, mediada por SNAREs e sinaptotagmina) e, depois, em **corrente pós-sináptica** por receptores ionotrópicos (ms) ou metabotrópicos (100 ms a s).
    - **EPSPs** (glutamato via AMPA/NMDA) e **IPSPs** (GABA via GABA-A/GABA-B) duram **10–100+ ms** e somam-se no tempo e no espaço. São a **fonte dominante** do EEG.
    - O **balanço excitação/inibição (E/I)** organiza oscilações e estabilidade da rede. Seu desequilíbrio é uma hipótese central em epilepsia, autismo e esquizofrenia, e pode ser estimado indiretamente pelo **expoente aperiódico** do espectro ([Gao et al., 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078)).
    - **Neuromoduladores** (acetilcolina, noradrenalina, serotonina, dopamina, histamina, orexina) mudam o "estado" cortical: dessincronização na vigília e sincronização lenta no sono.

## Sequência da transmissão química

![Etapas da transmissão sináptica química](../assets/figuras/sinapse_quimica.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Etapas da transmissão química numa sinapse glutamatérgica, com os tempos típicos. O influxo de Ca²⁺ pela zona ativa dispara a fusão das vesículas; o glutamato atravessa a fenda em microssegundos e abre receptores AMPA e NMDA na densidade pós-sináptica; a corrente resultante gera um PSP que dura dezenas de milissegundos. Transportadores (por exemplo, nos astrócitos) retiram o neurotransmissor da fenda.
///

O retardo sináptico é de ~0,5–2 ms. A probabilidade de liberação (\(p_r\)) varia de 0,05 a 0,9 conforme a sinapse e a história recente, o que produz **plasticidade de curto prazo** (facilitação e depressão).

## Receptores principais

| Receptor | Ligante | Tipo | Íons / efetor | Cinética | Farmacologia relevante |
|---|---|---|---|---|---|
| **AMPA** | Glutamato | Ionotrópico | Na⁺/K⁺ (alguns Ca²⁺) | Rápida (τ ~2–5 ms) | Perampanel (antagonista) |
| **NMDA** | Glutamato + glicina | Ionotrópico, voltagem-dependente (bloqueio por Mg²⁺) | Na⁺/K⁺/**Ca²⁺** | Lenta (τ ~50–300 ms) | Cetamina, memantina; encefalite anti-NMDAR |
| **Kainato** | Glutamato | Ionotrópico | Na⁺/K⁺ | Intermediária | — |
| **mGluR** | Glutamato | Metabotrópico (Gq/Gi) | Segundos mensageiros | Lenta | — |
| **GABA-A** | GABA | Ionotrópico | **Cl⁻** (e HCO₃⁻) | Rápida (τ ~5–30 ms) | **Benzodiazepínicos**, barbitúricos, propofol, etomidato, neuroesteroides, álcool |
| **GABA-B** | GABA | Metabotrópico (Gi/o) | Abre GIRK (K⁺), fecha Ca²⁺ | Lenta (100–500 ms) | Baclofeno, GHB |
| **Glicina** | Glicina | Ionotrópico | Cl⁻ | Rápida | Estricnina (tronco/medula) |
| **nAChR** | Acetilcolina | Ionotrópico | Na⁺/K⁺/Ca²⁺ | Rápida | Nicotina; epilepsia frontal noturna (CHRNA4) |
| **mAChR** | Acetilcolina | Metabotrópico | Fecha K_M (KCNQ), despolariza | Lenta | Escopolamina, anticolinérgicos (lentificação do EEG) |

![Cinética dos receptores sinápticos e bloqueio do NMDA por magnésio](../assets/figuras/receptores_cinetica.svg){ .fig loading=lazy }
/// caption
**Figura 2.** (A) Curso temporal da condutância de cada receptor (dupla exponencial, constantes dentro das faixas da tabela). AMPA e GABA-A são rápidos; NMDA e, sobretudo, GABA-B são lentos e sustentam correntes por centenas de milissegundos. (B) O NMDA é bloqueado por Mg²⁺ no repouso e só conduz quando a membrana já está despolarizada (equação de [Jahr & Stevens, 1990](https://doi.org/10.1523/JNEUROSCI.10-09-03178.1990)): é um **detector de coincidência** entre atividade pré e pós-sináptica, base da plasticidade dependente de NMDA.
///

!!! note "Inversão do Cl⁻ no desenvolvimento"
    Em neurônios imaturos, o cotransportador **NKCC1** mantém o [Cl⁻]ᵢ alto. Por isso o GABA-A é **despolarizante** no período neonatal, e a expressão de **KCC2** inverte isso nas primeiras semanas de vida. Esse é um dos motivos pelos quais benzodiazepínicos e fenobarbital são menos eficazes em crises neonatais, e pelos quais o EEG neonatal tem padrões próprios (*delta brushes*, traçado descontínuo). Veja [Desenvolvimento](desenvolvimento.md).

## Potenciais pós-sinápticos e integração

![PSPs](../assets/figuras/psp_somacao.svg){ .fig loading=lazy }
/// caption
**Figura 3.** EPSP, IPSP e somação temporal (modelo com função alfa). Como cada PSP dura dezenas de ms, entradas que chegam com intervalos de poucos ms se somam linearmente. É essa **lentidão** que permite a soma de milhões de neurônios no EEG.
///

- **Somação espacial**: EPSPs em sinapses diferentes somam-se no soma, ponderados pela atenuação dendrítica.
- **Somação temporal**: entradas repetidas dentro de \(\tau_m\) se acumulam.
- **Inibição por *shunting***: abrir GABA-A perto do soma reduz a resistência de membrana e "curto-circuita" EPSPs, mesmo quando \(E_{Cl}\) ≈ \(V_{repouso}\).
- **Inibição perissomática (PV+) × dendrítica (SST+)**: a primeira controla **o momento** do disparo (sincronização gama); a segunda controla **o ganho** da integração dendrítica.

![Inibição por shunting](../assets/figuras/shunting.svg){ .fig loading=lazy }
/// caption
**Figura 4.** Inibição por *shunting* simulada num compartimento passivo (τ = 20 ms). Com \(E_{Cl}\) igual ao repouso, abrir o GABA-A sozinho não muda o potencial (tracejado), mas reduz o EPSP que chega em seguida, porque a condutância aberta "curto-circuita" a corrente excitatória. Com \(E_{Cl}\) = −75 mV (pontilhado), a mesma inibição também hiperpolariza.
///

### Sinal das correntes e polaridade no EEG

A polaridade vista no escalpo depende de **onde** a sinapse está e de **qual** é o seu tipo:

| Sinapse | Local | Corrente na camada superficial | Polaridade no escalpo (fonte radial) |
|---|---|---|---|
| Excitatória | Dendrito apical (camadas I–III) | Sumidouro (entrada de carga +) | **Negativa** |
| Excitatória | Próxima ao soma (camadas IV–V) | Fonte superficial (retorno) | **Positiva** |
| Inibitória | Dendrito apical | Fonte (saída de carga +) | **Positiva** |
| Inibitória | Próxima ao soma | Sumidouro superficial | **Negativa** |

![Polaridade no escalpo conforme local e tipo de sinapse](../assets/figuras/polaridade_sinapses.svg){ .fig loading=lazy }
/// caption
**Figura 5.** Os quatro casos da tabela. O dipolo \(q\) aponta do sumidouro (−) para a fonte (+), e o escalpo vê o polo superficial. Excitação no dendrito apical e inibição perto do soma produzem o **mesmo** sinal negativo no escalpo; excitação perto do soma e inibição apical produzem o mesmo sinal positivo.
///

!!! warning "Polaridade não identifica sozinha excitação ou inibição"
    Uma onda negativa no escalpo pode vir de excitação superficial **ou** de inibição profunda. A interpretação fisiológica exige contexto (laminar, farmacológico, de modelagem). Esse ponto é essencial na interpretação de ERPs e de descargas epileptiformes ([Kirschstein & Köhling, 2009](https://doi.org/10.1177/155005940904000305); [Buzsáki et al., 2012](https://doi.org/10.1038/nrn3241)).

## Sinapses elétricas (*gap junctions*)

Formadas por **conexinas** (Cx36 em neurônios), permitem passagem direta de corrente. São abundantes entre interneurônios PV+ e no núcleo reticular talâmico (TRN), onde **sincronizam** redes de interneurônios e facilitam ritmos gama e fusos. Também são implicadas na sincronização de oscilações rápidas pré-ictais.

## Neuromoduladores e estados corticais

| Sistema | Núcleo de origem | Efeito cortical predominante | Assinatura no EEG |
|---|---|---|---|
| **Acetilcolina** | Prosencéfalo basal (Meynert), PPT/LDT | Despolariza tálamo e córtex; suprime o modo de salvas | **Dessincronização** (vigília, REM); ↑ teta hipocampal |
| **Noradrenalina** | Locus coeruleus | Aumenta ganho e alerta | Dessincronização; silencia no REM |
| **Serotonina** | Núcleos da rafe | Modulação ampla (5-HT1A inibitório, 5-HT2A excitatório) | Psicodélicos (5-HT2A): ↓ alfa, ↑ entropia |
| **Dopamina** | Área tegmental ventral, substância negra | Modula pré-frontal e estriado | Beta exagerado em núcleos da base no Parkinson |
| **Histamina** | Núcleo tuberomamilar | Promove vigília | Anti-H1: sonolência, lentificação |
| **Orexina/hipocretina** | Hipotálamo lateral | Estabiliza a vigília | Deficiência causa narcolepsia (SOREMPs) |
| **Adenosina** | Acúmulo metabólico extracelular | Pressão de sono | ↑ atividade delta após privação; cafeína antagoniza |

Esses sistemas definem o **eixo vigília → sono NREM → sono REM** e explicam por que o EEG muda tanto com o estado comportamental ([Saper et al., 2010](https://doi.org/10.1016/j.neuron.2010.11.032); [Lee & Dan, 2012](https://doi.org/10.1016/j.neuron.2012.09.012)).

## Balanço excitação/inibição (E/I)

O córtex opera num regime em que excitação e inibição são aproximadamente proporcionais (*balanced state*). Consequências:

- **Estabilidade:** evita atividade descontrolada (crises).
- **Ritmicidade:** a interação E↔I gera oscilações. Veja [Geração de oscilações](oscilacoes.md).
- **Marcadores no EEG:** o **expoente aperiódico** (inclinação 1/f do espectro) correlaciona-se com a razão E/I em modelos e em manipulações farmacológicas: espectro mais "plano" (expoente menor) sugere mais excitação ([Gao et al., 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078); [Donoghue et al., 2020](https://doi.org/10.1038/s41593-020-00744-x)).

![Razão excitação/inibição e inclinação do espectro](../assets/figuras/ei_aperiodico.svg){ .fig loading=lazy }
/// caption
**Figura 6.** Simulação no espírito de [Gao et al. (2017)](https://doi.org/10.1016/j.neuroimage.2017.06.078): o sinal é a soma de correntes AMPA (rápidas) e GABA-A (lentas) disparadas por entradas aleatórias. (A) Aumentar o peso da inibição desloca potência para frequências baixas e deixa o espectro mais inclinado. (B) A inclinação entre 30 e 50 Hz cai de −0,42 (E:I = 1:2) para −0,87 (1:6). Os valores absolutos dependem do modelo; o que importa é a direção da relação.
///

!!! danger "Cautela interpretativa"
    O expoente aperiódico também depende de idade, filtro, referência, artefatos musculares e da faixa de ajuste. Não o use como medida direta de E/I em indivíduos sem controle rigoroso dessas variáveis.

### Hipótese E/I em condições clínicas

| Condição | Alteração proposta | Evidência EEG |
|---|---|---|
| Epilepsia | ↑ E/I local ou em rede | Descargas epileptiformes, HFOs |
| Autismo | ↑ E/I ([Rubenstein & Merzenich, 2003](https://doi.org/10.1034/j.1601-183X.2003.00037.x)) | Alteração de gama e do expoente aperiódico; resultados heterogêneos |
| Esquizofrenia | Hipofunção de NMDA em interneurônios PV+ | ↓ ASSR de 40 Hz, ↓ MMN (ver [Transtornos psiquiátricos](transtornos-psiquiatricos.md)) |
| Síndrome do X frágil | ↓ inibição GABAérgica | ↑ gama de repouso, ↓ sincronização evocada |
| Síndrome de Dup15q | ↑ função GABA-A (GABRB3) | **↑ beta** proeminente (biomarcador robusto) |

## Plasticidade sináptica

- **LTP/LTD** dependentes de NMDA e Ca²⁺ são a base celular do aprendizado.
- **Homeostase sináptica no sono** (hipótese SHY): a atividade de ondas lentas (SWA, 0,5–4 Hz) no início da noite é proporcional à potenciação acumulada na vigília e diminui ao longo da noite ([Tononi & Cirelli, 2014](https://doi.org/10.1016/j.neuron.2013.12.025)).
- **Plasticidade em ERPs**: a habituação e a MMN refletem adaptação sináptica de curto prazo.

## Referências

1. Südhof TC. Neurotransmitter release: the last millisecond in the life of a synaptic vesicle. *Neuron*. 2013;80(3):675–690. [doi:10.1016/j.neuron.2013.10.022](https://doi.org/10.1016/j.neuron.2013.10.022)
2. Buzsáki G, Anastassiou CA, Koch C. The origin of extracellular fields and currents — EEG, ECoG, LFP and spikes. *Nat Rev Neurosci*. 2012;13:407–420. [doi:10.1038/nrn3241](https://doi.org/10.1038/nrn3241)
3. Kirschstein T, Köhling R. What is the source of the EEG? *Clin EEG Neurosci*. 2009;40(3):146–149. [doi:10.1177/155005940904000305](https://doi.org/10.1177/155005940904000305)
4. Gao R, Peterson EJ, Voytek B. Inferring synaptic excitation/inhibition balance from field potentials. *NeuroImage*. 2017;158:70–78. [doi:10.1016/j.neuroimage.2017.06.078](https://doi.org/10.1016/j.neuroimage.2017.06.078)
5. Donoghue T, Haller M, Peterson EJ, et al. Parameterizing neural power spectra into periodic and aperiodic components. *Nat Neurosci*. 2020;23:1655–1665. [doi:10.1038/s41593-020-00744-x](https://doi.org/10.1038/s41593-020-00744-x)
6. Saper CB, Fuller PM, Pedersen NP, Lu J, Scammell TE. Sleep state switching. *Neuron*. 2010;68(6):1023–1042. [doi:10.1016/j.neuron.2010.11.032](https://doi.org/10.1016/j.neuron.2010.11.032)
7. Lee SH, Dan Y. Neuromodulation of brain states. *Neuron*. 2012;76(1):209–222. [doi:10.1016/j.neuron.2012.09.012](https://doi.org/10.1016/j.neuron.2012.09.012)
8. Rubenstein JLR, Merzenich MM. Model of autism: increased ratio of excitation/inhibition in key neural systems. *Genes Brain Behav*. 2003;2(5):255–267. [doi:10.1034/j.1601-183X.2003.00037.x](https://doi.org/10.1034/j.1601-183X.2003.00037.x)
9. Yizhar O, Fenno LE, Prigge M, et al. Neocortical excitation/inhibition balance in information processing and social dysfunction. *Nature*. 2011;477:171–178. [doi:10.1038/nature10360](https://doi.org/10.1038/nature10360)
10. Marín O. Interneuron dysfunction in psychiatric disorders. *Nat Rev Neurosci*. 2012;13:107–120. [doi:10.1038/nrn3155](https://doi.org/10.1038/nrn3155)
11. Tononi G, Cirelli C. Sleep and the price of plasticity: from synaptic and cellular homeostasis to memory consolidation and integration. *Neuron*. 2014;81(1):12–34. [doi:10.1016/j.neuron.2013.12.025](https://doi.org/10.1016/j.neuron.2013.12.025)
12. Ben-Ari Y. Excitatory actions of GABA during development: the nature of the nurture. *Nat Rev Neurosci*. 2002;3:728–739. [doi:10.1038/nrn920](https://doi.org/10.1038/nrn920)
13. Frohlich J, Reiter LT, Saravanapandian V, et al. Mechanisms underlying the EEG biomarker in Dup15q syndrome. *Mol Autism*. 2019;10:29. [doi:10.1186/s13229-019-0280-6](https://doi.org/10.1186/s13229-019-0280-6)
14. Jahr CE, Stevens CF. Voltage dependence of NMDA-activated macroscopic conductances predicted by single-channel kinetics. *J Neurosci*. 1990;10(9):3178–3182. [doi:10.1523/JNEUROSCI.10-09-03178.1990](https://doi.org/10.1523/JNEUROSCI.10-09-03178.1990)
