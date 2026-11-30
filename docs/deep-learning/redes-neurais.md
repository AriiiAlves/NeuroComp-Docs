# Redes Neurais (Primeiro Estudo)

Esse estudo foi meu primeiro contato com redes neurais. Todos os cálculos e explicações foram baseados no vídeo do 3Blue1Brown.

Penso em fazer um guia melhor, pois aprendi muito mais a fundo coisas sobre redes neurais após ter feito essas notas. Quando for possível, o farei aqui.

<div class="nc-videos">
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/aircAruvnKk?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi" title="But what is a neural network? | Deep learning chapter 1" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 1</strong> · But what is a neural network?</figcaption>
  </figure>
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/IHZwWFHWa-w?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&index=2" title="Gradient descent, how neural networks learn | Deep learning chapter 2" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 2</strong> · Gradient descent, how neural networks learn</figcaption>
  </figure>
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/Ilg3gGewQ5U?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&index=3" title="What is the backpropagation really doing? | Deep learning chapter 3" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 3</strong> · What is the backpropagation really doing?</figcaption>
  </figure>
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/tIeHLnjs5U8?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&index=4" title="backpropagation calculus | Deep learning chapter 3" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 4</strong> · backpropagation calculus</figcaption>
  </figure>
</div>

## 1 Introdução

### 1.1 A rede neural e suas camadas

A rede neural consiste em um aglomerado de neurônios divididos por camadas. Em cada camada, cada neurônio recebe como input todas as saídas dos neurônios anteriores, aplicando pesos.

No exemplo, estamos tentando reconhecer o número 9. De modo teórico, pode-se assumir que:

**1° Camada** → Inputs (Pixels da imagem). É uma imagem 27x27 (729 pixels, 729 inputs)

**2° Camada** → Reconhecimento de pequenos padrões. Reconhece pequenas retas e curvas, onde cada tipo de reta/curva é uma feature, representada por um único neurônio.

**3° Camada** → Junta todos os padrões anteriores encontrados (retas e curvas) para formar features mais complexas. Agora é capaz de reconhecer círculos e retas grandes.

**4° Camada** → Camada de classificação. Utiliza os padrões encontrados pela 3° camada para classificar.

Cada camada reconhece padrões com base nas camadas anteriores, de modo que a camada seguinte reconhecerá padrões mais complexos, pois a camada atual já reconheceu alguns padrões pequenos.

![](assets/redes-neurais/1.png){ loading=lazy width="60%" }

### 1.2 Neurônio

Cada neurônio coleta como input TODAS as saídas da camada anterior, e aplica pesos.

![](assets/redes-neurais/2.png){ loading=lazy width="100%" }

A ideia é que, mudando os pesos, os neurônios consigam enfatizar mais certas features específicas dos inputs.

A saída do neurônio não será um número grande. Usamos a função sigmoide (ou curva logística) para forçar o valor entre 0 e 1.

$$
\sigma = \frac{1}{1+e^{-x}}
$$

![](assets/redes-neurais/3.png){ loading=lazy width="100%" }

Assim, essa função será aplicada à saída do neurônio.

$$
S=\sigma(w_1 a_1+\ldots+w_n a_n)
$$

E não para por aí. Bom, o neurônio ativará quando o S = 0, pois o resultado será 0.5. Mas, se você quer que o neurônio ative somente a partir de S = 10, adicionamos um bias:

$$
S=\sigma(w_1 a_1+\ldots+w_n a_n-10)
$$

Assim:

- **Pesos**: Extraem característica com todos os inputs da camada anterior
- **Sigmoide**: Normaliza resultado (entre 0 e 1). Ativação do neurônio ocorre a partir de 0.5
- **Bias**: Controla quando o neurônio ativa.

## 2 Modelo matemático de output para a rede neural

### 2.1 Para um único neurônio

Para o primeiro neurônio da 2° camada, por exemplo, teremos a seguinte função:

