# π₁ 深度论文讲义 · 编写与设计规范（`style_spec.md`）

本文档是 `pi1_tutor/site/` 全站模块作者与 QA 验收脚本的**唯一权威契约**。所有模块必须严格遵守本规范，确保整套讲义在视觉气质、学术深度、数学排版、图表工艺与工程可靠性上与参考基准（`cs336_tutor/site/` Lecture 1）保持高度一致。

---

## 1. 视觉与排版基准（暖纸书卷风）

全站零外部 CDN 依赖，直接复用以下三个基础资产：
- 样式表：`style.css`（路径：`pi1_tutor/site/style.css`）
- MathJax 配置与轻量阅读增强：`math.js`（路径：`pi1_tutor/site/math.js`）
- 离线 MathJax SVG 引擎：`vendor/tex-svg.js`（路径：`pi1_tutor/site/vendor/tex-svg.js`）

### 1.1 调色板（CSS 变量与内联 SVG 共用）

| 语义角色 | CSS 变量 | 十六进制色值 | 使用场景 |
|---|---|---|---|
| 暖纸底色 | `--paper` | `#faf8f3` | 页面背景、SVG 外画布底色 |
| 侧栏 / 面板底色 | `--panel` | `#f3efe5` | 侧边导航栏、行内代码底色、表头辅助填充 |
| 纯白卡片 | `--card` | `#ffffff` | `.paper-card`、`.page-toc`、`.diagram-card`、`.compare-col`、`.quiz details` |
| 暖灰分割线 | `--line` | `#e5dfd0` | 边框、虚线分隔、表格横线、SVG 网格线 |
| 主墨色 | `--ink` | `#2a251d` | 正文、标题、SVG 主文字与加粗箭头 |
| 次墨色 | `--muted` | `#78705d` | 元数据、图注、公式注释、SVG 辅助文字 |
| 淡墨色 | `--faint` | `#a49a83` | 导航分组标签、页脚、方向标识 |
| 黛绿主强调 | `--accent` / `--accent-soft` | `#1f5a4c` / `#e9f2ee` | 链接、侧栏激活态、`.note`、`.chip.blog`、SVG 核心主路径/正向增益 |
| 暖金强调 | `--gold` / `--gold-soft` | `#9c7a2a` / `#faf4e1` | `.kicker`、`.lede` 左边框、`.tldr`、`.chip`（PDF 页码）、SVG 关键变量/数值高亮 |
| 陶红警示 | `--warn` / `--warn-soft` | `#a1522c` / `#fbf0e5` | `.warn`、失效模式/瓶颈/消融退化、SVG 冲突/风险节点 |
| 烟紫洞见 | `--violet` / `--violet-soft` | `#605690` / `#f0edf8` | `.insight`（导师点评/课外延伸）、`.chip.paper`、SVG 理论/先验/RL 模块 |

### 1.2 字体层级

- **正文（`--serif`）**：`Georgia, "Songti SC", "STSong", "Noto Serif SC", "SimSun", serif`，`16.5px`，行高 `1.9`——保证长文深度精读的书籍感。
- **结构 UI（`--sans`）**：`-apple-system, "SF Pro Text", "PingFang SC", "Helvetica Neue", "Noto Sans SC", sans-serif`——用于侧栏、目录、论文元数据、表格、图注、胶囊、标签。
- **等宽（`--mono`）**：`ui-monospace, "SF Mono", Menlo, Consolas, monospace`——用于行内 `<code>`、伪代码 `<pre>`、逻辑回顾树 `.formula-tree`、SVG 中的张量形状与超参符号。

---

## 2. 教学口吻与深度硬指标（对标 CS336 Lecture 1）

### 2.1 导师口吻（Voice）

