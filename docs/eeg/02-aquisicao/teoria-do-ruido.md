# Teoria do ruído elétrico

!!! abstract "Resumo"
    "Ruído" é tudo no registro que não é o sinal cerebral de interesse. Ele pode ser **intrínseco** (térmico, 1/f, eletroquímico, quantização), **ambiental** (acoplamento **capacitivo** e **indutivo** da rede de 50/60 Hz, radiofrequência, laços de terra) ou **biológico** (EOG, EMG, ECG, discutidos em [Artefatos](artefatos.md)). O ruído intrínseco define o **piso** (~0,5–2 µV RMS). O ruído ambiental se combate com **geometria** (cabos curtos e trançados, longe de fontes), **blindagem**, **isolamento**, **impedância baixa e equilibrada** e **DRL**.

## Ruído intrínseco

### Ruído térmico (Johnson-Nyquist)

Toda resistência \(R\) à temperatura \(T\) gera tensão de ruído branco:

\[
v_{n,RMS} = \sqrt{4\,k_B\,T\,R\,\Delta f}
\]

com \(k_B\) = 1,38×10⁻²³ J/K e \(\Delta f\) a largura de banda ([Johnson, 1928](https://doi.org/10.1103/PhysRev.32.97); [Nyquist, 1928](https://doi.org/10.1103/PhysRev.32.110)).

| \(R\) (parte real da impedância) | Banda 0,1–100 Hz | Ruído térmico RMS (310 K) |
|---|---|---|
| 1 kΩ | 100 Hz | 0,04 µV |
| 10 kΩ | 100 Hz | 0,13 µV |
| 100 kΩ | 100 Hz | 0,41 µV |
| 1 MΩ | 100 Hz | 1,3 µV |
| 10 MΩ | 100 Hz | 4,1 µV |

Por isso eletrodos secos (MΩ) são intrinsecamente mais ruidosos.

![Ruído térmico em função da resistência](../assets/figuras/ruido_termico.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Ruído térmico RMS calculado pela fórmula de Johnson-Nyquist (banda de 100 Hz, 310 K), comparado às amplitudes típicas dos sinais. Para um eletrodo com gel e pele preparada (5 kΩ) ele é de 0,09 µV; para um eletrodo seco de 2 MΩ, 1,85 µV, já comparável a componentes pequenos de ERP. O ruído cresce com \(\sqrt{R}\): cada fator de 100 na resistência multiplica o ruído por 10.
///

### Ruído 1/f (*flicker*) e eletroquímico

- Densidade espectral \(\propto 1/f^\alpha\), dominante em baixas frequências (< 1–10 Hz), originado em semicondutores e na **interface eletrodo-eletrólito-pele**.
- Na prática, o **ruído da interface eletrodo-pele** em baixas frequências costuma superar o térmico e o do amplificador ([Huigen et al., 2002](https://doi.org/10.1007/BF02344216)). Ele diminui com **gel**, **tempo de hidratação** (10–20 min) e **abrasão**.

### Ruído do amplificador

Modelado por uma fonte de tensão \(e_n\) e uma de corrente \(i_n\) na entrada. A corrente de ruído atravessa a impedância do eletrodo e gera \(i_n Z_e\). Por isso amplificadores para eletrodos de alta impedância precisam de \(i_n\) muito baixo (entrada FET/CMOS, fA/√Hz).

### Ruído de quantização

\[
v_{q,RMS} = \frac{\text{LSB}}{\sqrt{12}}
\]

Desprezível com ADCs de 24 bits. Relevante se a escala física do EDF de 16 bits for mal configurada.

### Soma de ruídos independentes

\[
v_{total} = \sqrt{v_{térmico}^2 + v_{eletrodo}^2 + v_{amp}^2 + v_{quant}^2}
\]

## Ruído ambiental: mecanismos de acoplamento

```mermaid
flowchart TB
    R["Rede elétrica 127/220 V<br/>50/60 Hz"] -->|"campo elétrico<br/>(capacitivo)"| B["Corpo do paciente<br/>(modo comum: mV–V)"]
    R -->|"campo elétrico"| C["Cabos dos eletrodos<br/>(corrente de deslocamento)"]
    M["Transformadores, motores,<br/>reatores, fontes chaveadas"] -->|"campo magnético<br/>(indutivo)"| L["Laços formados pelos cabos<br/>(área do laço)"]
    G["Equipamentos com terras diferentes"] -->|"corrente de terra"| GL["Laço de terra"]
    RF["Celulares, Wi-Fi, bisturi elétrico"] -->|"radiofrequência<br/>(demodulação)"| A["Entrada do amplificador"]
```

### Acoplamento capacitivo (campo elétrico)

Cabos e corpo formam capacitores (pF) com condutores energizados. A corrente de deslocamento \(i = C\,dV/dt\) flui pela impedância do eletrodo:

\[
v_{interferência} \approx i_d\,Z_e = 2\pi f\,C_{acopl}\,V_{rede}\,Z_e
\]

**Exemplo:** \(C\) = 1 pF, \(V\) = 127 V, 60 Hz → \(i_d\) ≈ 48 nA. Com \(Z_e\) = 10 kΩ, a interferência é de **0,48 mV** (480 µV!) num único eletrodo. A parte comum aos dois eletrodos é rejeitada pelo CMRR; a parte diferencial não. **Soluções:** eletrodos ativos (impedância de saída baixa), blindagem do cabo, cabos curtos, impedâncias baixas e equilibradas, distância de fontes.

### Acoplamento indutivo (campo magnético)

Pela lei de Faraday, um campo magnético variável \(B(t)\) induz, num laço de área \(A\):

\[
v = -\frac{d\Phi}{dt} = -A\,\frac{dB}{dt}
\]

**Soluções:** **minimizar a área de laço** (cabos agrupados e trançados, correndo juntos até o amplificador), afastar de transformadores, reatores e motores. A blindagem eletrostática comum **não** bloqueia campos magnéticos de baixa frequência (para isso seria preciso mu-metal).

### Laços de terra

Quando dois equipamentos ligados ao paciente têm terras em potenciais diferentes, circula corrente pelo paciente e pelos cabos. **Solução:** um único ponto de aterramento, isolamento galvânico, alimentação por bateria e isolamento óptico de triggers (optoacopladores).

### Radiofrequência (RF)

Sinais de RF (celular, Wi-Fi, bisturi elétrico) são **retificados** por não linearidades na entrada e geram offsets e ruído na banda do EEG. **Soluções:** filtros de RF na entrada (comuns em equipamentos médicos), afastar celulares, gaiola de Faraday em pesquisas sensíveis.

## Hierarquia de medidas contra interferência

| Prioridade | Medida | Efeito |
|---|---|---|
| 1 | **Impedâncias baixas e equilibradas** | ↑ CMRR efetivo, ↓ captação capacitiva |
| 2 | **Eletrodo terra/DRL bem conectado** | ↓ tensão de modo comum |
| 3 | **Cabos agrupados, curtos e imóveis** | ↓ indução magnética, ↓ artefatos de movimento (triboeletricidade) |
| 4 | **Distância de fontes** (≥ 1–2 m de cabos de força, monitores, *no-breaks*, carregadores) | ↓ campos |
| 5 | Equipamentos da sala desligados ou por bateria; **iluminação incandescente/LED de boa qualidade** (reatores de fluorescentes são fontes fortes) | ↓ fontes |
| 6 | Eletrodos ativos ou blindagem ativa | ↓ captação no cabo |
| 7 | Sala blindada (gaiola de Faraday) | ↓ campos elétricos e RF |
| 8 | Notch / ZapLine **em software** | Último recurso (ver [Ruído de linha](../06-preprocessamento/ruido-de-linha.md)) |

!!! tip "Diagnóstico rápido de 50/60 Hz excessivo"
    - **Em um único canal**: impedância alta ou eletrodo solto. Refaça o contato.
    - **Em todos os canais**: problema na referência ou no terra (desconectado, impedância alta), ou fonte forte próxima.
    - **Em canais de um lado**: cabo passando perto de uma fonte.
    - **Variando com movimento**: cabos se movendo ou triboeletricidade.

## Relação sinal-ruído (SNR)

\[
\text{SNR}_{dB} = 10\log_{10}\frac{P_{sinal}}{P_{ruído}} = 20\log_{10}\frac{A_{sinal,RMS}}{A_{ruído,RMS}}
\]

Em EEG, o "ruído" de um experimento pode ser **atividade cerebral não relacionada** (por exemplo, o alfa de fundo para um ERP). Estratégias para aumentar a SNR:

- **Promediação** de ensaios (√N), veja [ERPs](../01-neurociencia/potenciais-evocados.md).
- **Filtragem** na banda de interesse.
- **Filtros espaciais** (Laplaciano, CSP, ICA, beamformers).
- **Mais tempo de registro** em análises espectrais (reduz a variância do estimador).

## Referências

1. Johnson JB. Thermal agitation of electricity in conductors. *Phys Rev*. 1928;32:97–109. [doi:10.1103/PhysRev.32.97](https://doi.org/10.1103/PhysRev.32.97)
2. Nyquist H. Thermal agitation of electric charge in conductors. *Phys Rev*. 1928;32:110–113. [doi:10.1103/PhysRev.32.110](https://doi.org/10.1103/PhysRev.32.110)
3. Huigen E, Peper A, Grimbergen CA. Investigation into the origin of the noise of surface electrodes. *Med Biol Eng Comput*. 2002;40(3):332–338. [doi:10.1007/BF02344216](https://doi.org/10.1007/BF02344216)
4. Metting van Rijn AC, Peper A, Grimbergen CA. High-quality recording of bioelectric events. Part 1: Interference reduction, theory and practice. *Med Biol Eng Comput*. 1990;28:389–397. [doi:10.1007/BF02441961](https://doi.org/10.1007/BF02441961)
5. Ott HW. *Electromagnetic Compatibility Engineering*. Wiley; 2009. ISBN 978-0-470-18930-6.
6. Kappenman ES, Luck SJ. The effects of electrode impedance on data quality and statistical significance in ERP recordings. *Psychophysiology*. 2010;47(5):888–904. [doi:10.1111/j.1469-8986.2010.01009.x](https://doi.org/10.1111/j.1469-8986.2010.01009.x)
7. Horowitz P, Hill W. *The Art of Electronics*. 3rd ed. Cambridge University Press; 2015 (cap. 8, "Low-noise techniques"). ISBN 978-0-521-80926-9.
8. Usakli AB. Improvement of EEG signal acquisition: an electrical aspect for state of the art of front end. *Comput Intell Neurosci*. 2010;2010:630649. [doi:10.1155/2010/630649](https://doi.org/10.1155/2010/630649)
