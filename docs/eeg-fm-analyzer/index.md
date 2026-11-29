---
# Cartão deste tópico na página inicial (lido por scripts/hook_topicos.py).
topic:
  description: "Guia prático da ferramenta EEG-FM-Analyzer: limpe um dataset de EEG e veja como modelos de fundação enxergam os seus dados, com UMAPs e relatório em PDF."
  icon: material/chart-scatter-plot
  color: "#8e24aa"
  ai: true
  ai_note: "Guia gerado com o Claude Opus 5.5 a partir do README e do código da ferramenta."
---

# EEG-FM-Analyzer

**Como os modelos de fundação de EEG "enxergam" os seus dados?** O [EEG-FM-Analyzer](https://github.com/AriiiAlves/EEG-FM-Analyzer) responde a essa pergunta em três passos: limpa um dataset de EEG, passa os sinais por até oito modelos pré-treinados e desenha mapas (UMAPs) de como cada modelo organiza as gravações. Tudo termina num único relatório em PDF.

## Comece pelos vídeos

<div class="nc-videos">
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/Ig683GOPXSs" title="EEG FM Analysis Tool #1 - Neuroscience and EEG" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 1</strong> · Neurociência e EEG: o problema que a ferramenta resolve</figcaption>
  </figure>
  <figure class="nc-video">
    <iframe src="https://www.youtube-nocookie.com/embed/Kf_1j0Y-RIo" title="EEG FM Analysis Tool #2 - Pre Processing" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    <figcaption><strong>Vídeo 2</strong> · Pré-processamento: do sinal bruto às janelas limpas</figcaption>
  </figure>
</div>

Prefere abrir no YouTube? [Vídeo 1](https://youtu.be/Ig683GOPXSs) · [Vídeo 2](https://youtu.be/Kf_1j0Y-RIo).

## O que a ferramenta faz

1. **Limpa o dataset** (`preprocessing.py`): detecta e corrige canais ruins, remove artefatos, filtra e corta cada gravação em janelas de 2 s, todas no mesmo formato.
2. **Passa as janelas pelos modelos** (`models_bench.py`): cada modelo transforma cada janela num vetor de números (o *embedding*), e o UMAP projeta esses vetores num gráfico 2D.
3. **Junta tudo num PDF** (`UMAPReport`): todos os gráficos, avisos e erros, organizados por modelo e dataset.

![Visão geral do EEG-FM-Analyzer](assets/figuras/fluxo_ferramenta.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Os três passos e o que cada um grava no disco. Como cada passo lê o que o anterior salvou, você pode rodar um de cada vez, parar no meio e continuar depois: o que já foi feito é pulado.
///

## Por onde seguir

| Página | O que você aprende |
|---|---|
| [Conceitos essenciais](conceitos-essenciais.md) | Modelo de fundação, embedding, UMAP e como ler o gráfico. Comece aqui se esses termos são novos |
| [Instalação](instalacao.md) | Preparar o ambiente e conferir se tudo funciona |
| [Passo 1: pré-processar](passo-1-pre-processar.md) | Carregar um dataset, limpar e salvar as janelas; como escolher cada parâmetro |
| [Passo 2: modelos e UMAPs](passo-2-modelos-e-umaps.md) | Codificar as janelas com os modelos e gerar os UMAPs |
| [Passo 3: relatório e demo.py](passo-3-relatorio-e-demo-py.md) | Gerar o PDF e rodar tudo de uma vez |
| [Exemplo guiado: sono (ds006576)](exemplo-guiado-sono-ds006576.md) | Ler resultados reais: PSDs antes e depois, gravações descartadas, UMAPs de seis modelos |
| [Solução de problemas](solucao-de-problemas.md) | Os erros mais comuns e como resolvê-los |

!!! tip "Quer só ver funcionando?"
    Depois da [instalação](instalacao.md), a receita completa (os três passos para um dataset) está em [Passo 3: relatório e demo.py](passo-3-relatorio-e-demo-py.md#receita-completa-em-um-script). Para entender o que sai, veja o [exemplo guiado](exemplo-guiado-sono-ds006576.md), que não exige rodar nada.

## O que você precisa saber antes

- **Python básico**: rodar um script, editar variáveis, entender uma função.
- **Noções de EEG** ajudam, mas não são obrigatórias. Se quiser se aprofundar, o [Guia Técnico em EEG](../eeg/index.md) deste site cobre o [pré-processamento](../eeg/06-preprocessamento/index.md), o [formato BIDS](../eeg/03-dados/bids-visao-geral.md) e os repositórios de dados ([EEGDash](../eeg/07-datasets/eegdash.md), [MOABB](../eeg/07-datasets/moabb.md)) usados pela ferramenta.
- **GPU** não é obrigatória: o passo 1 roda só na CPU, e o passo 2 também roda na CPU, só que bem mais devagar.

!!! info "Repositório e licença"
    Código: [github.com/AriiiAlves/EEG-FM-Analyzer](https://github.com/AriiiAlves/EEG-FM-Analyzer), licença MIT. Os pesos dos modelos têm licenças próprias, que valem para o seu uso: em especial **REVE** (licença de uso responsável) e **LUNA** (CC BY-ND 4.0). As imagens de resultados deste guia vêm da pasta `Examples/` do repositório.
