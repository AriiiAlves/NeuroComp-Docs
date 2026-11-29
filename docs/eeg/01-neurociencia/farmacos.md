# Fármacos e substâncias

!!! abstract "Resumo"
    Muitos fármacos de ação central produzem **assinaturas reconhecíveis** no EEG. A mais comum é o **aumento de beta** (benzodiazepínicos, barbitúricos), seguido da **lentificação difusa** (anticonvulsivantes em dose alta, antipsicóticos, anticolinérgicos, opioides) e da **redução do limiar convulsivo** (clozapina, bupropiona, tramadol, lítio tóxico, cefepima). **Sempre registre a medicação em uso** no laudo e nos metadados (BIDS `participants.tsv` ou `_scans.tsv`), porque ela é um confundidor importante em qEEG e em estudos de grupo.

## Tabela de efeitos por classe

| Classe / substância | Efeito típico no EEG | Risco de crises | Observações |
|---|---|---|---|
| **Benzodiazepínicos** (diazepam, clonazepam, lorazepam, midazolam) | **↑ beta difuso** (14–25 Hz), frontal; ↓ alfa; ↑ fusos | ↓ (anticonvulsivantes) | Achado mais comum de "EEG anormal por fármaco"; **abstinência** → crises |
| **Barbitúricos** (fenobarbital, tiopental) | ↑ beta (dose baixa); **surto-supressão** e coma barbitúrico (dose alta) | ↓ | Coma barbitúrico usado em status refratário e hipertensão intracraniana |
| **Propofol** | Sedação: ↑ beta; anestesia: **alfa frontal + oscilação lenta**; profundo: surto-supressão | ↓ (às vezes mioclonias) | Ver [Sono e anestesia](sono-e-vigilia.md#anestesia-geral) |
| **Cetamina** | ↑ **gama**, ↑ beta, ↓ alfa; teta | Baixo | Modelo farmacológico de psicose (↓ MMN) |
| **Dexmedetomidina** | Padrão de sono N2/N3 (fusos, ondas lentas) | — | — |
| **Opioides** | Lentificação, ↑ delta em dose alta | Meperidina/tramadol ↑ | Normeperidina pró-convulsivante |
| **Antipsicóticos típicos** | Lentificação leve, ↑ teta | Baixo a moderado (clorpromazina) | — |
| **Clozapina** | Lentificação dose-dependente, **descargas epileptiformes** (até ~50–60 % em doses altas) | **Alto** (dose-dependente; ~1 % < 300 mg/d a ~4–5 % ≥ 600 mg/d) | Monitorar EEG em dose alta ([Varma et al., 2011](https://doi.org/10.1177/2045125311405566)) |
| **Olanzapina, quetiapina** | Lentificação leve | Baixo/moderado | — |
| **Antidepressivos tricíclicos** | ↑ teta/beta, lentificação | Moderado (dose-dependente) | Intoxicação: crises, arritmia |
| **ISRS / IRSN** | Efeito mínimo; ↓ alfa leve | Baixo | — |
| **Bupropiona** | Pouco efeito no fundo | **Moderado/alto** (dose-dependente) | — |
| **Lítio** | Terapêutico: lentificação leve, ↑ teta; tóxico: lentificação acentuada, **trifásicas**, descargas | Moderado (tóxico) | Pode haver toxicidade com nível sérico "normal" |
| **Anticonvulsivantes** (fenitoína, carbamazepina, valproato) | Lentificação leve do ritmo posterior em dose alta | — | **Carbamazepina/fenitoína podem agravar ausências e mioclonias** |
| **Levetiracetam, lamotrigina** | Efeito mínimo no fundo | — | — |
| **Vigabatrina, tiagabina** | Lentificação; risco de estado de mal não convulsivo (tiagabina) | — | — |
| **Anticolinérgicos** (escopolamina, difenidramina) | Lentificação difusa (↑ delta/teta), ↓ alfa | Baixo | Delirium anticolinérgico |
| **Anti-histamínicos H1** | Sonolência, padrão de sono leve | Baixo (crianças) | — |
| **Cefepima, carbapenêmicos, penicilinas em dose alta** | Encefalopatia com **trifásicas / GPDs**, NCSE (especialmente na insuficiência renal) | **Alto** | Neurotoxicidade da cefepima |
| **Baclofeno** | Encefalopatia, trifásicas; abstinência → crises | Moderado | Intratecal: atenção à abstinência |
| **Metotrexato, ifosfamida, ciclosporina, tacrolimus** | Encefalopatia, PRES (lentificação posterior, crises) | Moderado | — |
| **Álcool** (agudo) | ↑ teta/alfa lento; ↓ amplitude | Abstinência: alto | — |
| **Cafeína** | ↓ teta/alfa, ↑ beta leve (antagonismo de adenosina) | Baixo | Confundidor em estudos de repouso |
| **Nicotina** | ↑ frequência alfa, ↓ teta | — | Abstinência: o oposto |
| **Psicodélicos** (psilocibina, LSD, DMT) | ↓ **alfa** de banda larga, ↑ complexidade/entropia (*Lempel-Ziv*) | Baixo | Agonismo 5-HT2A ([Muthukumaraswamy et al., 2013](https://doi.org/10.1523/JNEUROSCI.2063-13.2013)) |
| **Cannabis (THC)** | ↑ alfa leve, ↓ potência de outras bandas; ↓ sincronia | Baixo | — |
| **Cocaína / anfetaminas** | ↑ beta, dessincronização | Alto (overdose) | — |
| **Estimulantes para TDAH** (metilfenidato) | ↓ teta, ↑ beta; normalização do expoente aperiódico (estudos iniciais) | Baixo | — |

Fontes: [Blume (2006)](https://doi.org/10.1097/01.wnp.0000229137.94384.fa); [Saletu et al. (2006)](https://doi.org/10.1177/155005940603700205); [Purdon et al. (2015)](https://doi.org/10.1097/ALN.0000000000000841); [Brown et al. (2010)](https://doi.org/10.1056/NEJMra0808281).

## Farmaco-EEG (EEG quantitativo farmacológico)

Classes de psicofármacos produzem **"perfis" espectrais** distintos e reprodutíveis, que permitiram classificar compostos novos por similaridade com drogas conhecidas (por exemplo, ansiolíticos ↑ beta e ↓ alfa; neurolépticos ↑ delta/teta). Também permitem avaliar **biodisponibilidade central** e dose em estudos de fase I ([Saletu et al., 2006](https://doi.org/10.1177/155005940603700205)). Na pesquisa translacional, assinaturas como "↑ beta por moduladores GABA-A" e "↑ gama por antagonistas NMDA" servem de **biomarcadores de engajamento do alvo** (*target engagement*).

## Implicações práticas para análise

!!! tip "Checklist de confundidores farmacológicos"
    - [ ] Registrar fármacos, dose, horário da última dose e níveis séricos (quando disponíveis).
    - [ ] Sedação para EEG (pediatria): anotar agente e dose. Hidrato de cloral, melatonina e dexmedetomidina alteram a arquitetura do EEG.
    - [ ] Em estudos de grupo, **covariar** ou **estratificar** por classe de medicação (e equivalentes de dose, como equivalentes de clorpromazina ou de diazepam).
    - [ ] Considerar washout ou registro pré-dose quando o desenho permitir.
    - [ ] Cafeína e nicotina: padronizar a abstinência antes do registro de repouso.

## Referências

1. Blume WT. Drug effects on EEG. *J Clin Neurophysiol*. 2006;23(4):306–311. [doi:10.1097/01.wnp.0000229137.94384.fa](https://doi.org/10.1097/01.wnp.0000229137.94384.fa)
2. Saletu B, Anderer P, Saletu-Zyhlarz GM. EEG topography and tomography (LORETA) in the classification and evaluation of the pharmacological properties of psychotropic drugs. *Clin EEG Neurosci*. 2006;37(2):66–80. [doi:10.1177/155005940603700205](https://doi.org/10.1177/155005940603700205)
3. Brown EN, Lydic R, Schiff ND. General anesthesia, sleep, and coma. *N Engl J Med*. 2010;363:2638–2650. [doi:10.1056/NEJMra0808281](https://doi.org/10.1056/NEJMra0808281)
4. Purdon PL, Sampson A, Pavone KJ, Brown EN. Clinical electroencephalography for anesthesiologists: part I: background and basic signatures. *Anesthesiology*. 2015;123(4):937–960. [doi:10.1097/ALN.0000000000000841](https://doi.org/10.1097/ALN.0000000000000841)
5. Varma S, Bishara D, Besag FMC, Taylor D. Clozapine-related EEG changes and seizures: dose and plasma-level relationships. *Ther Adv Psychopharmacol*. 2011;1(2):47–66. [doi:10.1177/2045125311405566](https://doi.org/10.1177/2045125311405566)
6. Muthukumaraswamy SD, Carhart-Harris RL, Moran RJ, et al. Broadband cortical desynchronization underlies the human psychedelic state. *J Neurosci*. 2013;33(38):15171–15183. [doi:10.1523/JNEUROSCI.2063-13.2013](https://doi.org/10.1523/JNEUROSCI.2063-13.2013)
7. Payne LE, Gagnon DJ, Riker RR, et al. Cefepime-induced neurotoxicity: a systematic review. *Crit Care*. 2017;21:276. [doi:10.1186/s13054-017-1856-1](https://doi.org/10.1186/s13054-017-1856-1)
8. Purdon PL, Pierce ET, Mukamel EA, et al. Electroencephalogram signatures of loss and recovery of consciousness from propofol. *PNAS*. 2013;110(12):E1142–E1151. [doi:10.1073/pnas.1221180110](https://doi.org/10.1073/pnas.1221180110)
9. Schomer DL, Lopes da Silva FH (eds). *Niedermeyer's Electroencephalography*. 7th ed. (capítulos sobre efeitos de fármacos no EEG). Oxford University Press; 2018. ISBN 978-0-19-022848-4.