$$
S = \sigma\left(
  w_1^{21} \cdot \underbrace{\sigma(w_1^{11} a_1 + \ldots + w_n^{11} a_n - b_{11})}_{\text{Saída 1° neurônio, 1° camada}} +
  \ldots +
  w_n^{2n} \cdot \underbrace{\sigma(w_1^{1n} a_1 + \ldots + w_n^{1n} a_n - b_{1n})}_{\text{Saída último neurônio, 1° camada}}
\right)
$$

De modo matricial ( $1 \times M, M \times N, N \times 1)$:

$$
S_{1 \times 1}^{21} = \sigma\left(
  \underbrace{\begin{pmatrix} w_1^{21} & \ldots & w_m^{21} \end{pmatrix}}_{\text{Pesos neurônio}}
  \underbrace{\sigma\left(
    \begin{pmatrix}
      w_1^{11} & \ldots & w_n^{11} \\
      \vdots & \ddots & \vdots \\
      w_1^{1m} & \ldots & w_n^{1m}
    \end{pmatrix}
    \underbrace{\begin{pmatrix} a_1 \\ \ldots \\ a_n \end{pmatrix}}_{\text{Input}}
    -
    \begin{pmatrix} b^{11} \\ \ldots \\ b^{1m} \end{pmatrix}
  \right)}_{\text{1° camada}}
  -
  \underbrace{\begin{pmatrix} b^{21} \end{pmatrix}}_{\text{bias neurônio}}
\right)
$$

Note que a saída será um único número ( $1 \times M, M \times N, N \times \Rightarrow \times 1$). Esse é o output do neurônio.

### 2.2 Para toda a camada

Se ampliarmos para todos os neurônios da 2° camada:

$$
S_{m \times 1}^2 = \underbrace{\sigma\left(
  \underbrace{\begin{pmatrix}
    w_1^{21} & \ldots & w_n^{21} \\
    \vdots & \ddots & \vdots \\
    w_1^{2m} & \ldots & w_n^{2m}
  \end{pmatrix}}_{\text{Pesos}}
  \underbrace{\sigma\left(
    \begin{pmatrix}
      w_1^{11} & \ldots & w_n^{11} \\
      \vdots & \ddots & \vdots \\
      w_1^{1m} & \ldots & w_n^{1m}
    \end{pmatrix}
    \underbrace{\begin{pmatrix} a_1 \\ \ldots \\ a_n \end{pmatrix}}_{\text{Input}}
    -
    \begin{pmatrix} b^{11} \\ \ldots \\ b^{1m} \end{pmatrix}
  \right)}_{\text{1° camada}}
  -
  \underbrace{\begin{pmatrix} b^{21} \\ \ldots \\ b^{2m} \end{pmatrix}}_{\text{bias}}
\right)}_{\text{2° camada}}
$$

Podemos simplificar para:

$$
S^2_{\text{m x 1}}=\sigma(W_2 \times \sigma(W_1 A-B_1)-B_2)
$$

Onde:

- $\sigma:R \rightarrow R = (1)(1+e^{-x})$  (Função sigmoide)
- $W_k$ → Matriz de pesos da camada K. Cada linha é um neurônio.
- A → Input
- $B_k$ → Matriz de bias da camada K. Cada linha é um neurônio.

### 2.3 Para toda a rede

Note que cada camada consiste em uma única função:

$$
S_k= \sigma\left(W_k S_{\{k-1\}}-B_k\right)\text{ , }S_0=A
$$

Onde:

- $S_k$ → Vetor de output dos M neurônios da camada anterior.
- $\sigma:R \rightarrow R =(1)(1+e^{-x})$  (Função sigmoide) → Pode ser trocada por outra função qualquer
- $W_k$ → Matriz de pesos da camada K. Cada linha é um neurônio. Possui N pesos/colunas
- A → Vetor de input (N entradas)
- $B_k$ → Vetor de bias da camada K. Cada linha é um neurônio.

### 2.4 ReLU: Opção melhor do que Sigmoide

As sigmoides não são usadas mais, pois tornam mais difícil o treinamento. Atualmente, é usada uma função mais certeira, a ReLU.

