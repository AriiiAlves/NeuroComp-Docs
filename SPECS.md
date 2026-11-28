# Especificações

Aqui deve ser feito um site que tem propósito de consulta. Ele deve ser um guia prático, objetivo, e o mais completo possível acerca de EEG, podendo ter dezenas de páginas. Use o máximo possível da literatura técnica disponível online (de qualidade).

O site deve ser extremamente técnico. Deve incluir fontes para todas as páginas e guias, e deve usar fontes técnicas, artigos, etc, de modo que não se precise buscar fontes externas. O guia deve ter o MÁXIMO de informação. O objetivo é ser prático onde precisar ser prático, e teórico onde precisar ser teórico. Pode usar imagens, gráficos, flows, tudo.

Ele deve ter os seguintes temas:

1. Explica funcionamento do cérebro, dos neurônios, as faixas de frequência do cérebro e o que o EEG capta. Essa parte deve ser a mais densa em teoria, focando principalmente em como o cérebro funciona, desordens, neurodivergências, como isso afeta a propagação nos neurônios, etc.
2. Explica coleta do EEG. Explica o que o EEG consegue captar do cérebro, como utilizar um equipamento, as características do equipamento, os ruídos de coleta, lista de todas as configurações de eletrodos e os nomes dos canais de cada configuração. Essa parte também tem que ser bem densa, podendo incluir teoria sobre elétrica, ruído elétrico, etc.
3. Explica dados EEG. Explica BIDS (padrão internacional), como os dados EEG são tratados e divulgados, como é a hierarquia de arquivos, o que cada json fala, os eventos, anotações, etc. Não deixe nada de fora, como epochs, 
4. Explica biblioteca de visualização gráfica de EEG (se existir). A intenção é ter algo intuitivo aqui para visualizar os dados.
5. Explica principal biblioteca para mexer com dados EEG (como braindecode). Aqui, quero uma documentação completa das principais funções, e uma trilha ensinando a fazer do básico ao avançado com dados EEG, desde análise exploratória até coisas mais avançadas. A intenção é que um profissional de medicina consiga fazer suas principais atividades com o que o guia oferece.
6. Explica principal biblioteca de pré-processamento EEG.
7. Explica APIs de busca de datasets (como EEGdash)