/* CS336 Lecture 15 讲义 —— MathJax v3 配置与科学空间风格渲染增强 */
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
        SFT: '\\operatorname{SFT}',
        RL: '\\operatorname{RL}',
        RLHF: '\\operatorname{RLHF}',
        RLAIF: '\\operatorname{RLAIF}',
        PPO: '\\operatorname{PPO}',
        DPO: '\\operatorname{DPO}',
        SimPO: '\\operatorname{SimPO}',
        CAI: '\\operatorname{CAI}',
        TRPO: '\\operatorname{TRPO}',
        RM: '\\operatorname{RM}',
        KL: '\\operatorname{KL}',
        DKL: 'D_{\\mathrm{KL}}',
        piref: '\\pi_{\\mathrm{ref}}',
        pitheta: '\\pi_{\\theta}',
        pistar: '\\pi^{*}',
        yw: 'y_w',
        yl: 'y_l',
        rphi: 'r_{\\phi}',
        rhat: '\\hat{r}',
        ECE: '\\operatorname{ECE}',
        E: '\\mathbb{E}',
        Var: '\\operatorname{Var}',
        CE: '\\operatorname{CE}',
        clip: '\\operatorname{clip}',
        sigmoid: '\\operatorname{sigmoid}',
        softmax: '\\operatorname{softmax}',
        LLM: '\\operatorname{LLM}',
        LM: '\\operatorname{LM}',
        BoN: '\\operatorname{BoN}',
        MLE: '\\operatorname{MLE}',
        OOD: '\\operatorname{OOD}',
        PPL: '\\operatorname{PPL}',
        Acc: '\\operatorname{Acc}',
        mean: '\\operatorname{mean}',
        std: '\\operatorname{std}',
        argmax: '\\operatorname*{arg\\,max}',
        argmin: '\\operatorname*{arg\\,min}'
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
