/*
 * NeuroComp Docs — animação de ondas da página inicial
 * ----------------------------------------------------
 * Desenha, num <canvas> atrás do título, cinco "ritmos cerebrais" estilizados
 * (δ, θ, α, β, γ; cores de docs/assets/css/extra.css) que deslizam como num
 * traçado de EEG. Cada onda é uma soma de senoides próximas da frequência da
 * faixa, com modulação lenta de amplitude (fusos), afinada nas bordas.
 * O ponteiro do mouse "excita" localmente as ondas.
 *
 * Desempenho e acessibilidade:
 *   - pausa quando o hero sai da tela ou a aba fica oculta;
 *   - com "reduzir movimento" (prefers-reduced-motion) desenha um quadro estático;
 *   - resolução limitada a 2x (telas de alta densidade).
 *
 * Carregado só na página inicial (overrides/home.html).
 */
(function () {
  "use strict";

  const canvas = document.querySelector(".nc-hero__ondas");
  if (!canvas || !canvas.getContext) return;
  const hero = canvas.closest(".nc-hero");
  const ctx = canvas.getContext("2d");

  // Lê as cores das variáveis CSS (uma única fonte de verdade para a paleta)
  const css = getComputedStyle(document.documentElement);
  const cor = (nome, padrao) => (css.getPropertyValue(nome).trim() || padrao);

  // f: frequências "visuais" (ciclos por segundo de tela); a: peso de cada componente
  const BANDAS = [
    { cor: cor("--eeg-delta", "#4e79a7"), f: [0.55, 0.9, 1.3], a: [1, 0.55, 0.3], amp: 1.0, fuso: 0.12, dy: -1.6 },
    { cor: cor("--eeg-theta", "#59a14f"), f: [1.7, 2.3], a: [1, 0.6], amp: 0.72, fuso: 0.2, dy: -0.8 },
    { cor: cor("--eeg-alpha", "#f28e2b"), f: [3.3, 3.55], a: [1, 0.8], amp: 0.82, fuso: 0.32, dy: 0 },
    { cor: cor("--eeg-beta", "#e15759"), f: [6.2, 7.4, 8.9], a: [1, 0.7, 0.45], amp: 0.36, fuso: 0.5, dy: 0.8 },
    { cor: cor("--eeg-gamma", "#b07aa1"), f: [12.5, 15.1], a: [1, 0.7], amp: 0.2, fuso: 0.8, dy: 1.6 },
  ];
  // Fases fixas por componente (determinísticas: o quadro estático é sempre igual)
  BANDAS.forEach((b, i) => { b.fase = b.f.map((_, k) => (i * 1.91 + k * 2.37) % (2 * Math.PI)); });

  const VELOCIDADE = 0.22;     // "segundos de sinal" que passam por segundo real
  let JANELA = 4;              // segundos de sinal visíveis na largura (ajustado à tela)
  const PASSO = 3;             // px entre pontos amostrados

  let W = 0, H = 0, dpr = 1, MEIO = 0, AMP = 0;
  let visivel = true, rodando = false, quadro = 0, t0 = performance.now();
  const ponteiro = { x: -1, y: -1, forca: 0, alvo: 0 };

  function dimensionar() {
    const r = canvas.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = Math.max(1, r.width); H = Math.max(1, r.height);
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // Telas estreitas mostram menos "segundos": as ondas não ficam densas demais
    JANELA = Math.min(4.5, Math.max(1.4, W / 320));
    // As ondas passam atrás do TÍTULO (centro vertical dele) e não invadem o
    // subtítulo: a amplitude acompanha a altura do título (menor no celular).
    const titulo = hero.querySelector(".nc-hero__titulo");
    if (titulo) {
      // offsetTop/offsetHeight ignoram o transform da animação de entrada
      // (o hero é position: relative, logo é o offsetParent do título)
      MEIO = titulo.offsetTop + titulo.offsetHeight * 0.55;
      AMP = Math.min(H * 0.12, titulo.offsetHeight * 0.68);
    } else {
      MEIO = H * 0.5; AMP = H * 0.12;
    }
  }

  function grade(t) {
    // Papel de EEG: linhas verticais a cada 0,2 s de sinal, deslizando com as ondas
    const pxs = W / JANELA, passo = pxs / 5;
    const desloc = (t * VELOCIDADE * pxs) % passo;
    ctx.lineWidth = 1;
    for (let x = -desloc, i = 0; x < W + passo; x += passo, i++) {
      ctx.strokeStyle = "rgba(160,175,255," + (i % 5 === 0 ? 0.07 : 0.03) + ")";
      ctx.beginPath(); ctx.moveTo(Math.round(x) + 0.5, 0); ctx.lineTo(Math.round(x) + 0.5, H); ctx.stroke();
    }
  }

  function onda(b, t) {
    const pxs = W / JANELA;
    const meio = MEIO + b.dy * AMP * 0.18;
    const A = AMP * b.amp;
    const pts = [];
    for (let x = -PASSO; x <= W + PASSO; x += PASSO) {
      const s = x / pxs + t * VELOCIDADE;          // tempo do sinal neste pixel
      let y = 0;
      for (let k = 0; k < b.f.length; k++) y += b.a[k] * Math.sin(2 * Math.PI * b.f[k] * s + b.fase[k]);
      // fusos: modulação lenta de amplitude que viaja com o sinal
      y *= 0.62 + 0.38 * Math.sin(2 * Math.PI * b.fuso * s + b.fase[0]);
      // afina nas bordas (lente) e "respira" devagar
      const u = x / W;
      y *= Math.pow(Math.sin(Math.PI * Math.min(Math.max(u, 0), 1)), 1.4);
      y *= 0.88 + 0.12 * Math.sin(t * 0.35 + b.dy);
      // excitação local pelo ponteiro
      if (ponteiro.forca > 0.001) {
        const dx = (x - ponteiro.x) / (W * 0.09);
        y *= 1 + 1.1 * ponteiro.forca * Math.exp(-dx * dx);
      }
      pts.push(x, meio + A * y);
    }
    // Três passadas: halo largo, brilho médio e traço fino
    const passadas = [[9, 0.05], [3.2, 0.22], [1.3, 0.9]];
    for (const [largura, alfa] of passadas) {
      ctx.lineWidth = largura;
      ctx.strokeStyle = b.cor;
      ctx.globalAlpha = alfa;
      ctx.beginPath();
      ctx.moveTo(pts[0], pts[1]);
      for (let i = 2; i < pts.length; i += 2) ctx.lineTo(pts[i], pts[i + 1]);
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }

  function desenhar(agora) {
    const t = (agora - t0) / 1000;
    ponteiro.forca += (ponteiro.alvo - ponteiro.forca) * 0.06;
    ctx.clearRect(0, 0, W, H);
    ctx.globalCompositeOperation = "source-over";
    grade(t);
    ctx.globalCompositeOperation = "lighter";      // sobreposições brilham (aditivo)
    ctx.lineJoin = "round"; ctx.lineCap = "round";
    for (const b of BANDAS) onda(b, t);
    ctx.globalCompositeOperation = "source-over";
  }

  function laco(agora) {
    desenhar(agora);
    quadro = rodando ? requestAnimationFrame(laco) : 0;
  }

  const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)");

  function atualizar() {
    const deve = visivel && !document.hidden && !reduzir.matches;
    if (deve && !rodando) { rodando = true; quadro = requestAnimationFrame(laco); }
    else if (!deve && rodando) { rodando = false; cancelAnimationFrame(quadro); quadro = 0; }
    if (!deve) desenhar(t0 + 6000);                 // quadro estático, sempre o mesmo
  }

  dimensionar();
  atualizar();

  if ("ResizeObserver" in window) {
    new ResizeObserver(() => { dimensionar(); if (!rodando) atualizar(); }).observe(canvas);
  } else {
    window.addEventListener("resize", () => { dimensionar(); if (!rodando) atualizar(); });
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((e) => { visivel = e[0].isIntersecting; atualizar(); }).observe(hero);
  }
  document.addEventListener("visibilitychange", atualizar);
  // A fonte do título pode chegar depois: remede quando carregar
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => { dimensionar(); if (!rodando) atualizar(); });
  }
  if (reduzir.addEventListener) reduzir.addEventListener("change", atualizar);

  hero.addEventListener("pointermove", (ev) => {
    if (ev.pointerType !== "mouse") return;
    const r = canvas.getBoundingClientRect();
    ponteiro.x = ev.clientX - r.left; ponteiro.y = ev.clientY - r.top; ponteiro.alvo = 1;
  });
  hero.addEventListener("pointerleave", () => { ponteiro.alvo = 0; });
})();
