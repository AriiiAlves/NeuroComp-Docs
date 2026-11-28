# Sono, vigília e consciência

!!! abstract "Resumo"
    A vigília é mantida pelo **sistema reticular ativador ascendente** (colinérgico, noradrenérgico, serotoninérgico, histaminérgico, orexinérgico), que despolariza tálamo e córtex e dessincroniza o EEG. O sono é organizado por um **"interruptor" hipotalâmico** (VLPO ↔ sistemas de alerta) e dividido em **N1, N2, N3 e REM** (AASM). Cada estágio tem grafoelementos característicos: **ondas do vértex, fusos, complexos K, ondas lentas, dentes de serra**. Anestesia geral e coma compartilham mecanismos e padrões de EEG com o sono, mas não são equivalentes a ele (Brown et al., 2010).

## Sistemas de alerta e o interruptor sono-vigília

```mermaid
flowchart LR
    subgraph VIG["Sistemas promotores de vigília"]
      LC["Locus coeruleus<br/>(NA)"]; DR["Rafe dorsal<br/>(5-HT)"]; TMN["Tuberomamilar<br/>(histamina)"]
      PPT["PPT/LDT<br/>(ACh)"]; BF["Prosencéfalo basal<br/>(ACh, GABA)"]; ORX["Hipotálamo lateral<br/>(orexina)"]
    end
    VLPO["VLPO / MnPO<br/>(GABA, galanina)"]
    VLPO -- inibe --> LC & DR & TMN
    LC & DR & TMN -- inibem --> VLPO
    ORX -- estabiliza --> LC & TMN
    VIG --> TH["Tálamo + córtex<br/>despolarizados → EEG dessincronizado"]
    VLPO --> SONO["Sono NREM<br/>→ fusos, delta, oscilação lenta"]
```

- O modelo de **flip-flop** explica transições rápidas e estáveis entre estados (Saper et al., 2010).
- **Processo S** (pressão homeostática, ligada à adenosina) e **processo C** (circadiano, núcleo supraquiasmático) regulam o momento do sono (modelo de dois processos de Borbély).
- **Narcolepsia tipo 1**: perda de neurônios de orexina leva a instabilidade dos estados e REM de início precoce (SOREMP no TMLS).

## Estagiamento do sono (AASM)

Épocas de **30 s**, com montagem mínima de EEG (F4-M1, C4-M1, O2-M1 e as contrapartes esquerdas), EOG (E1-M2, E2-M2) e EMG submentoniano (Berry et al., AASM Manual v3, 2023).

| Estágio | % do sono (adulto) | Critérios EEG | EOG | EMG |
|---|---|---|---|---|
| **W** (vigília) | < 5 % | Ritmo alfa posterior (olhos fechados) em > 50 % da época; atividade rápida de baixa voltagem (olhos abertos) | Piscadas, movimentos rápidos de leitura | Tônus normal/alto |
| **N1** | 2–5 % | Alfa substituído por **atividade de baixa amplitude e frequência mista (4–7 Hz)** em > 50 % da época; **ondas agudas do vértex**; POSTS | **Movimentos oculares lentos** (SEM) | Pode reduzir |
| **N2** | 45–55 % | **Complexos K** e/ou **fusos do sono** (11–16 Hz, ≥ 0,5 s), sem critérios de N3 | Geralmente ausente | Reduzido |
| **N3** | 15–25 % (↓ com a idade) | **Ondas lentas** de 0,5–2 Hz, > 75 µV pico a pico (derivação frontal), em ≥ 20 % da época | Ausente | Baixo |
| **R** (REM) | 20–25 % | Baixa amplitude, frequência mista; **ondas em dente de serra** (2–6 Hz, central); alfa 1–2 Hz mais lento que na vigília | **Movimentos oculares rápidos** (REMs) | **Atonia** (mínimo da noite) |