$$
\text{ReLU}(x)=\max(0,x)
$$

Sim, é simples assim. Desse modo, se $x>0$, o neurônio será ativado.

![](assets/redes-neurais/4.png){ loading=lazy width="100%" }

As ReLU são utilizadas somente nas camadas intermediárias, pois propagam bem as features.

### 2.5 Camada final: Sem ReLU

Na camada final, precisamos de uma classificação binária (é/não é). Não faz sentido 0.91 quando se espera 1 ou 0. Assim, usamos uma função de ativação binária.

A ReLU é usada somente para hidden layers, para que os outputs possam transferir as features adequadamente.

Abaixo usaremos o Erro Quadrático Médio (MSE) para o treinamento. Portanto, a melhor função para a última camada com essa função custo é a Sigmoide.

!!! note "Sigmoide"
    Função que “espreme” qualquer valor real para o intervalo (0,1)

    $$
    S(z)=\frac{1}{1+e^{-z}}
    $$

#### 2.5.1 Problema matemático (saturação) com sigmoide

Ao usar MSE com sigmoide, a derivada na fórmula de ajuste torna-se um problema:

$$
S'=S \cdot (1-S)
$$

Isso significa que se o neurônio estiver “muito convicto” (saída perto de 0 ou 1), o valor de $S'$ será quase zero. Isso significa que o ajuste dos pesos será minúsculo, mesmo que o erro seja grande. Isso é chamado de vanishing gradient.

| Objetivo | Função de Saída | Função de Custo |
|---|---|---|
| Classificação | Softmax | Cross-Entropy |
| Regressão (prever) | Linear | MSE (Medium Square Error) |
| Classificação Binária | Sigmoide | Binary Cross-Entropy |

## 3 Como a rede neural aprende

### 3.1 Custo do erro (módulo do vetor erro)

O custo do erro de uma rede neural é a soma do quadrado das diferenças entre o vetor resultado e o vetor rótulo.

![](assets/redes-neurais/5.png){ loading=lazy width="90%" }

Na verdade, isso é o módulo do vetor erro:

- B -> Vetor Rótulo
- A -> Vetor Resultado
- $\|\overrightarrow{AB}\|$ -> Módulo do vetor erro (diferença)

Esse custo pode ser tratado como uma função que recebe uma função de milhares de parâmetros (pesos sendo aplicados a outputs da camada anterior em cascata) e cospe um único número.

$$
C(w_1, w_2, \ldots, w_k) = e
$$

Na verdade, existem muitas funções custo diferentes. Essa é a **função custo MSE (Medium Square Error)**.

### 3.2 Achando peso ideal em ℝ¹

Mas vamos imaginar que temos um único peso na rede inteira. Assim:

$$
C(w) = (w_1 a_1 - y)^2
$$

E, se fazermos um gráfico $w \times y$, veremos que o erro pode ser minimizado em um ponto:

![](assets/redes-neurais/6.png){ loading=lazy width="80%" }

Isso nos ajuda a achar o valor ideal para esse peso!

Mas nossa função real de custo leva muito mais parâmetros do que isso, o que nos leva a $\mathbb{R}^n$.

### 3.3 Achando peso ideal em ℝⁿ com Função Custo MSE

#### 3.3.1 Introdução

Agora, temos que levar em conta todos os pesos:

$$
\vec{C}(w_1, w_2, \ldots, w_k) = (S - Y)^2
$$

Como podemos achar os pesos ideais que minimizam este erro? Bom, podemos tratar os pesos como dimensões, e aplicar Cálculo II (Cálculo com muitas variáveis) para encontrar o mínimo global.

#### 3.3.2 Gradiente e gradiente descendente

