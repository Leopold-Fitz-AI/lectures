/* CS336 Lecture 17 讲义 —— MathJax v3 配置与科学空间风格渲染增强 */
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
        CLIP: '\\operatorname{CLIP}',
        SigLIP: '\\operatorname{SigLIP}',
        ViT: '\\operatorname{ViT}',
        VLM: '\\operatorname{VLM}',
        LLM: '\\operatorname{LLM}',
        LM: '\\operatorname{LM}',
        AnyRes: '\\operatorname{AnyRes}',
        MRoPE: '\\operatorname{M\\text{-}RoPE}',
        RoPE: '\\operatorname{RoPE}',
        VQVAE: '\\operatorname{VQ\\text{-}VAE}',
        QKNorm: '\\operatorname{QK\\text{-}Norm}',
        InfoNCE: '\\operatorname{InfoNCE}',
        CE: '\\operatorname{CE}',
        KL: '\\operatorname{KL}',
        DKL: 'D_{\\mathrm{KL}}',
        softmax: '\\operatorname{softmax}',
        sigmoid: '\\operatorname{sigmoid}',
        sg: '\\operatorname{sg}',
        E: '\\mathbb{E}',
        Var: '\\operatorname{Var}',
        FLOPs: '\\operatorname{FLOPs}',
        OCR: '\\operatorname{OCR}',
        BPE: '\\operatorname{BPE}',
        CoT: '\\operatorname{CoT}',
        SFT: '\\operatorname{SFT}',
        RL: '\\operatorname{RL}',
        RLHF: '\\operatorname{RLHF}',
        RLVR: '\\operatorname{RLVR}',
        MoE: '\\operatorname{MoE}',
        MLP: '\\operatorname{MLP}',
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
