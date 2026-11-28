# Glossário

Termos em ordem alfabética. Entre parênteses, o termo em inglês quando diferente.

## A

**ADC (conversor analógico-digital)**
:   Converte a tensão contínua em números. Caracterizado por taxa de amostragem e número de bits. Ver [Amplificadores](../02-aquisicao/amplificadores.md).

**Aliasing**
:   Dobramento de frequências acima da Nyquist para frequências mais baixas quando se amostra sem filtro anti-aliasing adequado.

**Amplitude pico a pico (*peak-to-peak*)**
:   Diferença entre o valor máximo e o mínimo de um sinal num intervalo; critério comum de rejeição de epochs.

**Anotação (*annotation*)**
:   Intervalo marcado com início, duração e descrição. No MNE, `BAD_*` exclui o trecho das análises.

**aEEG (EEG de amplitude integrada)**
:   Traçado comprimido, retificado e filtrado (2–15 Hz) usado em UTI neonatal.

**Artefato**
:   Sinal registrado de origem não cerebral (olhos, músculos, coração, eletrodos, ambiente).

**ASR (*Artifact Subspace Reconstruction*)**
:   Método que reconstrói subespaços com explosões de variância em relação a dados de calibração limpos.

**Atividade induzida × evocada**
:   Evocada: fase-travada ao evento (sobrevive à média). Induzida: alterações de potência sem fase fixa (some na média; aparece em TFR por ensaio).

## B

**Banda de transição**
:   Faixa de frequências entre a banda passante e a de rejeição de um filtro.

**BEM (*boundary element method*)**
:   Método numérico para o modelo direto usando superfícies (pele, crânio, cérebro).

**BIDS (*Brain Imaging Data Structure*)**
:   Padrão de organização de dados de neuroimagem e eletrofisiologia. Ver [BIDS](../03-dados/bids-visao-geral.md).

**Bipolar (montagem)**
:   Derivações formadas pela diferença entre eletrodos vizinhos.

**Braindecode**
:   Biblioteca de deep learning para EEG em PyTorch.

**Breach rhythm (ritmo de brecha)**
:   Atividade rápida e de maior amplitude sobre defeito ósseo craniano.

## C

**CAR (referência média comum)**
:   Subtração da média de todos os canais de cada canal.

**CMRR (razão de rejeição de modo comum)**
:   Capacidade do amplificador diferencial de rejeitar sinais comuns às duas entradas (em dB).

**CMS/DRL**
:   Esquema ativo de referência e terra da BioSemi.

**Coerência**
:   Medida de acoplamento linear entre dois sinais na frequência (0–1).

**Condução de volume (*volume conduction*)**
:   Propagação instantânea de campos elétricos pelos tecidos; faz eletrodos distantes registrarem a mesma fonte.

**CSD / Laplaciano de superfície**
:   Segunda derivada espacial do potencial; estima densidade de corrente radial e independe da referência.

**CSP (*Common Spatial Patterns*)**
:   Filtros espaciais que maximizam a razão de variância entre duas classes.

## D

**Dipolo de corrente**
:   Par fonte-sumidouro de corrente; modelo físico da atividade de populações de neurônios piramidais.

**dSPM / sLORETA / eLORETA**
:   Métodos de estimativa inversa distribuída normalizados.

**DRL (*driven right leg*)**
:   Circuito que reduz a tensão de modo comum por realimentação ativa ao corpo.

## E

**EDF / EDF+ / BDF**
:   Formatos abertos de biossinais (16 bits / 16 bits com anotações / 24 bits).

**EEGDash**
:   Biblioteca de busca e acesso a datasets de EEG em BIDS do OpenNeuro/NEMAR.

**Epoch**
:   Recorte do sinal contínuo relativo a um evento ou de duração fixa.

**ERD/ERS**
:   Dessincronização/sincronização relacionada a evento: queda ou aumento de potência numa banda.

**ERP (potencial relacionado a evento)**
:   Resposta média fase-travada a um evento.

**Espícula (*spike*) / onda aguda (*sharp wave*)**
:   Transientes epileptiformes de 20–70 ms / 70–200 ms.

## F

**Fiduciais**
:   Marcos anatômicos (násio, pré-auriculares) que definem o sistema de coordenadas da cabeça.

**FIR / IIR**
:   Filtros de resposta ao impulso finita / infinita.

**FIRDA / OIRDA / TIRDA**
:   Delta rítmico intermitente frontal / occipital / temporal.

**Fuso do sono (*sleep spindle*)**
:   Surto de 11–16 Hz, ≥ 0,5 s, característico do N2, gerado pelo laço tálamo-reticular.

## G

**GFP (*global field power*)**
:   Desvio padrão espacial entre canais em cada instante.

**GPDs / LPDs**
:   Descargas periódicas generalizadas / lateralizadas (terminologia ACNS).

## H

**HED (*Hierarchical Event Descriptors*)**
:   Vocabulário hierárquico para anotar o significado de eventos.

