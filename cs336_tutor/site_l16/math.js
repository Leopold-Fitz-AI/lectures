/* CS336 Lecture 16 讲义 —— MathJax v3 配置与科学空间风格渲染增强 */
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
        RLVR: '\\operatorname{RLVR}',
        RLHF: '\\operatorname{RLHF}',
        RLAIF: '\\operatorname{RLAIF}',
        RL: '\\operatorname{RL}',
        SFT: '\\operatorname{SFT}',
        TRPO: '\\operatorname{TRPO}',
        PPO: '\\operatorname{PPO}',
        GRPO: '\\operatorname{GRPO}',
        DrGRPO: '\\operatorname{Dr.GRPO}',
        DPO: '\\operatorname{DPO}',
        SimPO: '\\operatorname{SimPO}',
        GAE: '\\operatorname{GAE}',
        RFT: '\\operatorname{RFT}',
        RM: '\\operatorname{RM}',
        PRM: '\\operatorname{PRM}',
        MCTS: '\\operatorname{MCTS}',
        CoT: '\\operatorname{CoT}',
        KL: '\\operatorname{KL}',
        DKL: 'D_{\\mathrm{KL}}',
        piref: '\\pi_{\\mathrm{ref}}',
        pitheta: '\\pi_{\\theta}',
        piold: '\\pi_{\\mathrm{old}}',
        pistar: '\\pi^{*}',
        Ahat: '\\hat{A}',
        E: '\\mathbb{E}',
        Var: '\\operatorname{Var}',
        std: '\\operatorname{std}',
        mean: '\\operatorname{mean}',
        clip: '\\operatorname{clip}',
        sigmoid: '\\operatorname{sigmoid}',
        softmax: '\\operatorname{softmax}',
        LLM: '\\operatorname{LLM}',
        LM: '\\operatorname{LM}',
        BoN: '\\operatorname{BoN}',
        PassAtK: '\\operatorname{pass@}k',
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