![Sono](../assets/figuras/sono_hipnograma.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Hipnograma de uma noite típica e grafoelementos sintéticos. N3 predomina nos primeiros ciclos; REM se alonga ao longo da noite. Ciclos NREM–REM de ~90 min.
///

### Grafoelementos do sono

| Grafoelemento | Morfologia | Gerador | Significado |
|---|---|---|---|
| **Onda aguda do vértex** | Transiente agudo, negativo, máximo em Cz, < 0,5 s | Córtex sensório-motor/vértex | N1 (e N2); resposta a estímulos; pode ser ampla e aguda em crianças (**não é epileptiforme**) |
| **POSTS** | Ondas agudas positivas occipitais, em trens, monofásicas | Occipital | N1-N2; variante normal |
| **Fuso do sono** | 11–16 Hz (lento ~12 Hz frontal; rápido ~14 Hz centroparietal), 0,5–2 s, em fuso | **TRN ↔ TC** | Consolidação de memória; **↓ na esquizofrenia**, idade, benzodiazepínicos aumentam fusos |
| **Complexo K** | Onda bifásica (negativa aguda + positiva), ≥ 0,5 s, frontal; espontânea ou evocada | Estado *down* cortical | Proteção do sono; marca o N2 |
| **Ondas lentas / SWA** | 0,5–2 Hz, > 75 µV | Oscilação lenta cortical + delta talâmica | Homeostase sináptica; ↓ com idade |
| **Dentes de serra** | 2–6 Hz triangulares, central | — | Antecedem salvas de REMs |
| **Despertar (arousal)** | Mudança abrupta para alfa/teta/> 16 Hz por ≥ 3 s | — | Fragmentação do sono (apneia, PLMS) |

### Mudanças ao longo da vida

- **Recém-nascido**: sono ativo (precursor do REM, ~50 %) e sono quieto (traçado alternante). Ciclos de ~50–60 min.
- **Fusos** aparecem ao redor de 6–8 semanas de vida (inicialmente assíncronos entre hemisférios até ~2 anos).
- **Adolescência**: queda de ~60 % na SWA, paralela à poda sináptica (Feinberg & Campbell, 2010).
- **Idosos**: ↓ N3, ↓ amplitude de ondas lentas e fusos, ↑ despertares, avanço de fase circadiana.

## Anestesia geral

| Agente | Mecanismo | Assinatura EEG |
|---|---|---|
| **Propofol** | GABA-A | Perda de consciência com **alfa frontal** (*anteriorização*, ~10 Hz) + **oscilação lenta** (< 1 Hz); níveis profundos: **surto-supressão** → isoelétrico |
| **Sevoflurano / isoflurano** | GABA-A + outros | Alfa frontal + lenta; em concentrações altas, **teta** coerente adicional; surto-supressão |
| **Cetamina** | Antagonista NMDA | **Gama** aumentado (~30–40 Hz), beta; *não* produz alfa frontal; índices processados (BIS) podem *subir* |
| **Dexmedetomidina** | Agonista α2 | Padrão semelhante a N2/N3: **fusos** e ondas lentas |
| **Óxido nitroso** | NMDA | Beta/gama alto; ↓ potência lenta |
| **Opioides** | µ-opioide | Delta em doses altas |

Fonte: Purdon et al. (2013, 2015); Brown et al. (2010). Índices processados (BIS, PSI, entropia) são aproximações proprietárias desses padrões e falham com cetamina, óxido nitroso e EMG.

## Consciência e coma

| Padrão | Contexto | Interpretação |
|---|---|---|
| Lentificação difusa (θ → δ) | Encefalopatia | Gravidade proporcional |
| **Surto-supressão** | Anestesia profunda, pós-anóxia, hipotermia, encefalopatia grave | Supressão (< 10 µV) por 50–99 % do tempo; **idêntica** (surtos estereotipados) em pós-anóxia = mau prognóstico |
| **Supressão difusa** (< 10 µV) | Pós-anóxia, intoxicação, hipotermia, morte encefálica | Prognóstico depende de causa e tempo |
| **Alfa-, teta- e fuso-coma** | Lesões do tronco, anóxia, intoxicações | Reatividade é o principal fator prognóstico |
| **Periódicos (GPDs/LPDs)** | Anóxia, metabólico, lesões | Risco de crises; ver terminologia ACNS |
| **Reatividade** | Mudança do EEG com estímulo (dor, som, abertura ocular) | **Presença = melhor prognóstico** |

No coma pós-parada cardíaca, um EEG "altamente maligno" (supressão, surto-supressão com ou sem descargas) após 24 h prediz mau desfecho com alta especificidade (Westhall et al., 2016; Nolan et al., 2021). EEG **contínuo, reativo e de voltagem normal** em 12–24 h prediz bom desfecho.

### Morte encefálica

O EEG é teste **auxiliar** (não obrigatório em todos os protocolos) e exige requisitos técnicos estritos: **ausência de atividade elétrica cerebral > 2 µV**, sensibilidade de 2 µV/mm, ≥ 30 min de registro, distâncias inter-eletrodo ≥ 10 cm, impedâncias entre 100 Ω e 10 kΩ, testes de reatividade e exclusão de hipotermia e depressores do SNC (Stecker et al., 2016; Greer et al., 2023). No Brasil, a **Resolução CFM nº 2.173/2017** define o protocolo e aceita o EEG como exame complementar.

## Referências

1. Saper CB, Fuller PM, Pedersen NP, Lu J, Scammell TE. Sleep state switching. *Neuron*. 2010;68(6):1023–1042. [doi:10.1016/j.neuron.2010.11.032](https://doi.org/10.1016/j.neuron.2010.11.032)
2. Moruzzi G, Magoun HW. Brain stem reticular formation and activation of the EEG. *Electroencephalogr Clin Neurophysiol*. 1949;1(4):455–473. [doi:10.1016/0013-4694(49)90219-9](https://doi.org/10.1016/0013-4694(49)90219-9)
3. Berry RB, Quan SF, Abreu AR, et al. *The AASM Manual for the Scoring of Sleep and Associated Events: Rules, Terminology and Technical Specifications*. Version 3. American Academy of Sleep Medicine; 2023. [aasm.org](https://aasm.org/clinical-resources/scoring-manual/)
4. Rechtschaffen A, Kales A. *A Manual of Standardized Terminology, Techniques and Scoring System for Sleep Stages of Human Subjects*. UCLA Brain Information Service; 1968.
5. Steriade M, Nuñez A, Amzica F. A novel slow (< 1 Hz) oscillation of neocortical neurons in vivo: depolarizing and hyperpolarizing components. *J Neurosci*. 1993;13(8):3252–3265. [doi:10.1523/JNEUROSCI.13-08-03252.1993](https://doi.org/10.1523/JNEUROSCI.13-08-03252.1993)
6. Fernandez LMJ, Lüthi A. Sleep spindles: mechanisms and functions. *Physiol Rev*. 2020;100(2):805–868. [doi:10.1152/physrev.00042.2018](https://doi.org/10.1152/physrev.00042.2018)
7. Feinberg I, Campbell IG. Sleep EEG changes during adolescence: an index of a fundamental brain reorganization. *Brain Cogn*. 2010;72(1):56–65. [doi:10.1016/j.bandc.2009.09.008](https://doi.org/10.1016/j.bandc.2009.09.008)
8. Brown EN, Lydic R, Schiff ND. General anesthesia, sleep, and coma. *N Engl J Med*. 2010;363:2638–2650. [doi:10.1056/NEJMra0808281](https://doi.org/10.1056/NEJMra0808281)
9. Purdon PL, Pierce ET, Mukamel EA, et al. Electroencephalogram signatures of loss and recovery of consciousness from propofol. *PNAS*. 2013;110(12):E1142–E1151. [doi:10.1073/pnas.1221180110](https://doi.org/10.1073/pnas.1221180110)
10. Purdon PL, Sampson A, Pavone KJ, Brown EN. Clinical electroencephalography for anesthesiologists: part I: background and basic signatures. *Anesthesiology*. 2015;123(4):937–960. [doi:10.1097/ALN.0000000000000841](https://doi.org/10.1097/ALN.0000000000000841)
11. Westhall E, Rossetti AO, van Rootselaar AF, et al. Standardized EEG interpretation accurately predicts prognosis after cardiac arrest. *Neurology*. 2016;86(16):1482–1490. [doi:10.1212/WNL.0000000000002462](https://doi.org/10.1212/WNL.0000000000002462)
12. Nolan JP, Sandroni C, Böttiger BW, et al. European Resuscitation Council and European Society of Intensive Care Medicine guidelines 2021: post-resuscitation care. *Intensive Care Med*. 2021;47:369–421. [doi:10.1007/s00134-021-06368-4](https://doi.org/10.1007/s00134-021-06368-4)
13. Stecker MM, Sabau D, Sullivan L, et al. American Clinical Neurophysiology Society Guideline 6: minimum technical standards for EEG recording in suspected cerebral death. *J Clin Neurophysiol*. 2016;33(4):324–327. [doi:10.1097/WNP.0000000000000322](https://doi.org/10.1097/WNP.0000000000000322)
14. Greer DM, Kirschen MP, Lewis A, et al. Pediatric and adult brain death/death by neurologic criteria determination: consensus guideline. *Neurology*. 2023;101(24):1112–1132. [doi:10.1212/WNL.0000000000207740](https://doi.org/10.1212/WNL.0000000000207740)
15. Conselho Federal de Medicina. Resolução CFM nº 2.173/2017: define os critérios do diagnóstico de morte encefálica. *Diário Oficial da União*; 15 dez 2017. [portal.cfm.org.br](https://sistemas.cfm.org.br/normas/visualizar/resolucoes/BR/2017/2173)
16. Hirsch LJ, Fong MWK, Leitinger M, et al. American Clinical Neurophysiology Society's Standardized Critical Care EEG Terminology: 2021 Version. *J Clin Neurophysiol*. 2021;38(1):1–29. [doi:10.1097/WNP.0000000000000806](https://doi.org/10.1097/WNP.0000000000000806)
