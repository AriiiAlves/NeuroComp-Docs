# Eletrodos e interface pele-eletrodo

!!! abstract "Resumo"
    O eletrodo converte **corrente iônica** (tecido) em **corrente eletrônica** (fio). Essa interface eletroquímica gera um **potencial de meia-célula** (offset DC de dezenas a centenas de mV), uma **impedância** dependente da frequência e **ruído**. Eletrodos de **Ag/AgCl** são o padrão por serem **não polarizáveis** (offset baixo e estável, bom para sinais lentos). A **camada córnea** da pele domina a impedância: preparo (limpeza, abrasão leve) e eletrólito (gel, pasta, solução salina) a reduzem. Movimento altera a dupla camada e o potencial da pele, o que gera **artefatos de baixa frequência**.

## Eletroquímica da interface

Quando um metal entra em contato com um eletrólito, forma-se uma **dupla camada elétrica** (camada de Helmholtz) e um **potencial de meia-célula** \(E_{hc}\), descrito pela equação de Nernst para a reação de oxirredução do metal.

| Material | Potencial de meia-célula (vs. H₂, V) | Polarização | Uso |
|---|---|---|---|
| **Ag/AgCl** (sinterizado ou revestido) | +0,223 | **Não polarizável** | **Padrão ouro** para EEG, inclusive DC |
| Ouro (Au) | +1,50 (Au³⁺) | Polarizável | EEG clínico de rotina (copos), boa durabilidade; pior para DC |
| Estanho (Sn) | −0,14 | Polarizável | Toucas antigas (Electro-Cap) |
| Prata (Ag) não clorada | +0,80 | Polarizável | — |
| Platina / Pt-Ir | +1,2 | Polarizável | Agulhas subdérmicas; eletrodos intracranianos |
| Aço inoxidável | variável | Polarizável | Agulhas, uso intraoperatório |
| Polímeros condutores / carbono | — | — | Eletrodos secos, compatíveis com RM |

