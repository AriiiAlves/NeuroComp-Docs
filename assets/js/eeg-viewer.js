/*
 * NeuroComp Docs — Visualizador de EEG no navegador
 * -------------------------------------------
 * Lê arquivos EDF/EDF+/BDF localmente (nada é enviado a servidores), aplica
 * montagens (referencial, média comum, bipolar longitudinal/transversal),
 * filtros de exibição (passa-alta, passa-baixa, notch; Butterworth 2ª ordem,
 * fase zero), e mostra o espectro (Welch) do canal selecionado e o de todos
 * os canais, cada um com a cor da sua posição na cabeça (como o
 * `raw.compute_psd().plot()` do MNE-Python).
 *
 * Sem dependências. Para editar: as funções principais são
 *   parseEDF()        -> leitura do arquivo
 *   buildMontage()    -> definição das derivações
 *   render()          -> desenho dos traços
 *   renderPSD()       -> espectro do canal selecionado
 *   renderPSDTodos()  -> espectro de todos os canais + mapa de cores na cabeça
 * O dado de demonstração é sintético (gerarDemo()).
 */
(function () {
  "use strict";

  // ------------------------------------------------------------------ utilidades
  const $ = (id) => document.getElementById(id);
  const ALIAS = { T3: "T7", T4: "T8", T5: "P7", T6: "P8" };
  // Posições 2D idealizadas do sistema 10-10 (vista de cima, nariz para cima, raio 1 =
  // equador da cabeça), as mesmas das figuras do guia (scripts/figuras/desenho.py).
  const POS = { A1: [-1.060, -0.120], A2: [1.060, -0.120], AF3: [-0.229, 0.648], AF4: [0.229, 0.648], AF7: [-0.470, 0.647], AF8: [0.470, 0.647], AFz: [0.000, 0.600], C1: [-0.200, 0.000], C2: [0.200, 0.000], C3: [-0.400, 0.000], C4: [0.400, 0.000], C5: [-0.600, 0.000], C6: [0.600, 0.000], CP1: [-0.188, -0.232], CP2: [0.188, -0.232], CP3: [-0.377, -0.251], CP4: [0.377, -0.251], CP5: [-0.568, -0.258], CP6: [0.568, -0.258], CPz: [0.000, -0.200], Cz: [0.000, 0.000], F1: [-0.156, 0.443], F10: [0.809, 0.588], F2: [0.156, 0.443], F3: [-0.316, 0.471], F4: [0.316, 0.471], F5: [-0.480, 0.481], F6: [0.480, 0.481], F7: [-0.647, 0.470], F8: [0.647, 0.470], F9: [-0.809, 0.588], FC1: [-0.188, 0.232], FC2: [0.188, 0.232], FC3: [-0.377, 0.251], FC4: [0.377, 0.251], FC5: [-0.568, 0.258], FC6: [0.568, 0.258], FCz: [0.000, 0.200], FT10: [0.951, 0.309], FT7: [-0.761, 0.247], FT8: [0.761, 0.247], FT9: [-0.951, 0.309], Fp1: [-0.247, 0.761], Fp2: [0.247, 0.761], Fpz: [0.000, 0.800], Fz: [0.000, 0.400], Iz: [0.000, -1.000], M1: [-1.000, -0.300], M2: [1.000, -0.300], O1: [-0.247, -0.761], O2: [0.247, -0.761], Oz: [0.000, -0.800], P1: [-0.156, -0.443], P10: [0.809, -0.588], P2: [0.156, -0.443], P3: [-0.316, -0.471], P4: [0.316, -0.471], P5: [-0.480, -0.481], P6: [0.480, -0.481], P7: [-0.647, -0.470], P8: [0.647, -0.470], P9: [-0.809, -0.588], PO3: [-0.229, -0.648], PO4: [0.229, -0.648], PO7: [-0.470, -0.647], PO8: [0.470, -0.647], POz: [0.000, -0.600], Pz: [0.000, -0.400], T10: [1.000, 0.000], T7: [-0.800, 0.000], T8: [0.800, 0.000], T9: [-1.000, 0.000], TP10: [0.951, -0.309], TP7: [-0.761, -0.247], TP8: [0.761, -0.247], TP9: [-0.951, -0.309] };

  function normalizarNome(n) {
    // "EEG Fp1-REF" -> "Fp1"; "T3" -> "T7"; "FP1" -> "Fp1"; "CZ" -> "Cz"
    const s = n.trim().replace(/^(EEG|EOG|ECG|EMG)\s+/i, "").replace(/[-_ ](REF|LE|AR|AVG|A1A2|M1M2)$/i, "").replace(/\s+/g, "").replace(/\.+$/, "");
    const m = s.match(/^(FP|AF|FC|FT|CP|TP|PO|F|C|T|P|O|A|M|I|N)(Z|\d+)$/i);
    if (!m) return s;
    let pre = m[1].toUpperCase();
    if (pre === "FP") pre = "Fp";
    const nome = pre + (/z/i.test(m[2]) ? "z" : m[2]);
    return ALIAS[nome] || nome;
  }

  // ------------------------------------------------------------------ leitura EDF/BDF
  function lerTexto(bytes, ini, n) {
    let s = "";
    for (let i = ini; i < ini + n; i++) s += String.fromCharCode(bytes[i]);
    return s.trim();
  }

  function parseEDF(buffer) {
    const b = new Uint8Array(buffer);
    const isBDF = b[0] === 255 && lerTexto(b, 1, 7) === "BIOSEMI";
    const h = {
      formato: isBDF ? "BDF" : "EDF",
      paciente: lerTexto(b, 8, 80),
      registro: lerTexto(b, 88, 80),
      data: lerTexto(b, 168, 8),
      hora: lerTexto(b, 176, 8),
      bytesCabecalho: parseInt(lerTexto(b, 184, 8), 10),
      reservado: lerTexto(b, 192, 44),
      nRecords: parseInt(lerTexto(b, 236, 8), 10),
      duracaoRecord: parseFloat(lerTexto(b, 244, 8)),
      ns: parseInt(lerTexto(b, 252, 4), 10),
    };
    const ns = h.ns;
    let p = 256;
    const campo = (tam) => {
      const arr = [];
      for (let i = 0; i < ns; i++) arr.push(lerTexto(b, p + i * tam, tam));
      p += ns * tam;
      return arr;
    };
    const rotulos = campo(16), transd = campo(80), dim = campo(8);
    const pmin = campo(8).map(Number), pmax = campo(8).map(Number);
    const dmin = campo(8).map(Number), dmax = campo(8).map(Number);
    const prefiltro = campo(80), nsamp = campo(8).map(Number);
    campo(32);
    const bps = isBDF ? 3 : 2;
    const recBytes = nsamp.reduce((a, n) => a + n * bps, 0);
    let nRec = h.nRecords;
    if (!(nRec > 0)) nRec = Math.floor((b.length - h.bytesCabecalho) / recBytes);
    nRec = Math.min(nRec, Math.floor((b.length - h.bytesCabecalho) / recBytes));

    // escolhe a taxa mais comum entre canais que não são anotação
    const idxAnn = rotulos.map((r, i) => (/annotations/i.test(r) ? i : -1)).filter((i) => i >= 0);
    const contagem = {};
    nsamp.forEach((n, i) => { if (!idxAnn.includes(i)) contagem[n] = (contagem[n] || 0) + 1; });
    const nAlvo = Number(Object.entries(contagem).sort((a, b2) => b2[1] - a[1])[0][0]);
    const usar = nsamp.map((n, i) => n === nAlvo && !idxAnn.includes(i));
    const sfreq = nAlvo / h.duracaoRecord;

    const canais = [];
    const dados = [];
    const ganhos = [], offs = [];
    for (let i = 0; i < ns; i++) {
      if (!usar[i]) continue;
      const g = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i]);
      const o = pmin[i] - g * dmin[i];
      // converte para µV
      const u = dim[i].toLowerCase();
      const fator = u.startsWith("mv") ? 1000 : u === "v" ? 1e6 : u.startsWith("nv") ? 1e-3 : 1;
      ganhos.push(g * fator); offs.push(o * fator);
      canais.push({ nome: rotulos[i], nomeNorm: normalizarNome(rotulos[i]), unidade: dim[i], prefiltro: prefiltro[i], idx: i });
      dados.push(new Float32Array(nRec * nAlvo));
    }

    const dv = new DataView(buffer);
    const anotacoes = [];
    let pos = h.bytesCabecalho;
    for (let r = 0; r < nRec; r++) {
      let k = 0;
      for (let i = 0; i < ns; i++) {
        const n = nsamp[i];
        if (usar[i]) {
          const out = dados[k], g = ganhos[k], o = offs[k], base = r * n;
          if (isBDF) {
            for (let j = 0; j < n; j++) {
              const q = pos + j * 3;
              let v = b[q] | (b[q + 1] << 8) | (b[q + 2] << 16);
              if (v & 0x800000) v |= ~0xffffff;
              out[base + j] = v * g + o;
            }
          } else {
            for (let j = 0; j < n; j++) out[base + j] = dv.getInt16(pos + j * 2, true) * g + o;
          }
          k++;
        } else if (idxAnn.includes(i)) {
          anotacoes.push(...parseTAL(b.subarray(pos, pos + n * bps)));
        }
        pos += n * bps;
      }
    }
    return { cab: h, sfreq, canais, dados, anotacoes: anotacoes.filter((a) => a.texto), n: nRec * nAlvo };
  }

  function parseTAL(bytes) {
    // TAL: +onset[\x15duration]\x14texto\x14...\x14\x00
    const res = [];
    let s = "";
    for (const c of bytes) s += String.fromCharCode(c);
    for (const tal of s.split("\x00")) {
      if (!tal) continue;
      const partes = tal.split("\x14");
      const [onsetDur, ...textos] = partes;
      const [on, du] = onsetDur.split("\x15");
      const onset = parseFloat(on);
      if (isNaN(onset)) continue;
      for (const t of textos) if (t.trim()) res.push({ onset, dur: du ? parseFloat(du) : 0, texto: t.trim() });
    }
    return res;
  }

  // ------------------------------------------------------------------ dados de demonstração
  function gerarDemo() {
    const nomes = "Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2".split(" ");
    const pos = {   // coordenadas 2D aproximadas (x: esq→dir, y: post→ant)
      Fp1: [-0.3, 0.95], Fp2: [0.3, 0.95], F7: [-0.8, 0.6], F3: [-0.4, 0.55], Fz: [0, 0.55], F4: [0.4, 0.55], F8: [0.8, 0.6],
      T7: [-1, 0], C3: [-0.5, 0], Cz: [0, 0], C4: [0.5, 0], T8: [1, 0], P7: [-0.8, -0.6], P3: [-0.4, -0.55],
      Pz: [0, -0.55], P4: [0.4, -0.55], P8: [0.8, -0.6], O1: [-0.3, -0.95], O2: [0.3, -0.95],
    };
    const fs = 256, dur = 60, n = fs * dur;
    let seed = 7;
    const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * Math.PI * rnd());
    // fontes comuns
    const alfa = new Float32Array(n), env = new Float32Array(n), pink = new Float32Array(n), beta = new Float32Array(n);
    let b0 = 0, b1 = 0, b2 = 0;
    for (let i = 0; i < n; i++) {
      const t = i / fs;
      const olhosAbertos = (t > 20 && t < 30) || (t > 45 && t < 50);
      env[i] = olhosAbertos ? 0.15 : 0.7 + 0.3 * Math.sin(2 * Math.PI * 0.2 * t);
      alfa[i] = Math.sin(2 * Math.PI * 10 * t + 0.3 * Math.sin(2 * Math.PI * 0.5 * t));
      beta[i] = Math.sin(2 * Math.PI * 21 * t) * (0.5 + 0.5 * Math.sin(2 * Math.PI * 0.7 * t));
      const w = gauss();
      b0 = 0.99765 * b0 + w * 0.099046; b1 = 0.963 * b1 + w * 0.2965164; b2 = 0.57 * b2 + w * 1.0526913;
      pink[i] = (b0 + b1 + b2 + w * 0.1848) * 0.25;
    }
    const piscadas = [3, 11.5, 21, 24.5, 28, 37, 46.2, 48.8, 55];
    const espicula = 41.3;  // espícula-onda temporal esquerda (T7/P7)
    const dados = nomes.map((nome) => {
      const [x, y] = pos[nome];
      const pesoAlfa = Math.max(0, -y) * 35 + 5;
      const pesoBeta = Math.max(0, y) * 4 + 2;
      const pesoPisc = Math.max(0, y - 0.4) ** 2 * 450;
      const d = new Float32Array(n);
      let loc = 0;
      for (let i = 0; i < n; i++) {
        const t = i / fs;
        let v = pesoAlfa * env[i] * alfa[i] + pesoBeta * beta[i] + 8 * pink[i] + 2.5 * gauss();
        for (const tp of piscadas) { const dt = t - tp; if (Math.abs(dt) < 0.6) v += pesoPisc * Math.exp(-(dt * dt) / (2 * 0.09 * 0.09)); }
        const dt = t - espicula;
        if (Math.abs(dt) < 0.6) {
          const dist = Math.hypot(x + 0.95, y + 0.25);
          const ganho = Math.exp(-(dist * dist) / 0.18);
          v -= ganho * (110 * Math.exp(-(dt * dt) / (2 * 0.018 ** 2)) + 55 * Math.exp(-((dt - 0.16) ** 2) / (2 * 0.07 ** 2)));
        }
        v += 6 * Math.sin(2 * Math.PI * 60 * t) * (nome === "T8" ? 4 : 1);   // ruído de linha (pior em T8)
        d[i] = v + loc;
      }
      return d;
    });
    return {
      cab: { formato: "Demonstração sintética", paciente: "—", registro: "—", data: "", hora: "" },
      sfreq: fs, n,
      canais: nomes.map((nome, i) => ({ nome, nomeNorm: nome, unidade: "uV", prefiltro: "", idx: i })),
      dados,
      anotacoes: [
        { onset: 0, dur: 20, texto: "Olhos fechados" }, { onset: 20, dur: 10, texto: "Olhos abertos" },
        { onset: 30, dur: 15, texto: "Olhos fechados" }, { onset: 41.2, dur: 0.4, texto: "Espícula T7/P7" },
        { onset: 45, dur: 5, texto: "Olhos abertos" },
      ],
    };
  }

  // ------------------------------------------------------------------ montagens
  const BIPOLAR_LONG = [
    ["Fp1", "F7"], ["F7", "T7"], ["T7", "P7"], ["P7", "O1"],
    ["Fp1", "F3"], ["F3", "C3"], ["C3", "P3"], ["P3", "O1"],
    ["Fz", "Cz"], ["Cz", "Pz"],
    ["Fp2", "F4"], ["F4", "C4"], ["C4", "P4"], ["P4", "O2"],
    ["Fp2", "F8"], ["F8", "T8"], ["T8", "P8"], ["P8", "O2"],
  ];
  const BIPOLAR_TRANS = [
    ["F7", "Fp1"], ["Fp1", "Fp2"], ["Fp2", "F8"],
    ["F7", "F3"], ["F3", "Fz"], ["Fz", "F4"], ["F4", "F8"],
    ["T7", "C3"], ["C3", "Cz"], ["Cz", "C4"], ["C4", "T8"],
    ["P7", "P3"], ["P3", "Pz"], ["Pz", "P4"], ["P4", "P8"],
    ["P7", "O1"], ["O1", "O2"], ["O2", "P8"],
  ];

  function buildMontage(rec, tipo) {
    const idx = {};
    rec.canais.forEach((c, i) => { idx[c.nomeNorm] = i; });
    if (tipo === "original") return rec.canais.map((c, i) => ({ nome: c.nome, mais: [i], menos: [] }));
    if (tipo === "media") {
      const eeg = rec.canais.map((c, i) => i).filter((i) => isEEG(rec.canais[i].nomeNorm));
      return rec.canais.map((c, i) => ({ nome: c.nomeNorm + "–Média", mais: [i], menos: isEEG(c.nomeNorm) ? eeg : [] }));
    }
    const pares = tipo === "bip_long" ? BIPOLAR_LONG : BIPOLAR_TRANS;
    const der = pares.filter(([a, b]) => a in idx && b in idx).map(([a, b]) => ({ nome: `${a}–${b}`, mais: [idx[a]], menos: [idx[b]] }));
    return der.length ? der : null;
  }
  const isEEG = (n) => /^(Fp|AF|F|FC|FT|C|CP|T|TP|P|PO|O|I|A|M)(z|\d+)$/.test(n);

  // ------------------------------------------------------------------ filtros (biquads RBJ, fase zero)
  function biquad(tipo, f0, fs, Q) {
    const w0 = 2 * Math.PI * f0 / fs, cw = Math.cos(w0), sw = Math.sin(w0), alpha = sw / (2 * Q);
    let b0, b1, b2, a0, a1, a2;
    if (tipo === "lp") { b0 = (1 - cw) / 2; b1 = 1 - cw; b2 = (1 - cw) / 2; }
    else if (tipo === "hp") { b0 = (1 + cw) / 2; b1 = -(1 + cw); b2 = (1 + cw) / 2; }
    else { b0 = 1; b1 = -2 * cw; b2 = 1; }               // notch
    a0 = 1 + alpha; a1 = -2 * cw; a2 = 1 - alpha;
    return [b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0];
  }
  function aplica(x, c) {
    const [b0, b1, b2, a1, a2] = c, y = new Float32Array(x.length);
    let x1 = x[0], x2 = x[0], y1 = x[0], y2 = x[0];
    if (c.hp) { y1 = 0; y2 = 0; }
    for (let i = 0; i < x.length; i++) {
      const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
      x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v;
    }
    return y;
  }
  function filtfilt(x, c) {
    const f = aplica(x, c); f.reverse();
    const g = aplica(f, c); g.reverse();
    return g;
  }
  function filtrar(x, fs, cfg) {
    let y = x;
    if (cfg.hp > 0) { const c = biquad("hp", cfg.hp, fs, Math.SQRT1_2); c.hp = true; y = filtfilt(y, c); }
    if (cfg.lp > 0 && cfg.lp < fs / 2) y = filtfilt(y, biquad("lp", cfg.lp, fs, Math.SQRT1_2));
    if (cfg.notch > 0 && cfg.notch < fs / 2) y = filtfilt(y, biquad("notch", cfg.notch, fs, 30));
    return y;
  }

  // ------------------------------------------------------------------ FFT / Welch
  function fft(re, im) {
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) {
      let bit = n >> 1;
      for (; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; }
    }
    for (let len = 2; len <= n; len <<= 1) {
      const ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang);
      for (let i = 0; i < n; i += len) {
        let cr = 1, ci = 0;
        for (let j = 0; j < len / 2; j++) {
          const ur = re[i + j], ui = im[i + j];
          const vr = re[i + j + len / 2] * cr - im[i + j + len / 2] * ci;
          const vi = re[i + j + len / 2] * ci + im[i + j + len / 2] * cr;
          re[i + j] = ur + vr; im[i + j] = ui + vi;
          re[i + j + len / 2] = ur - vr; im[i + j + len / 2] = ui - vi;
          const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
        }
      }
    }
  }
  function welch(x, fs) {
    let nfft = 1;
    while (nfft < fs * 2) nfft <<= 1;
    if (x.length < nfft) { nfft = 1; while (nfft * 2 <= x.length) nfft <<= 1; }
    const hann = Float32Array.from({ length: nfft }, (_, i) => 0.5 - 0.5 * Math.cos(2 * Math.PI * i / (nfft - 1)));
    const U = hann.reduce((a, w) => a + w * w, 0);
    const psd = new Float64Array(nfft / 2 + 1);
    let nseg = 0;
    for (let ini = 0; ini + nfft <= x.length; ini += nfft / 2) {
      let media = 0;
      for (let i = 0; i < nfft; i++) media += x[ini + i];
      media /= nfft;
      const re = new Float64Array(nfft), im = new Float64Array(nfft);
      for (let i = 0; i < nfft; i++) re[i] = (x[ini + i] - media) * hann[i];
      fft(re, im);
      for (let k = 0; k <= nfft / 2; k++) psd[k] += (re[k] ** 2 + im[k] ** 2) / (fs * U) * (k > 0 && k < nfft / 2 ? 2 : 1);
      nseg++;
    }
    for (let k = 0; k < psd.length; k++) psd[k] /= Math.max(nseg, 1);
    return { f: Array.from({ length: psd.length }, (_, k) => k * fs / nfft), p: psd };
  }

  // ------------------------------------------------------------------ estado e desenho
  const st = { rec: null, montagem: [], t0: 0, sel: 0, cache: null };

  function cfg() {
    return {
      montagem: $("eeg-montage").value,
      janela: Number($("eeg-window").value),
      sens: Number($("eeg-sens").value),
      hp: Number($("eeg-hp").value), lp: Number($("eeg-lp").value), notch: Number($("eeg-notch").value),
      negUp: $("eeg-neg-up").checked,
    };
  }

  function segmento(c) {
    // devolve as derivações já montadas e filtradas para a janela atual (com margem)
    const rec = st.rec, fs = rec.sfreq;
    const pad = Math.round(fs * 3);
    const i0 = Math.max(0, Math.round(st.t0 * fs) - pad);
    const i1 = Math.min(rec.n, Math.round((st.t0 + c.janela) * fs) + pad);
    const fora0 = Math.round(st.t0 * fs) - i0;
    const len = Math.min(Math.round(c.janela * fs), rec.n - Math.round(st.t0 * fs));
    return st.montagem.map((d) => {
      const x = new Float32Array(i1 - i0);
      for (const k of d.mais) { const s = rec.dados[k]; for (let i = 0; i < x.length; i++) x[i] += s[i0 + i]; }
      if (d.menos.length) {
        const w = 1 / d.menos.length;
        for (const k of d.menos) { const s = rec.dados[k]; for (let i = 0; i < x.length; i++) x[i] -= w * s[i0 + i]; }
      }
      const y = filtrar(x, fs, c);
      return y.subarray(fora0, fora0 + len);
    });
  }

  function prepararCanvas(cv) {
    const dpr = window.devicePixelRatio || 1;
    const w = cv.clientWidth, h = cv.clientHeight;
    if (cv.width !== w * dpr || cv.height !== h * dpr) { cv.width = w * dpr; cv.height = h * dpr; }
    const ctx = cv.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w, h };
  }

  function render() {
    if (!st.rec) return;
    const c = cfg(), rec = st.rec, fs = rec.sfreq;
    const dur = rec.n / fs;
    st.t0 = Math.max(0, Math.min(st.t0, Math.max(0, dur - c.janela)));
    $("eeg-pos").max = Math.max(0, dur - c.janela).toFixed(1);
    $("eeg-pos").value = st.t0;
    const segs = segmento(c);
    st.cache = segs;
    const { ctx, w, h } = prepararCanvas($("eeg-canvas"));
    const esq = 82, dir = 10, topo = 18, base = 22;
    ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, w, h);
    const n = segs.length, passoY = (h - topo - base) / Math.max(n, 1);
    // grade de 1 s
    ctx.strokeStyle = "#e6e6e6"; ctx.lineWidth = 1; ctx.font = "11px sans-serif"; ctx.fillStyle = "#666";
    for (let s = Math.ceil(st.t0); s <= st.t0 + c.janela; s++) {
      const x = esq + (s - st.t0) / c.janela * (w - esq - dir);
      ctx.beginPath(); ctx.moveTo(x, topo); ctx.lineTo(x, h - base); ctx.stroke();
      ctx.fillText(s + " s", x - 8, h - 6);
    }
    // anotações
    for (const a of rec.anotacoes) {
      const a0 = a.onset, a1 = a.onset + (a.dur || 0);
      if (a1 < st.t0 || a0 > st.t0 + c.janela) continue;
      const x0 = esq + Math.max(0, a0 - st.t0) / c.janela * (w - esq - dir);
      const x1 = esq + Math.min(c.janela, a1 - st.t0) / c.janela * (w - esq - dir);
      ctx.fillStyle = a.dur > 0 ? "rgba(255,112,67,0.10)" : "rgba(255,112,67,0.9)";
      ctx.fillRect(x0, topo, Math.max(2, x1 - x0), h - topo - base);
      ctx.fillStyle = "#d84315"; ctx.fillText(a.texto.slice(0, 40), x0 + 3, topo - 5);
    }
    // traços
    const pxPorUV = passoY / c.sens / 2;   // sens = µV por meia distância entre canais
    const sinal = c.negUp ? -1 : 1;
    ctx.font = "11px monospace";
    segs.forEach((y, k) => {
      const y0 = topo + passoY * (k + 0.5);
      ctx.fillStyle = k === st.sel ? "#d32f2f" : "#333";
      ctx.fillText(st.montagem[k].nome.slice(0, 11), 4, y0 + 4);
      ctx.strokeStyle = k === st.sel ? "#d32f2f" : "#1f3b73";
      ctx.lineWidth = k === st.sel ? 1.2 : 0.8;
      ctx.beginPath();
      const step = Math.max(1, Math.floor(y.length / (w * 2)));
      for (let i = 0; i < y.length; i += step) {
        const x = esq + i / fs / c.janela * (w - esq - dir);
        let v = y0 + sinal * y[i] * pxPorUV;
        v = Math.max(topo - passoY, Math.min(h, v));
        if (i === 0) ctx.moveTo(x, v); else ctx.lineTo(x, v);
      }
      ctx.stroke();
    });
    // barra de escala
    ctx.strokeStyle = "#e15759"; ctx.lineWidth = 2;
    const yb = h - base - 4;
    ctx.beginPath(); ctx.moveTo(w - 16, yb); ctx.lineTo(w - 16, yb - c.sens * pxPorUV * 2); ctx.stroke();
    ctx.fillStyle = "#e15759"; ctx.font = "10px sans-serif";
    ctx.fillText(`${2 * c.sens} µV`, w - 70, yb - c.sens * pxPorUV);
    $("eeg-status").textContent =
      `${rec.cab.formato} · ${rec.canais.length} canais · ${fs.toFixed(1)} Hz · ${(dur / 60).toFixed(1)} min · ` +
      `janela ${st.t0.toFixed(1)}–${(st.t0 + c.janela).toFixed(1)} s · filtros: HP ${c.hp || "—"} / LP ${c.lp || "—"} / notch ${c.notch || "—"} Hz` +
      ` · polaridade ${c.negUp ? "negativo para cima (clínica)" : "positivo para cima"}`;
    renderPSD();
    renderPSDTodos();
  }

  // ------------------------------------------------------------------ PSD de todos os canais
  function posicaoDerivacao(d) {
    // posição de uma derivação: o eletrodo (+) ou, se houver um único (−), o ponto médio
    const nomes = st.rec.canais.map((c) => c.nomeNorm);
    const p = d.mais.map((i) => POS[nomes[i]]);
    if (p.some((v) => !v)) return null;
    if (d.menos.length === 1) {
      const q = POS[nomes[d.menos[0]]];
      if (!q) return null;
      return [(p[0][0] + q[0]) / 2, (p[0][1] + q[1]) / 2];
    }
    return p[0];
  }

  function coresEspaciais(posicoes) {
    // Como as "spatial colors" do MNE: R, G e B vêm das coordenadas normalizadas
    // (esquerda→direita, trás→frente, borda→vértice) dos canais presentes.
    const val = posicoes.filter(Boolean);
    if (!val.length) return posicoes.map(() => "#888");
    const xs = val.map((v) => v[0]), ys = val.map((v) => v[1]), zs = val.map((v) => 1 - Math.hypot(v[0], v[1]));
    const norm = (v, a) => (v - Math.min(...a)) / (Math.max(...a) - Math.min(...a) || 1);
    return posicoes.map((v) => {
      if (!v) return "#9e9e9e";
      const r = norm(v[0], xs), g = norm(v[1], ys), b = norm(1 - Math.hypot(v[0], v[1]), zs);
      return `rgb(${Math.round(30 + 200 * r)},${Math.round(30 + 180 * g)},${Math.round(30 + 200 * b)})`;
    });
  }

  function renderPSDTodos() {
    const cv = $("eeg-psd-todos");
    if (!cv || !st.cache) return;
    const fs = st.rec.sfreq;
    const { ctx, w, h } = prepararCanvas(cv);
    ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, w, h);
    const fmax = Math.min(fs / 2, 60);
    const esq = 54, base = 26, topo = 22, dir = 10;
    const espectros = st.cache.map((y) => {
      if (y.length < 64) return null;
      const { f, p } = welch(y, fs);
      const v = [];
      f.forEach((fi, k) => { if (fi >= 0.5 && fi <= fmax) v.push([fi, 10 * Math.log10(p[k] + 1e-12)]); });
      return v;
    });
    const todos = espectros.filter(Boolean).flat().map((v) => v[1]).sort((a, b) => a - b);
    if (!todos.length) return;
    const ymin = todos[Math.floor(todos.length * 0.002)], ymax = todos[todos.length - 1];
    const X = (fi) => esq + fi / fmax * (w - esq - dir);
    const Y = (v) => topo + (1 - (v - ymin) / (ymax - ymin + 1e-9)) * (h - topo - base);
    const posicoes = st.montagem.map(posicaoDerivacao);
    const cores = coresEspaciais(posicoes);
    st.insetPos = [];
    // grade e eixos
    ctx.strokeStyle = "#eee"; ctx.lineWidth = 1; ctx.font = "11px sans-serif"; ctx.fillStyle = "#555";
    for (let fi = 0; fi <= fmax; fi += 10) {
      ctx.beginPath(); ctx.moveTo(X(fi), topo); ctx.lineTo(X(fi), h - base); ctx.stroke();
      ctx.fillText(fi + "", X(fi) - 4, h - 8);
    }
    const passo = (ymax - ymin) > 40 ? 10 : 5;
    for (let v = Math.ceil(ymin / passo) * passo; v <= ymax; v += passo) {
      ctx.beginPath(); ctx.moveTo(esq, Y(v)); ctx.lineTo(w - dir, Y(v)); ctx.stroke();
      ctx.fillText(v + "", esq - 26, Y(v) + 4);
    }
    ctx.fillText("frequência (Hz)", w - 110, h - 8);
    ctx.save(); ctx.translate(13, h / 2 + 34); ctx.rotate(-Math.PI / 2); ctx.fillText("dB (µV²/Hz)", 0, 0); ctx.restore();
    // uma curva por canal (o selecionado por último, mais grosso)
    const ordem = espectros.map((_, k) => k).filter((k) => k !== st.sel).concat([st.sel]);
    for (const k of ordem) {
      const v = espectros[k];
      if (!v) continue;
      ctx.strokeStyle = cores[k]; ctx.globalAlpha = k === st.sel ? 1 : 0.75;
      ctx.lineWidth = k === st.sel ? 2.4 : 1;
      ctx.beginPath();
      v.forEach(([fi, y], i) => (i ? ctx.lineTo(X(fi), Y(y)) : ctx.moveTo(X(fi), Y(y))));
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
    ctx.fillStyle = "#333"; ctx.font = "11px sans-serif";
    ctx.fillText(`Espectro de todos os canais (Welch, janela visível) · destaque: ${st.montagem[st.sel].nome}`, esq, topo - 7);
    // cabeça em miniatura no canto superior direito, com a cor de cada canal
    const R = Math.min(52, (h - topo - base) / 2 - 8), cx = w - dir - R - 14, cy = topo + R + 10;
    ctx.fillStyle = "rgba(255,255,255,0.92)"; ctx.fillRect(cx - R - 12, cy - R - 12, 2 * R + 24, 2 * R + 22);
    ctx.strokeStyle = "#555"; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, 2 * Math.PI); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cx - R * 0.16, cy - R * 0.99); ctx.lineTo(cx, cy - R * 1.12); ctx.lineTo(cx + R * 0.16, cy - R * 0.99); ctx.stroke();
    for (const s of [-1, 1]) {
      ctx.beginPath(); ctx.ellipse(cx + s * R * 1.03, cy, R * 0.06, R * 0.18, 0, 0, 2 * Math.PI); ctx.stroke();
    }
    posicoes.forEach((p, k) => {
      if (!p) return;
      const px = cx + p[0] * R * 0.95, py = cy - p[1] * R * 0.95;
      st.insetPos.push([px, py, k]);
      ctx.fillStyle = cores[k];
      ctx.beginPath(); ctx.arc(px, py, k === st.sel ? 4.2 : 2.8, 0, 2 * Math.PI); ctx.fill();
      if (k === st.sel) { ctx.strokeStyle = "#000"; ctx.lineWidth = 1.2; ctx.stroke(); }
    });
    const semPos = posicoes.filter((p) => !p).length;
    if (semPos) {
      ctx.fillStyle = "#777"; ctx.font = "9px sans-serif"; ctx.textAlign = "center";
      ctx.fillText(`${semPos} sem posição (cinza)`, cx, cy + R + 8);
      ctx.textAlign = "left";
    }
  }

  function renderPSD() {
    const rec = st.rec, fs = rec.sfreq;
    const y = st.cache && st.cache[st.sel];
    const { ctx, w, h } = prepararCanvas($("eeg-psd"));
    ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, w, h);
    if (!y || y.length < 64) return;
    const { f, p } = welch(y, fs);
    const fmax = Math.min(fs / 2, 60);
    const esq = 50, base = 26, topo = 16;
    const val = [];
    f.forEach((fi, k) => { if (fi >= 0.5 && fi <= fmax) val.push([fi, Math.log10(p[k] + 1e-12)]); });
    const ymin = Math.min(...val.map((v) => v[1])), ymax = Math.max(...val.map((v) => v[1]));
    const X = (fi) => esq + fi / fmax * (w - esq - 10);
    const Y = (v) => topo + (1 - (v - ymin) / (ymax - ymin + 1e-9)) * (h - topo - base);
    const bandas = [["δ", 0.5, 4, "rgba(78,121,167,.13)"], ["θ", 4, 8, "rgba(89,161,79,.13)"], ["α", 8, 13, "rgba(242,142,43,.18)"],
                    ["β", 13, 30, "rgba(225,87,89,.12)"], ["γ", 30, fmax, "rgba(176,122,161,.12)"]];
    ctx.font = "11px sans-serif";
    for (const [nome, a, b, cor] of bandas) {
      ctx.fillStyle = cor; ctx.fillRect(X(a), topo, X(b) - X(a), h - topo - base);
      ctx.fillStyle = "#555"; ctx.fillText(nome, (X(a) + X(b)) / 2 - 3, topo - 3);
    }
    ctx.strokeStyle = "#d32f2f"; ctx.lineWidth = 1.4; ctx.beginPath();
    val.forEach(([fi, v], i) => (i ? ctx.lineTo(X(fi), Y(v)) : ctx.moveTo(X(fi), Y(v))));
    ctx.stroke();
    ctx.fillStyle = "#555";
    for (let fi = 0; fi <= fmax - 5; fi += 10) ctx.fillText(fi + "", X(fi) - 4, h - 8);
    ctx.fillText("frequência (Hz)", w - 100, h - 8);
    ctx.save(); ctx.translate(12, h / 2 + 30); ctx.rotate(-Math.PI / 2); ctx.fillText("log₁₀ µV²/Hz", 0, 0); ctx.restore();
    ctx.textAlign = "right";
    ctx.fillText(`Espectro (Welch, janela visível): ${st.montagem[st.sel].nome}`, w - 14, topo + 14);
    ctx.textAlign = "left";
  }

  function aplicarMontagem() {
    if (!st.rec) return;
    const tipo = $("eeg-montage").value;
    const m = buildMontage(st.rec, tipo);
    if (!m) {
      $("eeg-status").textContent = "Montagem bipolar indisponível: os nomes dos canais não seguem o sistema 10-20.";
      $("eeg-montage").value = "original";
      st.montagem = buildMontage(st.rec, "original");
    } else st.montagem = m;
    st.sel = Math.min(st.sel, st.montagem.length - 1);
    render();
  }

  function carregarRegistro(rec) {
    st.rec = rec; st.t0 = 0; st.sel = 0;
    const lista = $("eeg-ann");
    lista.innerHTML = '<option value="">— ir para anotação —</option>' +
      rec.anotacoes.slice(0, 500).map((a, i) => `<option value="${a.onset}">${a.onset.toFixed(1)} s · ${a.texto.replace(/</g, "")}</option>`).join("");
    aplicarMontagem();
  }

  // ------------------------------------------------------------------ eventos de interface
  function iniciar() {
    const raiz = $("eeg-viewer");
    if (!raiz || raiz.dataset.iniciado) return;
    raiz.dataset.iniciado = "1";
    ["eeg-montage"].forEach((id) => $(id).addEventListener("change", aplicarMontagem));
    ["eeg-window", "eeg-sens", "eeg-hp", "eeg-lp", "eeg-notch", "eeg-neg-up"].forEach((id) => $(id).addEventListener("change", render));
    $("eeg-pos").addEventListener("input", (e) => { st.t0 = Number(e.target.value); render(); });
    $("eeg-prev").addEventListener("click", () => { st.t0 -= cfg().janela; render(); });
    $("eeg-next").addEventListener("click", () => { st.t0 += cfg().janela; render(); });
    $("eeg-ann").addEventListener("change", (e) => { if (e.target.value !== "") { st.t0 = Math.max(0, Number(e.target.value) - 1); render(); } });
    $("eeg-demo").addEventListener("click", () => carregarRegistro(gerarDemo()));
    $("eeg-real").addEventListener("click", () => {
      $("eeg-status").textContent = "Baixando exemplo real (PhysioNet EEGBCI)…";
      fetch(raiz.dataset.exemplo)
        .then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
        .then((ab) => carregarRegistro(parseEDF(ab)))
        .catch((err) => { $("eeg-status").textContent = "Não foi possível baixar o exemplo: " + err.message; });
    });
    $("eeg-file").addEventListener("change", (e) => {
      const f = e.target.files[0];
      if (!f) return;
      $("eeg-status").textContent = `Lendo ${f.name}…`;
      const leitor = new FileReader();
      leitor.onload = () => {
        try { carregarRegistro(parseEDF(leitor.result)); }
        catch (err) { $("eeg-status").textContent = "Erro ao ler o arquivo: " + err.message; }
      };
      leitor.readAsArrayBuffer(f);
    });
    if ($("eeg-psd-todos")) $("eeg-psd-todos").addEventListener("click", (e) => {
      // clique num ponto da cabeça em miniatura seleciona o canal
      if (!st.rec || !st.insetPos) return;
      const r = e.target.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      let melhor = null, dmin = 8;
      for (const [px, py, k] of st.insetPos) { const d = Math.hypot(px - x, py - y); if (d < dmin) { dmin = d; melhor = k; } }
      if (melhor !== null) { st.sel = melhor; render(); }
    });
    $("eeg-canvas").addEventListener("click", (e) => {
      if (!st.rec) return;
      const r = e.target.getBoundingClientRect();
      const k = Math.floor((e.clientY - r.top - 18) / ((r.height - 40) / st.montagem.length));
      if (k >= 0 && k < st.montagem.length) { st.sel = k; render(); }
    });
    carregarRegistro(gerarDemo());
  }

  // ouvintes globais (registrados uma única vez)
  if (typeof document !== "undefined" && document.addEventListener) {
    document.addEventListener("keydown", (e) => {
      if (!st.rec || !$("eeg-viewer") || ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      if (e.key === "ArrowRight") { st.t0 += cfg().janela / (e.shiftKey ? 1 : 4); render(); e.preventDefault(); }
      if (e.key === "ArrowLeft") { st.t0 -= cfg().janela / (e.shiftKey ? 1 : 4); render(); e.preventDefault(); }
    });
    window.addEventListener("resize", () => { if ($("eeg-viewer")) render(); });
  }

  // Compatível com a navegação instantânea do Material for MkDocs
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(iniciar);
  else document.addEventListener("DOMContentLoaded", iniciar);

  // exporta para testes
  window.EEGViewer = { parseEDF, parseTAL, welch, filtrar, normalizarNome, buildMontage, gerarDemo, coresEspaciais, POS };
})();
