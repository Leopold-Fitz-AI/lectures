/* CS336 Lecture 14 讲义 —— MathJax v3 配置与科学空间风格渲染增强 */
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
  });

  window.MathJax = {
    tex: {
      inlineMath: [['\\(', '\\)']],
      displayMath: [['\\[', '\\]']],
      processEscapes: false,
      macros: {
        PPL: '\\operatorname{PPL}',
        Jaccard: '\\operatorname{Jaccard}',
        MinHash: '\\operatorname{MinHash}',
        LSH: '\\operatorname{LSH}',
        Pareto: '\\operatorname{Pareto}',
        Dir: '\\operatorname{Dir}',
        UniMax: '\\operatorname{UniMax}',
        RegMix: '\\operatorname{RegMix}',
        PassAtK: '\\operatorname{pass}@k',
        KenLM: '\\operatorname{KenLM}',
        CC: '\\operatorname{CC}',
        PII: '\\operatorname{PII}',
        DCLM: '\\operatorname{DCLM}',
        TB: '\\mathrm{TB}',
        GB: '\\mathrm{GB}',
        PB: '\\mathrm{PB}',
        KL: '\\operatorname{KL}',
        CE: '\\operatorname{CE}',
        Var: '\\operatorname{Var}',
        MSE: '\\operatorname{MSE}',
        LLM: '\\operatorname{LLM}',
        SWE: '\\operatorname{SWE}',
        Bloom: '\\operatorname{Bloom}',
        FPR: '\\operatorname{FPR}',
        WARC: '\\operatorname{WARC}',
        WET: '\\operatorname{WET}',
        ToS: '\\operatorname{ToS}',
        softmax: '\\operatorname{softmax}',
        tr: '\\operatorname{tr}',
        clip: '\\operatorname{clip}',
        mean: '\\operatorname{mean}',
        std: '\\operatorname{std}',
        sigmoid: '\\operatorname{sigmoid}',
        IID: '\\operatorname{IID}',
        MLE: '\\operatorname{MLE}',
        OOD: '\\operatorname{OOD}',
        Acc: '\\operatorname{Acc}',
        FLOPs: '\\operatorname{FLOPs}'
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
