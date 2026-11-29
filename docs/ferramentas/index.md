---
# Cartão deste tópico na página inicial (lido por scripts/hook_topicos.py).
topico:
  descricao: "Ferramentas interativas que rodam no navegador, sem instalar nada: por enquanto, um visualizador de arquivos de EEG."
  icone: material/tools
  #ia: False
  #ia_nota: "Página e visualizador gerados com o Claude Opus 5.5."
---

# Ferramentas online

Ferramentas interativas que rodam direto no navegador, sem instalar nada. Os arquivos que você abre são lidos localmente e não são enviados para nenhum servidor.

| Ferramenta | O que faz |
|---|---|
| [Visualizador de EEG](visualizador-de-eeg.md) | Abre arquivos EDF, EDF+ e BDF; montagens referencial, média e bipolares; filtros de exibição; anotações; espectro de potência por canal |

<!--
COMO ESTE TÓPICO ESTÁ ORGANIZADO (este comentário não aparece no site)

- Páginas: arquivos .md nesta pasta (docs/ferramentas/). Para criar uma página já
  registrada no menu:  make nova-pagina TOPICO=ferramentas TITULO="Título da página"
- Subseções: crie subpastas (docs/ferramentas/<subsecao>/index.md + páginas) e
  agrupe-as no `nav:` do mkdocs.yml:
      - "Ferramentas online":
          - ferramentas/index.md
          - Minha subseção:
              - ferramentas/minha-subsecao/index.md
              - Página: ferramentas/minha-subsecao/pagina.md
- Figuras e dados: docs/ferramentas/assets/ e, numa página, ![Legenda](assets/figura.svg)
  (a partir de uma subpasta: ../assets/figura.svg).
- Cartão da página inicial: edite a front matter `topico:` acima.
-->