请以**「一位深耕具身智能、VLA 与基础模型的资深导师，在白板前陪研究生逐段精读 π₁ 论文与官方博客」**的口吻写作：
- **拒绝翻译腔与提纲式水文**：不要写“本文提出了 X，实验表明 X 很有效”这类空话；每一节都必须先立起一个真实的**科学或工程张力**（为什么旧做法失败？物理/统计瓶颈在哪里？），再层层推演 π₁ 的解法。
- **零敷衍推导（Zero Hand-Waving）**：每个核心公式必须做到：
  1. 逐符号交代物理含义与张量维度（如 \(a_{t:t+H} \in \R^{H \times d_a}\)、控制频率 Hz、观测窗口）；
  2. 讲清楚**为什么采用这个形式**（与朴素替代方案的差异，如 L2 回归 vs Flow Matching、SFT vs 优势加权/在线 RL、离散 Action Token vs 连续动作专家）；
  3. 给出极限情形或数量级代入验算（如动作块步长 × 频率 = 物理执行秒数、推理延迟 vs 闭环频率预算）。
- **三层递进教学闭环**：每个关键概念按 **① 物理/直觉心智模型 → ② 严格数学/算法机制 → ③ 工程权衡、消融证据与失效边界** 展开。
- **绝对忠实于一手材料（Strict Grounding）**：所有公式、符号、超参、机器人本体、任务名称、数据集规模、基准分数、消融增减幅与图/表/页码引用，必须严格核对 `pi1_tutor/source/pi1_pdf_pages.md`、`pi1_tutor/source/pi1_pdf_inventory.md` 与 `pi1_tutor/source/pi1_blog.md`。**严禁编造数字或猜测未在原文出现的超参。** 补充前序背景文献（如 π₀、π₀.₅、π₀.₆\*、Flow Matching、PaliGemma、ACT、Diffusion Policy、FAST 等）时，必须在 `.paper-card` 或 `<div class="insight"><span class="tag">课外延伸</span>...</div>` 中清晰标注来源边界。

### 2.2 单模块量化质量基准（QA 验收口径）

| 指标 | 硬性底线（ERROR） | 推荐区间（Target） | 说明 |
|---|---|---|---|
| `<main>` 可见中文字符数（不含 `<svg>/<script>/<style>`） | `>= 4,500` | **`5,000 – 9,000` 字** | 对标 Lecture 1 深度，拒绝薄片摘要 |
| 单页 HTML 体积 | `>= 28 KB` | **`35 – 60 KB`** | 含内联 SVG、表格、公式与自测题 |
| `<h2>` 一级节数（含回顾与自测题） | `>= 5` | **`6 – 11` 节** | 与 `.page-toc` 一一对应 |
| 内联 `<svg>` 原理图（`.diagram-card`） | `>= 1` | **`2` 幅** | 架构图、数据流、训练/推理对比、标度曲线等 |
| 知识卡片（`.paper-card`） | `>= 1` | **`1 – 3` 张** | 拆解 π₁ 核心方法组件或关键前置论文 |
| 结构化数据表（`table.kv`）或双栏对比（`.compare-grid`） | `>= 1` | **`2 – 4` 处** | 关键数字、消融实验、方法对比 |
| 自测题（`.quiz > details`） | **严格等于 `5`** | **`5` 题** | 覆盖推导、手算、对比、失效边界与综合设计 |
| 一页纸逻辑串联树（`.formula-tree`） | **`1` 处** | **`1` 处（`#sec-recap`）** | 把全模块因果链压缩为一棵树 |
| 溯源胶囊（`.steps-line`） | 每个主体 `<h2>` 末尾皆有 | PDF `.chip` + 博客 `.chip.blog` | 让读者可秒定位到 `pi1.pdf` 页码与官方博客段落 |

---

## 3. 标准 HTML 模块骨架（直接复制使用）

每个模块文件命名为 `module_XX.html`（由总协调器锁定的最终目录决定）。下面是必须严格遵守的 DOM 骨架：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>模块 X · 模块短标题 · π₁ 深度论文讲义</title>
<link rel="stylesheet" href="style.css">
<script src="math.js"></script>
<script defer src="vendor/tex-svg.js"></script>
</head>
<body>
<aside class="sidebar">
  <div class="brand"><a href="index.html">π₁ · Tutor</a><span>深度论文讲义</span></div>
  <nav>
    <a href="index.html">⌂ 总览与路线</a>
    <!-- 由协调器锁定最终统一导航列表；仅当前页面对应 <a> 添加 class="active" -->
    <div class="nav-group">第一部分 · ...</div>
    <a href="module_01.html" class="active">1 · ...</a>
    <a href="module_02.html">2 · ...</a>
  </nav>
  <div class="foot">
    Physical Intelligence · π₁<br>
    深度论文精读讲义<br>
    <a href="https://www.pi.website/blog/pi1" target="_blank" rel="noopener">官方博客 π₁ ↗</a>
  </div>
