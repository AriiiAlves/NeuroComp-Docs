/*
 * NeuroComp Docs — Seletor de idioma (ícone de tradução no cabeçalho)
 * -------------------------------------------------------------------
 * O site é escrito em português. A opção "English" abre a página atual
 * traduzida automaticamente pelo proxy do Google Tradutor (*.translate.goog).
 *
 * O menu vem do <template id="nc-idioma"> (overrides/main.html); este script
 * o coloca no cabeçalho, antes da busca, e calcula os dois links a partir do
 * endereço público do site (<meta name="nc:site-url">, que é o site_url do
 * mkdocs.yml). Se o endereço do site mudar, basta alterar o site_url.
 *
 * Funciona em qualquer host: em `make serve` (localhost), no GitHub Pages e
 * dentro do próprio proxy de tradução. A tradução sempre usa o site
 * PUBLICADO, já que o Google precisa conseguir acessar a página.
 */
(function () {
  "use strict";

  const PARAMS_TRADUCAO = "_x_tr_sl=pt&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=wapp";

  // ariiialves.github.io -> ariiialves-github-io.translate.goog
  function hostTraduzido(host) {
    return host.replace(/-/g, "--").replace(/\./g, "-") + ".translate.goog";
  }

  function montar() {
    const modelo = document.getElementById("nc-idioma");
    const meta = document.querySelector('meta[name="nc:site-url"]');
    const cfg = document.getElementById("__config");
    const busca = document.querySelector('.md-header__inner > label[for="__search"]');
    if (!modelo || !meta || !meta.content || !cfg || !busca) return;

    // Caminho da página atual relativo à raiz do site (vale em qualquer host)
    const base = JSON.parse(cfg.textContent).base || ".";
    const raiz = new URL(base.replace(/\/?$/, "/"), location.href).pathname;
    const rel = location.pathname.startsWith(raiz) ? location.pathname.slice(raiz.length) : "";

    const publico = new URL(meta.content.replace(/\/?$/, "/"));
    const original = new URL(rel, publico);
    original.hash = location.hash;
    const traduzido = new URL(original.href);
    traduzido.host = hostTraduzido(publico.host);
    traduzido.search = PARAMS_TRADUCAO;

    const menu = modelo.content.firstElementChild.cloneNode(true);
    const destinos = { pt: original.href, en: traduzido.href };
    menu.querySelectorAll("a[data-idioma]").forEach((a) => {
      const destino = destinos[a.dataset.idioma];
      a.href = destino;
      // Navega direto: dentro do proxy, evita que o Google reescreva o link
      a.addEventListener("click", (ev) => {
        if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button !== 0) return;
        ev.preventDefault();
        location.assign(destino);
      });
    });
    busca.parentNode.insertBefore(menu, busca);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", montar);
  } else {
    montar();
  }
})();
