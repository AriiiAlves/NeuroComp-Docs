"""Hook do MkDocs: selo "AI Generated" em páginas e tópicos gerados por IA.

Serve para quem consulta o site (pesquisadores, sobretudo) saber como cada
conteúdo foi escrito. A marcação fica na front matter:

    # Num tópico inteiro (docs/<topico>/index.md): o cartão da página inicial
    # ganha o selo e TODAS as páginas do tópico o herdam.
    ---
    topico:
      descricao: ...
      ia: true
      ia_nota: Gerado com o Claude; revisado pela autora.   # opcional
    ---

    # Numa página isolada (vale só para ela; tem prioridade sobre o tópico):
    ---
    ia: true                       # mostra o selo
    ia_nota: Rascunho gerado por IA.   # opcional
    ---

    # Para tirar o selo de uma página num tópico marcado (ex.: texto escrito à mão):
    ---
    ia: false
    ---

O selo é inserido logo depois do título (<h1>) da página. Os cartões da página
inicial são montados por scripts/hook_topicos.py, que lê as mesmas chaves.
Estilos em docs/assets/css/extra.css (classes nc-ia*).
"""

from __future__ import annotations

import html
import re
from functools import lru_cache
from pathlib import Path

import material
from mkdocs.utils.meta import get_data

_ICONE = (Path(material.__file__).parent / "templates" / ".icons" / "material" / "robot-outline.svg").read_text()
_EXPLICACAO = ("Conteúdo gerado por inteligência artificial. Confira as referências originais "
               "antes de citar ou usar estas informações.")


@lru_cache(maxsize=None)
def _meta_topico(docs_dir: str, topico: str) -> dict:
    """Bloco `topico:` da front matter de docs/<topico>/index.md ({} se não houver)."""
    indice = Path(docs_dir) / topico / "index.md"
    if not indice.is_file():
        return {}
    _, meta = get_data(indice.read_text(encoding="utf-8"))
    bloco = meta.get("topico")
    return bloco if isinstance(bloco, dict) else {}


def estado_ia(meta_pagina: dict, meta_topico: dict) -> tuple[bool, str]:
    """(gerado por IA?, nota). A página tem prioridade sobre o tópico."""
    if "ia" in meta_pagina:
        return bool(meta_pagina["ia"]), str(meta_pagina.get("ia_nota") or meta_topico.get("ia_nota") or "")
    return bool(meta_topico.get("ia")), str(meta_topico.get("ia_nota") or "")


def selo_html(nota: str = "", classe: str = "nc-ia") -> str:
    dica = html.escape(_EXPLICACAO + (f" {nota}" if nota else ""), quote=True)
    nota_html = f'<span class="nc-ia__nota">{html.escape(nota)}</span>' if nota else ""
    return (f'<div class="{classe}" translate="no">'
            f'<span class="nc-ia__selo" title="{dica}" aria-label="{dica}">'
            f'<span class="nc-ia__icone" aria-hidden="true">{_ICONE}</span>AI Generated</span>'
            f"{nota_html}</div>")


def on_page_content(conteudo, page, config, files):
    partes = page.file.src_uri.split("/")
    meta_topico = _meta_topico(config["docs_dir"], partes[0]) if len(partes) > 1 else {}
    gerado, nota = estado_ia(page.meta, meta_topico)
    if not gerado:
        return conteudo
    selo = selo_html(nota)
    fim_h1 = re.search(r"</h1>", conteudo)
    if fim_h1:
        return conteudo[:fim_h1.end()] + selo + conteudo[fim_h1.end():]
    return selo + conteudo