</aside>

<main>
<div class="content">

  <div class="kicker">MODULE X · 第N部分 · 部分标题</div>
  <h1>模块主标题：副标题点明核心问题</h1>
  <p class="lede">用 2–4 句话交代本模块要解决的核心科学/工程问题、与前序模块的因果衔接、以及最关键的定量结论（可在导语中使用 <strong>加粗</strong> 与行内公式 \(\dots\)）。</p>

  <div class="page-toc">
    <div class="toc-title">本页内容</div>
    <ol>
      <li><a href="#sec-overview">节标题一（注意 &lt;ol&gt; 自带序号，勿重复写 "1 ·"）</a></li>
      <li><a href="#sec-method">节标题二</a></li>
      <!-- 每个主体 h2、以及 #sec-recap、#sec-quiz 均须列入目录 -->
      <li><a href="#sec-recap">全模块逻辑串联（一页纸回顾）</a></li>
      <li><a href="#sec-quiz">自测题</a></li>
    </ol>
  </div>

  <h2 id="sec-overview">1 · 节标题一</h2>
  <p>正文段落……</p>
  <!-- 穿插公式 .formula、原理图 figure.diagram-card、表格 table.kv、双栏 .compare-grid、提示框 .insight/.note/.warn、论文卡片 .paper-card -->
  <div class="steps-line">原文溯源：<span class="chip">pi1.pdf §1 · p.1–2</span> <a class="chip blog" href="https://www.pi.website/blog/pi1" target="_blank" rel="noopener">Blog · 引言 ↗</a></div>

  <h2 id="sec-recap">全模块逻辑串联（一页纸回顾）</h2>
  <div class="formula formula-tree no-mathjax">
    核心矛盾 / 物理瓶颈［起点］<br>
    &nbsp;&nbsp;└─ 朴素方案为何失效 → 具体定量代价<br>
    &nbsp;&nbsp;&nbsp;&nbsp;└─ π₁ 的关键机制 → 数学形式与架构落点<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ 实验与消融证据 → 实测数字（Table / Fig）<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ 遗留边界与下一模块伏笔
    <small>一句话收束，承上启下引出下一模块。</small>
  </div>

  <h2 id="sec-quiz">自测题</h2>
  <div class="quiz">
    <details>
      <summary>1 · 问题一（推导或公式辨析题，注意不要重复写 Q1，CSS 已自带圆形 Q 徽标）</summary>
      <div class="answer"><span class="tag">参考答案</span>给出完整推导、明确数值与因果解释（80–250 字，支持行内/块级公式）。</div>
    </details>
    <details>
      <summary>2 · 问题二（定量估算 / 维度核对题）</summary>
      <div class="answer"><span class="tag">参考答案</span>……</div>
    </details>
    <details>
      <summary>3 · 问题三（机制对比 / 消融归因题）</summary>
      <div class="answer"><span class="tag">参考答案</span>……</div>
    </details>
    <details>
      <summary>4 · 问题四（失效边界 / 工程坑点题）</summary>
      <div class="answer"><span class="tag">参考答案</span>……</div>
    </details>
    <details>
      <summary>5 · 问题五（跨模块综合设计题）</summary>
      <div class="answer"><span class="tag">参考答案</span>……</div>
    </details>
  </div>

  <div class="nav-footer">
    <a href="index.html"><span class="dir">← 上一模块</span>总览与路线</a>
    <a class="next" href="module_02.html"><span class="dir">下一模块 →</span>模块 2 · 下一模块名</a>
  </div>

