"""Hook do MkDocs: protege trechos que não devem ser traduzidos automaticamente.

A versão em inglês do site é gerada pelo Google Tradutor (botão de idioma no
cabeçalho; ver docs/assets/js/traducao.js). Tradutores automáticos respeitam o
atributo HTML `translate="no"`; sem ele, o código, as fórmulas TeX (que o
MathJax só renderiza depois) e os nomes de canais seriam "traduzidos" e
quebrariam. Registrado em `hooks:` no mkdocs.yml.
"""

import re

# <pre ...>, <code ...>
_TAGS = re.compile(r"<(pre|code)(?=[\s>])")
# elementos com classe arithmatex (fórmulas) ou canais (listas de eletrodos)
_CLASSES = re.compile(r'(<[a-z]+ class="(?:arithmatex|canais)\b[^"]*")')


def on_page_content(html, **kwargs):
    html = _TAGS.sub(r'<\1 translate="no"', html)
    html = _CLASSES.sub(r'\1 translate="no"', html)
    return html
