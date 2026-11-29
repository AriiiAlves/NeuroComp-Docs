# Anatomia cortical e redes

!!! abstract "Resumo"
    O neocórtex é uma lâmina de **6 camadas** com 1,5–4,5 mm de espessura, dobrada em giros e sulcos. A unidade funcional é a **coluna**: neurônios empilhados verticalmente, com piramidais paralelos entre si e **perpendiculares à superfície local**. Essa geometria define a **orientação do dipolo**: radial no topo dos giros, tangencial nas paredes dos sulcos. O **tálamo** é o grande marca-passo e relé do córtex, e as **redes de grande escala** (modo padrão, atenção, saliência) organizam a atividade em escalas que o EEG consegue medir.

## Lobos e funções (com eletrodos 10-20 sobrejacentes)

| Lobo / região | Funções principais | Eletrodos aproximados | Achados EEG característicos |
|---|---|---|---|
| **Frontal (pré-frontal)** | Funções executivas, memória de trabalho, comportamento | Fp1, Fp2, Fpz, AF3/AF4 | Teta frontal na linha média (Fmθ); artefatos oculares |
| **Frontal (motor/pré-motor)** | Planejamento e execução motora | F3, Fz, F4, FC1/FC2 | Potencial de prontidão (Bereitschaftspotential) |
| **Central (sensório-motor)** | Córtex motor primário (giro pré-central) e somatossensorial (pós-central) | C3, Cz, C4 | **Ritmo μ** (8–13 Hz) e beta rolândico, ERD com movimento |
| **Temporal** | Audição (giro de Heschl), linguagem (Wernicke), memória (mesial) | T7/T3, T8/T4, F7/F8, TP9/TP10, F9/F10 | Epilepsia do lobo temporal; "ritmo terceiro"/teta temporal na sonolência |
| **Parietal** | Integração sensorial, atenção espacial, praxia | P3, Pz, P4, CP1/CP2 | P300 (P3b) máximo em Pz |
| **Occipital** | Visão (V1 no sulco calcarino) | O1, Oz, O2, PO7/PO8 | **Ritmo alfa posterior**; ondas lambda; POSTS |
| **Ínsula** | Interocepção, gustação, autonômico | (profunda, sem eletrodo direto) | Mal captada no escalpo |
| **Mesial temporal** (hipocampo, amígdala) | Memória declarativa, emoção | (profunda; melhor em F9/F10, T9/T10, esfenoidais) | Teta hipocampal raramente visível no escalpo |
| **Cíngulo / mesial frontal** | Monitoramento de conflitos e erros | Fz, FCz, Cz | ERN, Fmθ |