</div>
</main>
</body>
</html>
```

### 侧边栏与底部导航契约
1. **侧栏一致性**：全站所有 HTML 文件的 `<aside class="sidebar"><nav>...</nav></aside>` 链接列表必须**逐字一致**，仅当前页面的 `<a>` 携带 `class="active"`。
2. **禁止手写进度条与展开按钮**：`math.js` 会在 `DOMContentLoaded` 自动挂载顶部极细阅读进度条 `.reading-progress` 以及每个 `.quiz` 右上角的「展开全部答案 / 收起全部答案」按钮，模块 HTML 中**不要重复手写** `<button>`。
3. **底部双向链**：首模块上一页指回 `index.html`，末模块下一页指回 `index.html`（“回到总览与路线”），中间模块严格按顺序相连。

---

## 4. 组件库与精确 HTML 契约

### 4.1 论文 / 核心机制卡片（`.paper-card`）

用于精读 π₁ 引用的奠基论文（如 π₀、π₀.₅、π₀.₆\*、Flow Matching、Diffusion Policy、ACT、FAST、PaliGemma 等），或独立拆解 π₁ 自身的关键子模块：

```html
<div class="paper-card" id="card-pi0">
  <h3>π₀: A Vision-Language-Action Flow Model for General Robot Control</h3>
  <div class="paper-meta">
    <span class="org">Physical Intelligence</span> · Kevin Black 等 · 2024 ·
    <a href="https://arxiv.org/abs/2410.24164" target="_blank" rel="noopener">arXiv:2410.24164</a>
  </div>
  <div class="tldr">一句话定位：把预训练 VLM 主干与 Flow Matching 动作专家拼装成通用灵巧操作模型，奠定 π 系列的双专家范式。</div>

  <h4>背景与动机</h4>
  <p>……</p>

  <h4>核心方法</h4>
  <p>……</p>
  <div class="formula">\[ \dots \]<small>符号定义……</small></div>

  <h4>关键数字与结果</h4>
  <div class="table-scroll">
    <table class="kv">
      <thead><tr><th>维度</th><th>配置 / 实测数值</th></tr></thead>
      <tbody>
        <tr><td>……</td><td>……</td></tr>
      </tbody>
    </table>
  </div>

  <h4>影响与传承（与 π₁ 的关系）</h4>
  <p>明确说明 π₁ 继承了哪部分、推翻/升级了哪部分。</p>

  <div class="note"><span class="tag">易混淆点</span>……</div>
  <div class="steps-line">原文溯源：<span class="chip">pi1.pdf §2 · p.3</span></div>
</div>
```

### 4.2 三色提示框（`.insight` / `.note` / `.warn`）

```html
<div class="insight">
  <span class="tag">导师点评</span>
  用于提炼第一性原理、研究品味、跨领域类比或 <code>课外延伸</code>。
</div>

<div class="note">
  <span class="tag">易混淆点</span>
  用于澄清容易误解的定义、维度细节、<code>关键性质</code> 或 <code>边界情况</code>。
</div>

<div class="warn">
  <span class="tag">失效警示</span>
  用于指出训练不稳定、分布偏移、延迟瓶颈、常见实现坑点或论文明确指出的局限性。
</div>
```

### 4.3 公式块与非数学语义块（`.formula`）

- **标准数学公式块**：使用 `\[ ... \]`，紧跟 `<small>` 写清所有符号含义、维度与直觉。
  ```html
  <div class="formula">
    \[\Loss_{\FM}(\theta) = \E_{t, \mathbf{a}, \boldsymbol{\epsilon}} \left[ \left\| v_\theta(\mathbf{a}_t, o_t, \tau) - (\boldsymbol{\epsilon} - \mathbf{a}) \right\|_2^2 \right]\]
    <small>\(\mathbf{a} \in \R^{H \times d_a}\) 为真实动作块，\(\boldsymbol{\epsilon} \sim \Normal(\mathbf{0}, I)\)，\(\tau \in [0, 1]\) 为流时间，\(\mathbf{a}_t\) 为插值带噪动作。</small>
  </div>
  ```
- **原文金句引用**：`<div class="formula formula-quote no-mathjax">“原文引语……”<small>中文译注与出处。</small></div>`
- **短流程 / 一行算法流**：`<div class="formula formula-code no-mathjax">...<small>...</small></div>`
- **逻辑串联树**：`<div class="formula formula-tree no-mathjax">...<small>...</small></div>`（用 `&nbsp;` 与 `└─` / `├─` 缩进，`<br>` 换行）。

> **重要**：非数学的引语/代码/逻辑树块务必加上 `no-mathjax` 类，防止意外触发公式解析。

### 4.4 伪代码与算法块（`pre.code-block` / `.code-card`）

用于展示训练循环、推理去噪步进、动作块异步执行或 RL 采样伪代码：

```html
<div class="code-card">
  <div class="code-header">Algorithm 1 · 推理期动作块生成与控制循环（示意）</div>
  <pre class="code-block"><code>def infer_action_chunk(obs, prompt, K=10):
    # obs: 多视角图像 + 本体状态 q_t
    kv_cache = vlm_prefill(obs, prompt)          # 复用 VLM 前缀 KV Cache
    x = torch.randn(H, d_a)                      # 初始高斯噪声
    dt = 1.0 / K
    for k in range(K):
        v = action_expert(x, tau=k * dt, kv_cache=kv_cache)
        x = x - dt * v                           # 欧拉积分一步
    return x                                     # 输出 H 步连续动作块</code></pre>
