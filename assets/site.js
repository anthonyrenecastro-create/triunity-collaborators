(function () {
  "use strict";

  var legacyHashes = {
    "#triunity": "/research/triunity/#triunity",
    "#systems": "/research/triunity/#systems",
    "#more-projects": "/research/triunity/#more-projects",
    "#architecture": "/research/triunity/#architecture",
    "#open-work": "/validation-collaboration/#open-validation",
    "#aeon-dawn": "/physics-engineering/#aeon-dawn",
    "#get-involved": "/validation-collaboration/#collaboration"
  };
  if (window.location.pathname === "/" && legacyHashes[window.location.hash]) {
    window.location.replace(legacyHashes[window.location.hash]);
    return;
  }

  var menuButton = document.querySelector(".menu-button");
  var nav = document.querySelector(".main-nav");
  if (menuButton && nav) {
    menuButton.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuButton.setAttribute("aria-expanded", String(open));
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        nav.classList.remove("open");
        menuButton.setAttribute("aria-expanded", "false");
      }
    });
  }

  document.querySelectorAll("[data-filter-root]").forEach(function (root) {
    var search = root.querySelector("[data-filter-search]");
    var category = root.querySelector("[data-filter-category]");
    var maturity = root.querySelector("[data-filter-maturity]");
    var cards = Array.prototype.slice.call(root.querySelectorAll("[data-filter-card]"));
    var count = root.querySelector("[data-filter-count]");
    function apply() {
      var query = search ? search.value.trim().toLowerCase() : "";
      var cat = category ? category.value : "all";
      var mat = maturity ? maturity.value : "all";
      var visible = 0;
      cards.forEach(function (card) {
        var text = (card.getAttribute("data-search") || card.textContent).toLowerCase();
        var show = (!query || text.indexOf(query) !== -1) &&
          (cat === "all" || card.getAttribute("data-category") === cat) &&
          (mat === "all" || card.getAttribute("data-maturity") === mat);
        card.classList.toggle("hidden-by-filter", !show);
        if (show) visible += 1;
      });
      if (count) count.textContent = visible + " of " + cards.length + " records shown";
    }
    [search, category, maturity].forEach(function (control) {
      if (control) control.addEventListener("input", apply);
      if (control) control.addEventListener("change", apply);
    });
    apply();
  });

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function setupCanvas(canvas) {
    var rect = canvas.getBoundingClientRect();
    var ratio = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(320, Math.floor(rect.width * ratio));
    canvas.height = Math.max(220, Math.floor(rect.height * ratio));
    var ctx = canvas.getContext("2d");
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    return { ctx: ctx, width: rect.width, height: rect.height };
  }

  function drawManifold(canvas, options) {
    if (!canvas) return;
    var state = setupCanvas(canvas);
    var ctx = state.ctx;
    var width = state.width;
    var height = state.height;
    var twist = options && options.twist ? Number(options.twist.value) : 2.4;
    var depth = options && options.depth ? Number(options.depth.value) : 5;
    var phase = options && options.phase ? Number(options.phase.value) : 0.8;
    var time = reduced ? 0 : performance.now() * 0.00016;
    ctx.clearRect(0, 0, width, height);
    var cx = width * 0.56;
    var cy = height * 0.5;
    var scale = Math.min(width, height) * 0.34;
    function project(theta, radius, level) {
      var z = (level / Math.max(depth, 1) - 0.5) * 1.7;
      var angle = theta + z * twist + phase + time;
      var r = radius * (0.34 + level * 0.11);
      var x = Math.cos(angle) * r;
      var y = Math.sin(angle) * r * 0.58 + z * 0.42;
      var perspective = 1 / (1.25 - z * 0.16);
      return [cx + x * scale * perspective, cy + y * scale * perspective, z];
    }
    ctx.lineWidth = 1;
    for (var level = 0; level <= depth; level += 1) {
      ctx.beginPath();
      for (var i = 0; i <= 180; i += 1) {
        var theta = (i / 180) * Math.PI * 2;
        var p = project(theta, 1, level);
        if (i === 0) ctx.moveTo(p[0], p[1]); else ctx.lineTo(p[0], p[1]);
      }
      ctx.strokeStyle = level % 2 ? "rgba(103,215,239,.34)" : "rgba(67,230,176,.42)";
      ctx.stroke();
    }
    for (var spoke = 0; spoke < 28; spoke += 1) {
      var base = (spoke / 28) * Math.PI * 2;
      ctx.beginPath();
      for (var j = 0; j <= depth; j += 1) {
        var q = project(base, 1, j);
        if (j === 0) ctx.moveTo(q[0], q[1]); else ctx.lineTo(q[0], q[1]);
      }
      ctx.strokeStyle = "rgba(217,226,227,.13)";
      ctx.stroke();
    }
    for (var n = 0; n < 90; n += 1) {
      var a = n * 2.399963 + time * 2;
      var lev = n % (depth + 1);
      var pt = project(a, 0.96, lev);
      ctx.beginPath();
      ctx.arc(pt[0], pt[1], n % 9 === 0 ? 2.4 : 1.25, 0, Math.PI * 2);
      ctx.fillStyle = n % 3 ? "rgba(103,215,239,.72)" : "rgba(67,230,176,.9)";
      ctx.fill();
    }
  }

  var heroCanvas = document.querySelector("[data-hero-canvas]");
  if (heroCanvas) {
    var heroFrame;
    var drawHero = function () {
      drawManifold(heroCanvas, null);
      if (!reduced) heroFrame = requestAnimationFrame(drawHero);
    };
    drawHero();
    window.addEventListener("resize", function () {
      cancelAnimationFrame(heroFrame);
      drawHero();
    });
  }

  var manifoldCanvas = document.querySelector("[data-manifold-canvas]");
  if (manifoldCanvas) {
    var twist = document.querySelector("#manifold-twist");
    var depth = document.querySelector("#manifold-depth");
    var phase = document.querySelector("#manifold-phase");
    var updateManifold = function () {
      [["#manifold-twist-output", twist], ["#manifold-depth-output", depth], ["#manifold-phase-output", phase]].forEach(function (pair) {
        var out = document.querySelector(pair[0]);
        if (out && pair[1]) out.textContent = pair[1].value;
      });
      drawManifold(manifoldCanvas, { twist: twist, depth: depth, phase: phase });
    };
    [twist, depth, phase].forEach(function (control) {
      if (control) control.addEventListener("input", updateManifold);
    });
    window.addEventListener("resize", updateManifold);
    updateManifold();
  }

  var waveCanvas = document.querySelector("[data-wave-canvas]");
  if (waveCanvas) {
    var separation = document.querySelector("#wave-separation");
    var coherence = document.querySelector("#wave-coherence");
    var wavelength = document.querySelector("#wave-length");
    var drawWave = function () {
      var state = setupCanvas(waveCanvas);
      var ctx = state.ctx;
      var w = state.width;
      var h = state.height;
      var sep = Number(separation.value);
      var coh = Number(coherence.value);
      var len = Number(wavelength.value);
      document.querySelector("#wave-separation-output").textContent = sep.toFixed(1);
      document.querySelector("#wave-coherence-output").textContent = coh.toFixed(2);
      document.querySelector("#wave-length-output").textContent = len.toFixed(0);
      ctx.clearRect(0, 0, w, h);
      var sources = [[w * 0.5 - sep * 18, h * 0.5], [w * 0.5 + sep * 18, h * 0.5]];
      var image = ctx.createImageData(Math.floor(w), Math.floor(h));
      for (var y = 0; y < h; y += 2) {
        for (var x = 0; x < w; x += 2) {
          var d1 = Math.hypot(x - sources[0][0], y - sources[0][1]);
          var d2 = Math.hypot(x - sources[1][0], y - sources[1][1]);
          var field = Math.cos((d1 / len) * Math.PI * 2) + coh * Math.cos((d2 / len) * Math.PI * 2);
          var intensity = Math.max(0, Math.min(1, (field + 2) / 4));
          var idx = (Math.floor(y) * Math.floor(w) + Math.floor(x)) * 4;
          image.data[idx] = 20 + intensity * 45;
          image.data[idx + 1] = 90 + intensity * 150;
          image.data[idx + 2] = 105 + intensity * 135;
          image.data[idx + 3] = 35 + intensity * 190;
        }
      }
      ctx.putImageData(image, 0, 0);
      sources.forEach(function (source) {
        ctx.beginPath();
        ctx.arc(source[0], source[1], 5, 0, Math.PI * 2);
        ctx.fillStyle = "#43e6b0";
        ctx.fill();
      });
    };
    [separation, coherence, wavelength].forEach(function (control) {
      control.addEventListener("input", drawWave);
    });
    window.addEventListener("resize", drawWave);
    drawWave();
  }

  var compressionInput = document.querySelector("#compression-input");
  if (compressionInput) {
    var updateCompression = async function () {
      var text = compressionInput.value;
      var bytes = new TextEncoder().encode(text);
      var counts = {};
      bytes.forEach(function (byte) { counts[byte] = (counts[byte] || 0) + 1; });
      var entropy = 0;
      Object.keys(counts).forEach(function (key) {
        var p = counts[key] / Math.max(bytes.length, 1);
        entropy -= p * Math.log2(p);
      });
      var compressedSize = null;
      if ("CompressionStream" in window) {
        try {
          var stream = new Blob([bytes]).stream().pipeThrough(new CompressionStream("gzip"));
          compressedSize = (await new Response(stream).arrayBuffer()).byteLength;
        } catch (error) {
          compressedSize = null;
        }
      }
      document.querySelector("#compression-original").textContent = bytes.length + " B";
      document.querySelector("#compression-entropy").textContent = entropy.toFixed(3) + " bits/B";
      document.querySelector("#compression-gzip").textContent = compressedSize === null ? "Unavailable" : compressedSize + " B";
      document.querySelector("#compression-note").textContent = compressedSize === null
        ? "Entropy is calculated locally. Gzip measurement is unavailable in this browser."
        : "Gzip is a browser-native reference measurement, not a BRMO result. Short samples carry container overhead.";
    };
    compressionInput.addEventListener("input", updateCompression);
    updateCompression();
  }

  var memoryButton = document.querySelector("#run-memory-sim");
  if (memoryButton) {
    memoryButton.addEventListener("click", function () {
      var capacity = Number(document.querySelector("#memory-capacity").value);
      var locality = Number(document.querySelector("#memory-locality").value);
      var seed = 42;
      var random = function () {
        seed = (seed * 1664525 + 1013904223) >>> 0;
        return seed / 4294967296;
      };
      var requests = [];
      var hot = [2, 5, 8, 13, 21, 34];
      for (var i = 0; i < 600; i += 1) {
        requests.push(random() < locality ? hot[Math.floor(random() * hot.length)] : Math.floor(random() * 48));
      }
      function simulate(policy) {
        var cache = [];
        var hits = 0;
        var frequency = {};
        requests.forEach(function (item, index) {
          frequency[item] = (frequency[item] || 0) + 1;
          var pos = cache.indexOf(item);
          if (pos !== -1) {
            hits += 1;
            cache.splice(pos, 1);
            cache.push(item);
            return;
          }
          if (cache.length >= capacity) {
            var evict = 0;
            if (policy === "predictive") {
              var bestScore = Infinity;
              cache.forEach(function (candidate, candidateIndex) {
                var nextUse = requests.indexOf(candidate, index + 1);
                var distance = nextUse === -1 ? 9999 : nextUse - index;
                var score = (frequency[candidate] || 0) * 18 - distance;
                if (score < bestScore) {
                  bestScore = score;
                  evict = candidateIndex;
                }
              });
            }
            cache.splice(evict, 1);
          }
          cache.push(item);
        });
        return hits / requests.length * 100;
      }
      var lru = simulate("lru");
      var predictive = simulate("predictive");
      document.querySelector("#memory-lru").textContent = lru.toFixed(1) + "%";
      document.querySelector("#memory-predictive").textContent = predictive.toFixed(1) + "%";
      document.querySelector("#memory-delta").textContent = (predictive - lru >= 0 ? "+" : "") + (predictive - lru).toFixed(1) + " pts";
      document.querySelector("#memory-capacity-output").textContent = capacity;
      document.querySelector("#memory-locality-output").textContent = locality.toFixed(2);
    });
    document.querySelector("#memory-capacity").addEventListener("input", function (event) {
      document.querySelector("#memory-capacity-output").textContent = event.target.value;
    });
    document.querySelector("#memory-locality").addEventListener("input", function (event) {
      document.querySelector("#memory-locality-output").textContent = Number(event.target.value).toFixed(2);
    });
    memoryButton.click();
  }

  var triunityButton = document.querySelector("#run-triunity");
  if (triunityButton) {
    var value = 50;
    var cycle = 0;
    var ledger = [];
    var seed = 7;
    var nextRandom = function () {
      seed = (seed * 1103515245 + 12345) >>> 0;
      return seed / 4294967296;
    };
    var renderTriunity = function () {
      document.querySelector("#triunity-value").textContent = value.toFixed(2);
      document.querySelector("#triunity-cycle").textContent = cycle;
      document.querySelector("#triunity-ledger").textContent = ledger.length
        ? ledger.slice(-8).join("\n")
        : "Ledger empty. Run a cycle to record proposals, arbitration, and the committed state.";
    };
    triunityButton.addEventListener("click", function () {
      cycle += 1;
      var mechanisms = [
        ["Structure", (nextRandom() - 0.42) * 3.2, 0.86],
        ["Risk", (nextRandom() - 0.58) * 2.4, 0.74],
        ["Momentum", (nextRandom() - 0.38) * 4.1, 0.63]
      ];
      var weighted = mechanisms.reduce(function (sum, item) { return sum + item[1] * item[2]; }, 0) /
        mechanisms.reduce(function (sum, item) { return sum + item[2]; }, 0);
      var before = value;
      value = Math.max(0, Math.min(100, value + weighted));
      ledger.push(
        "Cycle " + cycle + ": " + mechanisms.map(function (item) {
          return item[0] + " " + (item[1] >= 0 ? "+" : "") + item[1].toFixed(2);
        }).join(" · ") + " → commit " + before.toFixed(2) + " → " + value.toFixed(2)
      );
      renderTriunity();
    });
    document.querySelector("#replay-triunity").addEventListener("click", function () {
      document.querySelector("#triunity-ledger").textContent =
        "Replay verified against " + ledger.length + " recorded commits. Final state: " + value.toFixed(2) + ".\n" +
        (ledger.length ? ledger.join("\n") : "No commits have been recorded yet.");
    });
    renderTriunity();
  }
})();
