# Fundamentos de eletricidade para EEG

!!! abstract "Resumo"
    Para entender a aquisição de EEG bastam alguns conceitos: **tensão** (diferença de potencial, V), **corrente** (A), **resistência** e **impedância** (Ω; a impedância depende da frequência), **capacitância** (F), **divisor de tensão** (por que a impedância de entrada do amplificador deve ser muito maior que a do eletrodo), **filtros RC** (frequência de corte \(f_c = 1/2\pi RC\)) e **decibéis**. A segurança elétrica do paciente exige **isolamento galvânico** e limites de corrente de fuga (IEC 60601).

## Grandezas fundamentais

| Grandeza | Símbolo | Unidade | Ordem de grandeza no EEG |
|---|---|---|---|
| Tensão (diferença de potencial) | \(V\) | volt (V) | EEG: 10⁻⁶–10⁻⁴ V (µV); offset de eletrodo: 10⁻³–10⁻¹ V; interferência de modo comum: 10⁻³–1 V |
| Corrente | \(I\) | ampère (A) | Corrente de entrada do amplificador: pA–nA; fuga máxima permitida: ~10–100 µA |
| Resistência | \(R\) | ohm (Ω) | Pele preparada: 1–10 kΩ; pele seca: 100 kΩ–MΩ |
| Capacitância | \(C\) | farad (F) | Interface eletrodo-pele: nF–µF; cabo-rede: pF |
| Impedância | \(Z\) | ohm (Ω), complexa | Medida a 10–30 Hz pelos sistemas de EEG |
| Frequência | \(f\) | hertz (Hz) | EEG: 0,1–100 Hz; rede: 50/60 Hz |

## Leis básicas

**Lei de Ohm:** \(V = R\,I\). **Potência:** \(P = V I = I^2R\).

**Leis de Kirchhoff:** a soma das correntes que entram num nó é zero; a soma das tensões numa malha fechada é zero.

### Impedância (domínio da frequência)

Para sinais senoidais, resistores, capacitores e indutores têm impedância complexa:

\[
Z_R = R,\qquad Z_C = \frac{1}{j\,2\pi f\,C},\qquad Z_L = j\,2\pi f\,L
\]

A impedância do capacitor **cai com a frequência**: por isso a interface eletrodo-pele (que tem componente capacitiva) tem impedância maior em frequências baixas, e por isso o acoplamento capacitivo da rede elétrica (50/60 Hz) é eficiente.

### Divisor de tensão: por que \(Z_{in}\) deve ser alta

O eletrodo (impedância \(Z_e\)) e a entrada do amplificador (\(Z_{in}\)) formam um divisor:

\[
V_{medida} = V_{fonte}\,\frac{Z_{in}}{Z_{in}+Z_e}
\]

| \(Z_e\) | \(Z_{in}\) | Fração do sinal medida | Perda |
|---|---|---|---|
| 5 kΩ | 1 MΩ | 99,50 % | 0,5 % |
| 50 kΩ | 1 MΩ | 95,2 % | 4,8 % |
| 50 kΩ | 1 GΩ | 99,995 % | desprezível |
| 500 kΩ (seco) | 1 GΩ | 99,95 % | desprezível |