</div>
```
- `<pre>` 与 `<code>` 已被 MathJax 自动跳过；代码内遇到 `<`、`>`、`&` **必须**做 HTML 转义（`&lt;`、`&gt;`、`&amp;`）。

### 4.5 双栏对比卡片（`.compare-grid`）

适用于架构对比、训练目标对比（如 SFT vs RL、离散 Token vs 连续 Flow、π₀.₅ vs π₁、开环 vs 闭环）：

```html
<div class="compare-grid">
  <div class="compare-col">
    <span class="col-tag">方案 A · 黛绿默认</span>
    <h4>标题 A</h4>
    <p>核心机制概述……</p>
    <ul>
      <li><strong>优势</strong>：……</li>
      <li><strong>代价</strong>：……</li>
    </ul>
  </div>
  <div class="compare-col gold">
    <span class="col-tag">方案 B · 可选 .gold / .warn / .violet</span>
    <h4>标题 B</h4>
    <p>核心机制概述……</p>
    <ul>
      <li><strong>优势</strong>：……</li>
      <li><strong>代价</strong>：……</li>
    </ul>
  </div>
</div>
```

### 4.6 书钉式关键数字表（`table.kv`）

宽表（列数 `>= 4` 或含长公式）一律包裹在 `<div class="table-scroll">` 内，确保窄屏不撑破布局：

```html
<div class="table-scroll">
<table class="kv">
  <thead><tr><th>基准任务</th><th>基线 A</th><th>π₁</th><th>绝对提升</th></tr></thead>
  <tbody>
    <tr><td>任务一</td><td>62.0%</td><td><strong>84.5%</strong></td><td>+22.5 pp</td></tr>
  </tbody>
</table>
</div>
```

### 4.7 原文溯源胶囊条（`.steps-line`）

每个主体 `<h2>` 末尾与重要 `.paper-card` 末尾应放置 `.steps-line`，严格区分两种胶囊：
- **论文定位胶囊（默认暖金色 `.chip`）**：标注 `pi1.pdf` 的精确节号、页码、图号、表号或附录号。默认使用 `<span class="chip">`（除非站点显式打包了 `assets/pi1.pdf`，否则**不要**写会 404 的本地 PDF 相对路径）。
- **官方博客链接胶囊（黛绿色 `.chip.blog`）**：直连 `https://www.pi.website/blog/pi1`（附带 `pi1_blog.md` 中核验的精确 `#anchor`），始终带 `target="_blank" rel="noopener"`。7 个已核验官方博客锚点速查：
  - `#pi1-introduction`（引言与范式总览）
  - `#-an-architecture-for-general-long-horizon-control`（长程控制架构）
  - `#how-the-physical-task-horizon-grows-over-time`（物理任务时域增长定律）
  - `#enabling-robots-to-tackle-practical-long-horizon-tasks`（实用长程任务评测与消融）
  - `#the-vision-language-capabilities-of-`（VLM 视觉语言能力基准）
  - `#zero-shot-generalization-over-robot-embodiments`（跨本体零样本泛化）
  - `#the-future-of-general-purpose-robot-foundation-models`（未来展望与 API）