**Eletrodo polarizável** (ideal: Pt): a interface se comporta como capacitor, sem transferência real de carga. O offset deriva e é sensível a movimento. **Não polarizável** (ideal: Ag/AgCl): a corrente atravessa a interface por reação reversível (\(\text{Ag} + \text{Cl}^- \rightleftharpoons \text{AgCl} + e^-\)), com offset estável e baixo ruído em baixas frequências ([Tallgren et al., 2005](https://doi.org/10.1016/j.clinph.2004.10.001)).

!!! warning "Não misture metais"
    Eletrodos de metais diferentes no mesmo registro geram **diferenças de offset** de até centenas de mV entre canais (bateria galvânica), saturando amplificadores AC ou produzindo derivas. Use o **mesmo material** em todos os eletrodos, inclusive referência e terra.

## Modelo elétrico pele-eletrodo

```mermaid
flowchart LR
    subgraph Eletrodo
      Ehc["E_hc<br/>(meia-célula)"]
      Rd["R_d ∥ C_d<br/>(dupla camada)"]
    end
    Rg["R_gel<br/>(eletrólito)"]
    subgraph Pele["Epiderme (camada córnea)"]
      Ese["E_se<br/>(potencial da pele)"]
      Re["R_e ∥ C_e"]
    end
    Ru["R_u<br/>(derme e tecidos)"]
    Ehc --- Rd --- Rg --- Ese --- Re --- Ru
```

- **Camada córnea** (10–40 µm de células mortas queratinizadas): \(R_e\) de **100 kΩ a vários MΩ** se não preparada; **1–10 kΩ** após preparo.
- **Potencial da pele** \(E_{se}\) (~10–30 mV) varia com **suor**, pressão e estiramento. É a principal fonte de **artefatos lentos** (suor, movimento). Abrasão leve reduz a sensibilidade a esses fatores.
- **Gel**: Cl⁻ em concentração adequada estabiliza a interface Ag/AgCl. A hidratação da pele reduz \(R_e\) ao longo dos primeiros 10–20 minutos.

### Impedância do eletrodo

Medida injetando uma pequena corrente AC (tipicamente 10–30 Hz, ≤ 10 nA–1 µA) entre o eletrodo e os demais. Valores-alvo:

| Tipo de sistema | Alvo de impedância | Justificativa |
|---|---|---|
| Passivo, clínico | **< 5 kΩ** (ACNS/IFCN) e equilibradas (< 2:1 entre pares) | Rejeição de modo comum, ruído térmico, artefatos de movimento |
| Passivo, pesquisa | < 5–10 kΩ | [Kappenman & Luck (2010)](https://doi.org/10.1111/j.1469-8986.2010.01009.x): impedância alta ↑ ruído de baixa frequência e reduz poder estatístico, principalmente em ambientes quentes ou úmidos |
| **Ativo** (pré-amplificador no eletrodo) | < 25–50 kΩ (até ~100 kΩ dependendo do sistema) | Impedância de entrada alta + cabo de baixa impedância reduz captação |
| **Seco** | 100 kΩ – MΩ | Exige eletrônica ativa de altíssima impedância de entrada |
| Redes de alta impedância (EGI HydroCel) | < 50–100 kΩ | Amplificadores com \(Z_{in}\) > 1 GΩ |
| Morte encefálica (ACNS) | 100 Ω – 10 kΩ | Requisito específico |

!!! note "Impedância alta não "atenua" o EEG, mas aumenta o ruído"
    Com amplificadores modernos (\(Z_{in}\) ≥ 1 GΩ) a atenuação é desprezível. O problema real é: (1) **ruído térmico** (\(\propto\sqrt{R}\)), (2) **ruído de baixa frequência** e **artefatos de pele/movimento** e (3) **desbalanço** entre eletrodos, que degrada o CMRR efetivo.

![Impedância pele-eletrodo em função da frequência](../assets/figuras/impedancia_pele.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Módulo da impedância do modelo acima (\(R_d \parallel C_d\) + \(R_{gel}\) + \(R_e \parallel C_e\) + \(R_u\)), com valores ilustrativos dentro das faixas citadas no texto. A camada córnea (\(R_e\)) domina: sem preparo, a impedância fica na casa de centenas de kΩ; com abrasão, cai para poucos kΩ. Os capacitores fazem a impedância cair em frequências altas, por isso o valor depende da frequência de medição (faixa cinza, 10–30 Hz).
///

## Tipos de eletrodos

| Tipo | Descrição | Vantagens | Desvantagens | Uso |
|---|---|---|---|---|
| **Copo (cup)** com pasta condutora/colódio | Copo de Ag/AgCl ou ouro, fixado com pasta (Ten20, EC2) ou colódio | Posição individual precisa; estável por dias (colódio) | Preparo demorado; colódio exige solvente (acetona) | **EEG clínico**, vídeo-EEG prolongado, UTI |
| **Touca com eletrodos de anel** (gel) | Ag/AgCl em suporte plástico; gel injetado por seringa | Rápido para muitos canais; posições padronizadas | Gel suja o cabelo; resseca em horas | **Pesquisa** (EasyCap, actiCAP, Waveguard) |
| **Ativos** (com pré-amplificador no eletrodo) | Buffer de ganho unitário no eletrodo | Tolera impedâncias maiores; menos artefato de cabo | Custo, peso | Pesquisa (BioSemi, actiCHamp, g.SCARABEO) |
| **Esponja / salina** | Esponjas com solução salina (KCl) | Aplicação em minutos; sem gel | Secam em ~1–2 h; risco de pontes salinas | Redes geodésicas (EGI HydroCel), pediatria |
| **Secos** (pinos, polímero, escovas) | Contato direto, sem eletrólito | Aplicação imediata; uso doméstico | Impedância alta, mais ruído e artefatos de movimento | Consumo, BCI, monitoramento, wearable |
| **Semi-secos** | Liberação lenta de eletrólito | Compromisso | — | Pesquisa/monitoramento |
| **Agulha subdérmica** | Pt/Ir ou aço | Aplicação muito rápida | Invasivo, risco de infecção, impedância alta | UTI, centro cirúrgico, morte encefálica |
| **Adesivos descartáveis** (testa/mastoide) | Hidrogel + Ag/AgCl | Prático | Só áreas sem cabelo | Sono (EOG, EMG), monitores de anestesia |
| **Tatuagem / impressos (e-tattoo)** | Filmes ultrafinos | Conformidade | Experimental | Pesquisa |
| **Ear-EEG / cEEGrid** | Ao redor da orelha / no canal auditivo | Discreto, uso diário | Cobertura limitada | Monitoramento de longa duração |
| **Esfenoidais / nasofaríngeos** | Fio inserido sob o zigoma / pela narina | Lobo temporal mesial | Invasivos, desconfortáveis | Pouco usados hoje |

### Eletrodos intracranianos (para contexto)

- **ECoG** (grades/tiras subdurais): discos de Pt-Ir de 2–4 mm, espaçamento de 1 cm.
- **SEEG**: eletrodos de profundidade com 5–18 contatos de 2 mm, implantados por estereotaxia.
- **Microeletrodos** (Behnke-Fried, matrizes de Utah): registram unidades isoladas.

## Gel, pasta e solução

| Eletrólito | Uso | Cuidados |
|---|---|---|
| Gel de alta viscosidade (Signa, SuperVisc) | Toucas com abertura | Excesso cria **pontes** entre eletrodos adjacentes (curto-circuito) |
| Pasta condutora/adesiva (Ten20, EC2) | Eletrodos de copo | — |
| **Colódio** | Fixação de longa duração (vídeo-EEG, UTI) | Inflamável, vapores; secagem com ar comprimido |
| Solução salina (KCl/NaCl + xampu) | Redes de esponja | Secagem; pontes salinas |
| Gel abrasivo (Nuprep, Abralyt) | Preparo da pele | Não usar em pele lesada |

!!! danger "Pontes de eletrólito"
    Gel em excesso ou solução escorrendo une eletrodos adjacentes. Eles passam a registrar **sinais quase idênticos**, com correlação ~1 e diferença próxima de zero na montagem bipolar, o que distorce mapas topográficos e a análise de fontes. Detecção automática: `mne.preprocessing.compute_bridged_electrodes()` ([Tenke & Kayser, 2001](https://doi.org/10.1016/S1388-2457(00)00553-8); [Alschuler et al., 2014](https://doi.org/10.1016/j.clinph.2013.08.024)).

## Cuidados de biossegurança e higiene

- Limpeza e desinfecção dos eletrodos reutilizáveis entre pacientes (protocolos institucionais; atenção a príons em suspeita de DCJ, caso em que se usam **eletrodos descartáveis**).
- Evitar abrasão excessiva: microlesões aumentam o risco infeccioso ([Ferree et al., 2001](https://doi.org/10.1016/S1388-2457(00)00533-2)).
- Alergia a colódio, níquel ou adesivos.

## Referências

1. Tallgren P, Vanhatalo S, Kaila K, Voipio J. Evaluation of commercially available electrodes and gels for recording of slow EEG potentials. *Clin Neurophysiol*. 2005;116(4):799–806. [doi:10.1016/j.clinph.2004.10.001](https://doi.org/10.1016/j.clinph.2004.10.001)
2. Kappenman ES, Luck SJ. The effects of electrode impedance on data quality and statistical significance in ERP recordings. *Psychophysiology*. 2010;47(5):888–904. [doi:10.1111/j.1469-8986.2010.01009.x](https://doi.org/10.1111/j.1469-8986.2010.01009.x)
3. Ferree TC, Luu P, Russell GS, Tucker DM. Scalp electrode impedance, infection risk, and EEG data quality. *Clin Neurophysiol*. 2001;112(3):536–544. [doi:10.1016/S1388-2457(00)00533-2](https://doi.org/10.1016/S1388-2457(00)00533-2)
4. Lopez-Gordo MA, Sanchez-Morillo D, Pelayo Valle F. Dry EEG electrodes. *Sensors*. 2014;14(7):12847–12870. [doi:10.3390/s140712847](https://doi.org/10.3390/s140712847)
5. Mathewson KE, Harrison TJL, Kizuk SAD. High and dry? Comparing active dry EEG electrodes to active and passive wet electrodes. *Psychophysiology*. 2017;54(1):74–82. [doi:10.1111/psyp.12536](https://doi.org/10.1111/psyp.12536)
6. Huigen E, Peper A, Grimbergen CA. Investigation into the origin of the noise of surface electrodes. *Med Biol Eng Comput*. 2002;40(3):332–338. [doi:10.1007/BF02344216](https://doi.org/10.1007/BF02344216)
7. Tenke CE, Kayser J. A convenient method for detecting electrolyte bridges in multichannel electroencephalogram and event-related potential recordings. *Clin Neurophysiol*. 2001;112(3):545–550. [doi:10.1016/S1388-2457(00)00553-8](https://doi.org/10.1016/S1388-2457(00)00553-8)
8. Alschuler DM, Tenke CE, Bruder GE, Kayser J. Identifying electrode bridging from electrical distance distributions: a survey of publicly-available EEG data using a new method. *Clin Neurophysiol*. 2014;125(3):484–490. [doi:10.1016/j.clinph.2013.08.024](https://doi.org/10.1016/j.clinph.2013.08.024)
9. Webster JG (ed). *Medical Instrumentation: Application and Design*. 4th ed. Wiley; 2010 (cap. 5, "Biopotential electrodes"). ISBN 978-0-471-67600-3.
10. Debener S, Emkes R, De Vos M, Bleichner M. Unobtrusive ambulatory EEG using a smartphone and flexible printed electrodes around the ear. *Sci Rep*. 2015;5:16743. [doi:10.1038/srep16743](https://doi.org/10.1038/srep16743)
