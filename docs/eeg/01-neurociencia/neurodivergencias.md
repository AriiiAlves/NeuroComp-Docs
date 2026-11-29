# Neurodivergências

!!! abstract "Resumo"
    "Neurodivergência" engloba condições do neurodesenvolvimento, como **TDAH, autismo (TEA), dislexia e outros transtornos específicos de aprendizagem, síndrome de Tourette, dispraxia**, e condições genéticas associadas (X frágil, Dup15q, Rett, Angelman). O diagnóstico é **clínico**. **Nenhum marcador EEG isolado é validado para diagnóstico individual**. Ainda assim, o EEG mostra **diferenças médias de grupo** em ritmos, sincronização e ERPs, que informam sobre mecanismos (balanço E/I, conectividade, processamento sensorial temporal). Também tem papel clínico **estabelecido** na investigação de **epilepsia comórbida**, que é muito mais frequente nessas populações.

!!! warning "Leitura crítica obrigatória"
    - Achados de grupo ≠ biomarcador individual. Sobreposição grande entre distribuições.
    - Heterogeneidade: subgrupos, comorbidades (ansiedade, epilepsia, deficiência intelectual), medicação.
    - Confusores: **idade, sexo, QI, estado de alerta, movimento e artefatos** (mais frequentes em crianças e em autistas com desconforto sensorial).
    - "qEEG para diagnóstico de TDAH ou autismo" vendido comercialmente geralmente **não tem validação suficiente**.

## Como neurodivergências afetam a propagação e a sincronização neural

```mermaid
flowchart TB
    G["Variantes genéticas<br/>(SHANK3, FMR1, UBE3A, SCN2A, CNTNAP2…)"] --> S["Sinapse<br/>densidade de espinhas, receptores NMDA/GABA"]
    S --> EI["Balanço E/I<br/>e cinética da inibição"]
    S --> CN["Conectividade<br/>local ↑ / longa distância ↓ (hipótese)"]
    EI --> OSC["Oscilações<br/>gama, alfa, expoente aperiódico"]
    CN --> SYNC["Sincronização inter-regional<br/>coerência, PLV"]
    OSC --> SENS["Processamento sensorial<br/>ASSR, MMN, habituação"]
    SYNC --> COG["Integração, atenção,<br/>previsão"]
```

---

## TDAH (transtorno de déficit de atenção/hiperatividade)

### Achados

