/*
 * NeuroComp Docs — rolagem da barra de abas (tópicos)
 * ---------------------------------------------------
 * O Material deixa a lista de abas rolar na horizontal, mas esconde a barra de
 * rolagem e a roda do mouse não a move. Quando há mais tópicos do que cabem na
 * largura, este script:
 *   - mostra setas ‹ › nas pontas (só quando há abas escondidas daquele lado);
 *   - faz a roda do mouse (vertical) rolar a barra na horizontal;
 *   - centraliza a aba do tópico atual ao abrir a página.
 * Estilos em docs/assets/css/extra.css (classes nc-abas*).
 */
(function () {
  "use strict";

  function corDeFundo(el) {
    // primeira cor de fundo não transparente subindo pela árvore (para o degradê das setas)
    for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
      const c = getComputedStyle(e).backgroundColor;
      if (c && c !== "transparent" && !/rgba\(.*,\s*0\)$/.test(c)) return c;
    }
    return "var(--md-primary-fg-color)";
  }

  function preparar() {
    const lista = document.querySelector(".md-tabs__list");
    if (!lista || lista.dataset.ncAbas) return;
    lista.dataset.ncAbas = "1";
    const grade = lista.parentElement;
    grade.classList.add("nc-abas");
    grade.style.setProperty("--nc-abas-fundo", corDeFundo(lista.closest(".md-tabs") || grade));

    const seta = (lado) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = `nc-abas__seta nc-abas__seta--${lado}`;
      b.setAttribute("aria-label", lado === "esq" ? "Rolar os tópicos para a esquerda" : "Rolar os tópicos para a direita");
      b.textContent = lado === "esq" ? "‹" : "›";
      b.addEventListener("click", () =>
        lista.scrollBy({ left: (lado === "esq" ? -1 : 1) * lista.clientWidth * 0.7, behavior: "smooth" }));
      grade.appendChild(b);
      return b;
    };
    const esq = seta("esq"), dir = seta("dir");

    const atualizar = () => {
      const max = lista.scrollWidth - lista.clientWidth;
      esq.hidden = lista.scrollLeft <= 2;
      dir.hidden = max <= 2 || lista.scrollLeft >= max - 2;
    };
    lista.addEventListener("scroll", atualizar, { passive: true });
    window.addEventListener("resize", atualizar);
    lista.addEventListener("wheel", (e) => {
      if (lista.scrollWidth <= lista.clientWidth || Math.abs(e.deltaY) <= Math.abs(e.deltaX)) return;
      lista.scrollLeft += e.deltaY;
      e.preventDefault();
    }, { passive: false });

    const ativa = lista.querySelector(".md-tabs__item--active");
    if (ativa) lista.scrollLeft = ativa.offsetLeft - (lista.clientWidth - ativa.offsetWidth) / 2;
    atualizar();
  }

  if (window.document$ && window.document$.subscribe) window.document$.subscribe(preparar);
  else document.addEventListener("DOMContentLoaded", preparar);
})();
