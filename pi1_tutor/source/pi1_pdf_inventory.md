# $\pi_1$ Technical Report — Master Knowledge & Verification Inventory

> **Source Document:** `/Users/leopoldfitz/Downloads/pi1.pdf` (33 pages)
> **Companion Page-by-Page Extraction:** [`pi1_pdf_pages.md`](file:///Users/leopoldfitz/Documents/GitHub/lectures/pi1_tutor/source/pi1_pdf_pages.md)
> **Rendered Visual Verification Archive:** [`pdf_pages/`](file:///Users/leopoldfitz/Documents/GitHub/lectures/pi1_tutor/source/pdf_pages/) (`page_01.png`–`page_33.png`)

---

## 1. Bibliographic Metadata & Links

| Field | Value (Verified from PDF & Metadata) |
| :--- | :--- |
| **Exact Title** | $\pi_1$: Action-native pre-training for long-horizon reasoning and dexterous control |
| **Author / Organization** | Physical Intelligence (`Physical Intelligence (π)`) |
| **Contributors** | 205 contributors listed alphabetically (Pages 19–20), from Ali Amin to Sergio Zurita (including Chelsea Finn, Sergey Levine, Karol Hausman, Kevin Black, Danny Driess, Brian Ichter, Karl Pertsch, Suraj Nair, Jost Tobias Springenberg, Quan Vuong, Lachy Groom, et al.) |
| **Publication Date** | December 2026 (PDF build metadata: `2026-12-16 23:57:06 UTC`, `pdfTeX-1.40.29`, TeX Live 2026, `LaTeX with hyperref`) |
| **Subject / Keywords** | Robot Foundation Models |
| **Official Blog / Project URL** | https://pi.website/pi1 |
| **Total Page Count** | **33 pages** (Pages 1–19: main technical text; Pages 19–20: Contributors & Acknowledgements; Pages 20–33: References `[1]`–`[187]`) |
| **Appendices** | **None (0 appendices)** |
| **Figures & Tables** | 17 Figures (Figs. 1–17), 2 Tables (Tables 1–2), 1 numbered display equation (Eq. 1) |

---

## 2. Complete Section & Structure Outline (with Page Ranges)

| Section / Element | Title | Pages | Core Technical Scope |
| :--- | :--- | :---: | :--- |
| **Front Matter** | Title, Abstract, Date & Blog Link | 1 | Introduces $\pi_1$ as an action-native multimodal model pairing a text-only LLM with a from-scratch ViT, unifying perception, multi-level embodied reasoning, continuous action generation, future video prediction, and RL advantage conditioning. |
| **Sec. 1** | Introduction | 1–3 | Motivates long-horizon autonomy beyond single dexterous skills; defines *action-native pre-training*; contrasts with post-hoc VLM fine-tuning and modular high/low-level splits; introduces motion-level reasoning, joint action-video generation, RL value expert, and METR-inspired physical task horizon evaluation (Figs. 1–2). |
| **Sec. 2** | Related Work | 3–4 | Four thematic subsections: (1) *Generalist robotic policies* (3 families: VLAs, video-diffusion backbones, VLM explicit interfaces); (2) *Action-native pre-training* (contrasting with off-the-shelf VLM adaptation and FAR-1 [67]); (3) *Long horizon robotic control* (CoT/test-time compute, Embodied CoT [1], EgoLAP [4], non-Markovian memory & MEM [82] extension); (4) *RL in pre-training* (offline RL, RECAP/$\pi_{0.6}^*$ [24], $\pi_{0.7}$ [6], AXIS-Bench [103]). |
| **Sec. 3** | The $\pi_1$ Model | 4–7 | Formal I/O interface (Eq. 1), Fig. 3 architecture diagram, 8B Qwen3 text-only LLM init, Mixture-of-Transformers (MoT) layout (VLM backbone + generation expert + value expert), Knowledge Insulation [30], and 5 detailed architectural/inference subsections: |
| **Sec. 3.1** | Vision encoder | 5 | From-scratch ViT-g/16 + NaViT packing; 5 training objective families (image-text contrastive, image captioning, action supervision [$\ell_1$ + action contrastive], object grounding [bboxes/keypoints as captions], dense prediction [depth, surface normals, segmentation]). |
| **Sec. 3.2** | Visual memory | 5 | Sliding-window attention [113, 114] over current multi-view frame + 5 preceding frames at 1 Hz; persistent task prompt, metadata, and advantage tokens; constant $O(1)$ per-step inference cost via rolling KV cache eviction. |
| **Sec. 3.3** | Action and video generation expert | 5–6 | Joint conditional flow matching over action chunk $a$ and frozen-VAE future video latents $v_{\text{future}}$; asymmetric attention mask ($v_{\text{future}} \to a$, never $a \to v_{\text{future}}$) enabling zero-overhead action-only inference; Knowledge Insulation; decoupled noise schedules ($\pi_0$ $\beta$-schedule for actions, heavily noise-skewed schedule for video); shared time projection with zero-init per-layer RMSNorm offsets; mRoPE from shared time origin + learned per-view embeddings; video self-flow [120] auxiliary loss. |
| **Sec. 3.4** | Advantage conditioning | 6 | Continuous advantage quantile $q \in [0, 1]$ ($q \to 1$ near-optimal, $q = 0$ standard BC) replacing $\pi_{0.6}^*$'s binary indicator; simultaneous distributional TD learning of $V^{\pi_{\text{ref}}}$ and $Q^{\pi_{\text{ref}}}$ via an attached value expert amortizing backbone compute and inheriting policy context/data mix. |
| **Sec. 3.5** | Multi-level embodied reasoning | 6–7 | Three structured components (Fig. 4): *Memory* (MEM extension adding `<plan>` subtask checklist + `<memory>` textual object-state dossier), *Task-level reasoning* (scene description, completion verification w/ visual evidence, memory/plan correction, precondition check, `<subtask>` commitment), *Motion-level reasoning* (EgoLAP-style object/contact state, short-term state-change goal, hand/base/torso motions). *Real-time inference* via 3 techniques: learned reasoning-effort token (bursty reasoning), multi-rate execution (task-level 1–2 s, motion-level ~250 ms), and DFlash [121] speculative decoding + asynchronous serving. |
| **Sec. 4** | Evaluating Long-Horizon Robot Task Performance | 7–8 | METR-inspired physical task horizon protocol: 300+ synthetically generated prompts across 8 unseen, realistically cluttered environments with newly purchased objects (Figs. 5–6); expert teleoperation geometric-mean duration without repetition; 50% probability of >50% step completion threshold; post-hoc quartile training-overlap audit; >300 physical trials per model. |
| **Sec. 5** | Experiments | 8–19 | Five evaluation pillars: |
| **Sec. 5.1** | $\pi_1$ generalizes to unseen long-horizon manipulation tasks with increased complexity | 9–11 | >10,000 episodes, >600 evaluation hours; physical task horizon & success throughput scaling curves (Fig. 7), 4×8 environment×duration matrix (Fig. 8), comparisons vs. $\pi_0$–$\pi_{0.7}$, $\pi_1$-dev1/dev2, GPT-6.2 Astra & Fable 5.2 (via `inspect-robots` harness), and real-robot reasoning traces (Fig. 9). |
| **Sec. 5.2** | $\pi_1$ performs realistic, long-horizon tasks with complex prompts | 11–14 | 6 complex customizable real-world tasks (3 generalization family fine-tunes + 3 specialized fine-tunes): Unpacking groceries, Preparing a dish, Putting away laundry, Dialing in espresso, Kitting for manufacturing, Making a wire harness (Figs. 10–11). |
| **Sec. 5.3** | $\pi_1$ improves zero-shot transfer to new embodiments | 14–15 | Zero-shot cross-embodiment evaluation using relative end-effector actions across 1 seen + 8 unseen simulated robots (100 trials each) and 2 unseen real-world robots (Dexmate Vega-1P, FANUC CRX-30iA; 10 trials each) comparing $\pi_{0.7}$, $\pi_1$, and $\pi_1$ + thinking (Figs. 12–13). |
| **Sec. 5.4** | $\pi_1$ is a generally capable VLM | 15–18 | Comprehensive VLM & ViT evaluation: |
| **Sec. 5.4.1** | VLM benchmark results | 16–17, 19 | 56 benchmarks (38 public across 7 categories + 18 in-house across 4 categories; Table 1) vs. frontier APIs & open Qwen models (Figs. 14–15) and 15 external embodied VLMs 4B–122B on 10 public spatial/grounding benchmarks (Table 2). |
| **Sec. 5.4.2** | Vision encoder probe results | 17–18 | Frozen-feature linear/task-head probes on 7 general visual + 6 robot-specific held-out datasets comparing $\pi_1$ ViT vs. SigLIPv2 and Qwen3-VL ViT (Fig. 16). |
| **Sec. 5.5** | Ablations | 17–18 | Controlled robot-sample-matched ablations removing (1) video co-training, (2) reasoning, (3) advantage conditioning ($q=0$), and (4) action-native pre-training (`Qwen3-VL base`) on short- and longer-horizon tasks (Fig. 17). |
| **Sec. 6** | Discussion | 18–19 | Synthesis of contributions and open challenges toward multi-hour autonomy (continual learning from deployment, richer long-horizon memory, robust recovery in changing environments). |
| **Back Matter** | Contributors, Acknowledgements, References | 19–33 | 205 alphabetical contributors (pp. 19–20), operator/technician acknowledgements (p. 20), and 187 numbered references `[1]`–`[187]` (pp. 20–33). |

---

## 3. Complete Mathematical Notation & Equation Catalog

> **Important Pedagogical Note:** The $\pi_1$ report presents **1 formal numbered equation (Eq. 1)** and intentionally keeps component losses (flow matching, distributional TD, self-flow, action contrastive) at the conceptual/citation level rather than expanding full training loss equations. Every formal and inline mathematical expression appearing in the paper is cataloged verbatim below.

### 3.1 Numbered Equations

| Eq. # | Formula | Page | Description & Symbol Definitions |
| :---: | :--- | :---: | :--- |
| **(1)** | $$(l', a', I') = \pi\big((l, s, I)_{1:N}\big)$$ | 4 | **Unified Multimodal Input–Output Mapping of $\pi_1$:**<br>• $\pi$: the $\pi_1$ multi-modal foundation model.<br>• $N$: length of the interleaved input sequence.<br>• $l$: language tokens (task prompts, metadata, prior textual plan/memory).<br>• $s$: robot proprioceptive states.<br>• $I$: image/video visual observations.<br>• $l'$: predicted output language (intermediate task-level reasoning, updated `<plan>`/`<memory>`, `<subtask>`, motion-level reasoning; Sec. 3.5).<br>• $a' \in \mathbb{R}^{T \times d}$: predicted continuous chunk of $T$ timesteps of $d$-dimensional robot actions in joint or end-effector space.<br>• $I'$: predicted future video (modeled in VAE latent space during training only). |

### 3.2 Complete Inline Mathematical Symbol & Notation Catalog

| Symbol / Expression | Page(s) | Exact Definition & Role in $\pi_1$ |
| :--- | :---: | :--- |
| $\pi_1$, $\pi_1\text{-dev1}$, $\pi_1\text{-dev2}$ | 1–19 | Final $\pi_1$ model and two earlier development prototypes tracking scaling of the action-native pre-training recipe. |
| $\pi_0$, $\pi_{0.5}$, $\pi_{0.6}$, $\pi_{0.6}^*$ (also $\pi_{0.6}^\star$ in [24]), $\pi_{0.7}$ | 1, 4–6, 9–10, 13–15, 20–21 | Prior Physical Intelligence robot foundation models; $\pi_{0.6}^*$ is the RECAP advantage-conditioned VLA [24]. |
| $a, a' \in \mathbb{R}^{T \times d}$ | 4, 5 | Continuous robot action chunk of temporal length $T$ and action dimensionality $d$ (in joint space or relative end-effector space). |
| $a_{t:t+H}$ | 6 (Fig. 4) | Action chunk spanning future horizon $H$ starting from current timestep $t$. |
| $o_{t-N \dots t}$ | 6 (Fig. 4) | History of multi-view visual observations up to current step $t$ (in Sec. 3.2, current frame + 5 preceding frames at 1 Hz). |
| $v_{\text{future}}$ | 5 | Future video latents encoded by a frozen video VAE (Wan VAE [115]), jointly denoised with $a$ via conditional flow matching during training only. |
| $z_{t+1}, z_{t+2}$ | 4 (Fig. 3) | Future video latent tokens output by the action & video generation expert during training only. |
| $\ell_1$ | 5, 17, 18 (Fig. 16) | $\ell_1$ action prediction loss used during ViT vision encoder pre-training (Sec. 3.1) and evaluated as frozen-feature action prediction $\ell_1$-error probe (Sec. 5.4.2, Fig. 16). |
| $\beta$-distributed schedule | 5 | Action-chunk flow-matching noise-timestep sampling schedule defined by $\pi_0$ [9], decoupled from the heavily noise-skewed schedule used for future video latents $v_{\text{future}}$. |
| $q \in [0, 1]$ | 6, 17 | Continuous advantage **quantile** conditioning variable indicating relative optimality of an action chunk at a given state: $q \to 1$ extracts near-optimal behavior; $q = 0$ recovers standard behavior cloning (used in the `"no advantage"` ablation, Sec. 5.5). Also depicted as `p90` in Fig. 3 (90th percentile advantage conditioning). |
| $V^{\pi_{\text{ref}}},\ Q^{\pi_{\text{ref}}}$ | 6 (also `V`, `Q` in Fig. 3) | Distributional state-value function $V^{\pi_{\text{ref}}}$ and action-value function $Q^{\pi_{\text{ref}}}$ under reference policy $\pi_{\text{ref}}$, learned jointly with the policy via a distributional TD-learning loss in the attached value expert; $Q^{\pi_{\text{ref}}}$ is specifically required to compute action quantile values $q$. |
| $(x, y)$ 2D point coordinates (e.g., `(502, 364)`, `(600, 840)`, `(219, 750)`, `(638, 471)`, `(650, 758)`) | 6 (Fig. 4), 11 (Fig. 9) | Normalized 2D image-space grounding coordinates (0–1000 scale) embedded directly inside `<think>` task-level and motion-level reasoning traces to anchor objects visually. |
| $\text{Orient.} \le 30^\circ$ | 18 (Fig. 16) | ImageNet3D orientation probe metric: fraction of predictions within $30^\circ$ angular error. |
| $\text{Depth }\delta_1$ | 18 (Fig. 16) | Depth estimation threshold accuracy metric ($\max(\hat{d}/d, d/\hat{d}) < 1.25$) on NYU Depth v2 and RobbyVLA probes. |
| $\text{mIoU}$, $\text{PCK}$ | 18 (Fig. 16) | Mean Intersection-over-Union (ADE20K, IIT-AFF, UMD) and Percentage of Correct Keypoints (SPair-71k, RoboTAP). |

### 3.3 Referenced Mathematical Mechanisms (Cited, Not Expanded Algebraically in Paper)
- **Conditional Flow Matching [116] & $\pi_0$ $\beta$-schedule [9]:** Action chunks flow-matched directly in continuous action space; future video latents $v_{\text{future}}$ flow-matched in frozen Wan video VAE [115] latent space with a heavily noise-skewed schedule.
- **Asymmetric Attention Mask (Sec. 3.3):** Noisy video tokens $v_{\text{future}}$ attend to action embeddings $a$, but $a$ does **not** attend to $v_{\text{future}}$, guaranteeing zero test-time video generation overhead.
- **Knowledge Insulation [30] (Sec. 3, 3.3):** Experts (generation expert and value expert) read the VLM backbone's KV cache with stop-gradient preventing expert gradients from flowing back into the VLM backbone; VLM backbone simultaneously predicts discretized action tokens (Fig. 3) for representation shaping.
- **Shared Time Projection + Per-Layer RMSNorm Offsets [115, 118] (Sec. 3.3):** Conditions tokens carrying distinct noise levels (action vs. video) with one shared time projection plus zero-initialized per-layer offsets applied to every RMSNorm.
- **Multi-View Rotary Position Embeddings (mRoPE) [119] (Sec. 3.3):** Indexed from a shared time origin with learned per-view embeddings so dropping a camera or changing action chunk length leaves other token positions invariant.
- **Video Self-Flow [120] (Sec. 3.3):** Self-supervised auxiliary flow-matching loss encouraging noisy video latent representations to retain rich semantic structure.
- **Distributional TD Learning & RECAP [24] (Sec. 3.4):** Trains distributional $V^{\pi_{\text{ref}}}$ and $Q^{\pi_{\text{ref}}}$ jointly inside the value expert to compute continuous on-the-fly advantage quantiles $q \in [0,1]$.
- **DFlash Speculative Decoding [121] (Sec. 3.5):** Block-diffusion draft head accelerating autoregressive reasoning token generation for real-time asynchronous serving.

---

## 4. Complete Figure & Table Catalog

### 4.1 Figures (17 Total)

| Fig. | Page | Type | Content & Key Quantitative Takeaways |
| :---: | :---: | :--- | :--- |
| **Fig. 1** | 1 | Hero Summary Plot + Task Ladder | Three-panel summary showing throughput (`Successes/hour`: $\pi_1 = 30.6$ vs. Astra 6.2 $= 4.6$, Fable 5.2 $= 2.3$), illustrative task horizon ladder (pick a can → fold laundry → make iced americano → cook sheet-pan dinner), and linear-scale 50% task progress horizon ($\pi_1 = 6\text{m }53\text{s}$ vs. prior models). |
| **Fig. 2** | 2 | Real-World Long-Horizon Showcase | 2×2 rollout grid of 4 flagship tasks with explicit loop structures: *Build a wire harness* (`↻×2` per step), *Cook a sheet-pan dinner*, *Dial in an espresso shot* (`Repeat until 28 s`, 19 s → adjust grind `42` → 24 s), and *Pack a hardware kit* (`Repeat for 13 items`, screws 26.7 g → pour → seal & weigh 104 g [scale `103.95`]). |
| **Fig. 3** | 4 | Architecture Diagram | Unified Mixture-of-Transformers (MoT) overview: 8B action-native VLM backbone (ViT video + prompt + quality/speed metadata + `p90` advantage → task reasoning, motion reasoning, discretized actions `34, 142`), action & video generation expert (VAE + noise → continuous actions `-1.7, 3.14` & training-only future video latents $z_{t+1}, z_{t+2}$), and value expert (`V`, `Q`). |
| **Fig. 4** | 6 | Inference Reasoning Pipeline | Concrete workbench trace showing grounded 2D pointing `(502, 364)` & `(600, 840)`, structured `<plan>` (with ☑ strikethrough & ☐ checkboxes) and `<memory>` dossier, task-level `<think>` + `<subtask>` (`every 1–2 s`), motion-level `<think>` (`every ~250 ms`), continuous action chunk $a_{t:t+H}$, and 3-frame bimanual rollout. |
| **Fig. 5** | 7 | Evaluation Environment Gallery | Photos of all 8 unseen, realistically cluttered evaluation settings: Kitchen, Bathroom, Packing Station, Office Desk, Classroom, Cafe, Dining Table, Workbench. |
| **Fig. 6** | 8 | Evaluation Task Spectrum Cards | 6 tasks spanning the 300+ task evaluation suite from `12 sec / 1 step` (Bathroom) → `30 sec / 2 steps` (Office Desk) → `1 min / 3 steps` (Kitchen) → `3.3 min / 10 steps` (Classroom) → `13 min / 22 steps` (Packing Station) → `21 min / 103 steps` (Dining Table). |
| **Fig. 7** | 9 | Main Scaling & Horizon Plots (2×2) | >600 hours / >10,000 episodes evaluation: (1) Fitted task progress vs. log duration; (2) Log-scale 50% task progress horizon vs. model date showing exponential growth ($\pi_{0.5}$ 8 s → $\pi_{0.7}$ 39 s → $\pi_1$-dev1 1m 11s → $\pi_1$-dev2 2m 10s → $\pi_1$ 6m 53s; Astra 6.2 32 s, Fable 5.2 20 s); (3) Average task progress vs. date ($\pi_1 \approx 81\%$); (4) Success throughput ($\pi_1 = 30.6$/hr, $3.1\times$ $\pi_{0.7}$, $6.7\times$ Astra 6.2). |
| **Fig. 8** | 10 | 4×8 Environment × Duration Matrix | 32 cells covering 4 duration bands (`<30 s`, `30 s–1 min`, `1–3 min`, `3–32 min`) × 8 environments with representative prompts and exact $\pi_1$ average task progress (ranges from 78%–95% at `<30 s` down to 24%–67% at `3–32 min`, showing graceful degradation). |
| **Fig. 9** | 11 | Qualitative Reasoning Traces | 6 real-robot `TRACE START` → `TRACE END` panels with 2D point grounding: 3 task-level traces (out-of-view object memory, dropped-spoon slip recovery, preventing premature cabinet closure) and 3 motion-level traces (sliding flat protractor to table edge, coaxial bimanual pen capping, pressing right folder cover to prevent slip while folding left cover). |
| **Fig. 10** | 12 | Challenging Long-Horizon Rollouts | 4 detailed 6-frame rollouts with prompts & wall-clock times: Wire harness (14 min), Hardware kit with 2 mistake recoveries (8 min: dropped drill bit + extra bubble level 5.40 g vs. 2.75 g), Sheet-pan dinner with mistake recovery (27 min: dropped zucchini piece composted), Fold & put away laundry following multi-drawer preferences + AirPods (16 min). |
| **Fig. 11** | 13 | Challenging Long-Horizon Bar Charts | Quantitative comparison across 6 tasks ($\pi_1$ vs. $\pi_{0.7}$ vs. GPT-6.2-Astra): $\pi_1$ wins all 6 — Groceries 76% vs 44%/12%, Dish 77% vs 21%/0% (>3× $\pi_{0.7}$), Laundry 61% vs 39%/20%, Kitting 92% vs 55%/0%, Wire harness 52% vs 22%/4%, Espresso pull-time error 2.1 s vs 11.4 s/12.0 s (<20% of baselines). |
| **Fig. 12** | 14 | Cross-Embodiment Platform Gallery | 9 simulated robots (ARX [SEEN] + 8 UNSEEN: Fanuc CRX-5iA single/bimanual, Flexiv Rizon 4 single/bimanual, Kinova Gen3, Rethink Sawyer, UFactory Lite 6, Dexmate Vega-1P) and 2 unseen real-world robots (Dexmate Vega-1P, FANUC CRX-30iA) with 4 task photos. |
| **Fig. 13** | 15 | Zero-Shot Cross-Embodiment Bar Chart | Average task progress across all platforms: Sim seen ARX ($\pi_{0.7}$ 77%, $\pi_1$ 96%, $\pi_1$+thinking 94%); Sim unseen avg ($\pi_{0.7}$ 5%, $\pi_1$ 60%, $\pi_1$+thinking 70% — relative drop 25% vs >90%); Real unseen avg ($\pi_{0.7}$ 31% [Vega-1P 42%, CRX-30iA 20%] vs. $\pi_1$+thinking 95% [Vega-1P 94%, CRX-30iA 96%]). |
| **Fig. 14** | 16 | General VLM Benchmark Overview + Latency | 5 panels: Overall 56 benchmarks ($\pi_1$ 76.0%, #5; +12.0 over Qwen3.6-27B, +17.7 over Qwen3.5-9B), In-house 18 ($\pi_1$ 86.1%, #3), Public 38 ($\pi_1$ 71.2%, #5), VLA throughput ($\pi_1$ 30.6 vs 4.6/2.3), Median latency ($\pi_1$ 77 ms vs Qwen3.5-9B 75 ms, Qwen3.6-27B 211 ms, Fable 5.2 1.2 s, GPT-6.2 Astra 1.9 s, GPT-6 Astra 2.1 s, Gemini 4 Carbon 4.1 s). |
| **Fig. 15** | 17 | VLM Category Breakdown (10 Panels) | Unweighted means across 4 in-house + 6 public embodied categories for 7 models: $\pi_1$ ranks #2 in public Task planning (77.6, 0.7 behind Gemini 4 Carbon), #3 in public Spatial understanding (83.6), #3 in Pointing & grounding (82.1), #3 in in-house State estimation (86.2, within 3.3 of best), #3-tie in Object recognition (88.3), and beats both Qwen models in every single category. |
| **Fig. 16** | 18 | Frozen Vision Encoder Probes (13 Probes) | $\pi_1$ ViT vs. SigLIPv2 vs. Qwen3-VL ViT on 7 general + 6 robot-specific held-out probes: $\pi_1$ ViT beats Qwen3-VL on 5/7 general probes and achieves strongest overall robot-specific performance (Gripper state 95% vs 72%/69%, RobbyVLA depth 75 vs 61/43, IIT-AFF 71 vs 64/27, UMD 68 vs 65/40, Action $\ell_1$-error 0.109 vs 0.117/0.121; NYU Depth v2 87 vs 78/71). |
| **Fig. 17** | 18 | Ablation Bar Charts (Short & Longer Horizon) | Matched robot-sample ablations: Every component improves both throughput and progress. Short-horizon throughput / progress: Qwen3-VL base (36.4 / 73%) < No reasoning (41.7 / 78%) < No video co-training (44.0 / 76%) < No advantage (44.8 / 79%) < $\pi_1$ (49.9 / 83%). Longer-horizon: Qwen3-VL base (3.4 / 59%) < No reasoning (6.5 / 71%) < $\pi_1$ (9.8 / 79%). |

### 4.2 Tables (2 Total)

| Table | Page | Content & Key Quantitative Takeaways |
| :---: | :---: | :--- |
| **Table 1** | 16 | Complete taxonomy of all 56 VLM evaluation benchmarks: 38 public benchmarks across 7 categories (Task planning 5, Spatial understanding 5, Pointing & grounding 9, Multi-view reasoning 5, Embodied QA 4, Composite 4, General VLM 6) + 18 in-house benchmarks across 4 categories (State estimation 8, Object recognition 4, Spatial reasoning 3, Task reasoning 3). |
| **Table 2** | 19 | Comparison of $\pi_1$ (8B) against 7 frontier API models (evaluated by PI) and 15 external embodied VLMs (10 models $\le 10$B [4B–9B], 5 models $>10$B [30B–122B]) on 10 public spatial/grounding benchmarks. $\pi_1$ ranks **#1 overall on 4/10** (RoboSpatial 83.6, MindCube-Tiny 93.0, VSI-Bench 75.8, VABench-Point 75.9), top-5 on all 10/10, beats all $<10$B models on 9/10 (ties PhysBrain-1.5 8B on RoboRefIt at 89.6), and is surpassed by $>10$B embodied models on only 2/10 (RefSpatial: RynnBrain-1.1 122B-A10B 79.1 vs 76.2; PointBench: Capek-0.5 35B-A3B 81.2 vs 78.7). *(Note: Table 2 header cites `PartAfford [170]`, whereas Table 1 cites `[137]`.)* |

---

## 5. Master Quantitative Numbers, Hyperparameters & Experimental Claims

### 5.1 Architecture, Training & Real-Time Inference Specifications

| Specification | Exact Value / Design Choice in Paper | Source Page |
| :--- | :--- | :---: |
| **Language Backbone Initialization** | **Qwen3 8B** language-only LLM (no pre-existing multimodal pre-training) [107] | 4, 16 |
| **Vision Encoder Architecture** | **ViT-g/16** [109] trained **from scratch**, with **NaViT-style packing** [110] for variable aspect ratios & resolutions | 4, 5 |
| **Vision Encoder Training Objectives** | 5 families: (1) image-text contrastive [111], (2) image captioning [111], (3) action supervision ($\ell_1$ action prediction + action contrastive [112]), (4) object grounding (bounding boxes & keypoints as caption targets), (5) dense prediction heads (depth, surface normals, segmentation masks) | 5 |
| **Pre-training Data Sources** | Joint mix of internet data, egocentric human video (including motion-level reasoning traces [4]), and robot interaction data | 2, 4 |
| **Overall Model Topology** | **Mixture-of-Transformers (MoT)** [108]: 8B VLM backbone + weight-separated **action & video generation expert** + weight-separated **value expert**; both experts attend to VLM backbone's KV cache | 4–5 |
| **Gradient Isolation & Backbone Action Supervision** | **Knowledge Insulation** [30]: generation & value expert gradients do **not** flow into VLM backbone; VLM backbone separately trained on discretized action tokens (`34, 142` in Fig. 3) | 4–5 |
| **Visual Memory** | **Sliding-window attention** [113, 114]: current multi-view observation + **5 preceding observations at 1 Hz** (= 6 frames total, ~5 s window); prompt, metadata & advantage tokens remain persistently visible; rolling cache eviction keeps per-step inference compute constant | 5 |
| **Textual Memory** | Extension of **MEM** [82] adding (1) `<plan>` open/completed subtask checklist and (2) `<memory>` textual object-state dossier; recurrently conditioned on previous step's memory and trained to prune irrelevant info | 3, 6–7 |
| **Generation Expert Targets** | Continuous action chunk $a \in \mathbb{R}^{T \times d}$ (joint or end-effector space) + future video latents $v_{\text{future}}$ encoded by a **frozen video VAE** (Wan VAE [115]), trained via **conditional flow matching** [116] in one forward pass | 4–5 |
| **Generation Attention Mask** | **Asymmetric mask:** $v_{\text{future}}$ attends to action embeddings $a$, but $a$ does **not** attend to $v_{\text{future}}$ $\implies$ video generation skipped at inference with zero latency overhead | 5 |
| **Noise Schedules** | **Decoupled:** action chunks use $\pi_0$'s **$\beta$-distributed schedule** [9]; future video uses a **heavily noise-skewed schedule** so the expert predicts dynamics from observation + actions rather than refining nearly clean frames | 5–6 |
| **Noise Conditioning, Pos. Enc. & Aux Loss** | Shared time projection with **zero-initialized per-layer offsets** into every RMSNorm [115, 118]; **mRoPE** [119] from shared time origin + learned per-view embeddings; **video self-flow** [120] auxiliary loss | 6 |
| **RL / Advantage Conditioning** | Continuous **quantile** $q \in [0, 1]$ ($q \to 1$ near-optimal, $q = 0$ BC; `p90` shown in Fig. 3); **value expert** jointly learns distributional $V^{\pi_{\text{ref}}}$ and $Q^{\pi_{\text{ref}}}$ via distributional TD loss on the fly alongside the policy | 4, 6 |
| **Multi-Level Inference Cadence** | **Task-level reasoning & memory:** every **1–2 s**; **Motion-level reasoning:** every **~250 ms**; **Action chunking:** higher frequency conditioned on latest motion-level reasoning; all served **asynchronously** | 6–7 |
| **Real-Time Acceleration** | (1) Learned **reasoning-effort token** switching fast low-reasoning vs. slow high-reasoning steps; (2) multi-rate hierarchical execution; (3) **DFlash** block-diffusion speculative decoding draft head [121] | 7 |
| **VLM Question Latency** | **77 ms** median per question (vs. Qwen3.5-9B 75 ms, Qwen3.6-27B 211 ms, Fable 5.2 1.2 s, GPT-6.2 Astra 1.9 s, GPT-6 Astra 2.1 s, Gemini 4 Carbon 4.1 s) | 16 (Fig. 14) |

> **Explicitly NOT Disclosed in Paper (Do NOT Fabricate in Tutor Modules):**
> The technical report does **not** publish: parameter counts of the generation expert, value expert, or ViT-g/16 exact depth/width; training token/episode counts, compute cluster size (GPUs/TPUs), or wall-clock training duration; optimizer, learning rate, batch size, or exact loss weights; exact action chunk horizon $T$ / $H$ or control loop frequency (Hz) of the action expert; exact parameters of the $\beta$-distribution or video noise-skewed distribution; discrete action tokenizer vocabulary details (though FAST [28] is cited in Related Work); exact number of distributional TD atoms/bins; or exact speculative decoding acceptance rate/block size of DFlash.

### 5.2 Long-Horizon Physical Task Horizon Benchmark & Data Overlap Audit (Sec. 4 & 5.1)
- **Scale:** **>300** synthetically generated tasks across **8 unseen cluttered environments** (Kitchen, Bathroom, Packing Station, Office Desk, Classroom, Cafe, Dining Table, Workbench) with newly purchased eval-only objects; **>300 trials per model**, **>10,000 total episodes**, **>600 hours** of physical robot evaluations.
- **Task duration definition:** Geometric mean wall-clock time of successful expert human teleoperation, **disallowing repetition** (e.g., folding 100 T-shirts counts only as 1 shirt) so longer duration strictly entails higher complexity.
- **Physical task horizon definition:** Task duration at which estimated probability of **meaningful task progress** (>50% of task steps completed) equals **50%**.
- **Post-hoc training-set semantic similarity audit by duration quartile (75 tasks/quartile):**
  - Q1 (`8–30 s`): **49%** matched a semantically similar training prompt.
  - Q2 (`30–60 s`): **21%** matched.
  - Q3 (`1.0–2.5 min`): **3%** (2 of 75) matched.
  - Q4 (`2.5–32 min`): **0%** (0 of 75) matched.
- **Frontier API baseline harness:** Open-source `inspect-robots` [122] control harness (tool-call emitting end-effector setpoints linearly interpolated + IK to joint space; full episode text/reasoning kept in context; visual observations trimmed to last **3 steps**; minor mobile-base additions).

### 5.3 Physical Task Horizon & Success Throughput Results (Sec. 5.1, Figs. 1 & 7)

| Model | Model Date (Fig. 7) | 50% Physical Task Horizon | Horizon Ratio ($\pi_1$ / Model) | Success Throughput (successes/hr) | Throughput Ratio ($\pi_1$ / Model) | Avg. Task Progress (Fig. 7 visual) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\pi_0$** | 12/24 | ~7 s *(plot)* | — | ~2 *(plot)* | — | ~22% |
| **$\pi_{0.5}$** [3] | ~5/25 | **8 s** | 51.6× | **3.3** | 9.3× | ~27% |
| **$\pi_{0.6}$** | ~11/25 | ~25 s *(plot)* | — | ~5.5 *(plot)* | — | ~44% |
| **$\pi_{0.7}$** [6] | ~4/26 (8 mo prior) | **39 s** | **10.6×** *(text)* | **9.9** | **3.1×** *(text)* | ~54% |
| **$\pi_1\text{-dev1}$** | ~8/26 | **1 min 11 s** (71 s) | 5.8× | ~16.5 *(plot)* | — | ~62% |
| **$\pi_1\text{-dev2}$** | ~11/26 | **2 min 10 s** (130 s) | 3.2× | ~20.5 *(plot)* | — | ~65% |
| **$\pi_1$** | **12/26** | **6 min 53 s** (413 s) | **1.0×** | **30.6** | **1.0×** | **~81%** |
| **GPT-6.2 Astra** [52] | 12/26 | **32 s** | **12.9×** *(text)* | **4.6** | **6.7×** *(text)* | ~51% |
| **Fable 5.2** [53] | 12/26 | **20 s** | **20.6×** *(text)* | **2.3** | 13.3× | ~42% |

- **Figure 8 $\pi_1$ Average Task Progress by Duration Band (across 8 environments):**
  - `<30 sec`: **78%–95%** (Kitchen 78%, Bathroom 88%, Packing 90%, Office 79%, Classroom 95%, Cafe 90%, Dining 85%, Workbench 91%; unweighted mean **87.0%**).
  - `30 sec–1 min`: **65%–95%** (Kitchen 95%, Bathroom 83%, Packing 65%, Office 65%, Classroom 72%, Cafe 86%, Dining 86%, Workbench 84%; unweighted mean **79.5%**).
  - `1 min–3 min`: **40%–71%** (Kitchen 60%, Bathroom 71%, Packing 65%, Office 68%, Classroom 61%, Cafe 62%, Dining 71%, Workbench 40%; unweighted mean **62.25%**).
  - `3 min–32 min`: **24%–67%** (Kitchen 47%, Bathroom 24%, Packing 52%, Office 54%, Classroom 39%, Cafe 67%, Dining 31%, Workbench 39%; unweighted mean **44.1%**).

### 5.4 Challenging Long-Horizon Customized Real-World Tasks (Sec. 5.2, Figs. 10–11)
- **Two fine-tuning regimes:**
  1. *Generalization + customization* (fine-tuned on task family; tested in held-out environment/objects/prompts): Unpacking groceries, Preparing a dish, Putting away laundry.
  2. *Specialization* (fine-tuned on task-specific data; tested in seen environments & requirements): Dialing in espresso, Kitting for manufacturing, Making a wire harness.
- **Baseline timeout fairness:** GPT-6.2 Astra granted **4× normal timeout** on all tasks except Unpacking groceries (**40-minute timeout**).
- **Exact metrics (Fig. 11):**
  - **Unpacking groceries** (12 items, ~20 min): $\pi_1$ **76%** ($n=11$) vs. $\pi_{0.7}$ 44% ($n=9$) vs. GPT-6.2-Astra 12% ($n=11$).
  - **Preparing a dish** (unseen recipe/kitchen, ~22 min): $\pi_1$ **77%** ($n=10$) vs. $\pi_{0.7}$ 21% ($n=10$; **>3×** improvement) vs. GPT-6.2-Astra 0% ($n=10$).
  - **Putting away the laundry** (unseen bedroom, ~26 min): $\pi_1$ **61%** ($n=18$) vs. $\pi_{0.7}$ 39% ($n=17$) vs. GPT-6.2-Astra 20% ($n=5$).
  - **Kitting for manufacturing** (scale-verified parts + bag seal, ~6 min): $\pi_1$ **92%** ($n=21$) vs. $\pi_{0.7}$ 55% ($n=21$) vs. GPT-6.2-Astra 0% ($n=19$).
  - **Making a wire harness** (cut, strip, tin, solder to connector spec, ~23 min): $\pi_1$ **52%** ($n=10$) vs. $\pi_{0.7}$ 22% ($n=10$) vs. GPT-6.2-Astra 4% ($n=10$).
  - **Dialing in espresso** (target pull-time error capped at 12 s, ~9 min): $\pi_1$ **2.1 s** ($n=10$; **<20%** of baselines) vs. $\pi_{0.7}$ 11.4 s ($n=10$) vs. GPT-6.2-Astra 12.0 s ($n=5$).

### 5.5 Zero-Shot Cross-Embodiment Transfer (Sec. 5.3, Figs. 12–13)
- **Action space:** Both $\pi_1$ and $\pi_{0.7}$ output **relative end-effector actions**.
- **Simulation protocol:** 1 seen (ARX Bimanual) + **8 unseen platforms**, 3 tasks (place object in bin, insert pencils into cup, stack 4 blocks), **100 trials** per method/robot/task:
  - Seen ARX Bimanual: $\pi_{0.7}$ **77%**, $\pi_1$ **96%**, $\pi_1$ + thinking **94%**.
  - Unseen 8-robot Sim Average: $\pi_{0.7}$ **5%** (relative drop **>90%** [93.5%]), $\pi_1$ **60%**, $\pi_1$ + thinking **70%** (relative drop **25%** [25.5%]; range 57% on UFactory Lite 6 to 86% on Rethink Sawyer).
- **Real-world protocol:** **2 unseen platforms** in unseen environments, 2 tasks each, **10 trials** per method/robot/task:
  - Dexmate Vega-1P (different morphology; close laptop, place headphones on notebook): $\pi_{0.7}$ **42%** vs. $\pi_1$ + thinking **94%**.
  - FANUC CRX-30iA (much larger industrial arm; place tea box in tray, stack tape rolls by color): $\pi_{0.7}$ **20%** vs. $\pi_1$ + thinking **96%**.
  - **Real Average:** $\pi_{0.7}$ **31%** vs. $\pi_1$ + thinking **95%** (>90% on both).

### 5.6 VLM Benchmarks & Vision Encoder Probes (Sec. 5.4, Tabs. 1–2, Figs. 14–16)
- **56 VLM Benchmarks (Fig. 14):**
  - **Overall (56):** $\pi_1$ (8B) **76.0%** (#5) — beats Qwen3.5-9B (58.3%) by **+17.7 pts** and Qwen3.6-27B (64.0%, >3× params) by **+12.0 pts**; behind Gemini 4 Carbon (84.6%), GPT-6.2 Astra (83.5%), Fable 5.2 (79.0%), GPT-6 Astra (77.5%).
  - **In-house (18):** $\pi_1$ **86.1%** (#3), beating Fable 5.2 (84.8%) and GPT-6 Astra (81.5%); State estimation **86.2** (within **3.3 pts** of Gemini 4 Carbon 89.5).
  - **Public (38):** $\pi_1$ **71.2%** (#5); #2 in Task planning (**77.6**, **0.7 pts** behind Gemini 4 Carbon 78.3), #3 in Spatial understanding (**83.6**), #3 in Pointing & grounding (**82.1**); beats both Qwen models across all 10 embodied categories (Fig. 15).
- **10 Public Benchmarks vs. 15 Embodied VLMs (4B–122B) & 7 API Models (Table 2):**
  - $\pi_1$ (8B) places **#1 overall on 4/10**: RoboSpatial **83.6**, MindCube-Tiny **93.0**, VSI-Bench **75.8**, VABench-Point **75.9**.
  - Places **top-5 on all 10/10** (Where2Place 81.0, RefSpatial 76.2, PartAfford 90.5, PIO 78.5, RoboRefIt 89.6, PointBench 78.7).
  - Beats all $<10$B embodied VLMs on **9/10** (ties PhysBrain-1.5 8B on RoboRefIt at 89.6); beaten by $>10$B embodied VLMs (up to 15× larger, 122B) on only **2/10** (RefSpatial 79.1 by RynnBrain-1.1 122B-A10B; PointBench 81.2 by Capek-0.5 35B-A3B).
- **13 Frozen Vision Encoder Probes (Fig. 16):**
  - **7 General probes:** $\pi_1$ ViT beats Qwen3-VL ViT on **5/7** (SSv2 60 vs 54, ImageNet3D 55 vs 52, ADE20K 46 vs 28, NYU Depth v2 87 vs 71, VQAv2 61 vs 60; trails only ImageNet-1K 80 vs 82 and SPair-71k 36 vs 38) and matches/surpasses SigLIPv2 on dense geometry (ADE20K 46 vs 43, NYU Depth v2 87 vs 78, SSv2 60 vs 60).
  - **6 Robot-specific probes:** $\pi_1$ ViT wins **5/6** (IIT-AFF **71** vs 64/27, UMD **68** vs 65/40, RobbyVLA depth **75** vs 61/43, Wrist-camera gripper state **95%** vs 72%/69%, Action $\ell_1$-error **0.109** vs 0.117/0.121) and nearly matches SigLIPv2 on RoboTAP (66 vs 67, well above Qwen3-VL 52).

### 5.7 Ablation Study Results (Sec. 5.5, Fig. 17)
- **Control condition:** All models matched on number of robot training samples seen.
- **Short-horizon subtasks (Throughput [successes/hr] | Task Progress):**
  - Full **$\pi_1$**: **49.9** | **83%**
  - `No advantage` ($q = 0$, standard BC): **44.8** (−5.1 / −10.2%) | **79%** (−4 pts)
  - `No video co-training` (video loss removed, VAE latent inputs retained): **44.0** (−5.9 / −11.8%) | **76%** (−7 pts)
  - `No reasoning` (direct instruction → subtask → action like $\pi_{0.5}$): **41.7** (−8.2 / −16.4%) | **78%** (−5 pts)
  - `Qwen3-VL base` (off-the-shelf Qwen3-VL VLM of same size, keeping video co-training, RL & multilevel reasoning intact): **36.4** (−13.5 / −27.1%) | **73%** (−10 pts)
- **Longer-horizon tasks (Throughput [successes/hr] | Task Progress):**
  - Full **$\pi_1$**: **9.8** | **79%**
  - `No reasoning`: **6.5** (−3.3 / −33.7%) | **71%** (−8 pts)
  - `Qwen3-VL base`: **3.4** (−6.4 / −65.3%) | **59%** (−20 pts)
- **Key finding:** Action-native pre-training (`Qwen3-VL base` vs. $\pi_1$) produces the **single largest gain** in both short- and longer-horizon evaluations (nearly **2.9× throughput** and **+20 pts progress** on longer-horizon tasks), followed by multi-level reasoning (**1.5× throughput**, **+8 pts** on longer-horizon tasks), video co-training, and advantage conditioning.

---

## 6. Key Cited Foundational Papers Catalog

Organized thematically across the 187 citations, detailing **exact citation details as cited in $\pi_1$** and **why $\pi_1$ cites each paper**.

### 6.1 Physical Intelligence Lineage & Core Predecessors
- **`[9]` Black et al. (2024), *$\pi_0$: A vision-language-action flow model for general robot control*, arXiv:2410.24164** — Cited for continuous flow-matching action expert architecture and the exact **$\beta$-distributed noise schedule** reused by $\pi_1$ for action chunk flow matching (Sec. 2, 3.3).
- **`[3]` Black et al. (CoRL 2025), *$\pi_{0.5}$: a vision-language-action model with open-world generalization*** — Cited as predecessor open-world VLA with direct action-space flow matching, terse subtask prediction baseline (Sec. 3, 3.5), `"no reasoning"` ablation template (Sec. 5.5), and quantitative baseline (8 s horizon, 3.3 successes/hr; Sec. 5.1).
- **`[30]` Driess et al. (NeurIPS 2025), *Knowledge insulating vision-language-action models: Train fast, run fast, generalize better*** — Core training recipe adopted by $\pi_1$ for value, action, and video generation experts: experts attend to the VLM backbone KV cache without backpropagating expert gradients into the backbone, while the backbone predicts discretized actions (Sec. 3, 3.3).
- **`[24]` Physical Intelligence (2025), *$\pi_{0.6}^\star$: a VLA that learns from experience* (RECAP), arXiv:2511.14759** — Direct precursor to $\pi_1$'s RL-in-pre-training: conditions policy on binarized advantage from a separately trained VLM value function; $\pi_1$ upgrades this to continuous advantage quantiles $q \in [0,1]$ and jointly trained $V^{\pi_{\text{ref}}}, Q^{\pi_{\text{ref}}}$ via an attached value expert (Sec. 2, 3, 3.4).
- **`[6]` Physical Intelligence (CoRL 2026), *$\pi_{0.7}$: a steerable generalist robotic foundation model with emergent capabilities*** — Immediate predecessor (8 months earlier): introduced quality/speed/mistake metadata conditioning and 50% progress scoring; serves as primary robot baseline across physical horizon (39 s vs 6m 53s, 10.6×), throughput (9.9 vs 30.6, 3.1×), 6 challenging tasks, and cross-embodiment transfer (Sec. 1, 2, 5.1–5.3).
- **`[28]` Pertsch et al. (RSS 2025), *FAST: Efficient action tokenization for vision-language-action models*** — Cited under discrete action tokenization VLAs (Sec. 2).
- **`[61]` Shi et al. (2025), *Hi Robot: Open-ended instruction following with hierarchical vision-language-action models*, arXiv:2502.19417** — Cited for hierarchical VLM-directed policies and reasoning-before-acting (Sec. 2).
- **`[82]` Torne et al. (2026), *MEM: Multi-scale embodied memory for vision language action models*, arXiv:2603.03596** — Direct foundation of $\pi_1$'s multi-modal memory design (short-horizon visual memory + long-horizon recurrent text memory), which $\pi_1$ extends with `<plan>` and textual object-state `<memory>` dossiers (Sec. 2, 3.5).

### 6.2 Core Architecture, Vision, Video, Position & Inference Building Blocks
- **`[107]` Yang et al. (2025), *Qwen3 Technical Report*, arXiv:2505.09388** — Source of the **8B parameter text-only Qwen3 LLM** used to initialize $\pi_1$'s VLM backbone (Sec. 3).
- **`[173]` Bai et al. (2025), *Qwen3-VL Technical Report*, arXiv:2511.21631** — Used as both the ViT probe baseline (Sec. 5.4.2, Fig. 16) and the `"Qwen3-VL base"` ablation proving the massive impact of action-native pre-training over off-the-shelf VLM fine-tuning (Sec. 5.5, Fig. 17).
- **`[108]` Liang et al. (2024), *Mixture-of-Transformers: A sparse and scalable architecture for multi-modal foundation models*, arXiv:2411.04996** — Architectural paradigm underlying $\pi_1$'s weight-separated VLM backbone, generation expert, and value expert sharing cross-modal KV-cache attention (Sec. 3).
- **`[109]` Zhai et al. (CVPR 2022), *Scaling Vision Transformers*** — Defines the **ViT-g/16** architecture trained from scratch for $\pi_1$'s vision encoder (Sec. 3.1).
- **`[110]` Dehghani et al. (2023), *Patch n' Pack: NaViT, a vision transformer for any aspect ratio and resolution*, arXiv:2307.06304** — Packing scheme enabling $\pi_1$'s ViT to process variable-resolution images natively (Sec. 3.1).
- **`[111]` Yu et al. (2022), *CoCa: Contrastive captioners are image-text foundation models*, arXiv:2205.01917** — Baseline joint image-text contrastive + captioning ViT pre-training paradigm that $\pi_1$ augments with action, grounding, and dense objectives (Sec. 3.1).
- **`[112]` Sharma et al. (2026), *Contrastive action-image pre-training for visuomotor control*, arXiv:2606.17256** — Action contrastive objective combined with $\ell_1$ action loss in $\pi_1$'s ViT pre-training (Sec. 3.1).
- **`[113]` Xiao et al. (2024), *Efficient streaming language models with attention sinks*, arXiv:2309.17453** & **`[114]` Fu et al. (2025), *Sliding window attention training for efficient large language models*, arXiv:2502.18845** — Basis of $\pi_1$'s constant-cost sliding-window visual memory (persistent prompt/metadata/advantage + rolling 6-frame 1 Hz window; Sec. 3.2).
- **`[115]` Team Wan (2025), *Wan: Open and advanced large-scale video generative models*, arXiv:2503.20314** — Provides the **frozen video VAE** encoding $v_{\text{future}}$ and informs the shared time-projection RMSNorm conditioning (Sec. 3.3).
- **`[116]` Lipman et al. (ICLR 2023), *Flow matching for generative modeling*** — Generative formulation used by $\pi_1$'s generation expert for both continuous actions and future video latents (Sec. 3.3).
- **`[118]` Chen et al. (ICLR 2024), *PixArt-$\alpha$: Fast training of diffusion transformer for photorealistic text-to-image synthesis*** — Basis for the parameter-efficient shared time projection with zero-initialized per-layer RMSNorm offsets (Sec. 3.3).
- **`[119]` Su et al. (2021/2023), *RoFormer: Enhanced transformer with rotary position embedding*** — Basis for $\pi_1$'s multi-view rotary position embeddings (**mRoPE**) anchored to a shared time origin with learned per-view embeddings (Sec. 3.3).
- **`[120]` Chefer et al. (2026), *Self-supervised flow matching for scalable multi-modal synthesis*, arXiv:2603.06507** — Provides the **video self-flow** auxiliary loss preserving rich semantic structure in noisy video latents (Sec. 3.3).
- **`[121]` Chen, Liang & Liu (2026), *DFlash: Block diffusion for flash speculative decoding*, arXiv:2602.06036** — Draft head used for speculative decoding to achieve real-time asynchronous inference with multi-level reasoning (Sec. 3.5).

### 6.3 Embodied Reasoning, Action-Native Pre-training & World Action Models
- **`[1]` Zawalski et al. (2024), *Robotic control via embodied chain-of-thought reasoning* (ECoT), arXiv:2407.08693** — Early embodied CoT demonstration showing reasoning before acting improves generalization (Sec. 1, 2).
- **`[2]` Fang et al. (2026), *MolmoAct2: Action reasoning models for real-world deployment*, arXiv:2605.02881** — Cited both as subtask-level reasoning robot model (Sec. 1) and as `Molmo2-ER 4B` baseline in Table 2.
- **`[4]` Zha et al. (2026), *EgoLAP: Learning from egocentric human data through language-action reasoning*, arXiv:2610.08726** — Direct inspiration and co-training paradigm for $\pi_1$'s **motion-level reasoning** (grounded state, short-horizon goal, hand/base/torso motion descriptions from egocentric human video; Sec. 1, 2, 3.5).
- **`[67]` FAR Technical Staff (2026), *FAR-1: A robotics-native omni-model*, arXiv:2612.06623** — Closest action-native pre-training precursor (62B any-to-any from scratch with discrete auxiliary actions), contrasted because FAR-1 left real-robot policy evaluation to future work (Sec. 2).
- **`[41]` Zhu et al. (2025), *Unified World Models*, arXiv:2504.02792**, **`[42]` Guo et al. (2026), *Video Prediction Policy 2*, arXiv:2610.10270**, **`[44]` Ye et al. (2026), *World action models are zero-shot policies*, arXiv:2602.15922**, **`[45]` An et al. (2026), arXiv:2610.03391**, **`[46]` Zhang et al. (2026), arXiv:2607.08639**, **`[64]` Yuan et al. (2026), *Fast-WAM*, arXiv:2603.16666**, **`[65]` Agarwal et al. (2026), *Cosmos 3*, arXiv:2606.02800**, **`[117]` Kim et al. (2026), *Cosmos Policy*, arXiv:2601.16163** — Contextualize joint video-action modeling and asymmetric/test-time-free video co-training (Sec. 2, 3.3).
- **`[25]` Zha et al. (2026), *LAP*, arXiv:2602.10556**, **`[26]` Piseno et al. (2026), *Cloak*, arXiv:2606.22836**, **`[27]` Dream Labs (2026), *Dream-1*** — Contextualize zero-shot cross-embodiment transfer (Sec. 2).

### 6.4 Reinforcement Learning in Pre-training & Offline RL Foundations
- **`[85]` Kumar et al. (RSS 2023)**, **`[86]` Chebotar et al. (CoRL 2023, *Q-Transformer*)**, **`[87]` Nakamoto et al. (NeurIPS 2023, *Cal-QL*)**, **`[89]` Bousmalis et al. (2023, *RoboCat*)** — Pre-VLA offline RL generalist pre-training foundations (Sec. 2).
- **`[99]` Kumar et al. (2019, *Reward-Conditioned Policies*)**, **`[100]` Chen et al. (NeurIPS 2021, *Decision Transformer*)**, **`[101]` Kuba et al. (2023, *Advantage-Conditioned Diffusion*)**, **`[102]` Frans et al. (2025, arXiv:2505.23458)** — Theoretical foundation for reward/advantage conditioning as controllable policy improvement (Sec. 2).
- **`[103]` Yan et al. (2026, *AXIS-Bench*, arXiv:2610.18869)**, **`[104]` Yang et al. (2025, arXiv:2511.19528)**, **`[105]` Yi et al. (2026, *ActionX*)**, **`[106]` Wang et al. (2026, arXiv:2605.00416)** — Contemporary RL-in-VLA-pretraining approaches (Sec. 2).

### 6.5 Evaluation Methodologies, Harnesses & Frontier Baselines
- **`[5]` METR (March 2025), *Measuring AI ability to complete long software tasks*, https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/** — Direct methodological inspiration for $\pi_1$'s **50% physical task horizon** metric and exponential horizon-vs-date tracking (Sec. 1, 4).
- **`[122]` Robocurve (2026), *Inspect Robots*, https://github.com/robocurve/inspect-robots** — Open-source end-effector setpoint + IK harness used to evaluate GPT-6.2 Astra and Fable 5.2 as physical robot policies (Sec. 5.1).
- **`[50]` OpenAI (Sept 2026, *GPT-6 Astra*)**, **`[51]` Anthropic (Sept 2026, *Claude Fable 5.1 & Mythos 5.1*)**, **`[52]` OpenAI (2026, *GPT-6.2 Astra and Sol*)**, **`[53]` Anthropic (Nov 2026, *Claude Fable 5.2 and Mythos 5.2*)**, **`[54]` Kavukcuoglu / Google (Nov 2026, *Gemini 4 Neon*)**, **`[63]` Zhang et al. (2026, *GPT-6 Astra on RoboDojo*, arXiv:2609.24170)** — Frontier multimodal LLM baselines for both direct robot control and VLM benchmarks (Sec. 2, 5.1–5.4).
- **`[123]` Qwen Team (April 2026, *Qwen3.6-27B*)**, **`[124]` Qwen Team (Feb 2026, *Qwen3.5*)**, **`[174]` Tschannen et al. (2025, *SigLIP 2*, arXiv:2502.14786)** — Open-weights VLM and vision encoder baselines (Sec. 5.4).
- **Table 2 Competing Embodied VLMs:** `[175]` PhysBrain-1.5 8B (arXiv:2609.14973), `[176]` Embodied-R1.5 8B (arXiv:2606.11324), `[177]` MiMo-Embodied 7B (arXiv:2511.16518), `[178]` Vesta 8B (arXiv:2606.20905), `[2]` Molmo2-ER 4B (arXiv:2605.02881), `[179]` RynnBrain-1.1 9B & 122B-A10B (arXiv:2607.17977), `[180]` ACE-Brain-0.5 8B (arXiv:2607.04426), `[181]` RoboBrain-2.5 8B-NV (arXiv:2601.14352), `[182, 183]` SenseNova-SI-1.5 8B, `[184]` RoboSpatialBrain 8B (arXiv:2606.31645), `[185]` HY-Embodied-1.0 30B-A3B (arXiv:2607.12894), `[186]` Capek-0.5 35B-A3B (arXiv:2608.06756), `[187]` ME-VLM 35B-A3B (arXiv:2609.24526), `[66]` Isaac-0.5 36B-A2.5B.
- **VLM & ViT Probe Benchmark Suites:** Public VLM benchmarks `[125]`–`[161]` (Table 1; 38 benchmarks across 7 categories) and frozen-ViT probes `[162]`–`[172]` (ImageNet-1K, SSv2, ImageNet3D, ADE20K, NYU Depth v2, VQAv2, SPair-71k, IIT-AFF, UMD, RobbyVLA, RoboTAP, plus in-house gripper state & action $\ell_1$ prediction; Fig. 16).
