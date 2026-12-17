# π₁ 深度论文讲义 · 全局课程与导航锁定契约（`curriculum_lock.md`）

> 本文件锁定全站 **13 个 HTML 文件**（`index.html` + `module_01.html`–`module_12.html`）的唯一权威目录、侧边栏 HTML、页脚双向链、模块职责边界与一手材料映射。所有模块作者与 QA 验收脚本必须**逐字遵守**。

---

## 1. 全站 12 模块总表（4 大部分）

| 文件 | 所属部分 | 侧栏短标题 | 模块全标题建议 | 负责作者 | 严格对应一手出处 |
|---|---|---|---|---|---|
| `index.html` | 总览 | `⌂ 总览与路线` | `《π₁: Action-Native Pre-training》深度论文讲义` | `site-architect` | 全文与官方博客总览 |
| `module_01.html` | 第一部分 · 范式转向与历史脉络 | `1 · 为什么需要动作原生预训练` | `为什么需要动作原生预训练：从单技能灵巧操作到开放长程自主` | `author-part1` | `pi1.pdf` p.1–3 (Abstract, §1, Fig. 1–2); Blog `#pi1-introduction` + Launch Film |
| `module_02.html` | 第一部分 · 范式转向与历史脉络 | `2 · 具身基础模型的四条技术谱系` | `具身基础模型的四条技术谱系：VLA、世界模型、显式接口与长程/RL 演进` | `author-part1` | `pi1.pdf` p.3–4 (§2 Related Work, Refs `[1]`–`[106]`) |
| `module_03.html` | 第二部分 · π₁ 统一架构深拆 | `3 · MoT 总架构与从零视觉底座` | `MoT 总架构与从零视觉底座：Eq.(1)、知识隔离、ViT-g/16 与滑动视觉记忆` | `author-arch` | `pi1.pdf` p.4–5 (§3, Eq. 1, Fig. 3, §3.1, §3.2); Blog `#-an-architecture-for-general-long-horizon-control` (π ARM & MoT) |
| `module_04.html` | 第二部分 · π₁ 统一架构深拆 | `4 · 动作与视频联合生成专家` | `动作与视频联合生成专家：条件流匹配、非对称掩码、解耦噪声与 mRoPE` | `author-arch` | `pi1.pdf` p.5–6 (§3.3, Fig. 3 右分支); Blog `#-an-architecture-for-general-long-horizon-control` + `#pi1-ablations` |
| `module_05.html` | 第二部分 · π₁ 统一架构深拆 | `5 · 预训练中的强化学习与价值专家` | `预训练中的强化学习：连续优势分位数 q∈[0,1] 与联合分布式价值专家` | `author-rl-reason` | `pi1.pdf` p.4, 6 (§3.4, Fig. 3 价值分支, §2 RL 脉络, §5.5 No advantage); Blog `#-an-architecture-for-general-long-horizon-control` + `#pi1-ablations` |
| `module_06.html` | 第二部分 · π₁ 统一架构深拆 | `6 · 多层级具身推理与实时异步系统` | `多层级具身推理与实时异步系统：MEM 文本档案、EgoLAP、DFlash 与多频伺服` | `author-rl-reason` | `pi1.pdf` p.6–7, 11 (§3.5, Fig. 4, Fig. 9 六组推理轨迹); Blog `#-an-architecture-for-general-long-horizon-control` (异步时间轴) |
| `module_07.html` | 第三部分 · 评测科学与真机实验 | `7 · 物理任务视野（Horizon）评测科学` | `物理任务视野评测科学：METR 协议、>10k 回合标度律与 4×8 矩阵剖析` | `author-eval` | `pi1.pdf` p.7–11 (§4, §5.1, Figs. 1, 5–8); Blog `#how-the-physical-task-horizon-grows-over-time` (132.14天翻倍、5×延迟剖析、13任务轮播) |
| `module_08.html` | 第三部分 · 评测科学与真机实验 | `8 · 六大复杂长程任务与自主纠错` | `六大复杂长程真实任务与自主纠错：定制化泛化、工业精装与闭环纠偏` | `author-eval` | `pi1.pdf` p.2, 11–14 (Fig. 2, §5.2, Figs. 10–11); Blog `#enabling-robots-to-tackle-practical-long-horizon-tasks` + Launch Film |
| `module_09.html` | 第三部分 · 评测科学与真机实验 | `9 · 零样本跨本体迁移剖析` | `零样本跨本体迁移剖析：相对末端动作空间、仿真八平台与真机双臂 95.2%` | `author-transfer-vlm` | `pi1.pdf` p.14–15 (§5.3, Figs. 12–13); Blog `#zero-shot-generalization-over-robot-embodiments` |
| `module_10.html` | 第四部分 · 表征验证、消融与未来 | `10 · 动作原生 VLM 与冻结 ViT 探针` | `动作原生 VLM 与冻结 ViT 视觉探针：56 项基准、77ms 帕累托前沿与 13 项探针` | `author-transfer-vlm` | `pi1.pdf` p.15–19 (§5.4, §5.4.1, §5.4.2, Tabs. 1–2, Figs. 14–16); Blog `#the-vision-language-capabilities-of-` |
| `module_11.html` | 第四部分 · 表征验证、消融与未来 | `11 · 控制变量消融与未披露项审计` | `控制变量消融与未披露项审计：四大组件贡献拆解、长程放大效应与边界核查` | `author-ablation-future` | `pi1.pdf` p.17–18 (§5.5, Fig. 17) + Inventory §5.1 未披露清单; Blog `#pi1-ablations` (−3m13s / −5m20s) |
| `module_12.html` | 第四部分 · 表征验证、消融与未来 | `12 · 全局综览与通往多小时自主` | `全局综览、部署生态与通往多小时物理自主的三大开放前沿` | `author-ablation-future` | `pi1.pdf` p.18–20 (§6 Discussion, Contributors); Blog `#the-future-of-general-purpose-robot-foundation-models` (Pi API beta, 30m unseen homes) + 全站11模块总括 |

