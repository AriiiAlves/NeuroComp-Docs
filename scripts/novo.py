#!/usr/bin/env python3
"""Cria tópicos e páginas do NeuroComp Docs (só usa a biblioteca padrão).

Novo TÓPICO (pasta docs/<slug>/, index.md com o cartão da página inicial e
entrada de primeiro nível no `nav:` do mkdocs.yml):

    python scripts/novo.py topico ml "Aprendizado de máquina" \\
        --descricao "Notas sobre modelos para dados neurais." --icone material/robot

Nova PÁGINA dentro de um tópico (arquivo .md + entrada no fim do tópico no `nav:`):

    python scripts/novo.py pagina ml "Validação cruzada"

Atalhos no Makefile: `make novo-topico` e `make nova-pagina` (veja `make help`).
Depois, rode `make serve` para ver o resultado. O script só ACRESCENTA conteúdo:
nunca sobrescreve arquivos existentes.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
MKDOCS = RAIZ / "mkdocs.yml"
MARCADOR = "# ── NOVOS TÓPICOS"
ICONES = "https://squidfunk.github.io/mkdocs-material/reference/icons-emojis/"


def erro(msg: str) -> None:
    sys.exit(f"Erro: {msg}")


def slugificar(texto: str) -> str:
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def yaml_str(texto: str) -> str:
    """String YAML entre aspas duplas (JSON é YAML válido)."""
    return json.dumps(texto, ensure_ascii=False)


def ler_mkdocs() -> list[str]:
    return MKDOCS.read_text(encoding="utf-8").split("\n")


def gravar_mkdocs(linhas: list[str]) -> None:
    MKDOCS.write_text("\n".join(linhas), encoding="utf-8")


# --------------------------------------------------------------------- tópico
MODELO_TOPICO = """\
---
# Cartão deste tópico na página inicial (lido por scripts/hook_topicos.py).
topico:
  descricao: {descricao}
  icone: {icone}
{cor}  status: em construção      # apague esta linha quando o tópico estiver pronto
---

# {titulo}

Escreva aqui a introdução do tópico: o que ele cobre, para quem é e por onde começar.

<!--
COMO ESTE TÓPICO ESTÁ ORGANIZADO (este comentário não aparece no site)

- Páginas: arquivos .md nesta pasta (docs/{slug}/). Para criar uma página já
  registrada no menu:  make nova-pagina TOPICO={slug} TITULO="Título da página"
- Subseções: crie subpastas (docs/{slug}/<subsecao>/index.md + páginas) e
  agrupe-as no `nav:` do mkdocs.yml:
      - {titulo_yaml}:
          - {slug}/index.md
          - Minha subseção:
              - {slug}/minha-subsecao/index.md
              - Página: {slug}/minha-subsecao/pagina.md
- Figuras e dados: docs/{slug}/assets/ e, numa página, ![Legenda](assets/figura.svg)
  (a partir de uma subpasta: ../assets/figura.svg).
- Cartão da página inicial: edite a front matter `topico:` acima.
-->
"""


def cmd_topico(a: argparse.Namespace) -> None:
    slug = a.slug
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        erro(f"slug '{slug}' inválido: use minúsculas, números e hífens (ex.: aprendizado-de-maquina).")
    if slug in {"assets", "search"}:
        erro(f"'{slug}' é reservado pelo site; escolha outro slug.")
    pasta = DOCS / slug
    if pasta.exists():
        erro(f"docs/{slug}/ já existe.")

    linhas = ler_mkdocs()
    if any(re.search(rf"[\s:-]{re.escape(slug)}/index\.md\s*$", l) for l in linhas):
        erro(f"o nav: já tem uma entrada para {slug}/index.md.")
    try:
        i = next(i for i, l in enumerate(linhas) if l.strip().startswith(MARCADOR))
    except StopIteration:
        erro(f"marcador '{MARCADOR}' não encontrado no nav: do mkdocs.yml.")

    icone = a.icone.removesuffix(".svg")
    material_icones = _pasta_icones()
    if material_icones and not (material_icones / f"{icone}.svg").is_file():
        erro(f"ícone '{icone}' não existe. Veja a lista em {ICONES}")

    pasta.mkdir(parents=True)
    (pasta / "index.md").write_text(MODELO_TOPICO.format(
        titulo=a.titulo,
        titulo_yaml=yaml_str(a.titulo),
        slug=slug,
        descricao=yaml_str(a.descricao),
        icone=icone,
        cor=f"  cor: {yaml_str(a.cor)}\n" if a.cor else "",
    ), encoding="utf-8")

    bloco = [
        f"  # ── Tópico: {a.titulo} (docs/{slug}/) " + "─" * max(3, 50 - len(a.titulo) - len(slug)),
        f"  - {yaml_str(a.titulo)}:",
        f"      - {slug}/index.md",
        "",
    ]
    linhas[i:i] = bloco
    gravar_mkdocs(linhas)

    print(f"✓ criado docs/{slug}/index.md")
    print(f"✓ tópico '{a.titulo}' adicionado ao nav: do mkdocs.yml (antes do marcador)")
    print("  Próximos passos:")
    print(f"   - edite docs/{slug}/index.md (descrição do cartão e introdução)")
    print(f"   - crie páginas: make nova-pagina TOPICO={slug} TITULO=\"...\"")
    print("   - veja o resultado: make serve")


def _pasta_icones() -> Path | None:
    try:
        import material  # type: ignore
    except ImportError:
        return None   # sem o Material instalado não dá para validar; o build validará
    return Path(material.__file__).parent / "templates" / ".icons"


# --------------------------------------------------------------------- página
MODELO_PAGINA = """\
# {titulo}

