#!/usr/bin/env python3
"""Cria e exclui tópicos e páginas do NeuroComp Docs (só usa a biblioteca padrão).

CRIAR
  Tópico (pasta docs/<slug>/, index.md com o cartão da página inicial e entrada
  de primeiro nível no `nav:` do mkdocs.yml):
      python scripts/conteudo.py topic ml "Aprendizado de máquina" \\
          --description "Notas sobre modelos para dados neurais." --icon material/robot
  Página (arquivo .md + entrada no fim do tópico no `nav:`):
      python scripts/conteudo.py page ml "Validação cruzada"

EXCLUIR (pede confirmação; use --yes para pular)
      python scripts/conteudo.py delete-topic ml
      python scripts/conteudo.py delete-page ml/validacao-cruzada.md
  Nada é apagado de vez: os arquivos vão para .lixeira/<data-hora>/, junto com
  uma cópia do mkdocs.yml anterior. Para desfazer, copie-os de volta.

Atalhos no Makefile: make new-topic | new-page | delete-topic | delete-page
(veja `make help`). Depois, rode `make build` para conferir links quebrados.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
MKDOCS = RAIZ / "mkdocs.yml"
LIXEIRA = RAIZ / ".lixeira"
MARCADOR = "# ── NEW TOPICS"
ICONES = "https://squidfunk.github.io/mkdocs-material/reference/icons-emojis/"
LINK_MD = re.compile(r"\]\(\s*<?([^)\s>#]+?\.md)>?(?:#[^)]*)?\s*\)")


def erro(msg: str) -> None:
    sys.exit(f"Erro: {msg}")


def slugificar(texto: str) -> str:
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def yaml_str(texto: str) -> str:
    """String YAML entre aspas duplas (JSON é YAML válido)."""
    return json.dumps(texto, ensure_ascii=False)


def recuo(linha: str) -> int:
    return len(linha) - len(linha.lstrip())


def ler_mkdocs() -> list[str]:
    return MKDOCS.read_text(encoding="utf-8").split("\n")


def gravar_mkdocs(linhas: list[str]) -> None:
    MKDOCS.write_text("\n".join(linhas), encoding="utf-8")


def fim_do_bloco(linhas: list[str], i: int) -> int:
    """Índice logo após o bloco que começa em i (linhas com recuo >= o de i)."""
    r = recuo(linhas[i])
    fim = i + 1
    while fim < len(linhas) and linhas[fim].strip() and recuo(linhas[fim]) >= r:
        fim += 1
    return fim


# ===================================================================== criar
MODELO_TOPICO = """\
---
# Cartão deste tópico na página inicial (lido por scripts/hook_topicos.py).
topic:
  description: {description}
  icon: {icon}
{color}  status: em construção      # apague esta linha quando o tópico estiver pronto
  # ai: true                  # descomente se o tópico foi gerado por IA: selo "AI Generated" no cartão
  # handwritten: true         # ou, se você o escreveu: selo "Hand-Written" no cartão
---

# {titulo}

Escreva aqui a introdução do tópico: o que ele cobre, para quem é e por onde começar.

<!--
COMO ESTE TÓPICO ESTÁ ORGANIZADO (este comentário não aparece no site)

- Páginas: arquivos .md nesta pasta (docs/{slug}/). Para criar uma página já
  registrada no menu:  make new-page TOPIC={slug} TITLE="Título da página"
- Subseções: crie subpastas (docs/{slug}/<subsecao>/index.md + páginas) e
  agrupe-as no `nav:` do mkdocs.yml:
      - {titulo_yaml}:
          - {slug}/index.md
          - Minha subseção:
              - {slug}/minha-subsecao/index.md
              - Página: {slug}/minha-subsecao/pagina.md
- Figuras e dados: docs/{slug}/assets/ e, numa página, ![Legenda](assets/figura.svg)
  (a partir de uma subpasta: ../assets/figura.svg).