!!! note "Gradiente $\nabla$"
    Lembra do gradiente? Ele leva de $\mathbb{R}^1 \rightarrow \mathbb{R}^n$.

    $$
    \nabla [f(p_1, p_2, \ldots, p_n) : \mathbb{R}^n \rightarrow \mathbb{R}^1] = \left(\partial \frac{f}{\partial} p_1, \partial \frac{f}{\partial} p_2, \ldots, \partial \frac{f}{\partial} p_n\right)
    $$

    Pela definição, o vetor gradiente $\nabla f$:

    - Aponta para a direção de maior crescimento de $f$
      - Do mesmo modo, $-\nabla f$ aponta para a direção de maior decrecimento (gradiente descendente).
    - Se $\nabla f = \vec{0}$, não importa onde você vá, o crescimento/decrescimento sempre será o mesmo. Nesse ponto, caímos em um mínimo/máximo local (mesmo conceito de derivada = 0 em $R^2$)
      - Se for mínimo: Não importa a direção, $f$ decresce igualmente
      - Se for máximo: Não importa a direção, $f$ decresce igualmente
      - Em uma tigela, o mínimo global é o fundo.
    - É perpendicular às curvas de nível ($f(p_1, \ldots, p_n) = K$, superfícies de dimensão $n-1$ onde a função possui sempre o mesmo valor).
    - Sua magnitude representa o "tamanho" desse crescimento.

    ![](assets/redes-neurais/7.png){ loading=lazy width="50%" }

    Aqui, encontramos um mínimo local, com $f(p_1, \ldots, p_n) = z$

    ![](assets/redes-neurais/8.png){ loading=lazy width="50%" }

    Aqui, o gradiente nos diz que se formos naquela direção, a função vai crescer mais do que em qualquer outra direção.

Para ajustar os pesos, o gradiente vai nos ajudar a saber qual direção minimiza o erro.

![](assets/redes-neurais/9.png){ loading=lazy width="60%" }

Aqui, o gradiente (derivada comum, pois estamos em $R^2$) apontará para a direita, que é onde a função cresce mais. Portanto, devemos ir na direção $-\nabla f$.<br>
O conceito de gradiente descendente consiste em fazer vários ajustes nesse peso (não um ajuste único) para a direção de maior decrescimento, de modo a manter ele lá.<br>
E não importa quão aleatório seja o peso inicial, ele sempre vai ser mantido em um mínimo local.

Antes:

![](assets/redes-neurais/10.png){ loading=lazy width="60%" }

Depois:

![](assets/redes-neurais/11.png){ loading=lazy width="60%" }

#### 3.3.3 Aplicando gradiente descendente à Função Custo MSE

Vamos modelar a função custo de modo não matricial. Para um único neurônio da 2° camada...

$$
S_{21} = \sigma(w_1^{21} \cdot S_{11} + \ldots + w_n^{21} \cdot S_{11} - b_{21}) \Rightarrow W_2 \times S_1 - b_2
$$

E a função custo para esse único neurônio:

$$
\vec{C}(w_1^{21}, \ldots, w_n^{21}) = (S - Y)^2 \text{ (Função Custo Total)}
$$

$$
C = (S_{21} - y)^2
$$

$$
C = S_{21}^2 - 2y S_{21} + y^2
$$

Obs: Vou definir:<br>
$\sigma(W_k) = S_k$<br>
Assim, temos uma função final, para todos os neurônios da 2° camada:

$$
C(S_{21}, y) = S_{21}^2 - 2y S_{21} + y^2
$$

Vamos obter o primeiro termo do gradiente (a função de normalização tem que ser derivada também!)<br>
Calculando as derivadas individuais:

$$
\frac{d(S_{21}^2)}{d w_1^{21}} = 2 \frac{d(S_{21})}{d w_1^{21}} = 2 \sigma'(W_{21}) \frac{d(W_{21})}{d w_1^{21}} = 2 \sigma'(W_{21}) S_{11}
$$

$$
\frac{d(2y S_{21})}{d w_1^{21}} = 2y \sigma'(W_{21}) \frac{d(W_{21})}{d w_1^{21}} = 2y \sigma'(W_{21}) S_{11}
$$

$$
\frac{d(y^2)}{d w_1^{21}} = 0
$$

