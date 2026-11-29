#!/usr/bin/env python
"""
Gera docs/eeg/referencias/bibliografia.md a partir das seções "## Referências" de
todas as páginas do Guia Técnico em EEG (docs/eeg/).

- Deduplica por DOI (quando houver) ou pelo texto normalizado da referência.
- Ordena alfabeticamente pelo primeiro autor.
- Indica em quais páginas cada referência é citada (com links).

Uso:
    python scripts/gerar_bibliografia.py

Rode novamente sempre que adicionar ou alterar referências em qualquer página.
"""
from __future__ import annotations

import re
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs" / "eeg"   # tópico cuja bibliografia é consolidada
SAIDA = DOCS / "referencias" / "bibliografia.md"
IGNORAR = {SAIDA, DOCS / "referencias" / "index.md"}

ITEM = re.compile(r"^\d+\.\s+(.*)$")
SECAO = re.compile(r"^##[ \t]+Referências[ \t]*$", re.M)
DOI = re.compile(r"doi:(10\.[^\s\]]+)", re.I)


def titulo_da_pagina(md: Path, texto: str) -> str:
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)   # ignora a front matter YAML
    m = re.search(r"^#\s+(.+)$", texto, re.M)
    return m.group(1).strip() if m else md.stem


def chave(ref: str) -> str:
    m = DOI.search(ref)
    if m:
        return "doi:" + m.group(1).lower().rstrip(".")
    base = unicodedata.normalize("NFKD", ref).encode("ascii", "ignore").decode().lower()
    base = re.sub(r"\[.*?\]\(.*?\)", "", base)
    return re.sub(r"[^a-z0-9]+", " ", base).strip()[:160]


def ordenacao(ref: str) -> str:
    texto = re.sub(r"[*_`\[\]]", "", ref)
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()


def main() -> None:
    refs: dict[str, str] = {}
    paginas: dict[str, set[tuple[str, str]]] = defaultdict(set)
    n_paginas = 0
    for md in sorted(DOCS.rglob("*.md")):
        if md in IGNORAR or "_gerado" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8")
        # Só o título de seção de verdade (linha inteira "## Referências"); menções ao texto
        # "## Referências" no meio de um parágrafo ou de uma lista são ignoradas.
        titulos = list(SECAO.finditer(texto))
        if not titulos:
            continue
        n_paginas += 1
        secao = texto[titulos[-1].end():]
        secao = re.split(r"^#{1,2}\s", secao, maxsplit=1, flags=re.M)[0]
        titulo = titulo_da_pagina(md, texto)
        rel = md.relative_to(DOCS).as_posix()
        for linha in secao.splitlines():
            m = ITEM.match(linha.strip())
            if not m:
                continue
            ref = m.group(1).strip()
            k = chave(ref)
            if k not in refs or len(ref) > len(refs[k]):   # mantém a versão mais completa
                refs[k] = ref
            paginas[k].add((titulo, rel))

    linhas = [
        "<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_bibliografia.py — não edite à mão. -->",
        "",
        "# Bibliografia completa",
        "",
        '!!! abstract "Sobre esta página"',
        f"    Lista **consolidada e deduplicada** de todas as {len(refs)} referências citadas nas "
        f"{n_paginas} páginas do guia, em ordem alfabética, com links para as páginas que as citam. "
        "Gerada automaticamente a partir das seções *Referências* de cada página.",
        "",
    ]
    letra_atual = None
    for k in sorted(refs, key=lambda k: ordenacao(refs[k])):
        letra = ordenacao(refs[k])[:1].upper()
        if letra != letra_atual:
            linhas += ["", f"## {letra}", ""]
            letra_atual = letra
        citada = ", ".join(f"[{t}](../{r})" for t, r in sorted(paginas[k]))
        linhas.append(f"- {refs[k]}  ")
        linhas.append(f"  <small>Citada em: {citada}</small>")
    SAIDA.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"  ✓ {SAIDA.relative_to(RAIZ)}: {len(refs)} referências de {n_paginas} páginas")


if __name__ == "__main__":
    main()