Escreva aqui.

<!--
Dicas (este comentário não aparece no site):
- Caixas:   !!! note "Título"   (também tip, warning, abstract, example)
- Equações: \\( inline \\) e \\[ bloco \\]
- Código:   blocos ```python ... ``` ganham botão de copiar
- Figuras:  ![Legenda]({assets}assets/figura.svg)
- Termine com "## Referências" (lista numerada; inclua o DOI quando houver).
-->
"""


def cmd_pagina(a: argparse.Namespace) -> None:
    topico = a.topico.strip("/")
    if not (DOCS / topico / "index.md").is_file():
        erro(f"docs/{topico}/index.md não existe. Crie o tópico antes: make novo-topico SLUG={topico} TITULO=\"...\"")
    nome = (a.arquivo or slugificar(a.titulo)).removesuffix(".md")
    if not nome:
        erro("não foi possível gerar um nome de arquivo; informe --arquivo.")
    rel = f"{topico}/{nome}.md"
    arquivo = DOCS / rel
    if arquivo.exists():
        erro(f"docs/{rel} já existe.")

    linhas = ler_mkdocs()
    # Procura a entrada de primeiro nível do tópico (linha "- <topico>/index.md" logo abaixo dele)
    idx = next((i for i, l in enumerate(linhas) if l.strip() == f"- {topico}/index.md"), None)
    if idx is None:
        erro(f"não achei '- {topico}/index.md' no nav: do mkdocs.yml. Adicione a página ao nav: manualmente.")
    recuo = len(linhas[idx]) - len(linhas[idx].lstrip())
    fim = idx + 1
    while fim < len(linhas):
        l = linhas[fim]
        if not l.strip() or (len(l) - len(l.lstrip())) < recuo:
            break
        fim += 1
    linhas.insert(fim, " " * recuo + f"- {yaml_str(a.titulo)}: {rel}")

    arquivo.parent.mkdir(parents=True, exist_ok=True)
    profundidade = len(Path(rel).parts) - 2
    arquivo.write_text(MODELO_PAGINA.format(titulo=a.titulo, assets="../" * profundidade), encoding="utf-8")
    gravar_mkdocs(linhas)
    print(f"✓ criado docs/{rel}")
    print(f"✓ adicionado ao fim do tópico '{topico}' no nav: (mova a linha para reordenar)")


# ----------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("topico", help="cria um novo tópico")
    t.add_argument("slug", help="nome da pasta/URL, ex.: aprendizado-de-maquina")
    t.add_argument("titulo", help='título exibido, ex.: "Aprendizado de máquina"')
    t.add_argument("--descricao", default="Descreva este tópico em uma ou duas frases.",
                   help="texto do cartão na página inicial")
    t.add_argument("--icone", default="material/book-open-page-variant",
                   help=f"ícone do Material (lista: {ICONES})")
    t.add_argument("--cor", default=None, help='cor de destaque do cartão, ex.: "#26a69a"')
    t.set_defaults(func=cmd_topico)

    p = sub.add_parser("pagina", help="cria uma página dentro de um tópico")
    p.add_argument("topico", help="slug do tópico (pasta em docs/), ex.: eeg")
    p.add_argument("titulo", help="título da página")
    p.add_argument("--arquivo", default=None, help="nome do arquivo (padrão: gerado do título)")
    p.set_defaults(func=cmd_pagina)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
