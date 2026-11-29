"""Hook do MkDocs: selos de autoria, "AI Generated" e "Hand-Written".

Servem para quem consulta o site (pesquisadores, sobretudo) saber como cada
conteúdo foi escrito. A marcação fica na front matter, em dois níveis:

    # Tópico (docs/<topico>/index.md): o selo aparece SÓ no cartão da página
    # inicial (as páginas do tópico não o repetem, para não poluir).
    ---
    topic:
      description: ...
      ai: true                                   # selo "AI Generated"
      ai_note: Gerado com o Claude Opus 5.5.     # opcional (aparece na dica do cartão)
      # ou
      handwritten: true                          # selo "Hand-Written"
      handwritten_note: Escrito por mim.         # opcional
    ---

    # Página: o selo aparece logo abaixo do título, só nas páginas que o declaram.
    ---
    handwritten: true                  # ou ai: true; as duas juntas mostram os dois selos
    handwritten_note: Escrito por mim. # opcional, mostrada ao lado do selo
    ---

Os cartões são montados por scripts/hook_topicos.py com as funções `selos()` e
`selo_html()` daqui. Estilos em docs/assets/css/extra.css (classes nc-autoria e
nc-selo*).
"""

from __future__ import annotations

import html
import re
from functools import lru_cache
from pathlib import Path

import material

_ICONES = Path(material.__file__).parent / "templates" / ".icons" / "material"

# tipo: (chave da front matter, texto do selo, ícone do Material, explicação na dica)
SELOS = {
    "ia": ("ai", "AI Generated", "robot-outline",
           "Conteúdo gerado por inteligência artificial. Confira as referências originais "
           "antes de citar ou usar estas informações."),
    "manual": ("handwritten", "Hand-Written", "fountain-pen-tip",
               "Conteúdo de autoria própria, escrito sem geração por inteligência artificial."),
}


@lru_cache(maxsize=None)
def icone(nome: str) -> str:
    return (_ICONES / f"{nome}.svg").read_text()


def selos(meta: dict) -> list[tuple[str, str]]:
    """(tipo, nota) de cada selo declarado em `meta` (front matter da página ou bloco `topic:`)."""
    return [(tipo, str(meta.get(f"{chave}_note") or ""))
            for tipo, (chave, *_resto) in SELOS.items() if meta.get(chave)]


def selo_html(tipo: str, nota: str = "", classe: str = "nc-selo") -> str:
    """Um selo (span). `classe` base: nc-selo nas páginas, nc-cartao__selo nos cartões."""
    _, texto, nome_icone, explicacao = SELOS[tipo]
    dica = html.escape(explicacao + (f" {nota}" if nota else ""), quote=True)
    return (f'<span class="{classe} nc-selo--{tipo}" title="{dica}" aria-label="{dica}">'
            f'<span class="nc-selo__icone" aria-hidden="true">{icone(nome_icone)}</span>{texto}</span>')


def bloco_html(lista: list[tuple[str, str]]) -> str:
    partes = []
    for tipo, nota in lista:
        partes.append(selo_html(tipo, nota))
        if nota:
            partes.append(f'<span class="nc-selo__nota">{html.escape(nota)}</span>')
    return f'<div class="nc-autoria" translate="no">{"".join(partes)}</div>'


def on_page_content(conteudo, page, config, files):
    # Só o que a própria página declara; o selo do tópico fica no cartão da página inicial.
    lista = selos(page.meta)
    if not lista:
        return conteudo
    bloco = bloco_html(lista)
    fim_h1 = re.search(r"</h1>", conteudo)
    if fim_h1:
        return conteudo[:fim_h1.end()] + bloco + conteudo[fim_h1.end():]
    return bloco + conteudo