---

## 2. 唯一锁定侧边栏 HTML（所有 13 个页面必须逐字一致，仅当前页加 `class="active"`）

```html
<aside class="sidebar">
  <div class="brand"><a href="index.html">π₁ · Tutor</a><span>深度论文讲义</span></div>
  <nav>
    <a href="index.html">⌂ 总览与路线</a>
    <div class="nav-group">第一部分 · 范式转向与历史脉络</div>
    <a href="module_01.html">1 · 为什么需要动作原生预训练</a>
    <a href="module_02.html">2 · 具身基础模型的四条技术谱系</a>
    <div class="nav-group">第二部分 · π₁ 统一架构深拆</div>
    <a href="module_03.html">3 · MoT 总架构与从零视觉底座</a>
    <a href="module_04.html">4 · 动作与视频联合生成专家</a>
    <a href="module_05.html">5 · 预训练中的强化学习与价值专家</a>
    <a href="module_06.html">6 · 多层级具身推理与实时异步系统</a>
    <div class="nav-group">第三部分 · 评测科学与真机实验</div>
    <a href="module_07.html">7 · 物理任务视野（Horizon）评测科学</a>
    <a href="module_08.html">8 · 六大复杂长程任务与自主纠错</a>
    <a href="module_09.html">9 · 零样本跨本体迁移剖析</a>
    <div class="nav-group">第四部分 · 表征验证、消融与未来</div>
    <a href="module_10.html">10 · 动作原生 VLM 与冻结 ViT 探针</a>
    <a href="module_11.html">11 · 控制变量消融与未披露项审计</a>
    <a href="module_12.html">12 · 全局综览与通往多小时自主</a>
  </nav>
  <div class="foot">
    Physical Intelligence · π₁<br>
    Action-Native Pre-training · Dec 2026<br>
    <a href="https://www.pi.website/blog/pi1" target="_blank" rel="noopener">官方博客 π₁ ↗</a> ·
    <a href="https://www.pi.website/download/pi1.pdf" target="_blank" rel="noopener">论文 PDF ↗</a>
  </div>
</aside>
```

