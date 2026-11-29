# Potenciais relacionados a eventos (ERP)

!!! abstract "Resumo"
    Um **ERP** é a resposta elétrica **fase-travada** (*time-locked* e *phase-locked*) a um evento: estímulo, resposta ou decisão. Como sua amplitude (1–10 µV) é menor que a do EEG de fundo (10–50 µV), é extraído por **promediação** de dezenas a centenas de ensaios: a relação sinal-ruído cresce com \(\sqrt{N}\). Componentes são nomeados por **polaridade e latência** (P300, N400) ou por função (MMN, ERN). Clinicamente, **potenciais evocados sensoriais** (VEP, BAEP, SEP) avaliam vias aferentes; ERPs cognitivos (P300, MMN, N400) são biomarcadores em pesquisa e prognóstico de coma.

## Promediação e relação sinal-ruído

Modelo aditivo: cada ensaio \(x_k(t) = s(t) + n_k(t)\), com ruído de média zero e não correlacionado ao evento. A média de \(N\) ensaios:

\[
\bar x(t) = s(t) + \frac{1}{N}\sum_{k=1}^{N} n_k(t),
\qquad \text{SNR}_N = \sqrt{N}\cdot\text{SNR}_1
\]

| Componente | Ensaios típicos necessários (por condição) |
|---|---|
| P3 / P300 | 20–40 |
| N400 | 30–60 |
| N2pc, MMN, ERN | 50–200 (MMN: 150–300 desviantes) |
| BAEP | 1.000–4.000 |
| SEP (N20) | 300–1.000 |