- **相关文献胶囊（烟紫色 `.chip.paper`，可选）**：直连外部 arXiv 原文。

```html
<div class="steps-line">
  原文溯源：
  <span class="chip">pi1.pdf §3.2 · p.7</span>
  <span class="chip">Fig. 3 · p.8</span>
  <span class="chip">App. B.1 · p.26</span>
  <a class="chip blog" href="https://www.pi.website/blog/pi1" target="_blank" rel="noopener">Blog · 核心架构 ↗</a>
</div>
```

---

## 5. 内联 SVG 架构图与数据流图规范（`.diagram-card`）

每个模块须包含 **1–2 幅原创、信息密集且清晰易读的内联 SVG 图**（如系统数据流、注意力掩码矩阵、双专家耦合、训练阶段流水线、消融对比条形图、标度律趋势图）。

### 5.1 标准容器与必填属性

```html
<figure class="diagram-card" id="fig-m1-arch">
  <svg viewBox="0 0 800 340" width="800" height="340" xmlns="http://www.w3.org/2000/svg"
       role="img" aria-label="图 1.1 简要无障碍描述">
    <defs>
      <!-- 注意：defs 内所有 id 必须带模块+图号前缀，全页绝对唯一！ -->
      <marker id="arr-m1-1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#2a251d"/>
      </marker>
    </defs>
    <!-- 统一暖纸圆角画布底板 -->
    <rect x="0" y="0" width="800" height="340" rx="10" fill="#faf8f3"/>
    <!-- 图标题 -->
    <text x="400" y="28" text-anchor="middle"
          font-family="-apple-system, PingFang SC, Helvetica Neue, sans-serif"
          font-size="14.5" font-weight="700" fill="#2a251d">
      图 1.1 · 图表标题（纯文本 + Unicode 符号，禁止 LaTeX）
    </text>
    <!-- 图形主体 -->
  </svg>
  <figcaption><strong>图 1.1 · 图表标题</strong>：用 1–2 句话点出这张图要传达的核心结构洞见或定量结论，并注明对应原文图/表号（如对照 <code>pi1.pdf Fig. 2</code>）。</figcaption>
</figure>
```

### 5.2 SVG 工艺硬规则（QA 静态检查直接拦截违规）

1. **画布尺寸**：统一 `viewBox="0 0 800 H"`（`H` 推荐 `240`–`480`），同时写上 `width="800" height="H"`；外层 `.diagram-card svg` 样式会自动按比例自适应缩放，不溢出版心（`.content` 宽 `840px`，减去内边距恰好容纳 `800px` 原大清晰渲染）。
2. **严格遵守暖纸色板**：
   - 背景底板：`#faf8f3`，节点白卡：`#ffffff`，辅助底框：`#f3efe5`，常规描边：`#e5dfd0` 或 `#78705d`。
   - 语义填色与描边仅从四大强调组挑选：
     - 黛绿（核心模块 / VLM / 正向主路径）：`fill="#e9f2ee" stroke="#1f5a4c"`，文字 `#1f5a4c`
     - 暖金（动作输出 / 关键数值 / 数据层）：`fill="#faf4e1" stroke="#9c7a2a"`，文字 `#7d5f19` 或 `#9c7a2a`
     - 烟紫（RL / 价值函数 / 推理规划 / 理论抽象）：`fill="#f0edf8" stroke="#605690"`，文字 `#605690`
     - 陶红（瓶颈 / 噪声 / 失败路径 / 截断警示）：`fill="#fbf0e5" stroke="#a1522c"`，文字 `#a1522c`
   - 严禁使用刺眼霓虹色（如 `#ff0000`、`#00ff00`、`#0000ff`）。
