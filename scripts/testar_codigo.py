#!/usr/bin/env python
"""
Executa o código Python das páginas do site para garantir que ele funciona.

Para cada página (por padrão, todas em docs/eeg/05-analise/trilha/), extrai os
blocos ```python na ordem em que aparecem e os executa num único processo
(cada página = um script). Blocos cuja primeira linha contém "# nao-executar"
são pulados (ex.: exigem GPU, dados credenciados ou interface gráfica).

Uso:
    python scripts/testar_codigo.py                     # todas as páginas da trilha
    python scripts/testar_codigo.py 05-erp 06           # filtra por parte do nome
    python scripts/testar_codigo.py --pasta docs/eeg/06-preprocessamento
    python scripts/testar_codigo.py --mostrar 05-erp    # só imprime o script gerado

Saída: tabela com OK/FALHOU e tempo; scripts gerados ficam em .testes/.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / ".testes"

PREAMBULO = '''\
# --- preâmbulo automático (scripts/testar_codigo.py) ---
import os, warnings
warnings.filterwarnings("ignore")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.show = lambda *a, **k: None
import mne
mne.set_log_level("WARNING")
mne.viz.set_browser_backend("matplotlib")
os.chdir({tmp!r})
# --- fim do preâmbulo ---
'''

BLOCO = re.compile(r"^(?P<ind>[ \t]*)```python[^\n]*\n(?P<cod>.*?)^(?P=ind)```", re.S | re.M)


def extrair(md: Path) -> str:
    texto = md.read_text(encoding="utf-8")
    partes = []
    for i, m in enumerate(BLOCO.finditer(texto), 1):
        cod = textwrap.dedent(m.group("cod"))
        primeira = next((l for l in cod.splitlines() if l.strip()), "")
        if "nao-executar" in primeira:
            continue
        partes.append(f"# ===== bloco {i} =====\n{cod}")
    return "\n".join(partes)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("filtros", nargs="*")
    ap.add_argument("--pasta", default="docs/eeg/05-analise/trilha")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--mostrar", action="store_true")
    a = ap.parse_args()

    paginas = sorted((RAIZ / a.pasta).glob("*.md"))
    if a.filtros:
        paginas = [p for p in paginas if any(f in p.name for f in a.filtros)]
    SAIDA.mkdir(exist_ok=True)
    resultados = []
    for md in paginas:
        codigo = extrair(md)
        if not codigo.strip():
            continue
        tmp = SAIDA / md.stem
        tmp.mkdir(exist_ok=True)
        script = SAIDA / f"teste_{md.stem.replace('-', '_')}.py"   # prefixo evita sombrear pacotes (ex.: moabb.py)
        script.write_text(PREAMBULO.format(tmp=str(tmp)) + codigo, encoding="utf-8")
        if a.mostrar:
            print(script.read_text())
            continue
        t0 = time.time()
        proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=a.timeout)
        dt = time.time() - t0
        ok = proc.returncode == 0
        resultados.append((md.name, ok, dt))
        print(f"{'OK     ' if ok else 'FALHOU '} {md.name:40s} {dt:7.1f} s", flush=True)
        (SAIDA / f"{md.stem}.log").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
        if not ok:
            print(textwrap.indent(proc.stderr[-2500:], "    | "))
        # Artefatos que o site exibe: o JSON de QC do pipeline completo
        for qc in tmp.rglob("*_qc.json"):
            destino = RAIZ / "docs" / "eeg" / "_gerado" / "qc_pipeline_exemplo.json"
            destino.write_text(qc.read_text(encoding="utf-8"), encoding="utf-8")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} páginas OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