![Promediação de ensaios e relação sinal-ruído](../assets/figuras/promediacao_snr.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Simulação do modelo aditivo: um ERP de alvo com P3 de 8 µV em Pz somado a EEG de fundo sintético (ruído 1/f, 15 µV de desvio-padrão). (A) Em ensaios isolados o ERP é invisível. (B) A média revela o P3 à medida que N cresce; a linha pontilhada é o sinal verdadeiro. (C) A SNR medida (200 repetições independentes por N) segue \(\sqrt{N}\): dobrar a SNR exige quatro vezes mais ensaios.
///

!!! warning "Limitações do modelo aditivo"
    - **Variabilidade de latência** (*jitter*) achata e alarga componentes na média.
    - **Atividade induzida** (não fase-travada, como ERD/ERS) **some** na média. Use análise tempo-frequência por ensaio. Veja [Tempo-frequência](../05-analise/trilha/07-tempo-frequencia.md).
    - Cada ERP é a **soma de vários componentes sobrepostos** e de fontes distintas. Picos ≠ componentes ([Luck, 2014](https://openlibrary.org/isbn/9780262525855)).

![Limitações da promediação: jitter e atividade induzida](../assets/figuras/erp_limitacoes.svg){ .fig loading=lazy }
/// caption
**Figura 2.** Duas violações do modelo aditivo, simuladas. (A) Se a latência de um componente varia entre ensaios, a média fica mais baixa e mais larga, embora cada ensaio tenha a mesma amplitude. (B) Os ensaios têm um alfa de fase aleatória que diminui após o estímulo, além de uma resposta evocada pequena; a média de 300 ensaios preserva só a parte evocada. (C) A potência alfa calculada **em cada ensaio** e depois promediada mostra a queda (ERD); a potência calculada **sobre a média** perde quase todo o alfa.
///

![Picos do ERP não são componentes](../assets/figuras/componentes_sobrepostos.svg){ .fig loading=lazy }
/// caption
**Figura 3.** Picos ≠ componentes ([Luck, 2014](https://openlibrary.org/isbn/9780262525855)). O ERP registrado (linha cheia) é a soma de três componentes latentes (tracejados). Na condição 2 só o componente 3 aumenta, mas o pico negativo muda de latência (de 286 para 278 ms) e de amplitude, como se o componente 2 tivesse mudado. Medir amplitude média numa janela definida *a priori* e comparar topografias reduz esse problema, mas não o elimina.
///

![ERP no paradigma oddball](../assets/figuras/erp_componentes.svg){ .fig loading=lazy }
/// caption
**Figura 4.** ERP sintético no paradigma oddball (positivo para cima). O estímulo raro evoca P3 (P300) amplo em Pz. As faixas de latência são aproximadas.
///

## Componentes cognitivos e sensoriais (escalpo)

| Componente | Latência | Topografia | Paradigma | Significado / gerador |
|---|---|---|---|---|
| **C1** | 50–100 ms | Occipital (Oz) | Estímulos visuais em diferentes quadrantes | V1; polaridade inverte entre campo superior e inferior |
| **P1** | 80–130 ms | Occipital lateral | Visual | Córtex extraestriado; modulado por atenção espacial |
| **N1 (visual)** | 140–200 ms | Occipito-temporal | Visual | Discriminação; atenção |
| **N1 (auditivo)** | ~100 ms | Frontocentral (Cz) | Auditivo | Córtex auditivo (plano supratemporal) |
| **N170** | 150–190 ms | Occipito-temporal (P8 > P7) | Faces × objetos | Giro fusiforme; processamento de faces |
| **P2** | 150–250 ms | Frontocentral | Auditivo/visual | Classificação de estímulos |
| **MMN** (*mismatch negativity*) | 100–250 ms | Frontocentral (Fz), inverte nas mastoides | Oddball auditivo **passivo** | Detecção pré-atentiva de desvio; córtex auditivo + frontal; **NMDA-dependente** |
| **N2 / N2b** | 200–350 ms | Frontocentral | Oddball, Go/No-Go | Detecção de conflito, controle |
| **N2pc** | 180–300 ms | Occipito-temporal contralateral | Busca visual | Seleção atencional de alvos |
| **P3a** | 250–300 ms | Frontocentral | Distratores novos | Orientação involuntária (atenção ventral) |
| **P3b (P300)** | 300–600 ms | **Parietal (Pz)** | Oddball ativo | Atualização de contexto, alocação de recursos; amplitude ∝ raridade e relevância; latência ∝ tempo de avaliação |
| **N400** | 300–500 ms | Centroparietal | Incongruência semântica | Acesso ao significado ([Kutas & Federmeier, 2011](https://doi.org/10.1146/annurev.psych.093008.131123)) |
| **P600 / LPC** | 500–900 ms | Parietal | Anomalias sintáticas; reconhecimento | Reanálise; recordação |
| **ERN / Ne** | 0–100 ms **após a resposta** errada | Frontocentral (FCz) | Flanker, Stroop | Monitoramento de erros (cíngulo anterior) |
| **Pe** | 200–400 ms após o erro | Centroparietal | — | Consciência do erro |
| **CNV** | lenta, entre aviso e alvo | Frontocentral | S1-S2 | Expectativa e preparação ([Walter et al., 1964](https://doi.org/10.1038/203380a0)) |
| **Bereitschaftspotential (BP)** | −2 a 0 s antes do movimento | Central (Cz, C3/C4) | Movimentos voluntários | Preparação motora (área motora suplementar → M1) |
| **LRP** | antes da resposta | C3 vs C4 (diferença) | Escolha manual | Seleção da mão |

### Biomarcadores clínicos de ERP

| ERP | Alteração | Contexto |
|---|---|---|
| **MMN** | ↓ amplitude (d ≈ 1 na esquizofrenia crônica) | Esquizofrenia; preditor de conversão em alto risco; prognóstico de **despertar do coma** (MMN presente = melhor prognóstico) |
| **P300** | ↓ amplitude, ↑ latência | Esquizofrenia, demência, TDAH, alcoolismo (e familiares de alto risco) |
| **N400** | Reduzido/atrasado | Afasia, avaliação de compreensão em pacientes não responsivos |
| **ERN** | ↑ amplitude | TOC, ansiedade ([Weinberg et al., 2015](https://doi.org/10.1016/j.ijpsycho.2015.02.029)) |
| **ERN** | ↓ amplitude | Esquizofrenia, TDAH (heterogêneo) |
| **ASSR 40 Hz** | ↓ potência e sincronia de fase | Esquizofrenia ([Thuné et al., 2016](https://doi.org/10.1001/jamapsychiatry.2016.2619)) |

Diretrizes de registro e quantificação: [Duncan et al. (2009)](https://doi.org/10.1016/j.clinph.2009.07.045). Recurso aberto de paradigmas padronizados: **ERP CORE**, com 6 paradigmas e 7 componentes, dados e scripts ([Kappenman et al., 2021](https://doi.org/10.1016/j.neuroimage.2020.117465)).

## Potenciais evocados sensoriais (clínicos)

| PE | Estímulo | Componentes-chave (latência normal aprox.) | Gerador | Usos clínicos |
|---|---|---|---|---|
| **VEP** (pattern reversal) | Tabuleiro de xadrez, reversão ~2 Hz, 50' e 15' de arco | **P100** (~100 ms, limite superior ~115–118 ms) | Córtex visual (V1-V2) | **Neurite óptica / esclerose múltipla** (↑ latência), compressão de vias ópticas |
| **BAEP / PEATE** | Cliques 70–90 dB nHL, ~10/s | Ondas **I** (nervo VIII distal, ~1,7 ms), **III** (núcleo coclear/complexo olivar, ~3,9 ms), **V** (lemnisco lateral/colículo inferior, ~5,7 ms); intervalos I-III, III-V, I-V (~4,0 ms) | Via auditiva periférica e do tronco | Schwannoma vestibular, triagem auditiva neonatal, coma, monitoramento intraoperatório |
| **SEP mediano** | Estímulo elétrico no punho | N9 (plexo braquial), N13 (medula cervical), P14 (lemnisco medial), **N20** (córtex S1, ~19–20 ms) | Via lemniscal | **Prognóstico pós-anóxia** (ausência bilateral de N20 = mau prognóstico), EM, mielopatia |
| **SEP tibial** | Tornozelo | N22 (lombar), P37 (córtex, ~37–40 ms) | — | Medula, monitoramento intraoperatório |
| **MEP** (motor, via TMS) | Estímulo transcraniano | Latência e amplitude no músculo | Via corticoespinhal | Monitoramento, EM, ELA |
| **ERG** | Flash (ISCEV) | Ondas a e b | Retina | Distrofias retinianas (não é EEG) |

Padrões técnicos: ISCEV para VEP ([Odom et al., 2016](https://doi.org/10.1007/s10633-016-9553-y)) e diretrizes da ACNS para potenciais evocados.

![Formas esquemáticas dos potenciais evocados sensoriais](../assets/figuras/pe_sensoriais.svg){ .fig loading=lazy }
/// caption
**Figura 5.** Formas esquemáticas construídas com as latências da tabela (não são registros). (A) VEP de reversão de padrão em Oz: N75, P100 e N135. Na neurite óptica a P100 atrasa (aqui para ~128 ms, acima do limite de ~115–118 ms) e costuma perder amplitude. (B) BAEP: as ondas I, III e V são as mais usadas; o intervalo I–V (~4 ms) mede a condução no tronco. (C) SEP do mediano registrado em quatro pontos da via, do plexo braquial (N9) ao córtex somatossensorial (N20). Por convenção, PE somatossensoriais são plotados com negativo para cima.
///

## Respostas em estado estacionário (SSEP/SSVEP/ASSR)

A estimulação **periódica** (por exemplo, *flicker* visual a 15 Hz) gera resposta na **frequência de estimulação e seus harmônicos**. Vantagens: SNR alta, medida no domínio da frequência. Usos: BCIs SSVEP (alta taxa de comunicação), *frequency tagging* da atenção, ASSR de 40 Hz e ASSR para audiometria objetiva ([Norcia et al., 2015](https://doi.org/10.1167/15.6.4)).

![SSVEP a 15 Hz no tempo e na frequência](../assets/figuras/ssvep_espectro.svg){ .fig loading=lazy }
/// caption
**Figura 6.** SSVEP sintético: resposta a um *flicker* de 15 Hz (com harmônicos de 30 e 45 Hz) somada a EEG de fundo com alfa espontâneo. (A) No tempo, a resposta não se destaca. (B) No espectro de 40 s, ela aparece como linhas estreitas exatamente nas frequências de estimulação, enquanto o alfa ocupa uma banda larga. (C) A SNR de cada frequência, dividindo a amplitude pela média dos bins vizinhos, isola a resposta: é a medida usual em BCIs SSVEP e em *frequency tagging*.
///

## Boas práticas para ERP

- **Taxa de amostragem**: ≥ 250 Hz (500–1000 Hz para componentes precoces).
- **Filtros**: passa-alta ≤ **0,1 Hz** para componentes lentos (P3, N400). Passa-altas mais agressivos (> 0,3–0,5 Hz) **distorcem** e **criam** componentes ([Acunzo et al., 2012](https://doi.org/10.1016/j.jneumeth.2012.06.011); [Tanner et al., 2015](https://doi.org/10.1111/psyp.12437)). Veja [Filtragem](../06-preprocessamento/filtragem.md).
- **Baseline**: 100–200 ms pré-estímulo, sem atividade antecipatória (ou modele-a).
- **Referência**: declare e justifique (mastoides, média). A forma do ERP muda com a referência.
- **Quantificação**: amplitude média numa janela definida **a priori** (mais robusta que pico) ou latência de área fracionária (50 %).
- **Diferenças entre condições** com estatística corrigida para múltiplas comparações (*cluster-based permutation*). Veja [Estatística](../05-analise/trilha/10-estatistica.md).
- **Relate** o número de ensaios aceitos por condição e por participante ([Keil et al., 2014](https://doi.org/10.1111/psyp.12147)).

## Referências

1. Luck SJ. *An Introduction to the Event-Related Potential Technique*. 2nd ed. MIT Press; 2014. ISBN [978-0-262-52585-5](https://openlibrary.org/isbn/9780262525855).
2. Duncan CC, Barry RJ, Connolly JF, et al. Event-related potentials in clinical research: guidelines for eliciting, recording, and quantifying mismatch negativity, P300, and N400. *Clin Neurophysiol*. 2009;120(11):1883–1908. [doi:10.1016/j.clinph.2009.07.045](https://doi.org/10.1016/j.clinph.2009.07.045)
3. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE: An open resource for human event-related potential research. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
4. Polich J. Updating P300: an integrative theory of P3a and P3b. *Clin Neurophysiol*. 2007;118(10):2128–2148. [doi:10.1016/j.clinph.2007.04.019](https://doi.org/10.1016/j.clinph.2007.04.019)
5. Näätänen R, Paavilainen P, Rinne T, Alho K. The mismatch negativity (MMN) in basic research of central auditory processing: a review. *Clin Neurophysiol*. 2007;118(12):2544–2590. [doi:10.1016/j.clinph.2007.04.026](https://doi.org/10.1016/j.clinph.2007.04.026)
6. Kutas M, Federmeier KD. Thirty years and counting: finding meaning in the N400 component of the event-related brain potential (ERP). *Annu Rev Psychol*. 2011;62:621–647. [doi:10.1146/annurev.psych.093008.131123](https://doi.org/10.1146/annurev.psych.093008.131123)
7. Holroyd CB, Coles MGH. The neural basis of human error processing: reinforcement learning, dopamine, and the error-related negativity. *Psychol Rev*. 2002;109(4):679–709. [doi:10.1037/0033-295X.109.4.679](https://doi.org/10.1037/0033-295X.109.4.679)
8. Weinberg A, Dieterich R, Riesel A. Error-related brain activity in the age of RDoC: a review of the literature. *Int J Psychophysiol*. 2015;98(2):276–299. [doi:10.1016/j.ijpsycho.2015.02.029](https://doi.org/10.1016/j.ijpsycho.2015.02.029)
9. Walter WG, Cooper R, Aldridge VJ, McCallum WC, Winter AL. Contingent negative variation: an electric sign of sensorimotor association and expectancy in the human brain. *Nature*. 1964;203:380–384. [doi:10.1038/203380a0](https://doi.org/10.1038/203380a0)
10. Shibasaki H, Hallett M. What is the Bereitschaftspotential? *Clin Neurophysiol*. 2006;117(11):2341–2356. [doi:10.1016/j.clinph.2006.04.025](https://doi.org/10.1016/j.clinph.2006.04.025)
11. Odom JV, Bach M, Brigell M, et al. ISCEV standard for clinical visual evoked potentials: (2016 update). *Doc Ophthalmol*. 2016;133(1):1–9. [doi:10.1007/s10633-016-9553-y](https://doi.org/10.1007/s10633-016-9553-y)
12. Norcia AM, Appelbaum LG, Ales JM, Cottereau BR, Rossion B. The steady-state visual evoked potential in vision research: a review. *J Vis*. 2015;15(6):4. [doi:10.1167/15.6.4](https://doi.org/10.1167/15.6.4)
13. Umbricht D, Krljes S. Mismatch negativity in schizophrenia: a meta-analysis. *Schizophr Res*. 2005;76(1):1–23. [doi:10.1016/j.schres.2004.12.002](https://doi.org/10.1016/j.schres.2004.12.002)
14. Thuné H, Recasens M, Uhlhaas PJ. The 40-Hz auditory steady-state response in patients with schizophrenia: a meta-analysis. *JAMA Psychiatry*. 2016;73(11):1145–1153. [doi:10.1001/jamapsychiatry.2016.2619](https://doi.org/10.1001/jamapsychiatry.2016.2619)
15. Acunzo DJ, MacKenzie G, van Rossum MCW. Systematic biases in early ERP and ERF components as a result of high-pass filtering. *J Neurosci Methods*. 2012;209(1):212–218. [doi:10.1016/j.jneumeth.2012.06.011](https://doi.org/10.1016/j.jneumeth.2012.06.011)
16. Tanner D, Morgan-Short K, Luck SJ. How inappropriate high-pass filters can produce artifactual effects and incorrect conclusions in ERP studies of language and cognition. *Psychophysiology*. 2015;52(8):997–1009. [doi:10.1111/psyp.12437](https://doi.org/10.1111/psyp.12437)
17. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
18. Farwell LA, Donchin E. Talking off the top of your head: toward a mental prosthesis utilizing event-related brain potentials. *Electroencephalogr Clin Neurophysiol*. 1988;70(6):510–523. [doi:10.1016/0013-4694(88)90149-6](https://doi.org/10.1016/0013-4694(88)90149-6)
