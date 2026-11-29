# A origem do sinal EEG

!!! abstract "Resumo"
    - O EEG mede **potenciais elétricos no escalpo** gerados por **correntes extracelulares (de volume)** que fecham o circuito das **correntes intracelulares primárias** de neurônios piramidais.
    - Cada piramidal ativo é um pequeno **dipolo de corrente**. O escalpo só registra a **soma síncrona** de ~10⁵–10⁸ deles, cobrindo **≥ 6–10 cm²** de córtex.
    - Entre fonte e eletrodo há **LCR, crânio e pele**. O crânio, com condutividade 20–80× menor que a do cérebro, **espalha e atenua** o campo (×10–20), o que limita a resolução espacial a alguns cm.
    - **Problema direto** (fonte → escalpo) tem solução única. **Problema inverso** (escalpo → fonte) é **mal posto** e exige hipóteses adicionais.
    - O EEG é mais sensível a **fontes superficiais, extensas, síncronas e radiais**, e pouco sensível a fontes profundas, pequenas ou assíncronas.

## Da corrente iônica ao potencial no escalpo

### Correntes primárias e de volume

Quando uma sinapse excitatória no dendrito apical abre canais, cátions **entram** na célula (**sumidouro** extracelular de corrente). A carga flui **intracelularmente** ao longo do dendrito (**corrente primária**, \(\mathbf{J}^p\)) e **sai** pela membrana na região do soma e dos dendritos basais (**fonte** extracelular). O circuito se fecha pelo meio extracelular (**corrente de volume**, \(\sigma\mathbf{E}\)).

![Dipolo piramidal](../assets/figuras/dipolo_piramidal.svg){ .fig loading=lazy }
/// caption
**Figura 1.** À esquerda: potencial (cor) e linhas de corrente de um dipolo de corrente genérico num meio condutor homogêneo. A seta é o momento de dipolo \(\mathbf{q}\), que aponta do polo negativo para o positivo, no sentido da corrente primária. À direita: um neurônio piramidal funciona como dipolo quando há separação espacial entre sumidouro (dendrito apical) e fonte (soma). Num EPSP apical, a corrente primária desce pelo dendrito, \(\mathbf{q}\) aponta **para o interior** do córtex e a superfície fica **negativa**.
///

### Equações fundamentais (aproximação quasi-estática)