A perda de amplitude em si é pequena. O problema maior é que **diferenças de \(Z_e\) entre os dois eletrodos** de um par convertem interferência de modo comum em sinal diferencial (ver [Amplificadores](amplificadores.md#cmrr-efetivo-e-desbalanco-de-impedancia)).

## Filtros RC de primeira ordem

| Filtro | Circuito | Frequência de corte (−3 dB) | Constante de tempo |
|---|---|---|---|
| **Passa-alta** | C em série, R para a referência | \(f_c = \dfrac{1}{2\pi RC}\) | \(\tau = RC\) |
| **Passa-baixa** | R em série, C para a referência | \(f_c = \dfrac{1}{2\pi RC}\) | \(\tau = RC\) |

Equivalência clássica dos aparelhos analógicos: **constante de tempo** \(\tau\) (s) ↔ frequência de corte do passa-alta: \(f_c = 1/(2\pi\tau)\).

| Constante de tempo | Passa-alta equivalente |
|---|---|
| 0,1 s | 1,6 Hz |
| 0,3 s | 0,53 Hz |
| 1 s | 0,16 Hz |
| 10 s | 0,016 Hz |

Um filtro de 1ª ordem atenua **6 dB por oitava** (20 dB/década). Filtros de ordem \(n\) atenuam \(6n\) dB/oitava.

![Divisor de tensão e filtros RC](../assets/figuras/divisor_rc.svg){ .fig loading=lazy }
/// caption
**Figura 1.** (A) Fração do sinal que chega ao amplificador em função da impedância do eletrodo, para três impedâncias de entrada (\(Z_{in}/(Z_{in}+Z_e)\)). Com \(Z_{in}\) de 1 GΩ, mesmo eletrodos secos perdem menos de 1 %. (B) Resposta de filtros passa-alta de 1ª ordem com as constantes de tempo da tabela e de um passa-baixa de 70 Hz. No corte o ganho é −3 dB; abaixo dele, a atenuação cresce 20 dB por década.
///

## Decibéis

\[
G_{dB} = 20\log_{10}\frac{V_{out}}{V_{in}} \quad(\text{amplitude}),\qquad
G_{dB} = 10\log_{10}\frac{P_{out}}{P_{in}} \quad(\text{potência})
\]

| dB | Razão de amplitude | Razão de potência |
|---:|---:|---:|
| −3 | 0,707 | 0,5 |
| −6 | 0,5 | 0,25 |
| −20 | 0,1 | 0,01 |
| −40 | 0,01 | 10⁻⁴ |
| −100 | 10⁻⁵ | 10⁻¹⁰ |
| −120 | 10⁻⁶ | 10⁻¹² |

**Exemplo:** CMRR de 100 dB significa que uma tensão de modo comum de 10 mV aparece como 10 mV × 10⁻⁵ = **0,1 µV** na saída.

## Sinais AC e DC, RMS e pico

- **DC**: componente constante (offset de eletrodo, potenciais lentos).
- **AC**: componente variável (o EEG propriamente dito).
- Para uma senoide de amplitude \(A\): **pico a pico** = \(2A\); **RMS** = \(A/\sqrt{2}\). Especificações de ruído vêm em µV RMS ou µV pico a pico (p-p ≈ 6–6,6 × RMS para ruído gaussiano).

## Eletricidade e o corpo humano

- O corpo é um **condutor volumétrico** acoplado capacitivamente ao ambiente: cabos de 127/220 V, lâmpadas, equipamentos. Ele "flutua" a um potencial de **modo comum** que pode chegar a dezenas de mV ou volts (acoplamento de 50/60 Hz).
- **Correntes perigosas** (frequências de rede): ~1 mA é perceptível; ~10 mA causa tetania (não se consegue soltar); ~100 mA através do tórax pode causar fibrilação ventricular. Com acesso direto ao coração (*microshock*), **10–100 µA** já são perigosos.

## Segurança elétrica (IEC 60601-1)

| Conceito | Significado |
|---|---|
| **Isolamento galvânico** | O circuito ligado ao paciente não tem conexão elétrica direta com a rede (isolamento óptico ou por transformador; baterias) |
| **Partes aplicadas tipo BF / CF** | BF: contato corporal (EEG típico); CF: contato cardíaco direto (exigências mais rígidas) |
| **Corrente de fuga ao paciente** | Limites da ordem de 10 µA (condição normal) a 50 µA (falha única) para CF; 100/500 µA para BF |
| **Proteção contra desfibrilação** | Entradas de EEG em UTI devem suportar descargas de desfibrilador |
| **Aterramento** | O "terra" do paciente no EEG é uma referência de circuito isolada, **não** o terra de proteção da rede |

!!! danger "Regras práticas de segurança"
    - Use apenas equipamentos médicos certificados (no Brasil, registro na **ANVISA** e certificação pelo INMETRO para a família IEC 60601) em pacientes.
    - **Nunca** conecte o paciente a dois equipamentos com terras diferentes (laço de terra e risco de corrente de fuga).
    - Notebooks de registro: alimentar por bateria ou usar transformador de isolamento médico.
    - Em RM (EEG-fMRI), use apenas sistemas compatíveis com RM: risco de aquecimento e queimaduras.
    - Em ressonância, estimulação elétrica e desfibrilação, siga o manual do fabricante.

## Referências

1. Webster JG (ed). *Medical Instrumentation: Application and Design*. 4th ed. Wiley; 2010. ISBN 978-0-471-67600-3.
2. Horowitz P, Hill W. *The Art of Electronics*. 3rd ed. Cambridge University Press; 2015. ISBN 978-0-521-80926-9.
3. International Electrotechnical Commission. *IEC 60601-1: Medical electrical equipment – Part 1: General requirements for basic safety and essential performance*; e *IEC 80601-2-26: Particular requirements for the basic safety and essential performance of electroencephalographs*. [iec.ch](https://webstore.iec.ch/)
4. Prutchi D, Norris M. *Design and Development of Medical Electronic Instrumentation*. Wiley; 2005. ISBN 978-0-471-67623-2.
5. Usakli AB. Improvement of EEG signal acquisition: an electrical aspect for state of the art of front end. *Comput Intell Neurosci*. 2010;2010:630649. [doi:10.1155/2010/630649](https://doi.org/10.1155/2010/630649)