3. **【红线】SVG 内严禁出现任何 LaTeX 语法**：
   - MathJax 会跳过 `<svg>` 内部文本！在 `<svg>` 里写 `\(...\)`、`\frac`、`\theta`、`\times`、`$$` 会直接把丑陋的源码裸露在图上，QA 脚本将直接判 ERROR。
   - 正确做法：使用标准 Unicode 字符（`π₁`, `π₀`, `θ`, `τ`, `σ`, `μ`, `ε`, `Δ`, `×`, `÷`, `→`, `←`, `↔`, `≤`, `≥`, `≈`, `≠`, `∑`, `∈`, `ℝ`, `⊙`, `⊤`），需要上下标时用 `<tspan dy="3" font-size="9.5">t</tspan><tspan dy="-3">...</tspan>`。
4. **【红线】SVG 必须通过严格 XML 解析（`xml.etree.ElementTree.fromstring`）**：
   - 所有 `&` 必须写成 `&amp;`，`<` 写成 `&lt;`，`>` 写成 `&gt;`；
   - 所有属性必须加引号；所有自闭合标签以 `/>` 结尾；
   - `<defs>` 里的 `<marker>`、`<linearGradient>`、`<clipPath>` 的 `id` 必须带图号前缀（如 `arr-m3-fig2`），**禁止多个 SVG 复用 `id="arrow"`**（否则违反全页 `id` 唯一性！）。
5. **可读性与防重叠**：
   - 字体大小：图标题 `14–15px`、主标签 `12–13px`、次标签/形状标注 `10.5–11.5px`（不要小于 `10px`）；
   - 给中文文字框预留充足宽度（按每个汉字 `≈ font-size`、ASCII 字符 `≈ 0.6 × font-size` 估算），并预留左右至少 `10px` 内边距，防止文字撞框或互相遮挡。

---

## 6. MathJax 与 HTML 铁律（防报错与渲染故障清单）

### 6.1 分隔符规则
- **行内公式**：**唯一允许** `\(...\)`（例如 `\(a_t \in \R^{d_a}\)`）。
- **块级公式**：推荐使用 `\[...\]`（也兼容 `$$...$$`，但统一推荐 `\[...\]` 以避免任何歧义）。
- **绝对禁止裸单美元 `$...$`**！`math.js` 刻意关闭了单 `$` 解析，以保证 `$100M`、`$5/hr` 等货币表述绝不破坏页面。写出 `$\theta$` 会原样显示成未渲染的 `$` 字符串并触发 QA 报警。

### 6.2 `math.js` 预置宏速查表

所有模块可直接调用以下已验证可离线渲染的宏（**勿在公式里写 `\newcommand` 重复定义**）：

| 类别 | 可用宏 | 渲染效果 |
|---|---|---|
| 空间与分布 | `\E`, `\R`, `\Normal`, `\Uniform`, `\Data`, `\Loss` | \(\mathbb{E}, \mathbb{R}, \mathcal{N}, \mathcal{U}, \mathcal{D}, \mathcal{L}\) |
| 粗体兼容 | `\boldsymbol{...}`, `\bm{...}` | 已在 `math.js` 内离线映射到内置 `\pmb{...}`，可安全用于粗体希腊字母（拉丁向量仍推荐 `\mathbf{a}`） |
| 概率与优化 | `\KL`, `\DKL`, `\Var`, `\Cov`, `\mean`, `\std`, `\tr`, `\diag`, `\sign`, `\argmin`, `\argmax`, `\logsumexp`, `\clip`, `\StopGrad`, `\sg` | \(\operatorname{KL}, D_{\mathrm{KL}}, \operatorname{Var}, \dots, \operatorname*{arg\,min}, \operatorname{stopgrad}\) |
| 网络与损失 | `\softmax`, `\sigmoid`, `\Swish`, `\SiLU`, `\GELU`, `\ReLU`, `\RMSNorm`, `\LN`, `\AdaLN`, `\FFN`, `\Attn`, `\Attention`, `\Concat`, `\Sublayer`, `\KeepTopK`, `\CE`, `\BCE`, `\MSE`, `\MAE`, `\Huber` | 正体算子名 |
| VLA / RL / 系统 | `\FLOPs`, `\MFU`, `\Adv`, `\VLM`, `\VLA`, `\FM`, `\RL`, `\SFT`, `\PPO`, `\AWR`, `\CFG`, `\FAST` | 领域标准缩写 |