![Eletrodos do sistema 10-20 coloridos pelo lobo subjacente](../assets/figuras/lobos_1020.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Eletrodos do sistema 10-20 (vista de cima, nariz para cima) coloridos pelo lobo que fica sob cada um, segundo a tabela. As posições seguem a geometria idealizada do 10-20 numa cabeça esférica; os pontos cinza são as demais posições do sistema 10-10 (como AF3/AF4, FC1/FC2, TP9/TP10 e PO7/PO8), citadas na tabela.
///

!!! note "Por que o EEG "não vê" bem estruturas profundas"
    Estruturas profundas (hipocampo, tálamo, núcleos da base) ficam longe dos eletrodos. Além disso, têm geometria de **campo fechado** (*closed field*, como os núcleos talâmicos) ou dobram-se de modo que os dipolos se cancelam (hipocampo). O potencial decai aproximadamente com \(1/r^2\). Atividade mesial temporal geralmente só aparece no escalpo quando se **propaga** ao neocórtex lateral ([Tao et al., 2005](https://doi.org/10.1111/j.1528-1167.2005.11404.x)).

## Citoarquitetura: as seis camadas

| Camada | Nome | Conteúdo principal | Conexões |
|---|---|---|---|
| I | Molecular | Tufos dendríticos apicais, axônios horizontais, poucos corpos celulares | Retroalimentação cortico-cortical, matriz talâmica |
| II | Granular externa | Pequenos piramidais e estrelados | Cortico-cortical |
| III | Piramidal externa | Piramidais médios | Saídas cortico-corticais (calosas, associativas) |
| IV | Granular interna | Estrelados espinhosos | **Entrada talâmica principal** (núcleos relé) |
| V | Piramidal interna | **Grandes piramidais** (Betz no M1), dendrito apical até a camada I | Saída subcortical (tronco, medula, estriado) |
| VI | Multiforme | Piramidais modificados | Retroalimentação para o tálamo (cortico-talâmica) |

Os **piramidais da camada V** (e, em menor grau, os das camadas II/III) têm dendritos apicais que atravessam quase toda a espessura cortical e são **o principal gerador do EEG**. [Murakami e Okada (2006)](https://doi.org/10.1113/jphysiol.2006.105379) estimaram que piramidais das camadas II/III e V geram momentos de dipolo de ~0,2–0,8 pA·m por neurônio. São necessários ~10⁵–10⁶ neurônios sincronizados para um sinal mensurável no escalpo.

![As seis camadas do neocórtex](../assets/figuras/camadas_corticais.svg){ .fig loading=lazy }
/// caption
**Figura 2.** As seis camadas do neocórtex (espessuras aproximadas). A entrada talâmica principal chega à camada IV, onde predominam estrelados de campo fechado; a matriz talâmica e a retroalimentação cortical chegam à camada I. Os grandes piramidais da camada V, com dendrito apical até a camada I, são o principal gerador do EEG e enviam a saída subcortical; a camada VI projeta de volta ao tálamo. Setas verdes são entradas; setas azuis, saídas.
///

## Organização colunar e geometria

- **Minicoluna** (~50 µm, ~80–100 neurônios) e **macrocoluna** (~0,5–1 mm) ([Mountcastle, 1997](https://doi.org/10.1093/brain/120.4.701)).
- **Giros × sulcos**: no topo do giro (*crown*), a normal à superfície aponta para o escalpo e gera **dipolo radial**. Nas paredes do sulco, a normal é paralela ao escalpo e gera **dipolo tangencial**. Cerca de 2/3 do córtex fica nos sulcos.
- **Cancelamento**: fontes nos dois lados de um sulco têm orientações opostas e se cancelam parcialmente ([Ahlfors et al., 2010](https://doi.org/10.1007/s10548-010-0154-x)).

![Orientação dos dipolos em giros e sulcos](../assets/figuras/giro_sulco.svg){ .fig loading=lazy }
/// caption
**Figura 3.** A orientação do dipolo segue a normal à superfície cortical. Na crista do giro, ele é radial e está perto do escalpo; no fundo do sulco, também é radial, mas fica mais longe. Nas paredes, é tangencial, e as duas paredes de um mesmo sulco apontam em sentidos opostos, de modo que suas contribuições se cancelam em parte.
///

![Radial vs tangencial](../assets/figuras/dipolo_radial_tangencial.svg){ .fig loading=lazy }
/// caption
**Figura 4.** Modelo direto (esfera de 3 camadas, MNE-Python) de um dipolo de 20 nA·m sob C3. **Radial**: um polo máximo diretamente sobre a fonte. **Tangencial**: dois polos de sinais opostos ao lado da fonte, com valor ≈ 0 exatamente sobre ela. É por isso que o eletrodo de maior amplitude nem sempre está sobre a fonte.
///

### Áreas de Brodmann relevantes

| Área | Região | Relevância EEG |
|---|---|---|
| 4 | Córtex motor primário | ERD μ/β, MRCP |
| 3, 1, 2 | Somatossensorial primário | SEP N20 (área 3b) |
| 17 (V1) | Córtex visual primário | VEP P100, alfa |
| 18, 19 | Associação visual | Componentes N1, N170 (fusiforme, área 37) |
| 41, 42 | Auditivo primário | AEP N1, MMN, ASSR 40 Hz |
| 22 | Wernicke | N400 |
| 44, 45 | Broca | LAN, P600 (linguagem) |
| 24, 32 | Cíngulo anterior | ERN, Fmθ |
| 9, 46 | Pré-frontal dorsolateral | Alvo de EMT; assimetria alfa frontal |
| 7, 40 | Parietal posterior | P3b, atenção |

## O tálamo: relé e marca-passo

| Componente | Neurotransmissor | Papel nas oscilações |
|---|---|---|
| Núcleos relé (LGN, MGN, VPL/VPM, VL) | Glutamato | Transmitem informação sensorial e motora à camada IV |
| Núcleos de associação (pulvinar, MD) | Glutamato | Coordenam áreas corticais; o pulvinar modula o alfa |
| Núcleos intralaminares (CM-Pf) | Glutamato | Alerta, projeção difusa |
| **Núcleo reticular talâmico (TRN)** | **GABA** | Casca inibitória: **marca-passo dos fusos do sono** (11–16 Hz) |

Os neurônios tálamo-corticais (TC) têm **canais de Ca²⁺ tipo T** (Ca_v3.1) e **corrente h** (HCN). Hiperpolarizados (sono, ou por inibição do TRN), eles disparam **salvas de baixo limiar** que geram fusos, ondas delta talâmicas (1–4 Hz) e, em condições patológicas, a **espícula-onda de 3 Hz** das ausências. Por isso etossuximida e valproato, que bloqueiam correntes T, tratam ausências ([Steriade et al., 1993](https://doi.org/10.1126/science.8235588); [Huguenard & McCormick, 2007](https://doi.org/10.1016/j.tins.2007.05.007)).

![Laço tálamo-cortical](../assets/figuras/laco_talamocortical.svg){ .fig loading=lazy }
/// caption
**Figura 5.** O laço tálamo-cortical. Os neurônios TC excitam o córtex (camada IV) e o núcleo reticular (TRN); o TRN, inibitório, devolve inibição aos TC; a camada VI excita ambos. Despolarizados pelo tronco encefálico (vigília, sob acetilcolina e noradrenalina), os TC disparam de forma tônica e retransmitem a informação fielmente; hiperpolarizados, disparam salvas de Ca²⁺ tipo T que, repetidas pelo laço, geram fusos, delta talâmico e, na patologia, a espícula-onda de 3 Hz.
///

## Substância branca e conectividade

- **Fibras de associação** (fascículo longitudinal superior, arqueado, uncinado, cíngulo), **comissurais** (corpo caloso) e de **projeção** (cápsula interna).
- **Velocidades de condução** cortico-corticais de ~5–10 m/s implicam atrasos de 10–30 ms entre lobos. Isso é compatível com ressonâncias em alfa e beta e com a teoria de campos globais de Nunez ([Nunez et al., 2015](https://doi.org/10.1016/j.clinph.2014.04.003)).
- Lesões de substância branca (leucoencefalopatias, desmielinização, TCE difuso) produzem **lentificação polimórfica** (delta arrítmico) no EEG, especialmente quando o córtex é desaferentado.

## Redes de grande escala

| Rede | Nós principais | Correlatos EEG propostos |
|---|---|---|
| **Modo padrão (DMN)** | Pré-cúneo/cíngulo posterior, pré-frontal medial, parietal inferior | Alfa e teta de repouso; desativação em tarefas |
| **Atenção dorsal** | Sulco intraparietal, campos oculares frontais | ERD alfa parietal contralateral; N2pc |
| **Atenção ventral** | Junção temporo-parietal, giro frontal inferior | P3a, reorientação |
| **Saliência** | Ínsula anterior, cíngulo anterior dorsal | ERN, Fmθ |
| **Controle frontoparietal** | Pré-frontal dorsolateral, parietal posterior | Teta frontal, sincronia teta-gama |
| **Sensório-motora** | M1, S1, área motora suplementar | μ, β, MRCP |
| **Visual** | Occipital | Alfa posterior, VEP |

Os **microestados de EEG** (topografias quase estáveis por 60–120 ms, classes A–D e outras) são uma forma de estudar essas redes diretamente no EEG ([Michel & Koenig, 2018](https://doi.org/10.1016/j.neuroimage.2017.11.062)).

## Referências

1. Mountcastle VB. The columnar organization of the neocortex. *Brain*. 1997;120(4):701–722. [doi:10.1093/brain/120.4.701](https://doi.org/10.1093/brain/120.4.701)
2. Douglas RJ, Martin KAC. Neuronal circuits of the neocortex. *Annu Rev Neurosci*. 2004;27:419–451. [doi:10.1146/annurev.neuro.27.070203.144152](https://doi.org/10.1146/annurev.neuro.27.070203.144152)
3. Murakami S, Okada Y. Contributions of principal neocortical neurons to magnetoencephalography and electroencephalography signals. *J Physiol*. 2006;575(3):925–936. [doi:10.1113/jphysiol.2006.105379](https://doi.org/10.1113/jphysiol.2006.105379)
4. Ahlfors SP, Han J, Belliveau JW, Hämäläinen MS. Sensitivity of MEG and EEG to source orientation. *Brain Topogr*. 2010;23(3):227–232. [doi:10.1007/s10548-010-0154-x](https://doi.org/10.1007/s10548-010-0154-x)
5. Tao JX, Ray A, Hawes-Ebersole S, Ebersole JS. Intracranial EEG substrates of scalp EEG interictal spikes. *Epilepsia*. 2005;46(5):669–676. [doi:10.1111/j.1528-1167.2005.11404.x](https://doi.org/10.1111/j.1528-1167.2005.11404.x)
6. Steriade M, McCormick DA, Sejnowski TJ. Thalamocortical oscillations in the sleeping and aroused brain. *Science*. 1993;262:679–685. [doi:10.1126/science.8235588](https://doi.org/10.1126/science.8235588)
7. Huguenard JR, McCormick DA. Thalamic synchrony and dynamic regulation of global forebrain oscillations. *Trends Neurosci*. 2007;30(7):350–356. [doi:10.1016/j.tins.2007.05.007](https://doi.org/10.1016/j.tins.2007.05.007)
8. Nunez PL, Srinivasan R, Fields RD. EEG functional connectivity, axon delays and white matter disease. *Clin Neurophysiol*. 2015;126(1):110–120. [doi:10.1016/j.clinph.2014.04.003](https://doi.org/10.1016/j.clinph.2014.04.003)
9. Yeo BTT, Krienen FM, Sepulcre J, et al. The organization of the human cerebral cortex estimated by intrinsic functional connectivity. *J Neurophysiol*. 2011;106(3):1125–1165. [doi:10.1152/jn.00338.2011](https://doi.org/10.1152/jn.00338.2011)
10. Raichle ME. The brain's default mode network. *Annu Rev Neurosci*. 2015;38:433–447. [doi:10.1146/annurev-neuro-071013-014030](https://doi.org/10.1146/annurev-neuro-071013-014030)
11. Michel CM, Koenig T. EEG microstates as a tool for studying the temporal dynamics of whole-brain neuronal networks: a review. *NeuroImage*. 2018;180:577–593. [doi:10.1016/j.neuroimage.2017.11.062](https://doi.org/10.1016/j.neuroimage.2017.11.062)
12. Glasser MF, Coalson TS, Robinson EC, et al. A multi-modal parcellation of human cerebral cortex. *Nature*. 2016;536:171–178. [doi:10.1038/nature18933](https://doi.org/10.1038/nature18933)
