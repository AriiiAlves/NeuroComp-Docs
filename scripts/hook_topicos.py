"""Hook do MkDocs: monta a lista de TÓPICOS exibida em cartões na página inicial.

Um tópico é uma seção de primeiro nível do `nav:` (mkdocs.yml) cuja página
índice (docs/<topico>/index.md) tem, na front matter, a chave `topico:`:

    ---
    topico:
      descricao: Uma ou duas frases sobre o tópico.   # obrigatório
      icone: material/brain        # opcional; qualquer ícone do Material
      cor: "#3f51b5"               # opcional; cor de destaque do cartão
      status: em construção        # opcional; aparece como selo no cartão
      ia: true                     # opcional; selo "AI Generated" (ver scripts/hook_ia.py)
      manual: true                 # opcional; selo "Hand-Written" (autoria própria); só no cartão
    ---

O título do cartão é o título da seção no `nav:`; o número de páginas e a
lista de subseções são calculados automaticamente. A ordem dos cartões é a
ordem do `nav:`. Nada mais precisa ser editado para o cartão aparecer.

Registrado em `hooks:` no mkdocs.yml. O modelo overrides/home.html lê a
variável `topicos` definida aqui.
"""

from __future__ import annotations

import logging
from pathlib import Path

import material
from mkdocs.exceptions import PluginError
from mkdocs.structure.nav import Navigation, Section
from mkdocs.structure.pages import Page

import hook_ia  # selos de autoria (mesma regra das páginas)

log = logging.getLogger("mkdocs.hooks.topicos")

_ICONES = Path(material.__file__).parent / "templates" / ".icons"
_ICONE_PADRAO = "material/book-open-page-variant"

_nav: Navigation | None = None


def on_nav(nav, config, files):
    global _nav
    _nav = nav
    return nav


def _paginas(item) -> list[Page]:
    """Todas as páginas de uma seção (recursivo)."""
    if isinstance(item, Page):
        return [item]
    if isinstance(item, Section):
        return [p for filho in item.children for p in _paginas(filho)]
    return []


def _indice(secao: Section) -> Page | None:
    """Primeira página da seção, se for um index.md (navigation.indexes)."""
    for filho in secao.children:
        if isinstance(filho, Page):
            return filho if filho.file.src_uri.endswith("index.md") else None
        return None
    return None


def _topicos(nav: Navigation) -> list[dict]:
    topicos = []
    for item in nav.items:
        if not isinstance(item, Section):
            continue
        indice = _indice(item)
        if indice is None or not isinstance(indice.meta.get("topico"), dict):
            log.debug("Seção '%s' sem `topico:` no index.md; ignorada.", item.title)
            continue
        meta = indice.meta["topico"]
        origem = indice.file.src_uri

        if not meta.get("descricao"):
            raise PluginError(f"{origem}: a front matter `topico:` precisa de `descricao:`.")
        icone = str(meta.get("icone") or _ICONE_PADRAO).removesuffix(".svg")
        if not (_ICONES / f"{icone}.svg").is_file():
            raise PluginError(
                f"{origem}: ícone '{icone}' não existe. Use um nome como 'material/brain' "
                "(lista: https://squidfunk.github.io/mkdocs-material/reference/icons-emojis/)."
            )

        subsecoes = [f.title for f in item.children if isinstance(f, Section)]
        topicos.append({
            "titulo": item.title,
            "descricao": meta["descricao"],
            "icone": icone,
            "cor": meta.get("cor"),
            "status": meta.get("status"),
            "selos": [hook_ia.selo_html(tipo, nota, classe="nc-cartao__selo") for tipo, nota in hook_ia.selos(meta)],
            "url": indice.url,
            "n_paginas": len(_paginas(item)),
            "subsecoes": subsecoes,
        })
    return topicos


def on_env(env, config, files):
    # Neste ponto todas as páginas já foram lidas (front matter disponível).
    env.globals["topicos"] = _topicos(_nav) if _nav else []
    # Legenda dos selos de autoria, exibida abaixo dos cartões (textos de scripts/hook_ia.py)
    env.globals["selos_legenda"] = [
        {"selo": hook_ia.selo_html(tipo, classe="nc-cartao__selo"), "explicacao": explicacao}
        for tipo, (_chave, _texto, _icone, explicacao) in hook_ia.SELOS.items()
    ]
    if not env.globals["topicos"]:
        log.warning("Nenhum tópico encontrado: a página inicial ficará sem cartões.")
    return env