- Cartão da página inicial: edite a front matter `topic:` acima.
-->
"""


def cmd_topic(a: argparse.Namespace) -> None:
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

    icone = a.icon.removesuffix(".svg")
    material_icones = _pasta_icones()
    if material_icones and not (material_icones / f"{icone}.svg").is_file():
        erro(f"ícone '{icone}' não existe. Veja a lista em {ICONES}")

    pasta.mkdir(parents=True)
    (pasta / "index.md").write_text(MODELO_TOPICO.format(
        titulo=a.title,
        titulo_yaml=yaml_str(a.title),
        slug=slug,
        description=yaml_str(a.description),
        icon=icone,
        color=f"  color: {yaml_str(a.color)}\n" if a.color else "",
    ), encoding="utf-8")

    bloco = [
        f"  # ── Topic: {a.title} (docs/{slug}/) " + "─" * max(3, 50 - len(a.title) - len(slug)),
        f"  - {yaml_str(a.title)}:",
        f"      - {slug}/index.md",
        "",
    ]
    linhas[i:i] = bloco
    gravar_mkdocs(linhas)

    print(f"✓ criado docs/{slug}/index.md")
    print(f"✓ tópico '{a.title}' adicionado ao nav: do mkdocs.yml (antes do marcador)")
    print("  Próximos passos:")
    print(f"   - edite docs/{slug}/index.md (descrição do cartão e introdução)")
    print(f"   - crie páginas: make new-page TOPIC={slug} TITLE=\"...\"")
    print("   - veja o resultado: make serve")


def _pasta_icones() -> Path | None:
    try:
        import material  # type: ignore
    except ImportError:
        return None   # sem o Material instalado não dá para validar; o build validará
    return Path(material.__file__).parent / "templates" / ".icons"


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
- Selo de autoria: comece o arquivo com a front matter
      ---
      ai: true          # "AI Generated"   (ou)   handwritten: true   # "Hand-Written"
      ---
  O selo aparece abaixo do título só nesta página (o selo do tópico fica apenas no cartão).
-->
"""


def cmd_page(a: argparse.Namespace) -> None:
    topico = a.topic.strip("/")
    if not (DOCS / topico / "index.md").is_file():
        erro(f"docs/{topico}/index.md não existe. Crie o tópico antes: make new-topic SLUG={topico} TITLE=\"...\"")
    nome = (a.file or slugificar(a.title)).removesuffix(".md")
    if not nome:
        erro("não foi possível gerar um nome de arquivo; informe --file (no make: FILE=...).")
    rel = f"{topico}/{nome}.md"
    arquivo = DOCS / rel
    if arquivo.exists():
        erro(f"docs/{rel} já existe.")

    linhas = ler_mkdocs()
    idx = next((i for i, l in enumerate(linhas) if l.strip() == f"- {topico}/index.md"), None)
    if idx is None:
        erro(f"não achei '- {topico}/index.md' no nav: do mkdocs.yml. Adicione a página ao nav: manualmente.")
    linhas.insert(fim_do_bloco(linhas, idx), " " * recuo(linhas[idx]) + f"- {yaml_str(a.title)}: {rel}")

    arquivo.parent.mkdir(parents=True, exist_ok=True)
    profundidade = len(Path(rel).parts) - 2
    arquivo.write_text(MODELO_PAGINA.format(titulo=a.title, assets="../" * profundidade), encoding="utf-8")
    gravar_mkdocs(linhas)
    print(f"✓ criado docs/{rel}")
    print(f"✓ adicionado ao fim do tópico '{topico}' no nav: (mova a linha para reordenar)")


# =================================================================== excluir
def confirmar(pergunta: str, esperado: str, sim: bool) -> None:
    if sim:  # --yes
        return
    if not sys.stdin.isatty():
        erro("confirmação necessária. Rode de um terminal ou passe --yes (no make: CONFIRM=yes).")
    resposta = input(f"{pergunta}\nDigite '{esperado}' para confirmar: ").strip()
    if resposta != esperado:
        sys.exit("Cancelado: nada foi alterado.")


