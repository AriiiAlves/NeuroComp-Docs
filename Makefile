# NeuroComp Docs: development shortcuts
# Usage: make <target>        (requires the .venv environment; see README.md)

PY := .venv/bin/python
MKDOCS := .venv/bin/mkdocs
export NO_MKDOCS_2_WARNING := 1

.PHONY: help serve build new-topic new-page delete-topic delete-page figures figures-mne tables bibliography citations test test-track all deploy clean

help:            ## Show this help
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*## "}{printf "  %-14s %s\n", $$1, $$2}'

serve:           ## Local server with live reload (http://127.0.0.1:8000)
	$(MKDOCS) serve

build:           ## Build the static site into site/ (fails on any warning)
	$(MKDOCS) build --strict

# --- Content ------------------------------------------------------------------
# Examples:
#   make new-topic SLUG=ml TITLE="Machine Learning" DESCRIPTION="Models for neural data." ICON=material/robot
#   make new-page TOPIC=ml TITLE="Cross-Validation"
#   make delete-page PAGE=ml/cross-validation.md
#   make delete-topic SLUG=ml
# Deleting asks for confirmation (or CONFIRM=yes) and moves the files to .lixeira/ (the trash folder).
ICON ?= material/book-open-page-variant
DESCRIPTION ?= Descreva este tópico em uma ou duas frases.

new-topic:       ## Create a topic: SLUG=... TITLE="..." [DESCRIPTION="..."] [ICON=material/...] [COLOR="#hex"]
	@test -n "$(SLUG)" -a -n "$(TITLE)" || { echo 'Usage: make new-topic SLUG=my-topic TITLE="My topic" [DESCRIPTION="..."] [ICON=material/...] [COLOR="#26a69a"]'; exit 1; }
	@python3 scripts/conteudo.py topic "$(SLUG)" "$(TITLE)" --description "$(DESCRIPTION)" --icon "$(ICON)" $(if $(COLOR),--color "$(COLOR)")

new-page:        ## Create a page in a topic: TOPIC=... TITLE="..." [FILE=name]
	@test -n "$(TOPIC)" -a -n "$(TITLE)" || { echo 'Usage: make new-page TOPIC=eeg TITLE="My page" [FILE=my-page]'; exit 1; }
	@python3 scripts/conteudo.py page "$(TOPIC)" "$(TITLE)" $(if $(FILE),--file "$(FILE)")

delete-topic:    ## Delete a whole topic: SLUG=... [CONFIRM=yes]  (files go to .lixeira/)
	@test -n "$(SLUG)" || { echo 'Usage: make delete-topic SLUG=my-topic [CONFIRM=yes]'; exit 1; }
	@python3 scripts/conteudo.py delete-topic "$(SLUG)" $(if $(filter yes,$(CONFIRM)),--yes)

delete-page:     ## Delete a page: PAGE=topic/file.md [CONFIRM=yes]  (goes to .lixeira/)
	@test -n "$(PAGE)" || { echo 'Usage: make delete-page PAGE=my-topic/my-page.md [CONFIRM=yes]'; exit 1; }
	@python3 scripts/conteudo.py delete-page "$(PAGE)" $(if $(filter yes,$(CONFIRM)),--yes)

# --- Generated content (EEG guide and EEG-FM-Analyzer) -------------------------
figures:         ## Regenerate the diagrams and synthetic figures (docs/<topic>/assets/figuras/)
	$(PY) scripts/gerar_figuras.py

figures-mne:     ## Regenerate the figures made from real data (downloads data from PhysioNet)
	$(PY) scripts/gerar_figuras_mne.py

tables:          ## Regenerate the montage, BIDS and model tables (docs/eeg/_gerado/)
	$(PY) scripts/gerar_tabelas.py

bibliography:    ## Regenerate the consolidated bibliography of the EEG guide
	$(PY) scripts/gerar_bibliografia.py

citations:       ## Turn author-year citations in the text into links to the article (DOI)
	$(PY) scripts/linkar_citacoes.py

test-track:      ## Run the code of the EEG analysis track pages
	$(PY) scripts/testar_codigo.py

test:            ## Run the code of every section with code (track, preprocessing, datasets)
	$(PY) scripts/testar_codigo.py
	$(PY) scripts/testar_codigo.py --pasta docs/eeg/06-preprocessamento
	$(PY) scripts/testar_codigo.py --pasta docs/eeg/07-datasets

all: figures figures-mne tables citations bibliography build  ## Regenerate everything and build the site

deploy:          ## Publish the site to GitHub Pages (strict build + push to the gh-pages branch)
	@test -x $(MKDOCS) || { echo "Error: $(MKDOCS) not found. Create the environment: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"; exit 1; }
	@test -z "$$(git status --porcelain -- docs mkdocs.yml)" || echo "Warning: there are uncommitted changes in docs/ or mkdocs.yml; they will be published anyway."
	$(MKDOCS) gh-deploy --strict --force --message "Deploy {sha} (MkDocs {version})"

clean:           ## Remove generated outputs (site/ and .testes/)
	rm -rf site .testes
