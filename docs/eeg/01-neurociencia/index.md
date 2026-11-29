# 1. Neurociência do EEG

!!! abstract "Resumo da seção"
    O EEG de escalpo registra **diferenças de potencial elétrico** (tipicamente 10–100 µV) produzidas pela **soma de correntes pós-sinápticas** de milhões de **neurônios piramidais corticais** alinhados em paralelo e ativos **em sincronia**. Os potenciais de ação contribuem pouco, por serem breves e assíncronos. O sinal é filtrado espacialmente pelo crânio (condução de volume) e tem ótima resolução temporal (ms), mas resolução espacial pobre (cm). As **oscilações**, separadas em faixas (δ, θ, α, β, γ), refletem a dinâmica de circuitos tálamo-corticais e de redes de interneurônios. Doenças e neurodivergências alteram essa dinâmica: excitabilidade, balanço excitação/inibição, sincronização e conectividade. Por isso o EEG funciona como janela funcional do cérebro.

## Mapa conceitual

```mermaid
flowchart TB
    subgraph CEL["Nível celular"]
      A1["Canais iônicos<br/>Na⁺ K⁺ Ca²⁺ Cl⁻"] --> A2["Potencial de membrana<br/>(Nernst, GHK)"]
      A2 --> A3["Potencial de ação<br/>(Hodgkin-Huxley)"]
      A3 --> A4["Sinapse química<br/>glutamato / GABA"]
      A4 --> A5["Correntes pós-sinápticas<br/>EPSP / IPSP"]
    end
    subgraph CIRC["Nível de circuito"]
      B1["Neurônio piramidal<br/>= dipolo de corrente"] --> B2["Macrocoluna cortical<br/>~10⁵–10⁶ neurônios sincronizados"]
      B3["Interneurônios PV / SST"] --> B4["Ritmos gama / beta"]
      B5["Tálamo (TRN, TC)"] --> B6["Alfa, fusos, delta"]
    end
    subgraph ESC["Nível de escalpo"]
      C1["Condução de volume<br/>LCR, crânio, pele"] --> C2["EEG: µV, ms, cm"]
    end
    A5 --> B1
    B2 --> C1
    B4 --> B2
    B6 --> B2
```

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [Neurônio e potenciais elétricos](neuronio-e-potenciais.md) | Membrana, equações de Nernst e GHK, circuito equivalente, cabo dendrítico, modelo de Hodgkin-Huxley, tipos de neurônios |
| [Sinapses e neurotransmissão](sinapses.md) | Sinapse química e elétrica, receptores (AMPA, NMDA, GABA-A/B), EPSP/IPSP, integração, neuromoduladores, balanço E/I |
| [Anatomia cortical e redes](anatomia-cortical.md) | Lobos, camadas, colunas, áreas de Brodmann, tálamo, redes de grande escala, substância branca |
| [A origem do sinal EEG](origem-do-sinal.md) | Dipolos, campo distante, condução de volume, problema direto e inverso, área cortical mínima, o que o EEG capta e o que não capta |
| [Geração de oscilações](oscilacoes.md) | Mecanismos: marca-passos, PING/ING, tálamo-cortical, acoplamento entre frequências, ERD/ERS, componente aperiódica |
| [Faixas de frequência](faixas-de-frequencia.md) | δ, θ, α, μ, β, γ, HFO, infra-lentas: geradores, topografia, funções, valores normais |
| [Sono, vigília e consciência](sono-e-vigilia.md) | Sistemas de alerta, estágios AASM, grafoelementos, anestesia e coma |
| [Potenciais relacionados a eventos](potenciais-evocados.md) | ERPs cognitivos (P300, N400, MMN, ERN), potenciais evocados sensoriais (VEP, BAEP, SEP), SSVEP |
| [Desenvolvimento e envelhecimento](desenvolvimento.md) | EEG neonatal, infantil, adolescente, adulto e idoso |
| [Variantes normais](variantes-normais.md) | Padrões benignos que imitam doença |
| [Epilepsia](epilepsia.md) | Fisiopatologia, descargas epileptiformes, síndromes, padrões ictais, EEG crítico |
| [Desordens neurológicas](desordens-neurologicas.md) | Encefalopatias, demências, AVC, TCE, tumores, infecções, coma, morte encefálica, doenças do movimento |
| [Neurodivergências](neurodivergencias.md) | TDAH, autismo, dislexia, Tourette, X frágil, deficiência intelectual: o que o EEG mostra e o que não mostra |
| [Transtornos psiquiátricos](transtornos-psiquiatricos.md) | Depressão, esquizofrenia, bipolaridade, ansiedade, TOC, TEPT, dependência química |
| [Fármacos e substâncias](farmacos.md) | Assinaturas EEG de psicofármacos, anestésicos, drogas de abuso |

## Números de referência

