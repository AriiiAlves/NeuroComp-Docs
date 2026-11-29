# Conceitos essenciais

!!! abstract "Em uma frase"
    Um **modelo de fundação** transforma cada trecho de EEG num **vetor de números** (o *embedding*); o **UMAP** desenha esses vetores num plano, de modo que trechos parecidos para o modelo fiquem perto. A ferramenta compara esses desenhos entre modelos.

## Modelo de fundação

É uma rede neural **pré-treinada** em muito EEG (milhares de horas, de muitos datasets) para aprender uma representação geral do sinal, sem foco numa tarefa específica. Depois, essa representação pode ser reaproveitada em tarefas diferentes: detectar sono, crises, imagética motora…

A ferramenta usa os modelos **congelados**, sem nenhum ajuste (*fine-tuning*) aos seus dados. A pergunta é: **o que o modelo já sabe, sozinho, sobre o meu dataset?** Os oito modelos suportados são BrainOmni, LaBraM, CBraMod, BENDR, BIOT, EEGPT, REVE e LUNA; as diferenças entre eles estão em [Passo 2](passo-2-modelos-e-umaps.md#modelos-suportados).

## Embedding e espaço latente

O modelo recebe uma **janela** de EEG (por exemplo, 2 s de 64 canais) e devolve um **embedding**: um vetor de 200 a 2048 números, conforme o modelo. O conjunto de todos os embeddings possíveis é o **espaço latente** do modelo. Duas janelas que o modelo considera parecidas ficam com vetores parecidos.

![Do sinal ao ponto no gráfico](assets/figuras/conceito_embedding.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Cada janela de EEG vira um embedding; milhares de embeddings são reduzidos a 2 dimensões pelo UMAP. Se pontos do mesmo grupo (aqui, WAKE, REM e NREM) ficam juntos sem que o modelo tenha visto os rótulos, o modelo captou algo que distingue esses grupos.
///

## UMAP: como ler o gráfico

O **UMAP** é um método de redução de dimensionalidade: projeta vetores de centenas de dimensões num plano, tentando manter **vizinhos próximos** como vizinhos. Cada ponto é uma janela (ou uma gravação, ou um sujeito, conforme a [visualização](passo-2-modelos-e-umaps.md#modos-de-visualizacao)), e a cor vem dos metadados (grupo, sexo, idade, tarefa…).

| Pode concluir | Não conclua |
|---|---|
| Grupos que formam **ilhas separadas** são distinguíveis pelo modelo | Que a **distância** entre ilhas mede o tamanho da diferença: o UMAP distorce distâncias grandes |
| Pontos **misturados** indicam que o modelo, sozinho, não separa aqueles grupos | Que o modelo "não serve": com *fine-tuning* ele ainda pode aprender a separar |
| Ilhas que **não** correspondem a nenhuma cor sugerem outra estrutura nos dados (sujeito, sessão, equipamento) | Que um padrão é robusto com poucos pontos: com ~10 sujeitos, o gráfico reflete quase só ruído |

!!! tip "Sempre olhe mais de uma cor"
    A ferramenta gera um gráfico por coluna de metadados. Se as ilhas acompanham o **sujeito** e não o **grupo**, o modelo está reconhecendo pessoas, não estados. É o mesmo cuidado do [vazamento de dados em aprendizado de máquina](../eeg/05-analise/braindecode.md#boas-praticas-de-avaliacao).

## Janela, gravação e sujeito

Janela
:   Trecho de tamanho fixo (2 s por padrão) cortado de uma gravação. É a unidade que entra no modelo.

Gravação (*recording*)
:   Um arquivo contínuo: um sujeito, numa sessão, numa execução (*run*). Um sujeito pode ter várias; o dataset BNCI2014_001, por exemplo, tem 12 por sujeito. A ferramenta processa e descarta **gravações**, não sujeitos.

Sujeito
:   A pessoa. Nos gráficos agregados por sujeito, todas as janelas das gravações de uma pessoa viram **um único ponto** ([como funciona](passo-2-modelos-e-umaps.md#agregacao-de-janelas-para-sujeitos)).

## Por que um pré-processamento único para todos os modelos

Cada modelo foi treinado com um pré-processamento diferente (taxa de amostragem, filtros, duração da janela). A ferramenta limpa o dataset **uma vez**, num formato que serve a todos (256 Hz, janelas de 2 s, em volts), e **adapta** as janelas para cada modelo na hora de codificar. Assim, a comparação entre modelos não é afetada por diferenças de limpeza.

Pelo mesmo motivo, o padrão é aplicar o filtro *notch* em **50 e 60 Hz** em todos os datasets: se um dataset tivesse ruído de rede de 50 Hz e outro de 60 Hz, o modelo poderia separá-los só por isso. Mais sobre esses filtros no guia de EEG: [Ruído de linha](../eeg/06-preprocessamento/ruido-de-linha.md) e [Filtragem](../eeg/06-preprocessamento/filtragem.md).