**HFO (oscilações de alta frequência)**
:   *Ripples* (80–250 Hz) e *fast ripples* (250–500 Hz).

**Hipsarritmia**
:   Fundo caótico de alta amplitude com espículas multifocais (síndrome de West).

## I

**IAF (frequência alfa individual)**
:   Frequência do pico alfa de um indivíduo.

**ICA (análise de componentes independentes)**
:   Separação cega de fontes estatisticamente independentes. Ver [ICA](../06-preprocessamento/ica.md).

**ICLabel**
:   Classificador automático de componentes ICA em 7 classes.

**Impedância**
:   Oposição à corrente alternada; no EEG, a da interface pele-eletrodo.

**Inversão de fase**
:   Mudança de direção da deflexão em canais bipolares adjacentes que compartilham o eletrodo de máxima negatividade.

**ITC (coerência inter-ensaio)**
:   Consistência da fase entre ensaios (0–1).

## L

**Leadfield (matriz de campo-guia)**
:   Matriz do modelo direto que relaciona fontes a sensores.

**LSL (*Lab Streaming Layer*)**
:   Sistema de sincronização de fluxos de dados em rede.

## M

**MNE-Python**
:   Biblioteca central de análise de M/EEG em Python.

**MOABB**
:   Plataforma de datasets e benchmarks de BCI.

**Montagem**
:   Arranjo de derivações exibidas, ou conjunto de posições de eletrodos (no MNE, `montage`).

**Multitaper**
:   Estimação espectral com múltiplas janelas ortogonais (DPSS).

## N

**Notch**
:   Filtro rejeita-banda estreito (ex.: 60 Hz).

**Nyquist (frequência de)**
:   Metade da taxa de amostragem; maior frequência representável.

## P

**PDR (ritmo dominante posterior)**
:   Ritmo alfa occipital de vigília com olhos fechados.

**Potencial de meia-célula**
:   Diferença de potencial na interface metal-eletrólito.

**PLV / PLI / wPLI**
:   Medidas de sincronização de fase; PLI e wPLI são insensíveis a acoplamentos de lag zero.

**PREP**
:   Pipeline padronizado de pré-processamento (referência robusta, canais ruins, linha).

**PSD (densidade espectral de potência)**
:   Distribuição da potência por frequência (V²/Hz).

## R

**RANSAC**
:   Detecção de canais ruins pela previsibilidade a partir de subconjuntos aleatórios de canais.

**Referência**
:   Ponto contra o qual o potencial de cada canal é medido.

**REST**
:   Técnica que aproxima uma referência no infinito usando um modelo direto.

## S

**Sensibilidade (exibição)**
:   Escala vertical do traçado (µV/mm).

**Specparam (FOOOF)**
:   Parametrização do espectro em componentes aperiódica (1/f) e periódica (picos).

**Spherical splines**
:   Método de interpolação de potenciais na esfera (canais ruins, mapas).

**SSP (*signal-space projection*)**
:   Projeção que remove subespaços (ex.: artefato ocular).

**SSVEP**
:   Potencial evocado visual de estado estacionário na frequência de estimulação.

**Surto-supressão (*burst-suppression*)**
:   Alternância de surtos de atividade e supressão (< 10 µV).

## T

**TFR (representação tempo-frequência)**
:   Potência (ou fase) em função do tempo e da frequência.

**TUH**
:   Temple University Hospital EEG Corpus.

## V

**Variante normal**
:   Padrão benigno que pode imitar anormalidade (ex.: *wicket*, BETS, 14 & 6 Hz). Ver [Variantes normais](../01-neurociencia/variantes-normais.md).

## W

**Welch (método de)**
:   Estimativa espectral por média de periodogramas de segmentos janelados.

**Wavelet de Morlet**
:   Senoide complexa com envelope gaussiano usada em análise tempo-frequência.

## Referências

1. Kane N, Acharya J, Beniczky S, et al. A revised glossary of terms most commonly used by clinical electroencephalographers and updated proposal for the report format of the EEG findings. Revision 2017. *Clin Neurophysiol Pract*. 2017;2:170–185. [doi:10.1016/j.cnp.2017.07.002](https://doi.org/10.1016/j.cnp.2017.07.002)
2. Hirsch LJ, Fong MWK, Leitinger M, et al. American Clinical Neurophysiology Society's Standardized Critical Care EEG Terminology: 2021 Version. *J Clin Neurophysiol*. 2021;38(1):1–29. [doi:10.1097/WNP.0000000000000806](https://doi.org/10.1097/WNP.0000000000000806)
3. Cohen MX. *Analyzing Neural Time Series Data: Theory and Practice*. MIT Press; 2014. ISBN 978-0-262-01987-3.
4. Nunez PL, Srinivasan R. *Electric Fields of the Brain: The Neurophysics of EEG*. 2nd ed. Oxford University Press; 2006. ISBN 978-0-19-505038-7.
5. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