Por fim:

$$
\frac{dC}{d w_1^{21}} = 2 S_{21} \cdot \sigma'(W_{21}) \cdot S_{11} - 2y \cdot \sigma'(W_{21}) \cdot S_{11}
$$

Assim, se queremos minimizar o erro nessa direção, basta somar os pesos ao gradiente descendente (negativo do gradiente), para andar na direção que minimiza o erro.

$$
w_1^{21} = w_1^{21} - K \frac{dC}{d w_1^{21}} (S_{21}, y, A)
$$

$$
w_1^{21} = w_1^{21} - K (2 S_{21} \cdot \sigma'(W_{21}) \cdot S_{11} - 2y \cdot \sigma'(W_{21}) \cdot S_{11})
$$

$$
w_1^{21} = w_1^{21} - 2K (S_{21} - y) \cdot \sigma'(W_{21}) \cdot S_{11}
$$

Tcharam! Esse é o ajuste de peso de um único neurônio, por gradiente descendente.<br>
O termo K é o tamanho do "passo" que queremos dar, e é arbitrário. Se for muito grande, vamos passar muitas vezes do ponto ideal. Se for muito pequeno, serão necessárias muitas iterações.

#### 3.3.4 Conclusão para última camada

O gradiente da última camada é:

$$
\frac{\partial C}{\partial W} = \underbrace{2 (S_n - Y) \odot S'_n}_{\delta} \cdot S_{\text{ant}}^T
$$

Dimensões: $\delta_{n \times 1}, W_{m \times n}, S_{n \times 1}, S'_{n \times 1}, Y_{n \times 1}$. A transposta ao final faz com que haja produto externo ao invés de produto interno, e a dimensionalidade para W é mantida.

$$
S_n = \sigma(W_n \cdot S_{n-1} - b)
$$

$$
S'_n = \sigma(W_n \cdot S_{n-1} - b)
$$

Podemos generalizar o ajuste de peso na última camada (W = matriz de pesos agora):

$$
W_n = W_n - K [(2(S_n - Y) \odot S'_n) \cdot S_{\text{ant}}^T]
$$

Na forma matricial:<br>
A primeira multiplicação é elemento a elemento ($\odot$), e não um produto escalar. Isso pois a derivada parcial afeta localmente cada peso somente, todos são independentes.<br>
Note que o ajuste de uma camada depende da camada anterior. Assim, o ajuste é feito do fim ao início. Isso é chamado de backpropagation.

#### 3.3.5 Camadas anteriores

E para as camadas anteriores, ao invés de fazermos $\frac{\partial C}{\partial W_n}$, fazemos $\frac{\partial C}{\partial W_{n-1}}$. Cuidado, eu tava tentando obter $\frac{\partial C}{\partial W_{n-1}}$ a partir de $\frac{\partial C}{\partial W_n}$, o que é errado, acaba derivando duas vezes.<br>
Bom, fazendo isso para o layer $n-1$, temos (Obs: $S_{\text{ant}}$ seria do atual (penúltimo layer) e $S_{\text{ant}^2}$ seria do anterior):

$$
\frac{\partial C}{\partial W_{n-1}} = \underbrace{W^T \cdot \delta \odot S'_{\text{ant}}}_{\delta_{\text{ant}}} \cdot S_{\text{ant}^2}^T
$$

Generalizando para qualquer hidden layer:

$$
\frac{\partial C}{\partial W_i} = \delta_i \cdot S_{\text{ant}}^T
$$

$$
\delta_i = W_{i+1}^T \cdot \delta_{i+1} \odot S'_i
$$

Para a primeira camada, $S_{\text{ant}} = \text{Input}$. Ah, e W é transposto, pois é o próximo W. Assim, temos que transpor para as linhas/colunas baterem (estamos voltando!)<br>
OBS: $\delta_i = \text{Antes do ajuste}$.<br>
E, assim como fizemos na última camada, o ajuste é dado por:

$$
W = W - K \frac{\partial C}{\partial W}
$$

!!! note "Produto de Hadamard ($\odot$)"
    Multiplicação elemento a elemento.

!!! note "Inner Product / Outer Product em Vetores"
    Outer Product:

    $$
    \begin{pmatrix} a_1 \\ a_2 \end{pmatrix}_{2 \times 1} \cdot \begin{pmatrix} b_1 & b_2 \end{pmatrix}_{1 \times 2} = \begin{pmatrix} a_1 b_1 & a_1 b_2 \\ a_2 b_1 & a_2 b_2 \end{pmatrix}
    $$

    Inner product:

    $$
    \begin{pmatrix} a_1 & a_2 \end{pmatrix}_{1 \times 2} \cdot \begin{pmatrix} b_1 \\ b_2 \end{pmatrix}_{2 \times 1} = \begin{pmatrix} a_1 b_1 + a_2 b_2 \end{pmatrix}_{1 \times 1}
    $$

    (Do outer product eu não sabia).

#### 3.3.6 Resumo: Ajuste de peso em ℝⁿ (Função Custo: MSE)

##### 3.3.6.1 Ajuste de peso para última camada

$$
\frac{\partial C}{\partial W} = \underbrace{2 (S_n - Y) \cdots S'_n}_{\delta} \cdot S_{\text{ant}}^T
$$

$$
W_n = W_n - k \frac{\partial C}{\partial W}
$$

##### 3.3.6.2 Ajuste de peso para hidden layers

$$
\frac{\partial C}{\partial W_i} = \delta_i \cdot S^T_{\text{ant}}
$$

$$
\delta_i = W_{i+1}^T \cdot \delta_{i+1} \cdots S'_i
$$

$$
W_i = W_i - k \frac{\partial C}{(\partial W)_i}
$$

### 3.4 Achando Bias ideal em ℝⁿ para Função Custo Qualquer

O Bias também deve ser ajustado (aprendido) com o tempo. É ele quem define quando o neurônio ativa ou não.

$$
\frac{\partial C}{\partial b} = \frac{\partial C}{\partial S} \cdot \frac{\partial S}{\partial z} \cdot \frac{\partial z}{\partial b}
$$

Obs: $S = \sigma(z)$.

$$
\delta_{\text{camada}} = \frac{\partial C}{\partial S} \cdot \frac{\partial S}{\partial z}
$$

### 3.5 Achando Peso ideal em ℝⁿ para Função Custo qualquer

Para achar o ajuste de pesos, basta repetir o mesmo processo, mas com a Função Custo Escolhida.

1. Para a última camada: Dada a função custo $C(S, Y)$ e $S = W \times S_{\text{ant}} + b_2$, ache $\frac{\partial C}{\partial W}$. O $\delta$ é o termo de $\frac{\partial C}{\partial W}$ que multiplica a saída anterior.

2. Para as camadas anteriores: Ache $\frac{\partial C}{\partial W_{n-1}}$, depois $\frac{\partial C}{\partial W_{n-2}}$, e veja se pode se induzir um padrão. O delta é o termo de $\frac{\partial C}{\partial W_i}$ que multiplica a saída anterior.

No código:

1. **Forward Pass**: Gere a saída S da rede neural, passando por todas as camadas.
2. **Backward Pass**: Calcule os deltas e gradientes de uma só vez
3. **Update**: Mude as matrizes de pesos com os gradientes
4. **Update**: Mude os bias com os deltas, utilizando a taxa de aprendizado ($k$)

## Créditos das imagens

As figuras de fundo preto são capturas dos dois primeiros vídeos da série [*Neural Networks*](https://www.3blue1brown.com/topics/neural-networks), de Grant Sanderson ([3Blue1Brown](https://www.youtube.com/@3blue1brown)): [*But what is a neural network?*](https://www.youtube.com/watch?v=aircAruvnKk) (capítulo 1) e [*Gradient descent, how neural networks learn*](https://www.youtube.com/watch?v=IHZwWFHWa-w) (capítulo 2).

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