> **离线安全说明**：`math.js` 已显式关闭 MathJax 的 `autoload` 扩展（`packages: {'[-]': ['autoload']}`），避免离线访问未打包扩展时因 404 卡死整页公式渲染；同时内置了 `\boldsymbol` / `\bm` 的离线安全映射。`\argmin_\theta` 与 `\argmax_a` 已使用 `\operatorname*`，在块级公式中下标会自动居中置于算子正下方。

### 6.3 离线 MathJax 禁用命令（`vendor/tex-svg.js` 仅内置 `base` + `ams`）
以下扩展命令未打包进离线 `vendor/tex-svg.js`，使用会触发 `mjx-merror` 红字，**严禁使用**：
- `\cancel`, `\cancelto`, `\bcancel`, `\xcancel`
- `\enclose`, `\bbox`, `\require`
- `\color`, `\textcolor`, `\colorbox`, `\fcolorbox`, `\definecolor`
- `\bra`, `\ket`, `\braket`, `\set`（请用 `\{ \dots \}` 写集合）
- `\xmapsto`, `\xlongequal`, `\ce`, `\pu`, `\verb`

### 6.4 HTML 转义与公式内不等号陷阱
- **公式内的 `<` 和 `>`**：在 HTML 文档中，`\(x < y\)` 或 `\(a<b\)` 里的裸 `<` 容易被 HTML 解析器误当成标签起始符（尤其是 `<` 紧跟字母时）。因此在所有 `\(...\)` 和 `\[...\]` 中，**必须始终使用 `\lt`、`\gt`、`\le`、`\ge`**（例如 `\(1 \lt k \le K\)`），绝不写裸 `<` 或 `>`！
- **HTML 正文、属性、`<code>`、`<pre>` 与 `<svg>` 中**：必须转义 `&amp;`、`&lt;`、`&gt;`（例如 `&lt;BOS&gt;`、`A &amp; B`、`x &lt;= 1`）。
- **千位数字逗号**：在公式内写大整数建议用 `10{,}000`（花括号包裹逗号，避免逗号后产生多余数学间距）。

### 6.5 ID 唯一性与锚点完整性
- 页面内所有 `id="..."`（含 `<h2>`、`.paper-card`、`<figure>`、以及 SVG `<defs>` 里的 `<marker>`/`<linearGradient>`）必须**全局唯一**。
- `.page-toc` 中的每一条 `<a href="#...">` 必须对应本页存在的 `id`。
- 禁止出现占位链接 `href="#"`；所有相对路径链接（其他模块、样式表、脚本）必须真实存在。

---

## 7. 交稿前自检清单（Validator 必查项）

每位模块作者完成 HTML 后，须对照以下清单自检（最终将由全站验证脚本 + 无头 Chrome 逐页验收）：

1. **结构完整**：包含 `<!DOCTYPE html>`、`viewport`、`style.css`、`math.js`、`vendor/tex-svg.js`、统一 `.sidebar`（且 `class="active"` 唯一匹配当前文件）、`.kicker`、`<h1>`、`.lede`、`.page-toc`、`#sec-recap`（`.formula-tree`）、`#sec-quiz`（严格 5 道 `<details>`）、`.nav-footer`（上下页链准确）。
2. **HTML 与 SVG 合法**：所有 HTML 标签成对闭合无错位；所有 `id` 无重复；所有 `<svg>` 具备 `viewBox`、通过 XML 解析、且**零 LaTeX 语法**。
3. **MathJax 零故障**：`\(` 与 `\)` 成对、`\[` 与 `\]` 成对、零裸单美元公式、零禁用扩展命令、无头 Chrome 渲染后 `mjx-merror = 0`、无未渲染 TeX 残留、零浏览器控制台报错、零 HTTP 404。
4. **内容深度与保真**：可见中文 `5,000–9,000` 字、文件体积 `35–60 KB`、`>= 1` 张 `.paper-card`、`>= 1–2` 幅 `.diagram-card` SVG、所有数值与公式 100% 核对自 `pi1_pdf_pages.md` / `pi1_pdf_inventory.md` / `pi1_blog.md` 并附带精确 `.chip` / `.chip.blog` 溯源。