| Medida | Achado de grupo | Robustez |
|---|---|---|
| **Razão teta/beta (TBR)** em Cz | Historicamente ↑ | <span class="badge ev-c">INCONSISTENTE</span>: meta-análise mostrou efeito que **diminuiu ao longo dos anos** e alta heterogeneidade ([Arns et al., 2013](https://doi.org/10.1177/1087054712460087)). O aumento populacional de teta pode refletir mudanças em sono e alerta |
| Teta absoluto | ↑ (frontocentral) | Moderada, heterogênea |
| Subgrupos | ~20–30 % com **ritmo alfa lento**, padrão de **sonolência** ("hipoarousal"), ou excesso de beta | Sugere heterogeneidade fisiopatológica |
| **P300** | ↓ amplitude, ↑ latência (tarefas de atenção) | Moderada |
| **CNV**, Go/No-Go N2/P3 | ↓ (preparação e inibição) | Moderada |
| **ERN/Pe** | ↓ em algumas amostras | Variável |
| Expoente aperiódico | Espectro mais plano em crianças com TDAH não medicadas, normaliza com estimulantes (estudos iniciais) | <span class="badge ev-c">EXPERIMENTAL</span> |

### Contexto regulatório e clínico

- Em **2013 a FDA autorizou o NEBA** (*Neuropsychiatric EEG-Based Assessment Aid*), baseado em TBR, **apenas como auxiliar** a uma avaliação clínica completa e não como teste diagnóstico.
- Estudos posteriores questionaram o valor do TBR para diagnóstico ([Saad et al., 2018](https://doi.org/10.1177/1087054715578270)).
- **Neurofeedback** para TDAH: evidência mista. Ensaios duplo-cegos com *sham* mostram efeitos semelhantes ao placebo em vários desfechos ([Cortese et al., 2016](https://doi.org/10.1016/j.jaac.2016.03.007)). <span class="badge ev-c">CONTROVERSO</span>
- **Uso clínico real do EEG no TDAH**: excluir **crises de ausência** (que imitam desatenção; a hiperventilação as provoca) e investigar **epilepsia comórbida** (TDAH ocorre em ~30 % das crianças com epilepsia).

## Transtorno do espectro autista (TEA)

### Epilepsia e EEG epileptiforme

- **Prevalência de epilepsia no TEA: ~5–30 %** (versus ~1 % na população geral). É maior com deficiência intelectual, em meninas e em síndromes genéticas, com picos na primeira infância e na adolescência.
- **Descargas epileptiformes sem crises** em ~6–30 % (frequentemente centrotemporais ou frontais, ativadas pelo sono). O significado e a indicação de tratamento são **incertos** ([Spence & Schneider, 2009](https://doi.org/10.1203/PDR.0b013e31819e7168)).
- **Indicações de EEG no TEA**: suspeita de crises (inclusive episódios de "desligamento"), **regressão** de linguagem ou habilidades (afastar Landau-Kleffner / CSWS), comportamentos paroxísticos.

### Achados de pesquisa

| Medida | Achado (média de grupo) | Robustez |
|---|---|---|
| Potência espectral de repouso | Padrão em "U": ↑ baixas (delta/teta) e altas frequências (beta/gama), ↓ alfa relativo ([Wang et al., 2013](https://doi.org/10.1186/1866-1955-5-24)) | Moderada, heterogênea |
| **Pico alfa** | IAF mais baixo em parte das amostras; correlação com QI não verbal | Moderada |
| **Gama** | ↑ gama de repouso e ↓ sincronia gama evocada (consistente com alteração E/I) | <span class="badge ev-c">EXPERIMENTAL</span> |
| Conectividade | Hipótese de ↓ conectividade de longa distância e ↑ local; resultados **contraditórios** dependentes de método e de condução de volume | <span class="badge ev-c">EXPERIMENTAL</span> |
| **N170 a faces** | **Latência ↑** (atraso de ~10 ms), achado mais replicado | <span class="badge ev-b">PROMISSOR</span>: o **ABC-CT** propôs a latência do N170 como biomarcador de estratificação, aceito no programa de qualificação de biomarcadores da FDA ([Webb et al., 2023](https://doi.org/10.1176/appi.ajp.21050485)) |
| MMN / P3a | Alterações variáveis; hipersensibilidade sensorial | Variável |
| Habituação | ↓ habituação a estímulos repetidos | Moderada (especialmente em X frágil) |
| Expoente aperiódico | Alterado (direção depende da idade) | <span class="badge ev-c">EXPERIMENTAL</span> |
| Lactentes de alto risco (irmãos) | Trajetórias de potência e complexidade no 1º ano associadas a TEA posterior | <span class="badge ev-c">EXPERIMENTAL</span> |

### Síndromes genéticas com fenótipos EEG robustos

| Síndrome | Achado EEG | Mecanismo |
|---|---|---|
| **X frágil** (FMR1) | ↑ **gama** de repouso, ↓ alfa, ↓ sincronização evocada a *chirps*, ↑ amplitude de N1 e ↓ habituação | ↓ inibição GABAérgica, hiperexcitabilidade ([Ethridge et al., 2017](https://doi.org/10.1186/s13229-017-0140-1); [Wang et al., 2017](https://doi.org/10.1186/s11689-017-9191-z)) |
| **Dup15q** | **↑ beta (15–30 Hz)**, marcador forte | ↑ dosagem de GABRB3 (GABA-A β3) ([Frohlich et al., 2019](https://doi.org/10.1186/s13229-019-0280-6)) |
| **Angelman** (UBE3A materno) | **Delta rítmico de alta amplitude** (2–3 Hz), teta posterior, espículas; ↑ delta é biomarcador em ensaios clínicos | — |
| **Rett** (MECP2) | Lentificação progressiva, espículas centrotemporais, padrões periódicos | — |
| **Síndrome de Down** | ↓ IAF; lentificação precoce associada a Alzheimer | — |
| **Complexo da esclerose tuberosa** | Espículas multifocais precoces predizem autismo e epilepsia | Túberes corticais |

## Dislexia e transtornos de aprendizagem

- **Hipótese da amostragem temporal** (*temporal sampling framework*; [Goswami, 2011](https://doi.org/10.1016/j.tics.2010.10.001)): o córtex auditivo oscila em fase com a envoltória da fala (delta ~2 Hz: prosódia; teta ~4–7 Hz: sílabas; gama baixo ~30 Hz: fonemas). Na dislexia haveria menor sincronização (*entrainment*) a delta e teta e alteração da amostragem gama (~30 Hz) ([Lehongre et al., 2011](https://doi.org/10.1016/j.neuron.2011.11.002)).
- **MMN** a contrastes fonêmicos ↓ em crianças com risco familiar; preditiva de desenvolvimento de leitura em estudos longitudinais ([Leppänen et al., 2010](https://pubmed.ncbi.nlm.nih.gov/?term=Leppanen+2010+Newborn+brain+event-related+potentials+familial+dyslexia+Cortex)). <span class="badge ev-b">PROMISSOR</span>
- **N170 a palavras** (especialização visual da escrita): menor lateralização esquerda em leitores com dificuldade.

## Síndrome de Tourette e transtornos de tique

- EEG de rotina normal (exceto comorbidades).
- **Bereitschaftspotential** reduzido ou ausente antes dos tiques (diferente do movimento voluntário).
- Alterações de beta/mu sensório-motor e de controle inibitório (N2/P3 em Go/No-Go). Estimulação rítmica a 10 Hz para *entrainment* de oscilações sensório-motoras reduziu tiques em estudo inicial (Morera [Maiquez et al., 2020](https://doi.org/10.1016/j.cub.2020.04.044)). <span class="badge ev-c">EXPERIMENTAL</span>

## Deficiência intelectual e transtorno do desenvolvimento da coordenação

- Lentificação do ritmo de fundo, atraso de maturação, ↑ prevalência de epilepsia.
- Encefalopatias epilépticas e do desenvolvimento (DEE): o EEG é **parte do diagnóstico** (hipsarritmia, espícula-onda lenta, CSWS).

## Recomendações práticas para registrar EEG em pessoas neurodivergentes

1. **Dessensibilização prévia**: fotos e vídeos do procedimento, touca de treino em casa, histórias sociais.
2. **Ambiente**: luz reduzida, sem ruídos, horário adaptado, presença de cuidador.
3. **Equipamento**: toucas com eletrodos de esponja/salina ou redes geodésicas (aplicação rápida), menos abrasão, eletrodos ativos (tolerância a impedância maior).
4. **Sono**: EEG de sono natural (privação parcial) frequentemente produz dados de melhor qualidade que vigília forçada. Sedação (melatonina, hidrato de cloral, dexmedetomidina) altera o EEG: documente.
5. **Análise**: pipelines robustos para dados ruidosos e curtos, como **HAPPE** e **MADE** ([Gabard-Durnam et al., 2018](https://doi.org/10.3389/fnins.2018.00097); [Debnath et al., 2020](https://doi.org/10.1111/psyp.13580)). Relate a qualidade dos dados (canais interpolados, % de dados retidos) por grupo, porque diferenças de qualidade podem gerar falsos efeitos de grupo.

## Referências

1. Arns M, Conners CK, Kraemer HC. A decade of EEG theta/beta ratio research in ADHD: a meta-analysis. *J Atten Disord*. 2013;17(5):374–383. [doi:10.1177/1087054712460087](https://doi.org/10.1177/1087054712460087)
2. Saad JF, Kohn MR, Clarke S, Lagopoulos J, Hermens DF. Is the theta/beta EEG marker for ADHD inherently flawed? *J Atten Disord*. 2018;22(9):815–826. [doi:10.1177/1087054715578270](https://doi.org/10.1177/1087054715578270)
3. Barry RJ, Clarke AR, Johnstone SJ. A review of electrophysiology in attention-deficit/hyperactivity disorder: I. Qualitative and quantitative electroencephalography. *Clin Neurophysiol*. 2003;114(2):171–183. [doi:10.1016/S1388-2457(02)00362-0](https://doi.org/10.1016/S1388-2457(02)00362-0)
4. Loo SK, Makeig S. Clinical utility of EEG in attention-deficit/hyperactivity disorder: a research update. *Neurotherapeutics*. 2012;9(3):569–587. [doi:10.1007/s13311-012-0131-z](https://doi.org/10.1007/s13311-012-0131-z)
5. Cortese S, Ferrin M, Brandeis D, et al. Neurofeedback for attention-deficit/hyperactivity disorder: meta-analysis of clinical and neuropsychological outcomes from randomized controlled trials. *J Am Acad Child Adolesc Psychiatry*. 2016;55(6):444–455. [doi:10.1016/j.jaac.2016.03.007](https://doi.org/10.1016/j.jaac.2016.03.007)
6. U.S. Food and Drug Administration. De Novo classification: Neuropsychiatric EEG-Based Assessment Aid (NEBA) System, DEN110019; 2013. [FDA De Novo database](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/denovo.cfm?ID=DEN110019)
7. Wang J, Barstein J, Ethridge LE, et al. Resting state EEG abnormalities in autism spectrum disorders. *J Neurodev Disord*. 2013;5:24. [doi:10.1186/1866-1955-5-24](https://doi.org/10.1186/1866-1955-5-24)
8. Spence SJ, Schneider MT. The role of epilepsy and epileptiform EEGs in autism spectrum disorders. *Pediatr Res*. 2009;65:599–606. [doi:10.1203/PDR.0b013e31819e7168](https://doi.org/10.1203/PDR.0b013e31819e7168)
9. Jeste SS, Frohlich J, Loo SK. Electrophysiological biomarkers of diagnosis and outcome in neurodevelopmental disorders. *Curr Opin Neurol*. 2015;28(2):110–116. [doi:10.1097/WCO.0000000000000181](https://doi.org/10.1097/WCO.0000000000000181)
10. Webb SJ, Naples AJ, Levin AR, et al. The Autism Biomarkers Consortium for Clinical Trials: initial evaluation of a battery of candidate EEG biomarkers. *Am J Psychiatry*. 2023;180(1):41–49. [doi:10.1176/appi.ajp.21050485](https://doi.org/10.1176/appi.ajp.21050485)
11. Ethridge LE, White SP, Mosconi MW, et al. Neural synchronization deficits linked to cortical hyper-excitability and auditory hypersensitivity in fragile X syndrome. *Mol Autism*. 2017;8:22. [doi:10.1186/s13229-017-0140-1](https://doi.org/10.1186/s13229-017-0140-1)
12. Wang J, Ethridge LE, Mosconi MW, et al. A resting EEG study of neocortical hyperexcitability and altered functional connectivity in fragile X syndrome. *J Neurodev Disord*. 2017;9:11. [doi:10.1186/s11689-017-9191-z](https://doi.org/10.1186/s11689-017-9191-z)
13. Frohlich J, Reiter LT, Saravanapandian V, et al. Mechanisms underlying the EEG biomarker in Dup15q syndrome. *Mol Autism*. 2019;10:29. [doi:10.1186/s13229-019-0280-6](https://doi.org/10.1186/s13229-019-0280-6)
14. Goswami U. A temporal sampling framework for developmental dyslexia. *Trends Cogn Sci*. 2011;15(1):3–10. [doi:10.1016/j.tics.2010.10.001](https://doi.org/10.1016/j.tics.2010.10.001)
15. Lehongre K, Ramus F, Villiermet N, Schwartz D, Giraud AL. Altered low-gamma sampling in auditory cortex accounts for the three main facets of dyslexia. *Neuron*. 2011;72(6):1080–1090. [doi:10.1016/j.neuron.2011.11.002](https://doi.org/10.1016/j.neuron.2011.11.002)
16. Leppänen PHT, Hämäläinen JA, Salminen HK, et al. Newborn brain event-related potentials revealing atypical processing of sound frequency and the subsequent association with later literacy skills in children with familial dyslexia. *Cortex*. 2010;46(10):1362–1376. [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=Leppanen+2010+Newborn+brain+event-related+potentials+familial+dyslexia+Cortex)
17. Morera Maiquez B, Sigurdsson HP, Dyke K, et al. Entraining movement-related brain oscillations to suppress tics in Tourette syndrome. *Curr Biol*. 2020;30(12):2334–2342. [doi:10.1016/j.cub.2020.04.044](https://doi.org/10.1016/j.cub.2020.04.044)
18. Gabard-Durnam LJ, Mendez Leal AS, Wilkinson CL, Levin AR. The Harvard Automated Processing Pipeline for Electroencephalography (HAPPE): standardized processing software for developmental and high-artifact data. *Front Neurosci*. 2018;12:97. [doi:10.3389/fnins.2018.00097](https://doi.org/10.3389/fnins.2018.00097)
19. Debnath R, Buzzell GA, Morales S, et al. The Maryland analysis of developmental EEG (MADE) pipeline. *Psychophysiology*. 2020;57(6):e13580. [doi:10.1111/psyp.13580](https://doi.org/10.1111/psyp.13580)
20. Rubenstein JLR, Merzenich MM. Model of autism: increased ratio of excitation/inhibition in key neural systems. *Genes Brain Behav*. 2003;2(5):255–267. [doi:10.1034/j.1601-183X.2003.00037.x](https://doi.org/10.1034/j.1601-183X.2003.00037.x)