| Grandeza | Valor típico | Fonte |
|---|---|---|
| Neurônios no encéfalo humano | ~86 bilhões (~16 bilhões no córtex) | Azevedo et al., 2009 |
| Proporção de neurônios corticais que são piramidais | ~70–80 % | Douglas & Martin, 2004 |
| Espessura cortical | 1,5–4,5 mm | Fischl & Dale, 2000 |
| Área cortical total (ambos os hemisférios) | ~1.800–2.500 cm² (≈2/3 dentro de sulcos) | Nunez & Srinivasan, 2006 |
| Amplitude do EEG de escalpo | 10–100 µV (adulto acordado), até 200–300 µV no sono N3 e na infância | Niedermeyer, 2018 |
| Área cortical síncrona necessária para uma espícula visível no escalpo | ≥ 6–10 cm² | Cooper et al., 1965; Tao et al., 2005 |
| Atenuação córtex → escalpo | ~10–20× em amplitude | Nunez & Srinivasan, 2006 |
| Resolução temporal | < 1 ms (limitada pela taxa de amostragem) | — |
| Resolução espacial efetiva (escalpo) | ~2–3 cm (espalhamento pelo crânio) | Nunez & Srinivasan, 2006 |
| Momento de dipolo de um evento típico detectável | ~10–100 nA·m | Murakami & Okada, 2006 |

## Breve história

- **1875**: Richard Caton registra correntes elétricas no córtex exposto de coelhos e macacos.
- **1924–1929**: Hans Berger registra o primeiro EEG humano e descreve o **ritmo alfa** e sua atenuação ao abrir os olhos ("bloqueio alfa") ([Berger, 1929](https://doi.org/10.1007/BF01797193)).
- **1934**: Adrian e Matthews confirmam a origem cortical do ritmo de Berger ([Adrian & Matthews, 1934](https://doi.org/10.1093/brain/57.4.355)).
- **1935–1936**: Gibbs, Davis e Lennox descrevem o complexo espícula-onda de 3 Hz das crises de ausência; Loomis descreve estágios do sono no EEG.
- **1949**: Moruzzi e Magoun descrevem o sistema reticular ativador ascendente.
- **1952**: Hodgkin e Huxley publicam o modelo do potencial de ação.
- **1958**: Jasper publica o **sistema 10-20** pela Federação Internacional.
- **1968**: Rechtschaffen e Kales padronizam o estagiamento do sono.
- **Anos 1990–2000**: ICA para EEG, EEG digital, quantitativo e de alta densidade; MNE, EEGLAB, FieldTrip.
- **2019**: EEG-BIDS padroniza a organização de dados.
- **2020s**: deep learning e *foundation models* treinados em milhares de horas de EEG público.

## Referências

1. Azevedo FAC, Carvalho LRB, Grinberg LT, et al. Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain. *J Comp Neurol*. 2009;513(5):532–541. [doi:10.1002/cne.21974](https://doi.org/10.1002/cne.21974)
2. Douglas RJ, Martin KAC. Neuronal circuits of the neocortex. *Annu Rev Neurosci*. 2004;27:419–451. [doi:10.1146/annurev.neuro.27.070203.144152](https://doi.org/10.1146/annurev.neuro.27.070203.144152)
3. Fischl B, Dale AM. Measuring the thickness of the human cerebral cortex from magnetic resonance images. *PNAS*. 2000;97(20):11050–11055. [doi:10.1073/pnas.200033797](https://doi.org/10.1073/pnas.200033797)
4. Nunez PL, Srinivasan R. *Electric Fields of the Brain: The Neurophysics of EEG*. 2nd ed. Oxford University Press; 2006. ISBN 978-0-19-505038-7.
5. Cooper R, Winter AL, Crow HJ, Walter WG. Comparison of subcortical, cortical and scalp activity using chronically indwelling electrodes in man. *Electroencephalogr Clin Neurophysiol*. 1965;18:217–228. [doi:10.1016/0013-4694(65)90088-X](https://doi.org/10.1016/0013-4694(65)90088-X)
6. Tao JX, Ray A, Hawes-Ebersole S, Ebersole JS. Intracranial EEG substrates of scalp EEG interictal spikes. *Epilepsia*. 2005;46(5):669–676. [doi:10.1111/j.1528-1167.2005.11404.x](https://doi.org/10.1111/j.1528-1167.2005.11404.x)
7. Murakami S, Okada Y. Contributions of principal neocortical neurons to magnetoencephalography and electroencephalography signals. *J Physiol*. 2006;575(3):925–936. [doi:10.1113/jphysiol.2006.105379](https://doi.org/10.1113/jphysiol.2006.105379)
8. Berger H. Über das Elektrenkephalogramm des Menschen. *Arch Psychiatr Nervenkr*. 1929;87:527–570. [doi:10.1007/BF01797193](https://doi.org/10.1007/BF01797193)
9. Adrian ED, Matthews BHC. The Berger rhythm: potential changes from the occipital lobes in man. *Brain*. 1934;57(4):355–385. [doi:10.1093/brain/57.4.355](https://doi.org/10.1093/brain/57.4.355)
10. Moruzzi G, Magoun HW. Brain stem reticular formation and activation of the EEG. *Electroencephalogr Clin Neurophysiol*. 1949;1(4):455–473. [doi:10.1016/0013-4694(49)90219-9](https://doi.org/10.1016/0013-4694(49)90219-9)
11. Schomer DL, Lopes da Silva FH (eds). *Niedermeyer's Electroencephalography*. 7th ed. Oxford University Press; 2018. ISBN 978-0-19-022848-4.
12. Buzsáki G, Anastassiou CA, Koch C. The origin of extracellular fields and currents — EEG, ECoG, LFP and spikes. *Nat Rev Neurosci*. 2012;13:407–420. [doi:10.1038/nrn3241](https://doi.org/10.1038/nrn3241)
