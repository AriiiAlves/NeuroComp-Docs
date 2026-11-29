"""Transforma citações autor-ano do texto em links para o artigo citado.

Para cada página com uma seção `## Referências`, lê a lista numerada, extrai o
sobrenome do primeiro autor, o ano e o primeiro link (DOI ou URL) de cada item
e procura no texto citações como:

    (Saper et al., 2010)            → ([Saper et al., 2010](https://doi.org/...))
    (Goldman, 1943; Hodgkin & Katz, 1949)
    Murakami e Okada (2006)         → [Murakami e Okada (2006)](https://doi.org/...)
    Purdon et al. (2013, 2015)      → Purdon et al. ([2013](...), [2015](...))

Só vira link a citação que casa com exatamente um item da lista de referências
da mesma página; o resto fica como está e é listado no relatório. Código,
links existentes, títulos e a própria seção de referências não são alterados.
O script é idempotente: rodar de novo não duplica links.

Uso:
    .venv/bin/python scripts/linkar_citacoes.py            # aplica
    .venv/bin/python scripts/linkar_citacoes.py --verificar  # só relata
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
IGNORAR = ("_gerado", "referencias/bibliografia.md")

# Partículas no meio do nome ("Lopes da Silva") podem ser minúsculas. No início do nome,
# "de", "da", "do"... minúsculos são quase sempre preposições do português ("modelo de
# Izhikevich (2003)"), então só valem partículas maiúsculas ("De", "Van") ou van/von/der/den.
PARTICULA = r"(?:van|von|de|da|das|do|dos|der|den|del|di|du|le|la)"
PARTICULA_INICIAL = r"(?:Van|Von|De|Da|Der|Den|Del|Di|Du|Le|La|van|von|der|den)"
NOME = r"[A-ZÀ-Ý][\w'’\-]+"
AUTOR = rf"(?:(?:{PARTICULA_INICIAL}\s)*{NOME}(?:\s{PARTICULA}\s{NOME})*)"
AUTORES = rf"{AUTOR}(?:\s(?:et al\.|(?:&|e|and)\s{AUTOR}))?"
ANO = r"(?:19|20)\d\d[a-z]?"
ANOS = rf"{ANO}(?:,\s{ANO})*"
INICIAIS = r"[A-ZÀ-Ý\-]{1,4}|\d+(?:st|nd|rd|th)|Jr\.?|Sr\.?"
RE_NARRATIVA = re.compile(rf"(?<![\w\[])({AUTORES})\s\(({ANOS})\)")
RE_ITEM = re.compile(rf"(?<![\w\[])({AUTORES}),\s({ANOS})(?![\d\w])")
RE_PARENTESE = re.compile(r"\(([^()]*?(?:19|20)\d\d[^()]*?)\)")
# trechos protegidos: links/imagens markdown, código inline, tags HTML, URLs soltas
URL = r"https?://(?:[^()\s]|\([^()\s]*\))+"   # aceita um nível de parênteses (DOIs da Elsevier)
RE_PROTEGIDO = re.compile(rf"!?\[[^\]]*\]\((?:{URL}|[^)]*)\)|`[^`]*`|<[^>]+>|https?://\S+")


def normalizar(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


def sobrenome_chave(autor: str) -> str:
    """'van Rossum' → 'rossum'; 'Hodgkin' → 'hodgkin'."""
    return normalizar(autor.split()[-1])


class Ref:
    def __init__(self, texto: str):
        self.texto = texto
        primeiro = texto.split(",")[0].split(".")[0].strip()
        partes = primeiro.split()
        # remove as iniciais do fim ("Saper CB" → "Saper")
        while len(partes) > 1 and re.fullmatch(INICIAIS, partes[-1]):
            partes.pop()
        self.autor = sobrenome_chave(" ".join(partes)) if partes else ""
        segundo = texto.split(",")[1].split(".")[0].strip() if "," in texto else ""
        partes2 = segundo.split()
        while len(partes2) > 1 and re.fullmatch(INICIAIS, partes2[-1]):
            partes2.pop()
        self.autor2 = sobrenome_chave(" ".join(partes2)) if partes2 else ""
        self.anos = set(re.findall(r"(?<!\d)((?:19|20)\d\d)(?!\d)", texto))
        pub = re.search(r"(?:\*\.?\s*|;\s*|\.\s)((?:19|20)\d\d)[;:.(\s]", texto)
        self.ano_pub = pub.group(1) if pub else None
        url = re.search(rf"\]\(({URL})\)", texto) or re.search(r"<(https?://[^>\s]+)>", texto)
        self.url = url.group(1) if url else None


def ler_referencias(linhas: list[str]) -> tuple[list[Ref], int]:
    """Retorna as referências e o índice da linha do cabeçalho `## Referências`."""
    try:
        ini = next(i for i, l in enumerate(linhas) if re.match(r"^##\s+Referências\s*$", l))
    except StopIteration:
        return [], len(linhas)
    refs = []
    for l in linhas[ini + 1:]:
        if re.match(r"^#{1,2}\s", l):
            break
        m = re.match(r"^\d+\.\s+(.*)", l)
        if m:
            refs.append(Ref(m.group(1)))
    return refs, ini


def achar(refs: list[Ref], autores: str, ano: str) -> Ref | None:
    nomes = re.split(r"\s(?:&|e|and)\s|\set al\.", autores)
    a1 = sobrenome_chave(nomes[0])
    a2 = sobrenome_chave(nomes[1]) if len(nomes) > 1 and nomes[1].strip() else None
    ano = ano[:4]
    cand = [r for r in refs if r.autor == a1 and ano in r.anos]
    if len(cand) > 1 and a2:
        cand = [r for r in cand if r.autor2 == a2] or cand
    if len(cand) > 1:
        cand = [r for r in cand if r.ano_pub == ano] or cand
    return cand[0] if len(cand) == 1 else None


class Linkador:
    def __init__(self, refs: list[Ref]):
        self.refs = refs
        self.feitos = 0
        self.sem_ref: list[str] = []
        self.sem_url: list[str] = []

    def _url(self, autores, ano, original):
        r = achar(self.refs, autores, ano)
        if r is None:
            self.sem_ref.append(original)
            return None
        if r.url is None:
            self.sem_url.append(original)
            return None
        self.feitos += 1
        return r.url

    def narrativa(self, m):
        autores, anos = m.group(1), m.group(2)
        lista = [a.strip() for a in anos.split(",")]
        if len(lista) == 1:
            url = self._url(autores, lista[0], m.group(0))
            return f"[{m.group(0)}]({url})" if url else m.group(0)
        partes = []
        for a in lista:
            url = self._url(autores, a, f"{autores} ({a})")
            partes.append(f"[{a}]({url})" if url else a)
        return f"{autores} ({', '.join(partes)})"

    def item(self, m):
        autores, anos = m.group(1), m.group(2)
        lista = [a.strip() for a in anos.split(",")]
        primeiro = self._url(autores, lista[0], f"{autores}, {lista[0]}")
        saida = f"[{autores}, {lista[0]}]({primeiro})" if primeiro else f"{autores}, {lista[0]}"
        for a in lista[1:]:
            url = self._url(autores, a, f"{autores}, {a}")
            saida += f", [{a}]({url})" if url else f", {a}"
        return saida

    def parentese(self, m):
        dentro = em_trechos_livres(m.group(1), lambda s: RE_ITEM.sub(self.item, s))
        return f"({dentro})"


def em_trechos_livres(texto: str, func) -> str:
    """Aplica `func` só aos trechos fora de links, código inline e HTML."""
    saida, pos = [], 0
    for m in RE_PROTEGIDO.finditer(texto):
        saida.append(func(texto[pos:m.start()]))
        saida.append(m.group(0))
        pos = m.end()
    saida.append(func(texto[pos:]))
    return "".join(saida)


def processar(caminho: Path, aplicar: bool):
    linhas = caminho.read_text(encoding="utf-8").split("\n")
    refs, fim = ler_referencias(linhas)
    if not refs:
        return None
    lk = Linkador(refs)
    em_codigo = False
    front = linhas[0].strip() == "---"
    for i in range(fim):
        l = linhas[i]
        if front:
            if i > 0 and l.strip() == "---":
                front = False
            continue
        if re.match(r"^\s*(```|~~~)", l):
            em_codigo = not em_codigo
            continue
        if em_codigo or re.match(r"^\s*#", l) or "--8<--" in l:
            continue
        l = em_trechos_livres(l, lambda s: RE_NARRATIVA.sub(lk.narrativa, s))
        l = em_trechos_livres(l, lambda s: RE_PARENTESE.sub(lk.parentese, s))
        linhas[i] = l
    if aplicar and lk.feitos:
        caminho.write_text("\n".join(linhas), encoding="utf-8")
    return lk


def main():
    aplicar = "--verificar" not in sys.argv
    total, sem_ref, sem_url = 0, [], []
    for p in sorted(DOCS.rglob("*.md")):
        rel = p.relative_to(DOCS).as_posix()
        if any(x in rel for x in IGNORAR):
            continue
        lk = processar(p, aplicar)
        if lk is None:
            continue
        total += lk.feitos
        sem_ref += [f"{rel}: {c}" for c in lk.sem_ref]
        sem_url += [f"{rel}: {c}" for c in lk.sem_url]
    verbo = "linkadas" if aplicar else "a linkar"
    print(f"Citações {verbo}: {total}")
    if sem_url:
        print(f"\nCitações cuja referência não tem link ({len(sem_url)}):")
        print("\n".join(f"  {c}" for c in sem_url))
    if sem_ref:
        print(f"\nCitações sem referência correspondente na página ({len(sem_ref)}):")
        print("\n".join(f"  {c}" for c in sem_ref))


if __name__ == "__main__":
    main()