---

## 3. 底部导航 `.nav-footer` 精确双向链

- `module_01.html`: prev `index.html` (`总览与路线`) | next `module_02.html` (`模块 2 · 具身基础模型的四条技术谱系`)
- `module_02.html`: prev `module_01.html` (`模块 1 · 为什么需要动作原生预训练`) | next `module_03.html` (`模块 3 · MoT 总架构与从零视觉底座`)
- `module_03.html`: prev `module_02.html` (`模块 2 · 具身基础模型的四条技术谱系`) | next `module_04.html` (`模块 4 · 动作与视频联合生成专家`)
- `module_04.html`: prev `module_03.html` (`模块 3 · MoT 总架构与从零视觉底座`) | next `module_05.html` (`模块 5 · 预训练中的强化学习与价值专家`)
- `module_05.html`: prev `module_04.html` (`模块 4 · 动作与视频联合生成专家`) | next `module_06.html` (`模块 6 · 多层级具身推理与实时异步系统`)
- `module_06.html`: prev `module_05.html` (`模块 5 · 预训练中的强化学习与价值专家`) | next `module_07.html` (`模块 7 · 物理任务视野（Horizon）评测科学`)
- `module_07.html`: prev `module_06.html` (`模块 6 · 多层级具身推理与实时异步系统`) | next `module_08.html` (`模块 8 · 六大复杂长程任务与自主纠错`)
- `module_08.html`: prev `module_07.html` (`模块 7 · 物理任务视野（Horizon）评测科学`) | next `module_09.html` (`模块 9 · 零样本跨本体迁移剖析`)
- `module_09.html`: prev `module_08.html` (`模块 8 · 六大复杂长程任务与自主纠错`) | next `module_10.html` (`模块 10 · 动作原生 VLM 与冻结 ViT 探针`)
- `module_10.html`: prev `module_09.html` (`模块 9 · 零样本跨本体迁移剖析`) | next `module_11.html` (`模块 11 · 控制变量消融与未披露项审计`)
- `module_11.html`: prev `module_10.html` (`模块 10 · 动作原生 VLM 与冻结 ViT 探针`) | next `module_12.html` (`模块 12 · 全局综览与通往多小时自主`)
- `module_12.html`: prev `module_11.html` (`模块 11 · 控制变量消融与未披露项审计`) | next `index.html` (`回到总览与路线`)

---

## 4. 严禁虚构（Anti-Hallucination）铁律

所有作者必须遵守 `pi1_pdf_inventory.md` §5.1 中的「Not Disclosed in Paper」清单：
- **禁止编造**以下论文未披露数字：Generation expert / Value expert 参数量、ViT-g/16 的自定义层数/隐藏维（若提及原始 Zhai et al. 2022 ViT-g/16 标准规格须明确标注“原论文标准规格，π₁ 未公开是否微调”）、总训练 token/轨迹小时数、GPU/TPU 集群规模、优化器/学习率/batch size/各 loss 权重、动作块长度 $T$ 或控制频率 Hz、$\beta$ 分布具体参数、离散动作词表大小、分布式 TD 桶数（atom count）、DFlash 块长或接受率。
- 涉及背景数学展开（如标准 Conditional Flow Matching ODE、C51 分布式 RL、Sliding-Window KV 计算复杂度、复合误差 $(1-p)^K$）时，须用学术导师口吻明确区分**「π₁ 原文明确给出的机制/数字」**与**「为彻底讲透原理而展开的标准理论框架/引用文献公式」**。
