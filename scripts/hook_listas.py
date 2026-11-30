"""
Hook do MkDocs: aceita recuo de 2 (ou 3) espaços em sub-itens de lista e no corpo de
caixas (`!!! note`, `??? tip`, `???+ info`) e abas (`=== "Aba"`), que o Python-Markdown
só reconhece com 4.

O Python-Markdown (usado pelo MkDocs) só reconhece um sub-item quando ele está recuado
4 espaços em relação ao item-pai; com 2 espaços (o padrão de muitos editores, como o
Obsidian e o VS Code), o sub-item vira parte do texto do item de cima. Este hook,
antes da conversão, re-recua para 4 espaços todo sub-item que esteja recuado menos que
isso (e as linhas de continuação dele). Listas que já usam 4 espaços não mudam.

    - Item                      - Item
      - Sub-item       →            - Sub-item
        - Sub-sub-item                  - Sub-sub-item
"""
from __future__ import annotations

import re

ITEM = re.compile(r"^( *)(?:[-*+]|\d+[.)])(?: +|$)")
CERCA = re.compile(r"^ *(```|~~~)")


def _recuo(linha: str) -> int:
    return len(linha) - len(linha.lstrip(" "))


def normalizar(markdown: str) -> str:
    saida: list[str] = []
    pilha: list[tuple[int, int]] = []   # (recuo original, recuo novo) de cada nível aberto
    cerca: str | None = None             # delimitador do bloco de código aberto
    desloc_cerca = 0
    anterior_vazia = False

    for linha in markdown.split("\n"):
        if cerca is not None:            # dentro de bloco de código: só acompanha o item
            if desloc_cerca > 0 and linha.strip():
                linha = " " * desloc_cerca + linha
            if linha.strip().startswith(cerca):
                cerca = None
            saida.append(linha)
            continue

        if not linha.strip():
            saida.append(linha)
            anterior_vazia = True
            continue

        recuo = _recuo(linha)
        if ITEM.match(linha):
            while pilha and recuo <= pilha[-1][0]:
                pilha.pop()
            if pilha:
                pai_orig, pai_novo = pilha[-1]
                novo = pai_novo + 4 if recuo - pai_orig < 4 else recuo + (pai_novo - pai_orig)
            else:
                novo = recuo
            pilha.append((recuo, novo))
            desloc = novo - recuo
        elif pilha and recuo > pilha[-1][0]:
            desloc = pilha[-1][1] - pilha[-1][0]         # continuação do item
        else:
            if anterior_vazia:
                pilha.clear()                             # a lista terminou
            desloc = 0

        if desloc > 0:
            linha = " " * desloc + linha
        m = CERCA.match(linha)
        if m:
            cerca, desloc_cerca = m.group(1), desloc
        saida.append(linha)
        anterior_vazia = False

    return "\n".join(saida)


BLOCO = re.compile(r"^( *)(?:!!!|\?\?\?\+?|===)[ \t]")   # caixas (!!!, ???, ???+) e abas (===)


def normalizar_blocos(markdown: str) -> str:
    """Re-recua para 4 espaços o corpo de caixas e abas escrito com 1 a 3 espaços."""
    saida: list[str] = []
    # cada nível: [recuo orig. do cabeçalho, recuo novo do cabeçalho, recuo orig. do corpo, desloc.]
    pilha: list[list] = []
    cerca: str | None = None
    desloc_cerca = 0

    for linha in markdown.split("\n"):
        if cerca is not None:
            if desloc_cerca > 0 and linha.strip():
                linha = " " * desloc_cerca + linha
            if linha.strip().startswith(cerca):
                cerca = None
            saida.append(linha)
            continue
        if not linha.strip():
            saida.append(linha)
            continue

        recuo = _recuo(linha)
        while pilha and (recuo < pilha[-1][2] if pilha[-1][2] is not None else recuo <= pilha[-1][0]):
            pilha.pop()
        if pilha and pilha[-1][2] is None:            # primeira linha do corpo
            cab_orig, cab_novo = pilha[-1][0], pilha[-1][1]
            pilha[-1][2] = recuo
            pilha[-1][3] = cab_novo + 4 - recuo if recuo - cab_orig < 4 else cab_novo - cab_orig
        desloc = pilha[-1][3] if pilha else 0

        if BLOCO.match(linha):
            pilha.append([recuo, recuo + desloc, None, 0])
        if desloc > 0:
            linha = " " * desloc + linha
        m = CERCA.match(linha)
        if m:
            cerca, desloc_cerca = m.group(1), desloc
        saida.append(linha)

    return "\n".join(saida)


def on_page_markdown(markdown, page, config, files):
    return normalizar(normalizar_blocos(markdown))