def links_quebrados(removidos: list[Path], pasta: Path | None = None) -> list[str]:
    """Páginas que continuam no site e têm links para o que será removido."""
    alvos = {p.resolve() for p in removidos}
    pasta = pasta.resolve() if pasta else None
    achados = []
    for md in sorted(DOCS.rglob("*.md")):
        md_r = md.resolve()
        if md_r in alvos or (pasta and pasta in md_r.parents) or "_gerado" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8")
        for destino in LINK_MD.findall(texto):
            if "://" in destino:
                continue
            alvo = (md.parent / destino).resolve()
            if alvo in alvos or (pasta and pasta in alvo.parents):
                achados.append(f"docs/{md.relative_to(DOCS).as_posix()} → {destino}")
    return sorted(set(achados))


def para_lixeira(caminhos: list[Path]) -> Path:
    base = LIXEIRA / datetime.now().strftime("%Y-%m-%d_%H%M%S")
    destino, n = base, 1
    while destino.exists():          # duas exclusões no mesmo segundo
        n += 1
        destino = base.with_name(f"{base.name}-{n}")
    destino.mkdir(parents=True)
    shutil.copy2(MKDOCS, destino / "mkdocs.yml")
    for c in caminhos:
        alvo = destino / c.relative_to(RAIZ)
        alvo.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(c), str(alvo))
    return destino


def avisar_links(links: list[str]) -> None:
    if links:
        print(f"\n⚠ {len(links)} link(s) em outras páginas apontam para o conteúdo excluído:")
        for l in links[:20]:
            print(f"   - {l}")
        if len(links) > 20:
            print(f"   … e mais {len(links) - 20}")
        print("  Corrija-os (o `make build` falha enquanto existirem).")


def cmd_delete_topic(a: argparse.Namespace) -> None:
    slug = a.slug.strip("/")
    pasta = DOCS / slug
    if not slug or "/" in slug or not (pasta / "index.md").is_file():
        erro(f"docs/{slug}/index.md não existe: '{slug}' não é um tópico.")

    linhas = ler_mkdocs()
    idx = next((i for i, l in enumerate(linhas) if l.strip() == f"- {slug}/index.md"), None)
    if idx is None or idx == 0:
        erro(f"não achei '- {slug}/index.md' no nav: do mkdocs.yml.")
    cab = idx - 1
    if not (linhas[cab].strip().startswith("- ") and linhas[cab].rstrip().endswith(":") and recuo(linhas[cab]) == 2):
        erro(f"'{slug}/index.md' não está logo abaixo de uma entrada de primeiro nível do nav:; edite o mkdocs.yml à mão.")
    titulo = linhas[cab].strip()[2:-1].strip().strip('"')
    ini = cab
    if cab > 0 and linhas[cab - 1].strip().startswith(("# ── Topic:", "# ── Tópico:")) and f"(docs/{slug}/)" in linhas[cab - 1]:
        ini = cab - 1
    fim = fim_do_bloco(linhas, idx)

    paginas = sorted(pasta.rglob("*.md"))
    links = links_quebrados([], pasta)
    print(f"Tópico: {titulo} (docs/{slug}/)")
    print(f"  {len(paginas)} página(s) .md, {sum(1 for p in pasta.rglob('*') if p.is_file())} arquivo(s) no total")
    print(f"  {fim - cab} linha(s) do nav: serão removidas")
    if slug == "eeg":
        print("  ⚠ Os scripts gerar_*.py, testar_codigo.py e alvos do Makefile do guia de EEG apontam para docs/eeg/.")
    confirmar("Excluir este tópico?", slug, a.yes)

    del linhas[ini:fim]
    # evita duas linhas em branco seguidas onde o bloco estava
    if 0 < ini < len(linhas) and not linhas[ini].strip() and not linhas[ini - 1].strip():
        del linhas[ini]
    destino = para_lixeira([pasta])
    gravar_mkdocs(linhas)
    print(f"✓ tópico '{titulo}' removido do nav: e da página inicial")
    print(f"✓ arquivos movidos para {destino.relative_to(RAIZ)}/ (com o mkdocs.yml anterior)")
    avisar_links(links)


