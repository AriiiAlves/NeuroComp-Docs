#!/usr/bin/env python
"""
Gera tabelas de referência (Markdown) a partir de fontes oficiais/programáticas:

  1. docs/eeg/_gerado/montagens.md   ← montagens embutidas no MNE-Python
                                   (nomes de canais de cada sistema de eletrodos)
  2. docs/eeg/_gerado/bids_*.md      ← schema oficial do BIDS (pacote bidsschematools)

Esses arquivos são incluídos nas páginas com a sintaxe de snippets:
    --8<-- "eeg/_gerado/montagens.md"

Uso:
    python scripts/gerar_tabelas.py

Rode novamente após atualizar o MNE ou o bidsschematools para manter o site
sincronizado com as versões mais recentes.
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "docs" / "eeg" / "_gerado"
SAIDA.mkdir(parents=True, exist_ok=True)

NIVEL = {
    "required": '<span class="badge req">OBRIGATÓRIO</span>',
    "recommended": '<span class="badge rec">RECOMENDADO</span>',
    "optional": '<span class="badge opt">OPCIONAL</span>',
    "deprecated": '<span class="badge opt">OBSOLETO</span>',
}

CABECALHO = (
    "<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->\n\n"
)


def _limpa(txt: str) -> str:
    """Normaliza descrições do schema para caber numa célula de tabela Markdown."""
    txt = (txt or "").replace("\n", " ").replace("|", "\\|").strip()
    txt = txt.replace("\\ ", "")
    txt = txt.replace("SPEC_ROOT/", "https://bids-specification.readthedocs.io/en/stable/")
    txt = txt.replace(".md#", "/#").replace(".md)", "/)")
    while "  " in txt:
        txt = txt.replace("  ", " ")
    return txt


# ---------------------------------------------------------------------------
# 1. Montagens
# ---------------------------------------------------------------------------
GRUPOS_MONTAGEM = [
    ("Sistemas internacionais (10-20 / 10-10 / 10-05) — posições padrão",
     ["standard_1020", "standard_1005", "fsaverage_1020", "fsaverage_1010", "fsaverage_1005",
      "spherical_1020", "spherical_1010", "spherical_1005"]),
    ("Variantes de nomenclatura no modelo Colin27",
     ["colin27_1020", "colin27_1005", "colin27_alphabetic", "colin27_postfixed", "colin27_prefixed", "colin27_primed",
      "standard_alphabetic", "standard_postfixed", "standard_prefixed", "standard_primed"]),
    ("BioSemi (ActiveTwo) — nomenclatura alfanumérica A1…H32",
     ["biosemi16", "biosemi32", "biosemi64", "biosemi128", "biosemi160", "biosemi256"]),
    ("EGI / Magstim — Geodesic Sensor Net (HydroCel)",
     ["GSN-HydroCel-32", "GSN-HydroCel-64_1.0", "GSN-HydroCel-65_1.0", "GSN-HydroCel-128",
      "GSN-HydroCel-129", "GSN-HydroCel-256", "GSN-HydroCel-257", "EGI_256"]),
    ("EasyCap", ["easycap-M1", "easycap-M10", "easycap-M43"]),
    ("Brain Products", ["brainproducts-RNP-BA-128"]),
    ("Toucas institucionais (MGH)", ["mgh60", "mgh70"]),
]


def gerar_montagens() -> None:
    import mne

    mne.set_log_level("ERROR")
    disponiveis = dict(mne.channels.get_builtin_montages(descriptions=True))
    # Aliases antigos (standard_*) continuam aceitos pelo MNE mesmo fora da lista
    linhas = [CABECALHO]
    linhas.append(f"*Gerado com MNE-Python {mne.__version__}. "
                  f"{len(disponiveis)} montagens embutidas disponíveis.*\n")
    vistos: set[str] = set()
    resumo = ["| Montagem | Nº de eletrodos | Descrição (MNE) |", "|---|---:|---|"]
    corpo: list[str] = []
    for titulo, nomes in GRUPOS_MONTAGEM:
        corpo.append(f'\n<p class="nc-grupo">{titulo}</p>\n')
        for nome in nomes:
            try:
                m = mne.channels.make_standard_montage(nome)
            except Exception:  # noqa: BLE001 — montagem ausente nesta versão
                continue
            vistos.add(nome)
            desc = disponiveis.get(nome, "alias/legado aceito por `make_standard_montage`")
            n = len(m.ch_names)
            resumo.append(f"| [`{nome}`](#{_ancora(nome)}) | {n} | {_limpa(desc)} |")
            corpo.append(f"### {nome} {{#{_ancora(nome)}}}\n")
            corpo.append(f"**{n} eletrodos** — {_limpa(desc)}\n")
            fig = RAIZ / "docs" / "eeg" / "assets" / "figuras" / "montagens" / f"{nome}.svg"
            if fig.exists():
                corpo.append(f'??? example "Ver mapa de posições de `{nome}`"\n'
                             f'    ![{nome}](../assets/figuras/montagens/{nome}.svg){{ .fig loading=lazy width="520" }}\n')
            corpo.append('<div class="canais">' + " · ".join(m.ch_names) + "</div>\n")
            corpo.append(f"```python\nmontage = mne.channels.make_standard_montage(\"{nome}\")\n```\n")
    restantes = [n for n in disponiveis if n not in vistos and not n.startswith("artinis")]
    if restantes:
        corpo.append('\n<p class="nc-grupo">Outras montagens</p>\n')
        for nome in restantes:
            m = mne.channels.make_standard_montage(nome)
            resumo.append(f"| `{nome}` | {len(m.ch_names)} | {_limpa(disponiveis[nome])} |")
            corpo.append(f"### {nome}\n\n<div class=\"canais\">{' · '.join(m.ch_names)}</div>\n")
    (SAIDA / "montagens_resumo.md").write_text(CABECALHO + "\n".join(resumo) + "\n", encoding="utf-8")
    (SAIDA / "montagens.md").write_text("\n".join(linhas + corpo), encoding="utf-8")
    print("  ✓ docs/eeg/_gerado/montagens.md, montagens_resumo.md")


def _ancora(nome: str) -> str:
    return "mont-" + nome.lower().replace("_", "-").replace(".", "-")


# ---------------------------------------------------------------------------
# 2. BIDS
# ---------------------------------------------------------------------------
def _tabela_campos(schema, campos: dict, objeto: str = "metadata") -> str:
    rotulo = "Coluna" if objeto == "columns" else "Campo"
    linhas = [f"| {rotulo} | Nível | Tipo | Descrição oficial (BIDS, em inglês) |", "|---|---|---|---|"]
    for chave, nivel in campos.items():
        extra = ""
        if not isinstance(nivel, str):
            extra = _limpa(nivel.get("level_addendum", "") or "")
            nivel = nivel.get("level", "optional")
        obj = schema["objects"][objeto].get(chave, {})
        nome = obj.get("name", chave)
        tipo = obj.get("type", "")
        if not tipo and "anyOf" in obj:
            tipo = " ou ".join(sorted({str(o.get("type", "")) for o in obj["anyOf"]}))
        if "enum" in obj:
            vals = [v if isinstance(v, str) else str(v) for v in obj["enum"]][:12]
            tipo += "<br>valores: " + ", ".join(f"`{v}`" for v in vals)
        desc = _limpa(obj.get("description", ""))
        if extra:
            desc = f"**({extra})** " + desc
        linhas.append(f"| `{nome}` | {NIVEL.get(nivel, nivel)} | {tipo} | {desc} |")
    return "\n".join(linhas) + "\n"


def gerar_bids() -> None:
    from bidsschematools import schema as bschema

    s = bschema.load_schema()
    versao = f"*Gerado do schema oficial BIDS {s['bids_version']} (schema {s['schema_version']}).*\n\n"

    # _eeg.json
    partes = [CABECALHO, versao]
    nomes_grupos = {
        "EEGRequired": "Campos obrigatórios específicos de EEG",
        "EEGRecommended": "Campos recomendados específicos de EEG",
        "EEGOptional": "Campos opcionais específicos de EEG",
        "EEGHardware": "Hardware",
        "EEGTaskInformation": "Tarefa",
        "EEGInstitutionInformation": "Instituição",
    }
    for chave, titulo in nomes_grupos.items():
        partes.append(f"\n#### {titulo}\n\n")
        partes.append(_tabela_campos(s, dict(s["rules"]["sidecars"]["eeg"][chave]["fields"])))
    (SAIDA / "bids_eeg_json.md").write_text("".join(partes), encoding="utf-8")

    # coordsystem.json
    partes = [CABECALHO, versao]
    for chave, regra in s["rules"]["json"]["eeg"].items():
        partes.append(f"\n#### {chave}\n\n")
        cond = [c for c in regra.get("selectors", []) if "json." in c or "in json" in c]
        if cond:
            partes.append("Aplica-se quando: " + " e ".join(f"`{c}`" for c in cond) + "\n\n")
        partes.append(_tabela_campos(s, dict(regra["fields"])))
    (SAIDA / "bids_coordsystem.md").write_text("".join(partes), encoding="utf-8")

    # dataset_description.json
    partes = [CABECALHO, versao]
    for chave, regra in s["rules"]["json"]["dataset"].items():
        partes.append(f"\n#### {chave}\n\n")
        partes.append(_tabela_campos(s, dict(regra["fields"])))
    (SAIDA / "bids_dataset_description.md").write_text("".join(partes), encoding="utf-8")

    # Tabelas TSV
    def tab_colunas(regra) -> str:
        return _tabela_campos(s, dict(regra["columns"]), objeto="columns")

    td = s["rules"]["tabular_data"]
    alvo = {
        "bids_channels.md": td["eeg"]["EEGChannels"],
        "bids_electrodes.md": td["eeg"]["EEGElectrodes"],
        "bids_events.md": td["events"]["Events"],
        "bids_participants.md": td["modality_agnostic"]["Participants"],
        "bids_scans.md": td["modality_agnostic"]["Scans"],
        "bids_sessions.md": td["modality_agnostic"]["Sessions"],
    }
    for arq, regra in alvo.items():
        (SAIDA / arq).write_text(CABECALHO + versao + tab_colunas(regra), encoding="utf-8")

    # Tipos de canal
    tipos = s["objects"]["columns"]["type__channels"]
    linhas = [CABECALHO, versao, "| Tipo | Descrição |", "|---|---|"]
    descs = {}
    for termo in s["objects"]["enums"].values():
        if hasattr(termo, "get") and termo.get("value") in tipos["enum"]:
            descs[termo["value"]] = termo.get("description", termo.get("display_name", ""))
    for v in tipos["enum"]:
        linhas.append(f"| `{v}` | {_limpa(descs.get(v, ''))} |")
    (SAIDA / "bids_tipos_canal.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    # Entidades válidas para EEG, na ordem canônica
    ordem = list(s["rules"]["entities"])
    regras_eeg = {k: v for k, v in s["rules"]["files"]["raw"]["eeg"].items()}
    regras_eeg.update({k: v for k, v in s["rules"]["files"]["raw"]["channels"].items()
                       if "eeg" in v.get("datatypes", [])})
    regras_eeg["events"] = s["rules"]["files"]["raw"]["events"]["events"] if "events" in s["rules"]["files"]["raw"]["events"] else None
    linhas = [CABECALHO, versao, "| Arquivo (sufixo) | Extensões | Entidades (ordem canônica) |", "|---|---|---|"]
    for nome, r in regras_eeg.items():
        if r is None:
            continue
        ents = dict(r["entities"])
        txt = ", ".join(
            f"`{s['objects']['entities'][e]['name']}-` ({'obrig.' if (ents[e] if isinstance(ents[e], str) else ents[e].get('level')) == 'required' else 'opc.'})"
            for e in ordem if e in ents)
        linhas.append(f"| `_{'`, `_'.join(r['suffixes'])}` | {', '.join('`'+e+'`' for e in r['extensions'])} | {txt} |")
    (SAIDA / "bids_entidades_eeg.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    # Sistemas de coordenadas aceitos para EEG (+ templates padrão)
    enums = s["objects"]["enums"]
    linhas = [CABECALHO, versao, "| Sistema | Descrição oficial |", "|---|---|"]
    for v in enums["_EEGCoordSys"]["enum"]:
        termo = enums.get(v) or {}
        linhas.append(f"| `{v}` | {_limpa(termo.get('description', 'Sistema definido pelo usuário; exige `EEGCoordinateSystemDescription`.'))} |")
    linhas.append("\nTambém são aceitos os templates padrão: " + ", ".join(
        f"`{v}`" for v in enums["_StandardTemplateCoordSys"]["enum"]) + ".\n")
    (SAIDA / "bids_coord_sistemas.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("  ✓ docs/eeg/_gerado/bids_*.md")


# ---------------------------------------------------------------------------
# 3. Modelos do Braindecode
# ---------------------------------------------------------------------------
def gerar_braindecode() -> None:
    import re
    import warnings

    warnings.filterwarnings("ignore")
    import braindecode
    import braindecode.models as M
    from braindecode.models.base import EEGModuleMixin

    categorias = {"success": "Convolução", "secondary": "Recorrente", "info": "Atenção/Transformer",
                  "danger": "Foundation model", "dark-line": "Canal", "primary": "Grafo",
                  "warning": "Interpretável", "light": "Outro"}
    linhas = [CABECALHO, f"*Gerado do Braindecode {braindecode.__version__}.*\n\n",
              "| Modelo | Descrição (docstring) | Categorias |", "|---|---|---|"]
    n = 0
    for nome in sorted(dir(M)):
        cls = getattr(M, nome)
        if not (isinstance(cls, type) and issubclass(cls, EEGModuleMixin)) or cls is EEGModuleMixin:
            continue
        doc = (cls.__doc__ or "").strip().splitlines()
        desc = doc[0] if doc else ""
        desc = re.sub(r"\[[^\]]+\]_", "", desc).replace("**", "").replace("\\ ", "").replace("`", "")
        desc = re.sub(r"\s+", " ", desc).strip().rstrip(".")
        badges = re.findall(r":bdg-([a-z-]+):`([^`]+)`", "\n".join(doc[:15]))
        cats = ", ".join(b[1] for b in badges) or "—"
        linhas.append(f"| `{nome}` | {_limpa(desc)} | {cats} |")
        n += 1
    linhas.insert(2, f"**{n} arquiteturas** disponíveis em `braindecode.models`.\n\n")
    (SAIDA / "braindecode_modelos.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("  ✓ docs/eeg/_gerado/braindecode_modelos.md")


if __name__ == "__main__":
    print(f"Gerando tabelas em {SAIDA.relative_to(RAIZ)}/")
    gerar_montagens()
    gerar_bids()
    gerar_braindecode()
