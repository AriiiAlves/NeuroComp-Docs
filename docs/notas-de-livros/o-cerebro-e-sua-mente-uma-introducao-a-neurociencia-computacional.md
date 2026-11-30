# O Cérebro e sua Mente: Uma Introdução à Neurociência Computacional

Autor: Zsolt László Kovács, Professor da Escola Politécnica da USP.

Ano de Publicação: 1997

<!--
Dicas (este comentário não aparece no site):
- Caixas:   !!! note "Título"   (também tip, warning, abstract, example)
- Equações: \( inline \) e \[ bloco \]
- Código:   blocos ```python ... ``` ganham botão de copiar
- Figuras:  ![Legenda](assets/figura.svg)
- Termine com "## Referências" (lista numerada; inclua o DOI quando houver).
- Selo de autoria: comece o arquivo com a front matter
      ---
      ai: true          # "AI Generated"   (ou)   handwritten: true   # "Hand-Written"
      ---
  O selo aparece abaixo do título só nesta página (o selo do tópico fica apenas no cartão).
-->

## 1. Introdução Geral

### Histórico

- "Neurofisiologia pode ser descrita como (uma ciência) rica em dados e pobre em teoria" - Kiang (1966)

- Em 1850, Hermman Ludwig Ferdinand von Helmholtz estabeleceu a velocidade da ação nervosa no homem como sendo de 60 m/seg (medido em um músculo com fibras nervosas)
- Lei de Bell-Megendie: Primeira lei que estabelece funções distintas para partes distintas do sistema nervoso.
  - Troncos nervosos que adentram medula espinhal pela face dorsal (exterior) são compostos de fibras sensórias, trafegando informação da periferia nervosa para o sistema central (fibras aferentes)
  - Troncos nervosos que adentram medula espinhal pela face ventral (interior) conduzem os sinais motores para os músculos esqueléticos (fibras eferentes)
- 1906: Sherrington publica "The Integrative Action of the Nervous System", que dá base experimental e conceitual À ideia de que o sistema nervoso funciona por meio de redes de neurônios que se excitam e inibem.
- 1909: Broadman mapeia córtex cerebral humano em 50 áreas distintas por critérios citoarquiteturais.  
- Neurofisiologia funcional analisa funções primitivas do sistema nervoso central e as associa às áreas corticais específicas, mediante estudo sistemático de pacientes lobotomizados.
- 1981: Roger Sperry estuda corpo caloso, identificando funções distintas dos córtices cerebrais esquerdo e direito.

- Desde 1950, a coleta de dados experimentais de excelente qualidade cresceu exponencialmente. CAT-scan (tomografia computadorizada), NMR (ressonância magnética), PET-scan (positron emisson tomography) permitem a visualização do sistema nervoso ao vivo.

### Organização do Sistema Nervoso

- Espécies animais inferiores na escala filogenética (relação evolutiva) possuem sistemas nervosos rudimentares comparados aos vertebrados, e mais ainda em relaão aos primatas e homem. Mas possuem em comum uma unidade construtiva elementar: uma célula excitável, o neurônio

- O neurônio tem capacidade de propagar um sinal elétrico em resposta a estímulos provocados por ações do ambiente/células.
- Gânglios, núcleos, córtices: Arranjos de neurônios em aglomerados. Formam a base do sistema nervoso.
- Neurobiologia: Estuda sistemas nervosos mais simples. Entendimento básico do entendimento de processos básicos nos sistemas nervosos.
- Nos invertebrados mais simples, o sistema nervoso se resume a alguns gânglios interligados entre si, que envia fibras eferentes a vários atuadores e recebem as fibras aferentes de sensores especializados.
- Nas últimas décadas, alguns animais tiveram suas redes neuronais mapeadas com grande detalhe anatomicamente/funcionalmente.

!!! note "Cérebro de uma Mosca" 
    O cérebro de uma mosca foi mapeado completamente em 2026. [Confira o link](https://www.virtualflybrain.org/).

- Sistema nervoso central (SNC): cérebro, medula espinha, retina do sistema visual
- Sistema nervoso periférico (SNP): fibras aferentes/eferentes e suas conexãos com órgãos sensoriais, e efetores (órgãos reativos a estímulos) como os músculos. É mais simples do que o SNC.

!!! warning "Codificação de estímulos internos"
    Com exceção de órgãos sensoriais químicos (olfato e paladar), a codificação dos estímulos ambientais primários é razoavelmente bem entendida.

### O Neurônio

- O neurônio é como qualquer célula biológica, com uma membrana celular.
- Há 3 porções com funções distintas: Corpo celular/soma (contém núcleo celular e citoplasma), árvore dentrital e axônio.
  - O soma possui diâmetro de $2\mu m$ a $0.5 \text{mm}$. 
  - Em neurônio motor (comanda contração de fibras musculares), a soma está no centro da célula. Em neurônios sensórios, a soma está à margem.
  - Possuem, em geral, um único axônio: projeção filamentar de diâmetro aprox. uniforme que se estende por uma distância de mícrons até metros. 
  - Vários axônios juntam-se em troncos nervosos/nervos.
  - Axônios da maioria dos neurônios do sistema nervoso dos vertebrados estão envolvidos por capas de mielina produzida por células neurogliais de Schwamm. Isso permite acelerar, no mínimo, em uma ordem de grandeza a velocidade de propagação do pulso nervoso pelo axônio. Sistemas nervosos dos invertebrados não são mielinizados (o que indica um passo evolutivo para os vertebrados).
- A função básica do neurônio é transmitir informação na forma de pulsos elétricos regenerativos.
  - No SNP, axônios aferentes transportam a informação sensorial para dentro do sistema nervoso.
  - Axônios eferentes conduzem comandos do SNC aos efetores do organismo.