def cmd_delete_page(a: argparse.Namespace) -> None:
    rel = a.page.strip().removeprefix("docs/").strip("/")
    if not rel.endswith(".md"):
        rel += ".md"
    arquivo = DOCS / rel
    if not arquivo.is_file():
        erro(f"docs/{rel} não existe. Informe o caminho a partir de docs/, ex.: ml/validacao-cruzada.md")
    partes = Path(rel).parts
    if len(partes) == 1:
        erro("a página inicial e arquivos soltos em docs/ não podem ser excluídos por este comando.")
    if len(partes) == 2 and partes[1] == "index.md":
        erro(f"'{rel}' é a página de entrada do tópico. Para excluir o tópico inteiro: make delete-topic SLUG={partes[0]}")
    if partes[-1] == "index.md":
        erro(f"'{rel}' é o índice de uma subseção; exclua as páginas dela e ajuste o nav: à mão.")

    linhas = ler_mkdocs()
    entrada = re.compile(rf"^\s*- (?:.+:\s+)?{re.escape(rel)}\s*$")
    nav = [i for i, l in enumerate(linhas) if entrada.match(l)]
    links = links_quebrados([arquivo])
    print(f"Página: docs/{rel}")
    print(f"  {len(nav)} entrada(s) no nav:" + ("" if nav else " (a página não estava no menu)"))
    confirmar("Excluir esta página?", Path(rel).stem, a.yes)

    for i in reversed(nav):
        del linhas[i]
    destino = para_lixeira([arquivo])
    gravar_mkdocs(linhas)
    print(f"✓ página removida{' do nav: e' if nav else ''} de docs/")
    print(f"✓ arquivo movido para {destino.relative_to(RAIZ)}/ (com o mkdocs.yml anterior)")
    if partes[0] == "eeg":
        print("  Dica: rode `make bibliography` para atualizar a bibliografia do guia de EEG.")
    avisar_links(links)


# ====================================================================== main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("topic", help="cria um novo tópico")
    t.add_argument("slug", help="nome da pasta/URL, ex.: aprendizado-de-maquina")
    t.add_argument("title", help='título exibido, ex.: "Aprendizado de máquina"')
    t.add_argument("--description", default="Descreva este tópico em uma ou duas frases.",
                   help="texto do cartão na página inicial")
    t.add_argument("--icon", default="material/book-open-page-variant",
                   help=f"ícone do Material (lista: {ICONES})")
    t.add_argument("--color", default=None, help='cor de destaque do cartão, ex.: "#26a69a"')
    t.set_defaults(func=cmd_topic)

    p = sub.add_parser("page", help="cria uma página dentro de um tópico")
    p.add_argument("topic", help="slug do tópico (pasta em docs/), ex.: eeg")
    p.add_argument("title", help="título da página")
    p.add_argument("--file", default=None, help="nome do arquivo (padrão: gerado do título)")
    p.set_defaults(func=cmd_page)

    et = sub.add_parser("delete-topic", help="exclui um tópico inteiro (vai para .lixeira/)")
    et.add_argument("slug", help="slug do tópico (pasta em docs/)")
    et.add_argument("--yes", action="store_true", help="não pedir confirmação")
    et.set_defaults(func=cmd_delete_topic)

    ep = sub.add_parser("delete-page", help="exclui uma página (vai para .lixeira/)")
    ep.add_argument("page", help="caminho a partir de docs/, ex.: ml/validacao-cruzada.md")
    ep.add_argument("--yes", action="store_true", help="não pedir confirmação")
    ep.set_defaults(func=cmd_delete_page)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
