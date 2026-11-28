# CLAUDE.md: instruções para assistentes de código neste projeto

## O que é
Site estático de documentação técnica sobre EEG (português do Brasil), feito com MkDocs + Material for MkDocs. Especificação original em `SPECS.md`.

## Ambiente
- Python em `.venv/` (use `.venv/bin/python`, `.venv/bin/mkdocs`). Dependências em `requirements.txt`.
- Dados de exemplo baixados para `~/mne_data` (MNE, MOABB) e para `.testes/<pagina>/` (EEGDash).

## Comandos
- `make serve`: pré-visualização. `make build`: build estrito (deve terminar sem avisos).
- `make tabelas`, `make figuras`, `make figuras-mne`, `make bibliografia`: regeneram conteúdo derivado.
- `.venv/bin/python scripts/testar_codigo.py [filtro] [--pasta docs/...]`: executa os blocos ```python de cada página como um script.

## Regras ao editar
1. Conteúdo em `docs/<secao>/*.md`. Toda página nova precisa entrar no `nav:` do `mkdocs.yml`.
2. **Não edite `docs/_gerado/`** nem `docs/referencias/bibliografia.md` à mão: são gerados por `scripts/`.
3. Toda página termina com `## Referências` (lista numerada; DOI quando houver). Depois de mudar referências, rode `make bibliografia`.
4. Código nas páginas da trilha (`docs/05-analise/trilha`), do pré-processamento (`docs/06-preprocessamento`) e dos datasets (`docs/07-datasets`) deve ser **autocontido e executável**. Blocos que não devem rodar começam com `# nao-executar`. Após alterar código, rode o teste da página.
5. Figuras: crie funções em `scripts/gerar_figuras.py` (registre em `FIGURAS`) e referencie `../assets/figuras/<nome>.svg` com a classe `{ .fig }`.
6. Confira as APIs contra as versões instaladas (`inspect.signature`) antes de documentar funções.
7. Links internos são relativos entre arquivos `.md` (o MkDocs os converte). O build estrito acusa links quebrados.
8. Ao relatar resultados numéricos nas páginas, use os valores obtidos nos testes (logs em `.testes/*.log`).
