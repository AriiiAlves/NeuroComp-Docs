/*
 * EEG-Docs — Seletor de idioma (botão no canto superior direito)
 * ------------------------------------------------------------
 * O site é escrito em português. A opção "English" abre a página atual
 * traduzida automaticamente pelo proxy do Google Tradutor (*.translate.goog).
 * Os links do seletor são definidos em `extra.alternate` no mkdocs.yml
 * (apontam para a raiz do site); este script os ajusta para a página atual.
 *
 * Observação: a tradução usa o site publicado (site_url). Em `make serve`
 * o botão abre a versão traduzida da mesma página no GitHub Pages.
 */
(function () {
  "use strict";

  function ajustar() {
    const links = document.querySelectorAll(".md-select__list a[hreflang]");
    const cfg = document.getElementById("__config");
    if (!links.length || !cfg) return;

    // Caminho da página atual relativo à raiz do site (funciona em qualquer host)
    const base = JSON.parse(cfg.textContent).base || ".";
    const raiz = new URL(base.replace(/\/?$/, "/"), location.href).pathname;
    const rel = location.pathname.startsWith(raiz)
      ? location.pathname.slice(raiz.length)
      : "";

    links.forEach((a) => {
      const alvo = new URL(a.getAttribute("href"), location.href);
      const destino = new URL(rel, alvo.origin + alvo.pathname);
      destino.search = alvo.search; // parâmetros _x_tr_* do Google Tradutor
      destino.hash = location.hash;
      a.href = destino.href;
      // Navega diretamente (evita que o proxy reescreva o link de volta)
      a.addEventListener("click", (ev) => {
        ev.preventDefault();
        location.assign(destino.href);
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", ajustar);
  } else {
    ajustar();
  }
})();
