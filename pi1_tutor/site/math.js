/* π₁ 深度论文讲义 —— MathJax v3 离线渲染配置、公式自适应缩放与轻量阅读增强 */
(function () {
  const MIN_SCALE = 0.72;

  function markNotranslate(root) {
    const scope = root || document;
    scope.querySelectorAll('mjx-container').forEach((el) => {
      el.classList.add('notranslate');
      el.setAttribute('translate', 'no');
    });
  }

  function scaleDisplayFormulas(root) {
    const scope = root || document;
    const containers = scope.querySelectorAll('mjx-container[jax="SVG"][display="true"]');
    containers.forEach((container) => {
      const svg = container.querySelector('svg');
      if (!svg) return;

      const host = container.closest('.formula') || container.parentElement;
      if (!host) return;

      const cs = window.getComputedStyle(host);
      const padX = (parseFloat(cs.paddingLeft) || 0) + (parseFloat(cs.paddingRight) || 0);
      const availableWidth = host.clientWidth - padX;
      if (availableWidth <= 0) return;

      container.style.fontSize = '';
      container.classList.remove('mjx-overflow');
      const naturalWidth = svg.getBoundingClientRect().width;
      if (naturalWidth <= 0) return;

      if (naturalWidth > availableWidth) {
        const ratio = (availableWidth / naturalWidth) * 0.98;
        const applied = Math.max(ratio, MIN_SCALE);
        container.style.fontSize = (applied * 100).toFixed(2) + '%';
        if (ratio < MIN_SCALE) {
          container.classList.add('mjx-overflow');
        }
      }
    });
  }

  function initReadingProgress() {
    if (!document.body || document.querySelector('.reading-progress')) return;
    const bar = document.createElement('div');
    bar.className = 'reading-progress';
    bar.setAttribute('aria-hidden', 'true');
    const fill = document.createElement('span');
    bar.appendChild(fill);
    document.body.prepend(bar);

    let scheduled = false;
    function update() {
      scheduled = false;
      const doc = document.documentElement;
      const maxScroll = doc.scrollHeight - doc.clientHeight;
      const pct = maxScroll > 0 ? Math.min(100, Math.max(0, (window.scrollY / maxScroll) * 100)) : 0;
      fill.style.width = pct.toFixed(2) + '%';
    }
    function onScroll() {
      if (!scheduled) {
        scheduled = true;
        requestAnimationFrame(update);
      }
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
    update();
  }

  function initQuizToolbars() {
    document.querySelectorAll('.quiz').forEach((quiz) => {
      const items = Array.from(quiz.querySelectorAll(':scope > details'));
      if (items.length < 2 || quiz.querySelector('.quiz-toolbar')) return;

      const toolbar = document.createElement('div');
      toolbar.className = 'quiz-toolbar';
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'quiz-toggle-btn';
      btn.setAttribute('data-quiz-toggle', 'all');

      function syncLabel() {
        const allOpen = items.every((d) => d.open);
        btn.textContent = allOpen ? '收起全部答案' : '展开全部答案';
        btn.setAttribute('aria-expanded', allOpen ? 'true' : 'false');
      }

      btn.addEventListener('click', () => {
        const shouldOpen = !items.every((d) => d.open);
        items.forEach((d) => {
          d.open = shouldOpen;
        });
        syncLabel();
        if (shouldOpen) {
          requestAnimationFrame(() => scaleDisplayFormulas(quiz));
        }
      });

      items.forEach((d) => d.addEventListener('toggle', syncLabel));
      syncLabel();
      toolbar.appendChild(btn);
      quiz.prepend(toolbar);
    });
  }

  let resizeTimer = null;
  window.addEventListener('resize', () => {
    if (resizeTimer) clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => scaleDisplayFormulas(), 80);
  });

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('details').forEach((details) => {
      details.addEventListener('toggle', () => {
        if (details.open) {
          requestAnimationFrame(() => scaleDisplayFormulas(details));
        }
      });
    });
    initReadingProgress();
    initQuizToolbars();
  });

  window.MathJax = {
    tex: {
      packages: {'[-]': ['autoload']},
      inlineMath: [['\\(', '\\)']],
      displayMath: [['\\[', '\\]'], ['$$', '$$']],
      processEscapes: false,
      macros: {
        // Offline-safe bold fallback (tex-svg.js bundles base+ams only; no external boldsymbol.js)
        boldsymbol: ['\\pmb{#1}', 1],
        bm: ['\\pmb{#1}', 1],
        // Spaces, probability & optimization
        E: '\\mathbb{E}',
        R: '\\mathbb{R}',
        Normal: '\\mathcal{N}',
        Uniform: '\\mathcal{U}',
        Data: '\\mathcal{D}',
        Loss: '\\mathcal{L}',
        KL: '\\operatorname{KL}',
        DKL: 'D_{\\mathrm{KL}}',
        Var: '\\operatorname{Var}',
        Cov: '\\operatorname{Cov}',
        mean: '\\operatorname{mean}',
        std: '\\operatorname{std}',
        tr: '\\operatorname{tr}',
        diag: '\\operatorname{diag}',
        sign: '\\operatorname{sign}',
        argmin: '\\operatorname*{arg\\,min}',
        argmax: '\\operatorname*{arg\\,max}',
        logsumexp: '\\operatorname{logsumexp}',
        clip: '\\operatorname{clip}',
        StopGrad: '\\operatorname{stopgrad}',
        sg: '\\operatorname{sg}',
        // Neural network, Transformer & loss operators
        softmax: '\\operatorname{softmax}',
        sigmoid: '\\operatorname{sigmoid}',
        Swish: '\\operatorname{Swish}',
        SiLU: '\\operatorname{SiLU}',
        GELU: '\\operatorname{GELU}',
        ReLU: '\\operatorname{ReLU}',
        RMSNorm: '\\operatorname{RMSNorm}',
        LN: '\\operatorname{LN}',
        AdaLN: '\\operatorname{AdaLN}',
        FFN: '\\operatorname{FFN}',
        Attn: '\\operatorname{Attn}',
        Attention: '\\operatorname{Attention}',
        Concat: '\\operatorname{Concat}',
        Sublayer: '\\operatorname{Sublayer}',
        KeepTopK: '\\operatorname{KeepTopK}',
        CE: '\\operatorname{CE}',
        BCE: '\\operatorname{BCE}',
        MSE: '\\operatorname{MSE}',
        MAE: '\\operatorname{MAE}',
        Huber: '\\operatorname{Huber}',
        // Robotics, VLA, RL & systems shorthand
        FLOPs: '\\operatorname{FLOPs}',
        MFU: '\\operatorname{MFU}',
        Adv: '\\operatorname{Adv}',
        VLM: '\\mathrm{VLM}',
        VLA: '\\mathrm{VLA}',
        FM: '\\mathrm{FM}',
        RL: '\\mathrm{RL}',
        SFT: '\\mathrm{SFT}',
        PPO: '\\mathrm{PPO}',
        AWR: '\\mathrm{AWR}',
        CFG: '\\mathrm{CFG}',
        FAST: '\\mathrm{FAST}'
      }
    },
    svg: {
      fontCache: 'global'
    },
    options: {
      skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'],
      ignoreHtmlClass: 'no-mathjax',
      enableMenu: true
    },
    startup: {
      pageReady: () => {
        return window.MathJax.startup.defaultPageReady().then(() => {
          markNotranslate();
          scaleDisplayFormulas();
        });
      }
    }
  };
})();
