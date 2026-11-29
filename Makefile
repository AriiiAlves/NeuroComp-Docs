# NeuroComp Docs: atalhos de desenvolvimento
# Uso: make <alvo>        (requer o ambiente .venv; veja README.md)

PY := .venv/bin/python
MKDOCS := .venv/bin/mkdocs
export NO_MKDOCS_2_WARNING := 1

.PHONY: help serve build novo-topico nova-pagina excluir-topico excluir-pagina figuras figuras-mne tabelas bibliografia citacoes testar testar-trilha tudo deploy limpar

help:            ## Mostra esta ajuda
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*## "}{printf "  %-14s %s\n", $$1, $$2}'

serve:           ## Servidor local com recarga automática (http://127.0.0.1:8000)
	$(MKDOCS) serve

build:           ## Gera o site estático em site/ (falha se houver avisos)
	$(MKDOCS) build --strict

# --- Conteúdo ---------------------------------------------------------------
# Exemplos:
#   make novo-topico SLUG=ml TITULO="Aprendizado de máquina" DESCRICAO="Modelos para dados neurais." ICONE=material/robot
#   make nova-pagina TOPICO=ml TITULO="Validação cruzada"
#   make excluir-pagina PAGINA=ml/validacao-cruzada.md
#   make excluir-topico SLUG=ml
# A exclusão pede confirmação (ou CONFIRMAR=sim) e move os arquivos para .lixeira/.
ICONE ?= material/book-open-page-variant
DESCRICAO ?= Descreva este tópico em uma ou duas frases.

novo-topico:     ## Cria um tópico: SLUG=... TITULO="..." [DESCRICAO="..."] [ICONE=material/...] [COR="#hex"]
	@test -n "$(SLUG)" -a -n "$(TITULO)" || { echo 'Uso: make novo-topico SLUG=meu-topico TITULO="Meu tópico" [DESCRICAO="..."] [ICONE=material/...] [COR="#26a69a"]'; exit 1; }
	@python3 scripts/conteudo.py topico "$(SLUG)" "$(TITULO)" --descricao "$(DESCRICAO)" --icone "$(ICONE)" $(if $(COR),--cor "$(COR)")

nova-pagina:     ## Cria uma página num tópico: TOPICO=... TITULO="..." [ARQUIVO=nome]
	@test -n "$(TOPICO)" -a -n "$(TITULO)" || { echo 'Uso: make nova-pagina TOPICO=eeg TITULO="Minha página" [ARQUIVO=minha-pagina]'; exit 1; }
	@python3 scripts/conteudo.py pagina "$(TOPICO)" "$(TITULO)" $(if $(ARQUIVO),--arquivo "$(ARQUIVO)")

excluir-topico:  ## Exclui um tópico inteiro: SLUG=... [CONFIRMAR=sim]  (arquivos vão para .lixeira/)
	@test -n "$(SLUG)" || { echo 'Uso: make excluir-topico SLUG=meu-topico [CONFIRMAR=sim]'; exit 1; }
	@python3 scripts/conteudo.py excluir-topico "$(SLUG)" $(if $(filter sim,$(CONFIRMAR)),--sim)

excluir-pagina:  ## Exclui uma página: PAGINA=topico/arquivo.md [CONFIRMAR=sim]  (vai para .lixeira/)
	@test -n "$(PAGINA)" || { echo 'Uso: make excluir-pagina PAGINA=meu-topico/minha-pagina.md [CONFIRMAR=sim]'; exit 1; }
	@python3 scripts/conteudo.py excluir-pagina "$(PAGINA)" $(if $(filter sim,$(CONFIRMAR)),--sim)

# --- Guia Técnico em EEG (docs/eeg/) ------------------------------------------
figuras:         ## Regenera as figuras didáticas (docs/eeg/assets/figuras/)
	$(PY) scripts/gerar_figuras.py

figuras-mne:     ## Regenera as figuras com dados reais (baixa dados da PhysioNet)
	$(PY) scripts/gerar_figuras_mne.py

tabelas:         ## Regenera tabelas de montagens, BIDS e modelos (docs/eeg/_gerado/)
	$(PY) scripts/gerar_tabelas.py

bibliografia:    ## Regenera a bibliografia consolidada
	$(PY) scripts/gerar_bibliografia.py

citacoes:        ## Transforma citações autor-ano do texto em links para o artigo (DOI)
	$(PY) scripts/linkar_citacoes.py

testar-trilha:   ## Executa o código das páginas da trilha de análise
	$(PY) scripts/testar_codigo.py

testar:          ## Executa o código de todas as seções com código (trilha, pré-processamento, datasets)
	$(PY) scripts/testar_codigo.py
	$(PY) scripts/testar_codigo.py --pasta docs/eeg/06-preprocessamento
	$(PY) scripts/testar_codigo.py --pasta docs/eeg/07-datasets

tudo: figuras figuras-mne tabelas citacoes bibliografia build  ## Regenera tudo e constrói o site

deploy:          ## Publica o site no GitHub Pages (build estrito + push para o ramo gh-pages)
	@test -x $(MKDOCS) || { echo "Erro: $(MKDOCS) não encontrado. Crie o ambiente: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"; exit 1; }
	@test -z "$$(git status --porcelain -- docs mkdocs.yml)" || echo "Aviso: há alterações não commitadas em docs/ ou mkdocs.yml; elas serão publicadas mesmo assim."
	$(MKDOCS) gh-deploy --strict --force --message "Deploy {sha} (MkDocs {version})"

limpar:          ## Remove saídas geradas (site/ e .testes/)
	rm -rf site .testes
