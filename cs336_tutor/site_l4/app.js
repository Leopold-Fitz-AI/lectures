(() => {
  'use strict';
  const modules = [
    ['01', '线性注意力与因果状态', '1–5'],
    ['02', '门控递归与混合架构', '6–11'],
    ['03', 'DeepSeek 稀疏注意力', '12–13'],
    ['04', 'MoE：容量与计算解耦', '14–25'],
    ['05', '路由机制与专家结构', '26–35'],
    ['06', '离散路由如何训练', '36–39'],
    ['07', '负载均衡与 V3 Bias', '40–43'],
    ['08', '专家并行与通信', '44–47'],
    ['09', '稳定性、微调与 Upcycling', '48–53'],
    ['10', 'DeepSeek V1／V2／V3', '54–56'],
    ['11', 'MLA 与 RoPE 解耦', '57–58'],
    ['12', 'MTP 与全讲综合复盘', '59–60']
  ];
  const groups = { '01': '第一部分 · 注意力替代方案', '04': '第二部分 · MoE 机制与训练', '08': '第三部分 · 系统与工程', '10': '第四部分 · DeepSeek 联合设计' };
  const current = location.pathname.split('/').pop() || 'index.html';
  const moduleMatch = current.match(/^module_(\d{2})\.html$/);
  const moduleId = moduleMatch ? moduleMatch[1] : null;
  const storageKey = 'cs336:l4:progress:v1';
  let state = { completed: [], lastPage: 'module_01.html' };
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || 'null');
    if (saved && Array.isArray(saved.completed)) state = { ...state, ...saved };
  } catch (_) {}
  if (moduleId) state.lastPage = current;
  function save() { try { localStorage.setItem(storageKey, JSON.stringify(state)); } catch (_) {} }
  if (moduleId) save();

  const sidebar = document.querySelector('.sidebar');
  if (sidebar) {
    let nav = '<a href="index.html" class="' + (current === 'index.html' ? 'active' : '') + '"' + (current === 'index.html' ? ' aria-current="page"' : '') + '>总览与学习路线</a>';
    modules.forEach(([id, title, pages]) => {
      if (groups[id]) nav += `<div class="nav-group">${groups[id]}</div>`;
      const href = `module_${id}.html`;
      const active = current === href;
      const done = state.completed.includes(id);
      nav += `<a href="${href}" class="${active ? 'active' : ''} ${done ? 'done' : ''}"${active ? ' aria-current="page"' : ''}><span class="nav-dot" aria-hidden="true"></span><span>${Number(id)} · ${title}</span></a>`;
    });
    const navEl = sidebar.querySelector('nav');
    if (navEl) navEl.innerHTML = nav;
    const activeLink = navEl && navEl.querySelector('.active');
    if (activeLink) requestAnimationFrame(() => activeLink.scrollIntoView({ block: 'center' }));
  }

  function refreshProgress() {
    const count = state.completed.length;
    document.querySelectorAll('[data-progress-count]').forEach(el => { el.textContent = `${count} / ${modules.length}`; });
    document.querySelectorAll('.progress-fill').forEach(el => { el.style.width = `${count / modules.length * 100}%`; });
    document.querySelectorAll('.continue-link').forEach(el => {
      const next = modules.find(([id]) => !state.completed.includes(id));
      const target = next ? `module_${next[0]}.html` : 'index.html#mastery';
      const label = next ? `继续学习：${Number(next[0])} · ${next[1]}` : '全部完成 · 查看掌握标准';
      el.href = target; el.textContent = label;
    });
    document.querySelectorAll('tr[data-module-row]').forEach(row => {
      row.classList.toggle('completed', state.completed.includes(row.dataset.moduleRow));
      const status = row.querySelector('[data-status]');
      if (status) status.textContent = state.completed.includes(row.dataset.moduleRow) ? '已完成' : '未读';
    });
    document.querySelectorAll('[data-complete]').forEach(btn => {
      const done = state.completed.includes(btn.dataset.complete);
      btn.textContent = done ? '✓ 已完成（点击撤销）' : '标记本模块为已完成';
      btn.setAttribute('aria-pressed', String(done));
    });
    document.querySelectorAll('.sidebar nav a').forEach(a => {
      const match = a.getAttribute('href').match(/^module_(\d{2})\.html$/);
      if (match) a.classList.toggle('done', state.completed.includes(match[1]));
    });
  }
  document.querySelectorAll('[data-complete]').forEach(btn => btn.addEventListener('click', () => {
    const id = btn.dataset.complete;
    state.completed = state.completed.includes(id) ? state.completed.filter(x => x !== id) : [...state.completed, id].sort();
    state.lastPage = current; save(); refreshProgress();
  }));
  const reset = document.querySelector('[data-reset-progress]');
  if (reset) reset.addEventListener('click', () => {
    if (window.confirm('确定清除 Lecture 4 的本机学习进度吗？讲义内容不会受影响。')) {
      state.completed = []; state.lastPage = 'module_01.html'; save(); refreshProgress();
    }
  });
  refreshProgress();

  const menu = document.querySelector('.menu-button');
  const close = document.querySelector('.nav-close');
  const backdrop = document.querySelector('.nav-backdrop');
  function setNav(open) {
    if (!sidebar) return;
    sidebar.classList.toggle('open', open);
    backdrop && backdrop.classList.toggle('open', open);
    document.body.classList.toggle('nav-open', open);
    menu && menu.setAttribute('aria-expanded', String(open));
    if (open) close && close.focus(); else menu && menu.focus();
  }
  menu && menu.addEventListener('click', () => setNav(true));
  close && close.addEventListener('click', () => setNav(false));
  backdrop && backdrop.addEventListener('click', () => setNav(false));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && sidebar && sidebar.classList.contains('open')) setNav(false);
  });
  if (sidebar) sidebar.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => {
    if (window.innerWidth <= 940) { sidebar.classList.remove('open'); backdrop && backdrop.classList.remove('open'); document.body.classList.remove('nav-open'); menu && menu.setAttribute('aria-expanded', 'false'); }
  }));

  document.querySelectorAll('[data-quiz-expand]').forEach(btn => btn.addEventListener('click', () => {
    document.querySelectorAll('.quiz details').forEach(d => { d.open = true; });
  }));
  document.querySelectorAll('[data-quiz-collapse]').forEach(btn => btn.addEventListener('click', () => {
    document.querySelectorAll('.quiz details').forEach(d => { d.open = false; });
  }));
  const headings = [...document.querySelectorAll('.content h2[id]')];
  if ('IntersectionObserver' in window && headings.length) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.isIntersecting) {
        headings.forEach(h => h.classList.remove('current-section')); entry.target.classList.add('current-section');
      }});
    }, { rootMargin: '-10% 0px -75% 0px' });
    headings.forEach(h => observer.observe(h));
  }
  const top = document.querySelector('.back-top');
  if (top) {
    top.addEventListener('click', () => window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }));
    window.addEventListener('scroll', () => top.classList.toggle('visible', window.scrollY > 700), { passive: true });
  }

  const fmt = (n, digits = 2) => {
    if (!Number.isFinite(n)) return '—';
    if (Math.abs(n) >= 1e12 || (Math.abs(n) > 0 && Math.abs(n) < 1e-4)) return n.toExponential(3);
    return n.toLocaleString('zh-CN', { maximumFractionDigits: digits });
  };
  const bytes = (n, digits = 2) => n >= 1073741824 ? `${fmt(n / 1073741824, digits)} GiB` : n >= 1048576 ? `${fmt(n / 1048576, digits)} MiB` : `${fmt(n / 1024, digits)} KiB`;
  const el = (tag, cls, html) => { const node = document.createElement(tag); if (cls) node.className = cls; if (html !== undefined) node.innerHTML = html; return node; };
  function control(key, label, value, min, max, step = 1, type = 'range') {
    const wrap = el('div', 'control');
    const id = `lab-${key}-${Math.random().toString(36).slice(2, 7)}`;
    wrap.innerHTML = `<label for="${id}"><span>${label}</span><output data-out="${key}">${fmt(value, 3)}</output></label>`;
    const input = el('input'); input.id = id; input.name = key; input.type = type; input.min = min; input.max = max; input.step = step; input.value = value;
    wrap.appendChild(input); return wrap;
  }
  function labShell(node, title, description) {
    node.innerHTML = `<div class="lab-head"><div><div class="lab-title">${title}</div><p class="lab-description">${description}</p></div><span class="lab-badge">可复算实验</span></div><div class="lab-grid"><div class="controls"></div><div class="lab-output"></div></div><p class="lab-note"></p>`;
    return { controls: node.querySelector('.controls'), output: node.querySelector('.lab-output'), note: node.querySelector('.lab-note') };
  }
  function metrics(output, items) {
    output.innerHTML = `<div class="metric-grid">${items.map(([label, value]) => `<div class="metric"><span class="label">${label}</span><span class="value">${value}</span></div>`).join('')}</div>`;
  }
  function bars(output, items) {
    const max = Math.max(...items.map(x => x[1]), 1e-12);
    const host = el('div', 'bar-list');
    host.innerHTML = items.map(([label, value, alt], i) => `<div class="bar-item"><div class="bar-label"><span>${label}</span><strong>${fmt(value)}</strong></div><div class="bar-track"><div class="bar-fill ${alt ? 'alt' : ''}" style="width:${Math.max(1, value / max * 100)}%"></div></div></div>`).join('');
    output.appendChild(host);
  }
  function bindLab(node, defs, render, note) {
    const inputs = [...node.querySelectorAll('input')];
    const update = () => {
      const values = Object.fromEntries(inputs.map(i => [i.name, Number(i.value)]));
      inputs.forEach(i => { const out = node.querySelector(`[data-out="${i.name}"]`); if (out) out.textContent = fmt(Number(i.value), 4); });
      render(values);
    };
    inputs.forEach(i => i.addEventListener('input', update));
    node.querySelector('.lab-note').textContent = note;
    const resetBtn = el('button', 'button small', '恢复默认值'); resetBtn.type = 'button';
    resetBtn.addEventListener('click', () => { inputs.forEach(i => { i.value = defs[i.name]; }); update(); });
    node.querySelector('.controls').appendChild(resetBtn); update();
  }

  const labs = {
    'attention-cost'(node) {
      const ui = labShell(node, '两种加括号的成本实验', '比较同一组矩阵乘法的 MAC；它不是硬件延迟实测。');
      const defs = { n: 4096, dk: 128, dv: 128 };
      ui.controls.append(control('n', '序列长度 n', defs.n, 1, 32768, 1), control('dk', 'Key 维数 dₖ', defs.dk, 1, 512, 1, 'number'), control('dv', 'Value 维数 dᵥ', defs.dv, 1, 512, 1, 'number'));
      bindLab(node, defs, v => {
        const dense = v.n ** 2 * (v.dk + v.dv), linear = 2 * v.n * v.dk * v.dv, cross = 2 * v.dk * v.dv / (v.dk + v.dv);
        metrics(ui.output, [['Dense MAC', fmt(dense)], ['Linear MAC', fmt(linear)], ['Linear / Dense', fmt(linear / dense * 100) + '%'], ['理论交点 n', fmt(cross)]]);
        bars(ui.output, [['(QKᵀ)V', dense, false], ['Q(KᵀV)', linear, true]]);
      }, '前提：恒等映射、无 softmax、无因果掩码的矩阵成本比较。因果版本应使用前缀状态；投影、归一化和 kernel 常数未计入。');
    },
    'hybrid-cost'(node) {
      const ui = labShell(node, 'Hybrid 的二次项去了哪里？', '一个周期含 r 个 linear 层与 1 个 full 层；观察平均成本与渐近项。');
      const defs = { r: 7, n: 4096, d: 128 };
      ui.controls.append(control('r', 'Linear 层数 r', defs.r, 1, 24, 1), control('n', '序列长度 n', defs.n, 64, 32768, 64), control('d', 'dₖ = dᵥ = d', defs.d, 16, 512, 16, 'number'));
      bindLab(node, defs, v => {
        const rec = 2 * v.n * v.d ** 2, full = 2 * v.n ** 2 * v.d, avg = (v.r * rec + full) / (v.r + 1);
        metrics(ui.output, [['Full 层占比', fmt(100 / (v.r + 1)) + '%'], ['平均 / 全 Full', fmt(avg / full * 100) + '%'], ['Recurrent 每层 MAC', fmt(rec)], ['Full 每层 MAC', fmt(full)]]);
        bars(ui.output, [['平均每层', avg, false], ['全 Full 每层', full, true]]);
      }, '只要仍有 full attention 层，平均成本就保留 Θ(n²) 项；Hybrid 降低的是二次项系数，不是删除二次项。');
    },
    'moe-budget'(node) {
      const ui = labShell(node, 'MoE 参数与 FLOPs 账本', '两矩阵 FFN；每 token 选择 K 个 routed experts，shared experts 始终激活。');
      const defs = { d: 4, dff: 8, N: 8, K: 2, Ns: 0 };
      ui.controls.append(control('d', '隐藏维 d', defs.d, 1, 8192, 1, 'number'), control('dff', '专家中间维 dff', defs.dff, 1, 32768, 1, 'number'), control('N', 'Routed 专家数 N', defs.N, 1, 512, 1, 'number'), control('K', '每 token 选择 K', defs.K, 1, 32, 1, 'number'), control('Ns', 'Shared 专家数 Ns', defs.Ns, 0, 8, 1, 'number'));
      bindLab(node, defs, v => {
        const K = Math.min(v.K, v.N), pe = 2 * v.d * v.dff, router = v.d * v.N;
        const total = (v.N + v.Ns) * pe + router, active = (K + v.Ns) * pe + router;
        const expertFlops = 4 * (K + v.Ns) * v.d * v.dff, routerFlops = 2 * v.d * v.N;
        metrics(ui.output, [['Total params', fmt(total)], ['Active params', fmt(active)], ['专家 FLOPs / token', fmt(expertFlops)], ['含 Router 总 FLOPs', fmt(expertFlops + routerFlops)]]);
        ui.output.insertAdjacentHTML('beforeend', `<p class="lab-note">实际使用 K = ${K}（K 不超过 N）。固定 K 与专家形状时，routed 专家主体计算不随 N 增长；router、权重存储与通信仍会变。</p>`);
      }, '忽略 bias、norm 和非线性；矩阵乘按 2mnp FLOPs。Active params 不是显存占用，shared experts 已计入激活路径。');
    },
    'routing'(node) {
      const ui = labShell(node, 'Softmax／Sigmoid 与 V3 Bias', '固定 z=[2,1,z₃,-1]，Top-K 观察选择集合、门控权重和 bias 的两条通道。');
      const defs = { z3: 0, K: 2, b3: 0.25 };
      ui.controls.append(control('z3', '专家 3 的 logit z₃', defs.z3, -2, 2, .05), control('K', 'Top-K', defs.K, 1, 4, 1, 'number'), control('b3', '专家 3 的 bias b₃', defs.b3, -1, 1, .05));
      bindLab(node, defs, v => {
        const K = Math.max(1, Math.min(4, Math.round(v.K))), z = [2, 1, v.z3, -1], exps = z.map(Math.exp), sum = exps.reduce((a,b) => a+b,0), p = exps.map(x => x/sum);
        const idx = z.map((x,i) => [x,i]).sort((a,b) => b[0]-a[0]).slice(0,K).map(x => x[1]);
        const topSum = idx.reduce((a,i) => a+exps[i],0), topSoft = idx.map(i => exps[i]/topSum);
        const sig = z.map(x => 1/(1+Math.exp(-x))), scores = sig.map((s,i) => s+(i===2?v.b3:0));
        const v3idx = scores.map((x,i) => [x,i]).sort((a,b) => b[0]-a[0]).slice(0,K).map(x => x[1]);
        const sigSum = v3idx.reduce((a,i) => a+sig[i],0), v3gates = v3idx.map(i => sig[i]/sigSum);
        ui.output.innerHTML = `<div class="token-strip">${z.map((x,i) => `<span class="token ${idx.includes(i) ? 'selected' : ''}">E${i+1}<br>${fmt(x,2)}</span>`).join('')}</div><table class="lab-table"><thead><tr><th>方案</th><th>选中专家</th><th>门控权重</th><th>权重和</th></tr></thead><tbody><tr><td>Full softmax → mask</td><td>${idx.map(i=>'E'+(i+1)).join(', ')}</td><td>${idx.map(i=>fmt(p[i],4)).join(', ')}</td><td>${fmt(idx.reduce((a,i)=>a+p[i],0),4)}</td></tr><tr><td>Top-K → softmax</td><td>${idx.map(i=>'E'+(i+1)).join(', ')}</td><td>${topSoft.map(x=>fmt(x,4)).join(', ')}</td><td>1</td></tr><tr><td>V3 sigmoid + bias</td><td>${v3idx.map(i=>'E'+(i+1)).join(', ')}</td><td>${v3gates.map(x=>fmt(x,4)).join(', ')}</td><td>1</td></tr></tbody></table><p class="lab-note">V3 选择分数：${scores.map((x,i)=>`E${i+1}=${fmt(x,4)}`).join('；')}。最终输出门控只使用原始 sigmoid affinity，不使用加 bias 后的分数。</p>`;
      }, 'Softmax 单调，因此不改变无 bias 的 Top-K 索引；先后顺序真正改变的是归一化分母、门控权重和梯度路径。');
    },
    'balance'(node) {
      const ui = labShell(node, '负载均衡与 Bias 反馈', '4 个专家，K=1；调整硬分配计数，观察 f·P 损失、设备聚合和一步 bias 更新。');
      const defs = { c1: 4, c2: 2, c3: 1, c4: 1, u: .001 };
      ['c1','c2','c3','c4'].forEach((k,i) => ui.controls.append(control(k, `专家 ${i+1} 的 token 数`, defs[k], 0, 12, 1, 'number')));
      ui.controls.append(control('u', 'Bias 更新速度 u', defs.u, .0001, .01, .0001, 'number'));
      bindLab(node, defs, v => {
        const c = [v.c1,v.c2,v.c3,v.c4], T = c.reduce((a,b)=>a+b,0);
        if (!T) { ui.output.innerHTML = '<div class="empty-state">至少给专家分配 1 个 token，才能计算负载。</div>'; return; }
        const N=4, P=[.35,.25,.2,.2], f=c.map(x=>N*x/T), loss=f.reduce((a,x,i)=>a+x*P[i],0), mean=T/N, b=c.map(x=>v.u*Math.sign(mean-x));
        const fd=[(f[0]+f[1])/2,(f[2]+f[3])/2], Pd=[P[0]+P[1],P[2]+P[3]], dev=fd.reduce((a,x,i)=>a+x*Pd[i],0);
        metrics(ui.output, [['Expert loss / α₁', fmt(loss,4)], ['Device loss / α₂', fmt(dev,4)], ['平均每专家 token', fmt(mean)], ['Bias 更新', b.map(x=>fmt(x,4)).join(', ')]]);
        ui.output.insertAdjacentHTML('beforeend', `<table class="lab-table"><thead><tr><th>专家</th><th>计数 c</th><th>相对负载 f</th><th>P</th></tr></thead><tbody>${c.map((x,i)=>`<tr><td>E${i+1}</td><td>${x}</td><td>${fmt(f[i],3)}</td><td>${P[i]}</td></tr>`).join('')}</tbody></table><p class="lab-note">设备 1：f′=${fmt(fd[0],3)}, P′=${fmt(Pd[0],3)}；设备 2：f′=${fmt(fd[1],3)}, P′=${fmt(Pd[1],3)}。</p>`);
      }, '损失中的 f 来自不可微软计数，P=[.35,.25,.2,.2] 为固定可微平均概率示例。Bias 更新 bᵢ←bᵢ+u·sign(c̄−cᵢ)，只改变后续选择。');
    },
    'capacity'(node) {
      const ui = labShell(node, 'Capacity：丢弃与 Padding 的两难', '固定 T=8、E=4、K=1，负载为 [3,2,1,2]；只改变 capacity factor。');
      const defs = { gamma: 1 };
      ui.controls.append(control('gamma', 'Capacity factor γ', defs.gamma, .5, 2, .1));
      bindLab(node, defs, v => {
        const loads=[3,2,1,2], A=8,E=4,C=Math.ceil(v.gamma*A/E), kept=loads.map(x=>Math.min(x,C)), drop=A-kept.reduce((a,b)=>a+b,0), pad=E*C-kept.reduce((a,b)=>a+b,0);
        metrics(ui.output, [['每专家容量 C', C], ['丢弃 assignments', drop], ['Padding 槽位', pad], ['总槽位', E*C]]);
        bars(ui.output, loads.map((x,i)=>[`E${i+1}：${kept[i]} kept / ${Math.max(0,x-C)} dropped`,kept[i],x>C]));
        ui.output.insertAdjacentHTML('beforeend', `<div class="token-strip">${loads.map((x,i)=>`<span class="token ${x>C?'dropped':'selected'}">E${i+1}<br>${x} → ${kept[i]}</span>`).join('')}</div>`);
      }, '通用示例 C=ceil(γTK/E)，不同框架可能把 K 或设备数吸收到 capacity factor。Top-1 溢出通常是 MoE 分支置零，残差路径仍保留。');
    },
    'cache'(node) {
      const ui = labShell(node, 'MHA 与 MLA KV Cache 账本', '按 V3 形状做同精度理论张量比较，包含 MLA 的 latent 与解耦 RoPE key。');
      const defs = { heads:128, dh:128, dc:512, dr:64, layers:61, seq:8192, b:2 };
      ui.controls.append(control('heads','Attention heads',defs.heads,1,256,1,'number'),control('dh','Head dim',defs.dh,1,256,1,'number'),control('dc','KV latent d𝑐',defs.dc,1,2048,1,'number'),control('dr','RoPE key dim',defs.dr,0,256,1,'number'),control('layers','层数 L',defs.layers,1,128,1,'number'),control('seq','上下文 token 数',defs.seq,1,131072,1,'number'),control('b','每元素字节',defs.b,1,4,1,'number'));
      bindLab(node, defs, v => {
        const mhaE=2*v.heads*v.dh*v.layers, mlaE=(v.dc+v.dr)*v.layers, mha=mhaE*v.seq*v.b, mla=mlaE*v.seq*v.b;
        metrics(ui.output,[['MHA / token',bytes(mhaE*v.b,4)],['MLA / token',bytes(mlaE*v.b,4)],['MHA 全上下文',bytes(mha)],['MLA 全上下文',bytes(mla)]]);
        bars(ui.output,[['MHA bytes',mha,false],['MLA bytes',mla,true]]);
        ui.output.insertAdjacentHTML('beforeend',`<p class="lab-note">核心缓存元素数 MHA / MLA = ${fmt(mhaE/mlaE,2)}×；MLA 减少 ${fmt((1-mlaE/mhaE)*100,2)}%。</p>`);
      }, 'MHA 缓存 2·heads·dh·L；MLA 缓存 (dc+dr)·L。不含元数据、其他推理状态或实现对齐；Q latent 不属于历史 KV cache。');
    }
  };
  document.querySelectorAll('[data-lab]').forEach(node => { const init = labs[node.dataset.lab]; if (init) init(node); });
})();