Nas frequências do EEG (< 1 kHz), os efeitos indutivos, capacitivos e de propagação de onda são desprezíveis no tecido. Vale a **aproximação quasi-estática** das equações de Maxwell ([Plonsey & Heppner, 1967](https://doi.org/10.1007/BF02476917); [Hämäläinen et al., 1993](https://doi.org/10.1103/RevModPhys.65.413)):

\[
\mathbf{J} = \mathbf{J}^p + \sigma\mathbf{E} = \mathbf{J}^p - \sigma\nabla V
\]

Como não há acúmulo de carga (\(\nabla\cdot\mathbf{J} = 0\)):

\[
\nabla\cdot(\sigma\nabla V) = \nabla\cdot\mathbf{J}^p
\]

Esta é uma **equação de Poisson**: as fontes do potencial são os divergentes da corrente primária. Para um **dipolo de corrente** \(\mathbf{q}\) (unidade A·m) na posição \(\mathbf{r}_0\), num meio **infinito e homogêneo**:

\[
V(\mathbf{r}) = \frac{1}{4\pi\sigma}\,\frac{\mathbf{q}\cdot(\mathbf{r}-\mathbf{r}_0)}{\lvert\mathbf{r}-\mathbf{r}_0\rvert^{3}}
\]

O potencial decai com \(1/r^2\) (dipolo), mais devagar que o quadrupolo (\(1/r^3\)) dos potenciais de ação. É mais uma razão para o EEG refletir PSPs.

### Ordens de grandeza

| Elemento | Momento de dipolo típico |
|---|---|
| Um neurônio piramidal (camada V) durante um EPSP | ~0,2–0,8 pA·m ([Murakami & Okada, 2006](https://doi.org/10.1113/jphysiol.2006.105379)) |
| Fonte de um ERP sensorial (ex.: N20 do SEP) | ~10–20 nA·m |
| Espícula epileptiforme interictal | ~50–500 nA·m |
| Densidade de momento cortical (atividade evocada) | ~0,1–1 nA·m/mm² |

Assim, para 10 nA·m são necessários **~10⁴–10⁵ piramidais perfeitamente síncronos**. Como a sincronia nunca é perfeita, e há cancelamentos, o número efetivo é muito maior.

## Condições para um sinal visível no escalpo

```mermaid
flowchart LR
    A["Geometria aberta<br/>(piramidais em paliçada)"] --> E{"Sinal visível<br/>no escalpo?"}
    B["Sincronia temporal<br/>(PSPs sobrepostos)"] --> E
    C["Área extensa<br/>≥ 6–10 cm²"] --> E
    D["Orientação favorável<br/>(radial > tangencial)"] --> E
    F["Proximidade<br/>(córtex de convexidade)"] --> E
    E -- "Sim" --> G["Onda de 10–100 µV"]
    E -- "Não" --> H["Invisível: estruturas profundas,<br/>assincronia, campo fechado"]
```

- **[Cooper et al. (1965)](https://doi.org/10.1016/0013-4694(65)90088-X)** compararam eletrodos corticais e de escalpo e estimaram que é preciso ~**6 cm²** de córtex síncrono para atividade rítmica visível.
- **[Tao et al. (2005)](https://doi.org/10.1111/j.1528-1167.2005.11404.x)**, com registros simultâneos intracranianos e de escalpo, mostraram que **≥ 10 cm²** de córtex envolvido era necessário para a maioria das espículas interictais aparecer no escalpo. Espículas restritas a < 10 cm² raramente eram vistas.
- Consequência clínica: **um EEG de escalpo normal não exclui epilepsia**. A sensibilidade de um EEG de rotina isolado para descargas epileptiformes é de ~30–50 % e sobe com EEG repetidos, privação de sono e registro prolongado.

![Amplitude no escalpo em função da área de córtex síncrono](../assets/figuras/area_sincronia.svg){ .fig loading=lazy }
/// caption
**Figura 2.** Por que é preciso uma área grande de córtex síncrono. Modelo simplificado: uma lâmina circular de dipolos radiais num meio homogêneo, vista por um eletrodo de ECoG (~1 mm) e por um de escalpo (~15 mm). (A) O ECoG atinge quase o máximo com menos de 1 cm²; o escalpo cresce devagar e só passa de ~1/3 do máximo perto de 10 cm². (B) Para fontes pequenas, a atenuação entre ECoG e escalpo passa de 10×. O crânio, ausente deste modelo, espalha ainda mais o potencial e piora o quadro, o que é coerente com os limiares de 6–10 cm² medidos por [Cooper et al. (1965)](https://doi.org/10.1016/0013-4694(65)90088-X) e [Tao et al. (2005)](https://doi.org/10.1111/j.1528-1167.2005.11404.x).
///

## Condução de volume: o papel da cabeça

### Condutividades dos tecidos

| Tecido | Condutividade (S/m), faixa da literatura | Valor usado em modelos de 3 camadas |
|---|---|---|
| Couro cabeludo | 0,14–0,74 | 0,33 |
| **Crânio** | 0,003–0,03 (varia com idade, espessura, porosidade) | **0,0042–0,0132** |
| LCR | 1,5–1,8 | 1,79 (modelos de 4 camadas) |
| Substância cinzenta | 0,22–0,47 | 0,33 |
| Substância branca | 0,08–0,22 (anisotrópica) | 0,14 |

Razão cérebro/crânio entre **1:25 e 1:80** na literatura ([Oostendorp et al., 2000](https://doi.org/10.1109/TBME.2000.880100); [McCann et al., 2019](https://doi.org/10.1007/s10548-019-00710-2)). A incerteza nesse valor é uma das maiores fontes de erro na localização de fontes.

![Camadas da cabeça e espalhamento do potencial](../assets/figuras/conducao_volume.svg){ .fig loading=lazy }
/// caption
**Figura 3.** (A) Camadas da cabeça com as condutividades da tabela (espessuras ilustrativas). (B) Potencial no escalpo de um dipolo radial em meio homogêneo, para três profundidades: a 5 cm, o pico é 11 vezes menor que a 1,5 cm e a largura à meia altura sobe de 2,3 para 7,7 cm. É por isso que fontes profundas aparecem fracas e difusas, e eletrodos vizinhos registram sinais tão correlacionados.
///

### Efeitos práticos

1. **Atenuação** de ~10–20× entre ECoG e escalpo.
2. **Espalhamento espacial** (*spatial smearing*): uma fonte pontual vira uma "mancha" de vários cm. Eletrodos adjacentes (2–3 cm) registram sinais **altamente correlacionados**.
3. **Filtro espacial passa-baixa**: o EEG de escalpo raramente tem informação espacial independente além de ~64–128 canais ([Srinivasan et al., 1998](https://doi.org/10.3758/BF03209412)). Mesmo assim, a alta densidade melhora localização de fontes e interpolação.
4. **Condução de volume ≠ conectividade**: dois eletrodos podem ter coerência alta apenas por "verem" a mesma fonte. Veja [Conectividade](../05-analise/trilha/08-conectividade.md).
5. **Defeitos ósseos** (craniotomia, fraturas, fontanelas) produzem o **ritmo de brecha** (*breach rhythm*): atividade mais rápida e ampla sobre o defeito, que não deve ser confundida com patologia.

## Problema direto e problema inverso

### Problema direto (*forward problem*)

Dada uma configuração de fontes e um **modelo de cabeça**, calcular o potencial nos eletrodos. A solução é única e linear:

\[
\mathbf{v} = \mathbf{L}\,\mathbf{q} + \mathbf{n}
\]

onde \(\mathbf{v}\in\mathbb{R}^{M}\) são os potenciais nos \(M\) eletrodos, \(\mathbf{q}\in\mathbb{R}^{3N}\) os momentos dos \(N\) dipolos, \(\mathbf{L}\) é a **matriz de campo-guia** (*leadfield*) e \(\mathbf{n}\) o ruído.

| Modelo de cabeça | Método | Precisão | Requisitos |
|---|---|---|---|
| Esfera homogênea | Analítico | Baixa | Nenhum |
| Esferas concêntricas (3–4 camadas) | Analítico (Berg & Scherg; Zhang) | Moderada | Posições dos eletrodos |
| **BEM** (*boundary element method*) | Superfícies (pele, crânio interno e externo) | Boa | MRI individual ou template (fsaverage) |
| **FEM** (*finite element method*) | Volume com anisotropia | Alta | MRI + DTI; computacionalmente caro |

### Problema inverso (*inverse problem*)

Estimar \(\mathbf{q}\) a partir de \(\mathbf{v}\). É **mal posto** (Helmholtz, 1853): infinitas configurações de fontes produzem o mesmo campo externo. Soluções exigem **restrições**:

- **Dipolos equivalentes**: poucos dipolos, ajuste não linear. Usado em epilepsia focal e em potenciais evocados.
- **Mínima norma** (MNE) e variantes normalizadas (**dSPM**, **sLORETA**, **eLORETA**): soluções distribuídas no córtex com regularização.
- **Beamformers** (LCMV, DICS): filtros espaciais adaptativos.
- **Métodos esparsos / bayesianos** (MxNE, gamma-MAP, Champagne).

![Dimensões do problema direto e inverso](../assets/figuras/problema_inverso.svg){ .fig loading=lazy }
/// caption
**Figura 4.** O problema em números típicos: 64 eletrodos medem a combinação linear de 5000 fontes corticais, cada uma com 3 orientações. O problema direto (das fontes para os eletrodos) tem solução única; o inverso tem 64 equações para 15 000 incógnitas e, portanto, infinitas soluções. Cada método inverso é uma forma diferente de escolher uma delas.
///

Veja a implementação prática em [Localização de fontes](../05-analise/trilha/09-fontes.md).

## O que o EEG capta e o que não capta

| Capta bem | Capta mal ou não capta |
|---|---|
| Atividade sináptica síncrona de grandes áreas corticais | Atividade de neurônios individuais (*single units*) |
| Dinâmica temporal na escala de ms | Localização precisa (< 1 cm) sem modelo |
| Oscilações (δ a γ baixo) e potenciais evocados | Estruturas profundas (hipocampo, amígdala, tálamo, núcleos da base), salvo por propagação |
| Estados de vigília, sono, anestesia, coma | Fontes tangenciais em sulcos profundos (o MEG capta melhor) |
| Descargas epileptiformes de convexidade | Descargas restritas a < 6–10 cm² ou em regiões basais e mesiais |
| Assimetrias e lentificações focais | Atividade muito rápida (> 100 Hz) no escalpo, dominada por EMG |
| Respostas sensoriais e cognitivas (ERPs) | Metabolismo, fluxo sanguíneo, neurotransmissores (para isso: fMRI, PET, MRS) |

### EEG × outras modalidades

| Modalidade | Mede | Resolução temporal | Resolução espacial | Invasividade |
|---|---|---|---|---|
| **EEG** | Potencial elétrico (correntes de volume) | ~1 ms | ~2–3 cm | Não invasivo |
| MEG | Campo magnético (correntes primárias); insensível a fontes radiais | ~1 ms | ~0,5–1 cm | Não invasivo |
| ECoG | Potencial cortical direto | ~1 ms | ~1–5 mm | Invasivo (subdural) |
| SEEG / LFP | Potencial intracerebral | < 1 ms | mm | Invasivo |
| fMRI (BOLD) | Hemodinâmica | ~1–2 s (lag de 4–6 s) | 1–3 mm | Não invasivo |
| fNIRS | Hemodinâmica cortical | ~0,1–1 s | ~1–3 cm | Não invasivo |
| PET | Metabolismo / receptores | minutos | 4–5 mm | Radiação ionizante |

![Resolução espacial e temporal das técnicas de neuroimagem](../assets/figuras/modalidades.svg){ .fig loading=lazy }
/// caption
**Figura 5.** As técnicas da tabela no plano resolução espacial × temporal. EEG e MEG têm a melhor resolução temporal entre as não invasivas, mas resolução espacial de centímetros; fMRI e PET invertem essa relação. ECoG e SEEG combinam as duas, ao custo de serem invasivas.
///

## O que significa "sincronia" no EEG

A amplitude do EEG reflete muito mais o **grau de sincronia** do que o **número** de neurônios ativos. Se \(N\) fontes de amplitude \(a\) estão em fase, o sinal soma \(N\cdot a\). Se as fases são aleatórias, soma \(\sqrt{N}\cdot a\). Para \(N = 10^6\), a diferença é de **1000×**. Isso explica:

- **Alfa de olhos fechados** (alta sincronia, alta amplitude) × **olhos abertos** (dessincronização, baixa amplitude, mesmo com mais processamento).
- **Ondas lentas do sono N3**: alternância síncrona de estados *up/down* em grandes áreas corticais ([Steriade et al., 1993](https://doi.org/10.1126/science.8235588)).
- **Supressão de amplitude** em anestesia profunda, hipotermia, pós-anóxia e morte encefálica.

![Soma coerente e incoerente de fontes](../assets/figuras/sincronia_soma.svg){ .fig loading=lazy }
/// caption
**Figura 6.** (A) A amplitude de \(N\) fontes somadas cresce com \(N\) se estão em fase e com \(\sqrt{N}\) se as fases são aleatórias; com um milhão de fontes, a diferença é de 1000×. Basta uma fração em fase (tracejado) para dominar a soma. (B) Mil osciladores de 10 Hz: com fases agrupadas (desvio de 20°), a soma mantém ~94 % da amplitude; com fases aleatórias, quase desaparece. É o que acontece com o alfa ao abrir os olhos.
///

## Referências

1. Buzsáki G, Anastassiou CA, Koch C. The origin of extracellular fields and currents — EEG, ECoG, LFP and spikes. *Nat Rev Neurosci*. 2012;13:407–420. [doi:10.1038/nrn3241](https://doi.org/10.1038/nrn3241)
2. Nunez PL, Srinivasan R. *Electric Fields of the Brain: The Neurophysics of EEG*. 2nd ed. Oxford University Press; 2006. ISBN 978-0-19-505038-7.
3. Cohen MX. Where does EEG come from and what does it mean? *Trends Neurosci*. 2017;40(4):208–218. [doi:10.1016/j.tins.2017.02.004](https://doi.org/10.1016/j.tins.2017.02.004)
4. Lopes da Silva F. EEG and MEG: relevance to neuroscience. *Neuron*. 2013;80(5):1112–1128. [doi:10.1016/j.neuron.2013.10.017](https://doi.org/10.1016/j.neuron.2013.10.017)
5. Hämäläinen M, Hari R, Ilmoniemi RJ, Knuutila J, Lounasmaa OV. Magnetoencephalography — theory, instrumentation, and applications to noninvasive studies of the working human brain. *Rev Mod Phys*. 1993;65(2):413–497. [doi:10.1103/RevModPhys.65.413](https://doi.org/10.1103/RevModPhys.65.413)
6. Plonsey R, Heppner DB. Considerations of quasi-stationarity in electrophysiological systems. *Bull Math Biophys*. 1967;29(4):657–664. [doi:10.1007/BF02476917](https://doi.org/10.1007/BF02476917)
7. Murakami S, Okada Y. Contributions of principal neocortical neurons to magnetoencephalography and electroencephalography signals. *J Physiol*. 2006;575(3):925–936. [doi:10.1113/jphysiol.2006.105379](https://doi.org/10.1113/jphysiol.2006.105379)
8. Cooper R, Winter AL, Crow HJ, Walter WG. Comparison of subcortical, cortical and scalp activity using chronically indwelling electrodes in man. *Electroencephalogr Clin Neurophysiol*. 1965;18:217–228. [doi:10.1016/0013-4694(65)90088-X](https://doi.org/10.1016/0013-4694(65)90088-X)
9. Tao JX, Ray A, Hawes-Ebersole S, Ebersole JS. Intracranial EEG substrates of scalp EEG interictal spikes. *Epilepsia*. 2005;46(5):669–676. [doi:10.1111/j.1528-1167.2005.11404.x](https://doi.org/10.1111/j.1528-1167.2005.11404.x)
10. McCann H, Pisano G, Beltrachini L. Variation in reported human head tissue electrical conductivity values. *Brain Topogr*. 2019;32(5):825–858. [doi:10.1007/s10548-019-00710-2](https://doi.org/10.1007/s10548-019-00710-2)
11. Oostendorp TF, Delbeke J, Stegeman DF. The conductivity of the human skull: results of in vivo and in vitro measurements. *IEEE Trans Biomed Eng*. 2000;47(11):1487–1492. [doi:10.1109/TBME.2000.880100](https://doi.org/10.1109/TBME.2000.880100)
12. Srinivasan R, Tucker DM, Murias M. Estimating the spatial Nyquist of the human EEG. *Behav Res Methods Instrum Comput*. 1998;30(1):8–19. [doi:10.3758/BF03209412](https://doi.org/10.3758/BF03209412)
13. Hallez H, Vanrumste B, Grech R, et al. Review on solving the forward problem in EEG source analysis. *J NeuroEng Rehabil*. 2007;4:46. [doi:10.1186/1743-0003-4-46](https://doi.org/10.1186/1743-0003-4-46)
14. Grech R, Cassar T, Muscat J, et al. Review on solving the inverse problem in EEG source analysis. *J NeuroEng Rehabil*. 2008;5:25. [doi:10.1186/1743-0003-5-25](https://doi.org/10.1186/1743-0003-5-25)
15. Mosher JC, Leahy RM, Lewis PS. EEG and MEG: forward solutions for inverse methods. *IEEE Trans Biomed Eng*. 1999;46(3):245–259. [doi:10.1109/10.748978](https://doi.org/10.1109/10.748978)
16. Ahlfors SP, Han J, Lin FH, et al. Cancellation of EEG and MEG signals generated by extended and distributed sources. *Hum Brain Mapp*. 2010;31(1):140–149. [doi:10.1002/hbm.20851](https://doi.org/10.1002/hbm.20851)
17. Steriade M, McCormick DA, Sejnowski TJ. Thalamocortical oscillations in the sleeping and aroused brain. *Science*. 1993;262:679–685. [doi:10.1126/science.8235588](https://doi.org/10.1126/science.8235588)
