/**
 * Interactive Web Audio Lambdoma Studio for geometor.kayser
 *
 * Pure standalone browser JavaScript (zero inline <script> inside any SVG).
 * Activates automatically when #kayser-lambdoma-studio is present on the page.
 * Synthesizes exact rational ratios p / q via Web Audio API, supports Matrix
 * and Diamond layouts, harmonic chord presets, polyphonic hold mode, and
 * client-side Scala (.scl) and 16-bit PCM WAV downloads.
 */
(function () {
  "use strict";

  function gcd(a, b) {
    let x = Math.abs(a);
    let y = Math.abs(b);
    while (y !== 0) {
      const t = x % y;
      x = y;
      y = t;
    }
    return x || 1;
  }

  function primeFactorize(num, den) {
    const exp = {};
    function factorInto(n, sign) {
      let v = n;
      let d = 2;
      while (d * d <= v) {
        while (v % d === 0) {
          exp[d] = (exp[d] || 0) + sign;
          v = Math.floor(v / d);
        }
        d += 1;
      }
      if (v > 1) {
        exp[v] = (exp[v] || 0) + sign;
      }
    }
    factorInto(num, 1);
    factorInto(den, -1);
    const entries = Object.keys(exp)
      .map(Number)
      .sort((a, b) => a - b)
      .filter((p) => exp[p] !== 0)
      .map((p) => [p, exp[p]]);
    const limit = entries.length ? entries[entries.length - 1][0] : 1;
    return { entries, limit };
  }

  function octaveReduce(p, q) {
    let np = p;
    let nq = q;
    while (np >= 2 * nq) {
      nq *= 2;
    }
    while (np < nq) {
      np *= 2;
    }
    const g = gcd(np, nq);
    return [np / g, nq / g];
  }

  function limitClass(limit) {
    if (limit <= 2) return "limit-2";
    if (limit === 3) return "limit-3";
    if (limit === 5) return "limit-5";
    return "limit-7";
  }

  function formatFactors(entries) {
    if (!entries.length) return "1 (unison)";
    return entries.map(([p, e]) => (e === 1 ? `${p}` : `${p}^${e}`)).join(" · ");
  }

  function centsOf(p, q) {
    return 1200 * Math.log2(p / q);
  }

  function buildScalaText(pairs, baseName) {
    const seen = new Map();
    seen.set("2/1", [2, 1]);
    for (const [p, q] of pairs) {
      const [rp, rq] = octaveReduce(p, q);
      if (rp > rq) {
        seen.set(`${rp}/${rq}`, [rp, rq]);
      }
    }
    const sorted = Array.from(seen.values()).sort((a, b) => a[0] / a[1] - b[0] / b[1]);
    const lines = [
      `! ${baseName}.scl`,
      "! Generated live by geometor.kayser Web Audio Lambdoma Studio",
      `Exact rational Lambdoma selection (${sorted.length} degrees)`,
      ` ${sorted.length}`,
      "!",
      ...sorted.map(([a, b]) => ` ${a}/${b}`),
    ];
    return lines.join("\n") + "\n";
  }

  function buildWavBlob(pairs, baseHz, durationSec) {
    const sampleRate = 44100;
    const nFrames = Math.max(1, Math.floor(sampleRate * durationSec));
    const fade = Math.min(Math.floor(nFrames / 8), Math.floor(sampleRate / 80));
    const freqs = pairs.map(([p, q]) => (baseHz * p) / q);
    const harmonics = [
      [1, 1.0],
      [2, 1.0 / 3.0],
      [3, 1.0 / 6.0],
    ];
    const ampSum = harmonics.reduce((acc, h) => acc + h[1], 0);
    const scale = (0.85 * 32767) / (Math.max(1, freqs.length) * ampSum);

    const dataSize = nFrames * 2;
    const buffer = new ArrayBuffer(44 + dataSize);
    const view = new DataView(buffer);

    function writeStr(offset, text) {
      for (let i = 0; i < text.length; i += 1) {
        view.setUint8(offset + i, text.charCodeAt(i));
      }
    }
    writeStr(0, "RIFF");
    view.setUint32(4, 36 + dataSize, true);
    writeStr(8, "WAVE");
    writeStr(12, "fmt ");
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true);
    view.setUint16(22, 1, true);
    view.setUint32(24, sampleRate, true);
    view.setUint32(28, sampleRate * 2, true);
    view.setUint16(32, 2, true);
    view.setUint16(34, 16, true);
    writeStr(36, "data");
    view.setUint32(40, dataSize, true);

    const twoPiSr = (2 * Math.PI) / sampleRate;
    for (let i = 0; i < nFrames; i += 1) {
      let env = 1.0;
      if (i < fade) {
        env = 0.5 * (1 - Math.cos((Math.PI * i) / fade));
      } else if (nFrames - 1 - i < fade) {
        env = 0.5 * (1 - Math.cos((Math.PI * (nFrames - 1 - i)) / fade));
      }
      let acc = 0;
      for (let fIdx = 0; fIdx < freqs.length; fIdx += 1) {
        const basePhase = twoPiSr * freqs[fIdx] * i;
        for (let hIdx = 0; hIdx < harmonics.length; hIdx += 1) {
          acc += harmonics[hIdx][1] * Math.sin(basePhase * harmonics[hIdx][0]);
        }
      }
      const sample = Math.max(-32767, Math.min(32767, Math.round(acc * env * scale)));
      view.setInt16(44 + i * 2, sample, true);
    }
    return new Blob([buffer], { type: "audio/wav" });
  }

  function triggerDownload(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function initStudio(root) {
    const order = parseInt(root.dataset.order || "8", 10);
    let baseHz = 256;
    let waveform = "monochord";
    let holdMode = false;
    let layoutMode = "matrix";
    let audioCtx = null;
    const activeNodes = new Map(); // key "p:q" -> { oscs, gain, p, q }

    function ensureAudio() {
      if (!audioCtx) {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return null;
        audioCtx = new AudioCtx();
      }
      if (audioCtx.state === "suspended") {
        audioCtx.resume();
      }
      return audioCtx;
    }

    function startVoice(p, q, sustained) {
      const ctx = ensureAudio();
      if (!ctx) return;
      const key = `${p}:${q}`;
      if (activeNodes.has(key)) {
        stopVoice(key);
        if (sustained) return;
      }

      const now = ctx.currentTime;
      const freq = (baseHz * p) / q;
      const master = ctx.createGain();
      master.gain.setValueAtTime(0.0001, now);
      const targetGain = sustained ? 0.14 : 0.22;
      master.gain.exponentialRampToValueAtTime(targetGain, now + 0.025);
      master.connect(ctx.destination);

      const partials =
        waveform === "sine"
          ? [[1, 1.0, "sine"]]
          : waveform === "organ"
            ? [
                [1, 0.7, "sine"],
                [2, 0.35, "sine"],
                [3, 0.2, "sine"],
              ]
            : [
                [1, 0.8, "triangle"],
                [2, 0.25, "sine"],
              ];

      const oscs = partials.map(([mult, amp, type]) => {
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = type;
        osc.frequency.setValueAtTime(freq * mult, now);
        g.gain.setValueAtTime(amp, now);
        osc.connect(g);
        g.connect(master);
        osc.start(now);
        return osc;
      });

      const record = { oscs, gain: master, p, q };
      activeNodes.set(key, record);
      updateCellStates();
      updateInspector(p, q);

      if (!sustained) {
        const releaseAt = now + 0.85;
        master.gain.setValueAtTime(targetGain, releaseAt);
        master.gain.exponentialRampToValueAtTime(0.0001, releaseAt + 0.35);
        oscs.forEach((osc) => osc.stop(releaseAt + 0.38));
        setTimeout(() => {
          if (activeNodes.get(key) === record) {
            activeNodes.delete(key);
            updateCellStates();
          }
        }, 1250);
      }
    }

    function stopVoice(key) {
      const rec = activeNodes.get(key);
      if (!rec || !audioCtx) return;
      const now = audioCtx.currentTime;
      try {
        rec.gain.gain.cancelScheduledValues(now);
        rec.gain.gain.setValueAtTime(Math.max(0.0001, rec.gain.gain.value), now);
        rec.gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.09);
        rec.oscs.forEach((osc) => osc.stop(now + 0.11));
      } catch (_err) {
        // Ignore already-stopped oscillators
      }
      activeNodes.delete(key);
      updateCellStates();
    }

    function stopAll() {
      Array.from(activeNodes.keys()).forEach((k) => stopVoice(k));
    }

    function playPreset(pairs, label) {
      stopAll();
      pairs.forEach(([p, q]) => startVoice(p, q, holdMode));
      const statusEl = root.querySelector(".kls-preset-label");
      if (statusEl) {
        statusEl.textContent = label;
      }
    }

    // Build Studio UI
    root.innerHTML = `
      <div class="kls-toolbar">
        <label class="kls-control">
          <span>Fundamental f₀</span>
          <select class="kls-base-hz">
            <option value="256" selected>256 Hz (Pythagorean C4 = 2⁸)</option>
            <option value="261.625565">261.63 Hz (Concert C4)</option>
            <option value="220">220 Hz (A3)</option>
            <option value="432">432 Hz (Pythagorean A4)</option>
          </select>
        </label>
        <label class="kls-control">
          <span>Timbre</span>
          <select class="kls-waveform">
            <option value="monochord" selected>Monochord (Triangle + 2nd)</option>
            <option value="sine">Pure Sine</option>
            <option value="organ">Harmonic Organ (1+2+3)</option>
          </select>
        </label>
        <button type="button" class="kls-btn kls-hold-btn" aria-pressed="false">Chord Hold: OFF</button>
        <button type="button" class="kls-btn kls-layout-btn">View: Matrix</button>
        <button type="button" class="kls-btn kls-stop-btn">Stop All</button>
      </div>
      <div class="kls-presets">
        <span class="kls-presets-title">Exact Presets:</span>
        <button type="button" class="kls-chip" data-preset="dur">Dur Major (4:5:6)</button>
        <button type="button" class="kls-chip" data-preset="moll">Moll Minor (10:12:15)</button>
        <button type="button" class="kls-chip" data-preset="tetractys">Tetractys (1:2:3:4)</button>
        <button type="button" class="kls-chip" data-preset="septimal">Septimal 7th (4:5:6:7)</button>
        <button type="button" class="kls-chip" data-preset="paestum">Paestum Hera II (3:7 → 7/6)</button>
        <span class="kls-preset-label"></span>
      </div>
      <div class="kls-grid-wrap">
        <div class="kls-grid" role="grid" aria-label="Interactive Lambdoma Just-Intonation Lattice"></div>
      </div>
      <div class="kls-inspector">
        <div class="kls-inspect-readout">
          Click any <strong>(p, q)</strong> node to sound its exact frequency <code>f₀ · p/q</code>.
        </div>
        <div class="kls-export-bar">
          <button type="button" class="kls-btn kls-dl-scl">Download Scala (.scl)</button>
          <button type="button" class="kls-btn kls-dl-wav">Download Chord (.wav)</button>
        </div>
      </div>
    `;

    const gridEl = root.querySelector(".kls-grid");
    const readoutEl = root.querySelector(".kls-inspect-readout");
    const cellButtons = new Map();

    function renderGrid() {
      gridEl.innerHTML = "";
      cellButtons.clear();
      gridEl.className = `kls-grid kls-layout-${layoutMode}`;
      gridEl.style.setProperty("--kls-order", String(order));

      if (layoutMode === "matrix") {
        for (let q = 1; q <= order; q += 1) {
          for (let p = 1; p <= order; p += 1) {
            const btn = makeCellButton(p, q);
            gridEl.appendChild(btn);
            cellButtons.set(`${p}:${q}`, btn);
          }
        }
      } else {
        // Diamond layout: rows by depth y = p + q (2..2*order)
        for (let depth = 2; depth <= 2 * order; depth += 1) {
          const rowDiv = document.createElement("div");
          rowDiv.className = "kls-diamond-row";
          const pMin = Math.max(1, depth - order);
          const pMax = Math.min(order, depth - 1);
          for (let p = pMin; p <= pMax; p += 1) {
            const q = depth - p;
            const btn = makeCellButton(p, q);
            rowDiv.appendChild(btn);
            cellButtons.set(`${p}:${q}`, btn);
          }
          gridEl.appendChild(rowDiv);
        }
      }
      updateCellStates();
    }

    function makeCellButton(p, q) {
      const g = gcd(p, q);
      const rp = p / g;
      const rq = q / g;
      const pf = primeFactorize(rp, rq);
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `kls-cell ${limitClass(pf.limit)}${p === q ? " is-unison" : ""}${g > 1 ? " is-harmonic-multiple" : ""}`;
      btn.dataset.p = String(p);
      btn.dataset.q = String(q);
      btn.title = `(${p}, ${q}) = ${rp}/${rq} · ${centsOf(rp, rq).toFixed(2)} cents`;
      btn.innerHTML = `<span class="kls-ratio">${p}/${q}</span>${g > 1 ? `<span class="kls-red">${rp}/${rq}</span>` : ""}`;
      btn.addEventListener("click", () => startVoice(p, q, holdMode));
      return btn;
    }

    function updateCellStates() {
      cellButtons.forEach((btn, key) => {
        btn.classList.toggle("is-active", activeNodes.has(key));
      });
    }

    let lastPair = [1, 1];
    function updateInspector(p, q) {
      lastPair = [p, q];
      const g = gcd(p, q);
      const rp = p / g;
      const rq = q / g;
      const [op, oq] = octaveReduce(rp, rq);
      const pf = primeFactorize(rp, rq);
      const freq = (baseHz * p) / q;
      const activeList = Array.from(activeNodes.values()).map((v) => `${v.p}/${v.q}`);
      readoutEl.innerHTML = `
        <strong>Node (${p}, ${q})</strong> ·
        Reduced: <code>${rp}/${rq}</code> ·
        Octave [1, 2): <code>${op}/${oq}</code> ·
        Prime factors: <code>${formatFactors(pf.entries)}</code> (${pf.limit}-limit) ·
        Cents: <code>${centsOf(rp, rq).toFixed(2)} ¢</code> ·
        Pitch: <code>${freq.toFixed(2)} Hz</code>
        ${activeList.length > 1 ? `<br/>Active chord: <code>${activeList.join(" : ")}</code>` : ""}
      `;
    }

    root.querySelector(".kls-base-hz").addEventListener("change", (ev) => {
      baseHz = parseFloat(ev.target.value);
      updateInspector(lastPair[0], lastPair[1]);
    });

    root.querySelector(".kls-waveform").addEventListener("change", (ev) => {
      waveform = ev.target.value;
    });

    const holdBtn = root.querySelector(".kls-hold-btn");
    holdBtn.addEventListener("click", () => {
      holdMode = !holdMode;
      holdBtn.textContent = holdMode ? "Chord Hold: ON" : "Chord Hold: OFF";
      holdBtn.setAttribute("aria-pressed", String(holdMode));
      holdBtn.classList.toggle("is-on", holdMode);
      if (!holdMode) stopAll();
    });

    const layoutBtn = root.querySelector(".kls-layout-btn");
    layoutBtn.addEventListener("click", () => {
      layoutMode = layoutMode === "matrix" ? "diamond" : "matrix";
      layoutBtn.textContent = layoutMode === "matrix" ? "View: Matrix" : "View: Diamond";
      renderGrid();
    });

    root.querySelector(".kls-stop-btn").addEventListener("click", stopAll);

    const PRESETS = {
      dur: {
        label: "Dur Major Triad 4:5:6 (1/1, 5/4, 3/2)",
        pairs: [
          [4, 4],
          [5, 4],
          [6, 4],
        ],
      },
      moll: {
        label: "Moll Minor Triad 10:12:15 (1/1, 6/5, 3/2)",
        pairs: [
          [5, 5],
          [6, 5],
          [3, 2],
        ],
      },
      tetractys: {
        label: "Pythagorean Tetractys (1/1, 4/3, 3/2, 2/1)",
        pairs: [
          [1, 1],
          [4, 3],
          [3, 2],
          [2, 1],
        ],
      },
      septimal: {
        label: "Septimal Harmonic Seventh 4:5:6:7 (1/1, 5/4, 3/2, 7/4)",
        pairs: [
          [4, 4],
          [5, 4],
          [6, 4],
          [7, 4],
        ],
      },
      paestum: {
        label: "Paestum Hera II Septimal Interval (1/1, 7/6, 3/2, 7/4)",
        pairs: [
          [1, 1],
          [7, 6],
          [3, 2],
          [7, 4],
        ],
      },
    };

    root.querySelectorAll(".kls-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        const spec = PRESETS[chip.dataset.preset];
        if (spec) playPreset(spec.pairs, spec.label);
      });
    });

    root.querySelector(".kls-dl-scl").addEventListener("click", () => {
      const pairs = activeNodes.size
        ? Array.from(activeNodes.values()).map((v) => [v.p, v.q])
        : Array.from(cellButtons.values()).map((b) => [
            parseInt(b.dataset.p, 10),
            parseInt(b.dataset.q, 10),
          ]);
      const scl = buildScalaText(pairs, `kayser_lambdoma_${order}`);
      triggerDownload(new Blob([scl], { type: "text/plain;charset=utf-8" }), `kayser_lambdoma_${order}.scl`);
    });

    root.querySelector(".kls-dl-wav").addEventListener("click", () => {
      const pairs = activeNodes.size
        ? Array.from(activeNodes.values()).map((v) => [v.p, v.q])
        : [
            [4, 4],
            [5, 4],
            [6, 4],
          ];
      const blob = buildWavBlob(pairs, baseHz, 1.4);
      triggerDownload(blob, "kayser_lambdoma_chord.wav");
    });

    renderGrid();
  }

  document.addEventListener("DOMContentLoaded", () => {
    const studio = document.getElementById("kayser-lambdoma-studio");
    if (studio) {
      initStudio(studio);
    }
  });
})();
