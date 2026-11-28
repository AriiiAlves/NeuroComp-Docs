# EEG-Docs: atalhos de desenvolvimento
# Uso: make <alvo>        (requer o ambiente .venv; veja README.md)

PY := .venv/bin/python
MKDOCS := .venv/bin/mkdocs
export NO_MKDOCS_2_WARNING := 1

.PHONY: help serve build figuras figuras-mne tabelas bibliografia testar testar-trilha tudo deploy limpar

help:            ## Mostra esta ajuda
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*## "}{printf "  %-14s %s\n", $$1, $$2}'

serve:           ## Servidor local com recarga automática (http://127.0.0.1:8000)
	$(MKDOCS) serve

build:           ## Gera o site estático em site/ (falha se houver avisos)
	$(MKDOCS) build --strict

figuras:         ## Regenera as figuras didáticas (docs/assets/figuras/)
	$(PY) scripts/gerar_figuras.py

figuras-mne:     ## Regenera as figuras com dados reais (baixa dados da PhysioNet)
	$(PY) scripts/gerar_figuras_mne.py

tabelas:         ## Regenera tabelas de montagens, BIDS e modelos (docs/_gerado/)
	$(PY) scripts/gerar_tabelas.py

bibliografia:    ## Regenera a bibliografia consolidada
	$(PY) scripts/gerar_bibliografia.py

testar-trilha:   ## Executa o código das páginas da trilha de análise
	$(PY) scripts/testar_codigo.py

testar:          ## Executa o código de todas as seções com código (trilha, pré-processamento, datasets)
	$(PY) scripts/testar_codigo.py
	$(PY) scripts/testar_codigo.py --pasta docs/06-preprocessamento
	$(PY) scripts/testar_codigo.py --pasta docs/07-datasets

tudo: figuras figuras-mne tabelas bibliografia build  ## Regenera tudo e constrói o site

deploy:          ## Publica o site no GitHub Pages (build estrito + push para o ramo gh-pages)
	@test -x $(MKDOCS) || { echo "Erro: $(MKDOCS) não encontrado. Crie o ambiente: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"; exit 1; }
	@test -z "$$(git status --porcelain -- docs mkdocs.yml)" || echo "Aviso: há alterações não commitadas em docs/ ou mkdocs.yml; elas serão publicadas mesmo assim."
	$(MKDOCS) gh-deploy --strict --force --message "Deploy {sha} (MkDocs {version})"

limpar:          ## Remove saídas geradas (site/ e .testes/)
	rm -rf site .testes
