# $\pi_1$: Action-native pre-training for long-horizon reasoning and dexterous control — Complete Page-by-Page Extraction (Pages 1–33)

> **Source file:** `/Users/leopoldfitz/Downloads/pi1.pdf` (33 pages; 19 pages main text + 14 pages Contributors, Acknowledgements & References `[1]`–`[187]`; **no appendices**).
> **Verification method:** Full PDF text extraction via macOS PDFKit cross-checked visually page-by-page against rendered PNGs (`/Users/leopoldfitz/Documents/GitHub/lectures/pi1_tutor/source/pdf_pages/page_01.png`–`page_33.png`) plus 4× high-resolution zoomed crops and pixel-level RGB verification of all dense plots and tables. All dropped Greek letters ($\pi_1$, $\pi_{0.7}$, $\pi_{0.6}^*$, $\pi_{0.5}$, $\pi_0$, $\beta$, $\delta_1$, $\ell_1$), reversed reading-order regions (Page 17), figure bar labels, checkboxes/strikethroughs, and Table 2 bold highlights have been restored with 100% fidelity.

---

## Page 1

**Running Header (top-right):** `Physical Intelligence (π)`

### Title Block
**Title:** $\pi_1$: Action-native pre-training for long-horizon reasoning and dexterous control

**Author:** Physical Intelligence

**Abstract:**
We introduce $\pi_1$, an action-native multi-modal model that unifies perception, embodied reasoning, and continuous action and video generation. Instead of starting from a pre-trained vision-language model, we pair a pre-trained language-only model with our own vision encoder and jointly train vision and action for better action representations. This enables $\pi_1$ to reason at multiple levels of abstraction, from parsing detailed prompts to planning subtasks and reasoning about low-level motions. As a vision-language model, $\pi_1$ exhibits excellent visual understanding and reasoning capabilities, particularly with respect to grounding and spatial tasks. As a robot policy, $\pi_1$ can perform a broad range of tasks of various time horizons, including preparing an entire dish, putting away laundry based on user preferences, unpacking groceries, assembling wire harnesses, and dialing in an espresso. Quantitatively, $\pi_1$ sustains autonomous execution for far longer than prior models in such complex, long-horizon tasks based on detailed and intricate prompts.

**Metadata:** Date: December 2026 · Blog: https://pi.website/pi1

### 1 Introduction

#### Figure 1
> **Caption:** **Figure 1:** We measure the *throughput* and *physical task horizon* for $\pi_1$ and prior models to estimate the duration of tasks that each model can perform autonomously. $\pi_1$ significantly extends the achievable horizon of physical autonomy. For examples of long-horizon tasks that $\pi_1$ can perform, see Fig. 2 and Fig. 10.

**Visual Description & Extracted Chart Details:**
Three-panel overview graphic spanning the full page width:
1. **Left panel (`Successes / hour` vs. `Model date` from `12/24` to `12/26`, linear y-axis 0–30+):**
   - Step-and-curve progression of Physical Intelligence models: $\pi_0$ (~2), $\pi_{0.5}$ (3.3), $\pi_{0.6}$ (~5.5), $\pi_{0.7}$ (9.9), $\pi_1\text{-dev1}$ (~16.5), $\pi_1\text{-dev2}$ (~20.5), and $\pi_1$ (orange dot at 30.6 successes/hour).
   - Frontier API model markers at `12/26`: `Astra 6.2` (dark gray circle, 4.6 successes/hour) and `Fable 5.2` (salmon circle, 2.3 successes/hour).
2. **Center panel (Illustrative Task Horizon Ladder, bottom to top):**
   - Short horizon (bottom): **pick a can** (`pick up the can`) and **fold laundry** (`flatten` → `fold`).
   - Medium horizon (middle): **make an iced americano** (`grind the beans` → `pull the espresso` → `serve the drink`).
   - Long horizon (top): **cook a sheet-pan dinner** (`get vegetables from the fridge` → `slice the lemon` → `put the pan in the oven`). Note: in Fig. 1's rendered graphic, the center and right sub-frames of the top row appear blank/light placeholders whereas full rollout frames appear in Fig. 2 and Fig. 10.
   - An upward vertical arrow on the right links the task ladder to the horizon scale.
3. **Right panel (`50% task progress horizon` vs. `Model date` from `12/24` to `12/26`, linear y-axis `0`, `2m`, `4m`, `6m`, `8m`):**
   - Sharp upward exponential curve across PI generations: $\pi_0$, $\pi_{0.5}$ (8 s), $\pi_{0.6}$, $\pi_{0.7}$ (39 s), $\pi_1\text{-dev1}$ (1 min 11 s), $\pi_1\text{-dev2}$ (2 min 10 s), and $\pi_1$ (orange dot at 6 min 53 s, just under 7 m).
   - Frontier API model markers at `12/26`: `Astra 6.2` (32 s) and `Fable 5.2` (20 s), clustered near the bottom.

**Body Text (Page 1):**
Robot models are increasingly capable of performing challenging individual skills such as folding a shirt, peeling vegetables, striking a match, or even controlling an excavator. However, for robot foundation models to be broadly useful, they will have to combine individual skills to solve increasingly long-horizon tasks, such as cleaning up an entire apartment, preparing dinner, or manufacturing electronics to precise technical specifications. Such tasks require going beyond raw dexterous manipulation capabilities. They require following complex prompts, common-sense reasoning, long-horizon planning, and intelligent recovery from mistakes. Reasoning matters not only for deciding what to do next, but also for deciding how to do it: where to grasp a bulky object, how to free a stuck fold, or when to reposition before reaching. Common-sense knowledge can be learned from a variety of data sources, such as images, text, and videos, but grounding this knowledge in dexterous robotic control requires understanding physical interaction. Most robot models combine common-sense knowledge with robotic interaction data by either fine-tuning existing vision-language

---

## Page 2

**Running Header:** `π₁: Action-native pre-training for long-horizon reasoning and dexterous control` | `Physical Intelligence (π)`

#### Figure 2
> **Caption:** **Figure 2:** $\pi_1$ combines common-sense reasoning with highly dexterous robot control to solve complex, long-horizon tasks like assembling electronic components or preparing unseen recipes. $\pi_1$ interleaves language reasoning and robot control to process complex task prompts, break long-horizon tasks into subtasks, and intelligently react to failures along the way.

**Visual Description (2×2 task showcase grid, 3 frames each):**
1. **Top-left — Build a wire harness** (*Each step repeats for 2 wires*, each photo overlaid with `↻ ×2`):
   - Frame 1: `Cut the wires to length` (robot cutting wires with wire cutters next to spools).
   - Frame 2: `Strip the wire ends` (robot stripping insulation with wire strippers).
   - Frame 3: `Solder them into the connector` (robot applying soldering iron to XT60 connector clamped in helping hand).
2. **Top-right — Cook a sheet-pan dinner:**
   - Frame 1: `Get vegetables from the fridge` (bimanual mobile manipulator reaching into open refrigerator).
   - Frame 2: `Slice the zucchini` (robot using kitchen knife on cutting board).
   - Frame 3: `Put the pan in the oven` (robot placing sheet pan with seasoned vegetables into open oven).
3. **Bottom-left — Dial in an espresso shot** (*Repeat until 28 s*, feedback arrow from frame 3 back to frame 2):
   - Frame 1: `Pull and time the shot (19 s)` (espresso machine timer showing 19 s).
   - Frame 2: `Adjust the grind size` (robot turning analog grinder dial, grinder display showing `42`).
   - Frame 3: `Pull and time again (24 s)` (espresso machine pulling next shot).
4. **Bottom-right — Pack a hardware kit** (*Repeat for 13 items*, loop arrow cycling frames 1–2):
   - Frame 1: `Count out 2 large screws (26.7 g)` (parts on weighing wedge).
   - Frame 2: `Pour them into the bag` (scale reads `142.40` / pouring funnel into plastic bag).
   - Frame 3: `Seal and weigh the kit (104 g)` (sealed hardware kit on digital scale reading `103.95`).

**Body Text (Page 2):**
models with robot actions, or fully separating the model into “high-level” and “low-level” modules. Yet, it remains unclear whether such post-hoc adaptation of vision and language models to robot control is sufficient to achieve a tight integration of common-sense reasoning and dexterity. In this paper, we present $\pi_1$, a multi-modal model with *action-native pre-training*, in which vision and action are learned, and grounded in language, jointly in a single pre-training run starting from a text-only language model. Robot action data is treated as a first-class modality, enabling $\pi_1$ to tightly integrate common-sense knowledge with dexterous control, allowing it to perform complex long-horizon tasks.

Action-native pre-training is intended to integrate semantic understanding with physical grounding. Instead of treating understanding, high-level planning, and low-level action generation as separate modules, $\pi_1$ integrates these capabilities into a single model. It can serve as a generally capable vision-language model, with particularly strong physical grounding and spatial perception capabilities. In this respect, it is competitive even with state-of-the-art multi-modal LLMs that have orders of magnitude more parameters. During pre-training, $\pi_1$ jointly models continuous actions and future video prediction within a unified generation expert, providing dense supervision over contact and scene dynamics without adding inference-time overhead. It also integrates reinforcement learning directly into pre-training through an attached value expert that estimates action advantages. These improvements allow $\pi_1$ to parse complex and detailed prompts, make high-level plans over subtasks, keep track of world state, reason over low-level motions, and effectively learn from suboptimal demonstrations and autonomous rollouts.

Although prior robot foundation models have also incorporated reasoning, they typically only produce subtask-level commands, leaving physical motion and action generation to the low-level policy [1–3]. In $\pi_1$, reasoning extends into the motions themselves, so the common-sense knowledge of the model can shape not only which subtask to perform but also how to perform it, such as uprighting a box by pivoting it on its edge instead of grasping it. From task-level planning to motion-level reasoning to low-level action chunks, $\pi_1$ decomposes action generation into multiple levels of abstraction; such abstractions also allow $\pi_1$ to better absorb knowledge from many data sources, e.g., co-training on motion-level reasoning traces from egocentric data [4]. At inference time, $\pi_1$ simultaneously reasons at multiple levels, with lower-level thinking processes running at higher frequencies, while sharing the computation as much as possible among the processes.

Consequently, $\pi_1$ excels at both understanding the world and acting in it. It can carry out a broad range of complex, long-horizon tasks from detailed user instructions, integrating precise and dexterous motion with sophisticated reasoning and planning. We show examples of complex tasks $\pi_1$ can perform in Fig. 2: cooking a full, unseen recipe in an unseen kitchen, dialing in an espresso shot over multiple rounds of grind size adjustment, assembling complex electronic components, and packing items into kits to specification.

---

## Page 3

**Body Text (Page 3):**
To *quantify* the increase in long-horizon physical autonomy across model generations, we evaluate models across a broad set of procedurally generated, open-world tasks in unseen environments: from simple, short-horizon tasks like picking and placing objects, to complex tasks like cleaning up full rooms. We take inspiration from the METR Time Horizon study, which evaluates task horizons of coding agents [5], and use a 50% threshold on task progress [6] to measure the *physical task horizon* of a given robot policy. In our evaluations we find a rapid increase in the horizon of physical autonomy over recent model generations (Fig. 1), with $\pi_1$ significantly expanding the length of task it can tackle.

### 2 Related Work

**Generalist robotic policies.** Policies trained on diverse task trajectories can perform a wide range of manipulation tasks [7–14], generalize to unfamiliar tasks and environments [3, 15–19], and adapt to new embodiments with minimal fine-tuning [14, 17, 20–23]. These models have proven to be capable of dexterous tasks like making espresso and folding laundry [6, 9, 18, 19, 24], and some have demonstrated zero-shot transfer to previously unseen embodiments [25–27]. Existing work that brings large language or vision-language models to robot control falls into three families. The most common are VLA models, in which a language-model backbone with visual input is trained to produce robot actions. Actions are either discretized into tokens predicted directly by the backbone [15–17, 28, 29] or by attaching a continuous diffusion or flow matching action expert [3, 9, 24, 30–34]. The second family of models starts with a video diffusion backbone and treats actions as an additional modality to be denoised alongside future frames, where language often enters through a frozen text encoder [35, 36] inherited from the video model [37–46]. The third family uses large pre-trained vision-language models to control robots through explicit interfaces. Early systems generated programs that composed perception and control primitives [47–49]. More recent systems [50–54] can revise executable programs in response to physical feedback [55, 56], specify spatial targets such as keypoints or value maps that a planner converts into motion [57–59], or direct a learned manipulation policy [60–62]. Most related to our work are VLMs that issue end-effector target poses directly [55, 63], suggesting that a single model can encode useful knowledge for both high level planning and low level control.

**Action-native pre-training.** Most VLAs build on an off-the-shelf VLM and add action data either for task-specific fine-tuning [9, 17, 31] or co-training on robot, web video, and other sources [3, 15, 32, 64–66]. We refer to the alternative as action-native pre-training: vision and action are learned jointly in a single pre-training run, starting from scratch or a text-only LLM. FAR-1 [67] trains a 62B any-to-any model from scratch with actions as a discrete auxiliary modality, but leaves its utility as a base model for robot policies to future work. Here, we pre-train visual perception, video prediction, and action prediction natively from a language-only base model, and evaluate the resulting model extensively on diverse real-robot tasks.

**Long horizon robotic control.** Advances in chain-of-thought reasoning [68, 69] and test-time computation in language models [70–73] have motivated robotic policies that can reason about a scene, subtask, or intended motion before acting [1, 3, 61, 62, 74–76]. Embodied CoT [1] finds that training a policy to reason before acting improves generalization, while EgoLAP [4] uses grounded reasoning at the level of individual motions to describe how to move and why that motion produces the intended physical effect. $\pi_1$ is trained to produce task- and motion-level reasoning directly, enabling more controllable action generation.

Over long timescales, manipulation can be heavily non-Markovian with respect to the current observation [77–81], requiring accumulated context as the episode progresses. Multi-scale memory retains task-relevant information across long sequences [82], while closed-loop planning can analyze the impact of an action to revise or plan the subtask [83, 84]. We propose an extension of MEM [82] that adds a text-based dossier of subtasks and relevant objects. We find that this dramatically extends the time horizon of tasks that $\pi_1$ is capable of handling.

**RL in pre-training.** Prior to the rise of VLAs, offline reinforcement learning was shown to be an effective mechanism for pre-training generalist robot policies and value functions from diverse, suboptimal multi-task datasets [85–89]. Among VLAs, most RL work has focused on post-training or online fine-tuning of imitation-pre-trained policies, either via policy gradients [90–93], residual or latent-space RL [94–96], or offline

---

## Page 4

**Body Text (Page 4, continued from Sec. 2):**
RL fine-tuning [97, 98], while incorporating RL directly into VLA pre-training has emerged more recently. Building on reward- and advantage-conditioned offline RL [99–102], RECAP [24] pre-trains a generalist VLA ($\pi_{0.6}^*$) by conditioning the policy on binarized advantage estimates from a learned VLM value function, enabling learning from heterogeneous demonstrations and autonomous rollouts; $\pi_{0.7}$ [6] similarly conditions pre-training on quality, speed, and mistake metadata, and AXIS-Bench [103] systematically compares weighting, filtering, and conditioning on quality signals during VLA pre-training. Other recent approaches incorporate RL into pre-training by using RL as a scalable data engine to generate diverse pre-training trajectories [104], by pre-training the flow matching action expert with RL prior to joint VLM training [105], or by coupling an offline RL pre-training stage for both the policy and distributional critic with large-scale online post-training [106]. Here, we build on this line of work by integrating RL directly into our action-native pre-training pipeline, allowing the base model to learn from suboptimal and autonomous experience at scale.

### 3 The $\pi_1$ Model

#### Figure 3
> **Caption:** **Figure 3:** Overview of the $\pi_1$ model architecture. $\pi_1$ is an action-native multi-modal model that unifies perception, embodied reasoning, and continuous action generation. It takes a short history of image observations, a task prompt, and optionally detailed metadata and advantage conditioning as input. It performs reasoning about the task and the next motions in text, and predicts continuous actions via flow matching with a generation expert. During training, we additionally train $\pi_1$ to predict discretized action tokens and future video latents, and use a value expert to compute train-time advantages on the fly.

**Visual Description (Architecture Diagram):**
A unified horizontal Mixture-of-Transformers (MoT) stack comprising three weight-separated transformer columns sharing attention via the VLM backbone's KV cache:
1. **Left column — $\pi_1$ model: `action-native multimodal VLM (8B)` (blue):**
   - **Inputs (bottom):**
     - `video` (short stack of multi-view observation frames) → `ViT` (teal trapezoid) → VLM backbone.
     - `task prompt`: `"tidy the bench: put the screwdriver and hacksaw in the tray, close the drawer"` → VLM backbone.
     - `metadata` (`quality`: ★★★★★ [5/5 stars], `speed`: ★★★★☆ [4/5 stars]) and `advantage` (`p90`) → VLM backbone.
   - **Outputs (top):**
     - `task reasoning`: `<think> hacksaw is grasped and lifted clear of the bench, so picking it up is done. </think> <subtask> place the hacksaw in the tray </subtask>`
     - `motion reasoning`: `<think> saw held by left gripper; open right jaws above it. Move right hand left and down, close on the frame. </think>`
     - `discretized actions` (training auxiliary supervision on VLM backbone, green pill tokens): `34`, `142`.
2. **Middle column — `action & video generation expert` (green + purple):**
   - **Inputs (bottom):**
     - `video` → frozen `VAE` (purple trapezoid) → purple video-latent token slots (training only).
     - `noise` → dashed arrows feeding into both continuous action token slots (green) and future video latent token slots (purple).
   - **Outputs (top):**
     - `continuous actions` (green pill tokens): `-1.7`, `3.14`.
     - `future video latents (training only)` (purple pill tokens): $z_{t+1}$, $z_{t+2}$.
3. **Right column — `value expert` (yellow/orange):**
   - Attends to VLM backbone KV cache (and action tokens for $Q$).
   - **Outputs (top):** `values` — yellow pill tokens `V` and `Q`.

**Body Text & Equation (1) (Page 4):**
$\pi_1$ is a multi-modal foundation model that reads in an interleaved sequence of length $N$ consisting of language $l$, images/videos $I$, and robot proprioceptive states $s$, and predicts language $l'$, actions $a'$, and video $I'$:

$$(l', a', I') = \pi((l, s, I)_{1:N}). \tag{1}$$

The generated language $l'$ corresponds to intermediate reasoning, as discussed in Sec. 3.5, and the actions $a' \in \mathbb{R}^{T \times d}$ correspond to a chunk of $d$-dimensional robot actions in joint or end-effector space. Fig. 3 shows an overview of the $\pi_1$ architecture.

$\pi_1$ is trained to be a generally capable vision-language model with particular emphasis on real-world physical grounding and perception, while integrating robot action data early in its training process. Hence, we call it an *action-native* vision-language model. Consequently, unlike many prior VLAs, $\pi_1$ is not fine-tuned from an existing VLM. Instead, starting from a language-only model, we train the model on action prediction and general vision-language and language tasks, jointly, using a mix of internet data, egocentric human video, and robot data. The vision encoder is trained fully from scratch. We use the 8B parameter Qwen3 LLM (no multi-modal) as the language model initialization [107].

---

## Page 5

**Body Text (Page 5):**
The architecture of $\pi_1$ consists of a VLM backbone, a generation expert, and a value expert. The generation and value experts have separate weights and can attend to the VLM backbone’s KV cache, similarly to a Mixture-of-Transformers architecture [108]. The generation expert generates both actions and future video frames through flow matching. For the actions, flow matching happens directly in action space (in the same way as $\pi_{0.5}$ [3]). Video prediction happens in the latent space of a variational autoencoder (VAE). The value expert learns a distributional value function which is used to compute an advantage value for conditioning the policy, similar to $\pi_{0.6}^*$ [24], enabling $\pi_1$ to learn from suboptimal data and improve over pure behavior cloning. The training recipe for value, action, and video generation follows Knowledge Insulation [30].

To apply the multi-modal knowledge acquired in the pre-training phase for practical robotic manipulation, $\pi_1$ employs a multi-level reasoning process at inference time. The model reasons about the current scene at the semantic and geometric levels, creates and updates plans, incorporates both visual and textual memory, and then generates a motion-level plan. The low-level actions $a \in \mathbb{R}^{T \times d}$ are then produced based on this reasoning process. During runtime, different levels of reasoning run at different frequencies asynchronously. The following sections describe the $\pi_1$ model architecture and multi-level reasoning process in detail.

### 3.1 Vision encoder
We train a vision transformer (ViT) from scratch to capture both semantic content and robot-relevant features. It uses a ViT-g/16 architecture [109] and NaViT-style packing to process images at variable resolutions [110]. Most ViTs are predominantly trained with image-text contrastive and image captioning objectives [111]. We use both, but also add the following objectives that more explicitly elicit robot-relevant visual features:
- **Action supervision:** adding both an $\ell_1$ action prediction loss and an action contrastive objective [112].
- **Object grounding:** adding object bounding box and keypoint prediction as caption prediction targets.
- **Dense prediction:** training task-specific heads to predict depth, surface normals, and segmentation masks.

### 3.2 Visual memory
$\pi_1$ uses sliding-window attention [113, 114] for its visual memory system. At each step, the model attends to the current multi-view image observation and the five preceding observations at 1 Hz, while the task prompt, metadata, and advantage conditioning remain visible throughout the episode. At inference, each new observation is appended to a rolling cache and the oldest is evicted, so the per-step computational cost stays constant regardless of history length.

### 3.3 Action and video generation expert
Rather than training the generation expert on robot actions alone, as done in prior work [3, 6], we train it from scratch to predict both continuous action chunks *and* future video latents within a single sequence. Predicting future video provides a dense supervision signal for contact, object dynamics, and task progress, shaping the generation expert’s representations.

During training, both the action chunk $a$ and future video latents $v_{\text{future}}$ (encoded by a frozen video VAE [115]) are modeled via conditional flow matching [116] in a single forward pass. We apply an asymmetric attention mask in which noisy video features for $v_{\text{future}}$ attend to embeddings of actions $a$, but not vice versa. This ordering ensures that action prediction never depends on future video tokens, and as a result video generation is not required at inference time [42, 64, 65, 117]. We also apply Knowledge Insulation [30], i.e. training the expert to attend to the KV cache of the VLM backbone without its gradient affecting the backbone.

We find that the best performance is achieved by using decoupled noise schedules for the two prediction targets: action chunks use the $\beta$-distributed schedule defined by $\pi_0$ [9], while future video prediction uses a heavily noise-skewed schedule such that the generation expert predicts scene dynamics from the observation

---

## Page 6

**Body Text (Page 6, continued from Sec. 3.3):**
and actions rather than refining nearly clean frames, and thus can provide a better co-training signal.

To condition tokens with distinct noise levels without the parameter overhead of per-layer projection, we apply one shared time projection, with zero-initialized per-layer offsets, to every RMSNorm [115, 118]. We also use multi-view rotary position embeddings (mRoPE) [119] indexed from a shared time origin with learned per-view embeddings, ensuring that dropping a camera view or varying the action chunk length leaves other token positions unchanged. Finally, to encourage noisy video representations to retain rich semantic structures, we include video self-flow [120] as an auxiliary loss.

### 3.4 Advantage conditioning
Following $\pi_{0.6}^*$ [24], we condition the policy on an advantage-derived quantity representing the degree of optimality for a given action chunk at a given state. However, our method differs from $\pi_{0.6}^*$ in several ways. Rather than a binary indicator, we represent the advantage as a continuous *quantile*, $q \in [0, 1]$, indicating how optimal a given action is (compared to other actions) in a given situation. This allows us to extract near-optimal behavior as $q \to 1$, and standard behavior cloning at $q = 0$. Second, we learn both a value function and a Q-function at the same time, i.e., $V^{\pi_{\text{ref}}}$ and $Q^{\pi_{\text{ref}}}$, using a distributional temporal difference (TD)-learning loss; the Q-function is needed to compute quantile values for actions. Finally, we learn the value functions at the same time as the policy, via a value expert attached to the same VLM backbone. This is more compute-efficient than learning the value functions in a separate training stage, as it amortizes the cost of the backbone. As a result, the value functions naturally inherit the same context and training mix as the policy.

### 3.5 Multi-level embodied reasoning

#### Figure 4
> **Caption:** **Figure 4:** $\pi_1$ leverages grounded reasoning at inference time. Reasoning is structured into task-level and motion-level reasoning, and $\pi_1$ adaptively chooses the reasoning effort at inference time to balance performance and speed.

**Visual Description (Inference Reasoning Flow Diagram):**
Top-to-bottom structured flow showing four stages:
1. **Inputs (top row):**
   - `task`: `"tidy the bench: put the teal screwdriver and the mini hacksaw in the gray tray, then close the open top-left drawer"`
   - `observations` $o_{t-N \dots t}$: Stack of multi-view workbench camera frames with 2D normalized point annotations overlaid: orange circle `mini hacksaw (502, 364)` and blue circle `gray tray (600, 840)`.
   - `prev. plan & memory`:
     ```xml
     <plan>
     ☑ ~~put screwdriver in gray tray~~
     ☐ put hacksaw in tray
     ☐ close top-left drawer
     </plan>
     <memory>
     screwdriver: in gray tray
     mini hacksaw: on bench
     drawer: still open
     </memory>
     ```
2. **Task-level reasoning & memory** (`every 1–2 s`):
   - Left column:
     ```xml
     <think>
     The mini hacksaw (502, 364) is grasped and lifted clear of the bench, so picking it up is done. The gray tray (600, 840) with the screwdriver inside is within reach: place the hacksaw there next, then close the drawer.
     </think>
     <subtask>
     place the mini hacksaw in the gray tray
     </subtask>
     ```
   - Right column (updated plan & memory):
     ```xml
     <plan>
     ☑ ~~put screwdriver in gray tray~~
     ☐ put hacksaw in tray
     ☐ close top-left drawer
     </plan>
     <memory>
     Picked up the mini hacksaw from the bench.
     screwdriver: inside the gray tray
     mini hacksaw: held above the bench
     top-left drawer: still open
     </memory>
     ```
3. **Motion-level reasoning** (`every ~250 ms`):
   ```xml
   <think> The mini hacksaw (502, 364) is held by the left gripper, its frame sticking out to the right; the open right jaws are above it, no contact yet. Move the right hand left and down, close it on the frame, then carry the saw to the gray tray (600, 840). </think>
   ```
4. **Action generation & execution (bottom row):**
   - `action chunk` $a_{t:t+H}$ (illustrated as smooth continuous multi-DoF trajectory waveforms) → `rollout` (3 sequential execution frames showing bimanual handover and placement of the mini hacksaw into the gray tray).

**Body Text (Page 6, Sec. 3.5):**
To solve complex and long-horizon tasks, $\pi_1$ does not just output low-level actions directly, but instead produces multiple levels of intermediate reasoning to track task progress, maintain internal state, and plan future actions. By carefully examining current observations, past task progress, and task prompt, reasoning allows $\pi_1$ to decompose complex tasks into intermediate subgoals, interact with unfamiliar objects, and use common sense to adapt to unforeseen events. Such reasoning operates over different time scales: from planning the next subtask, like which item to bring to the fridge first, to deliberating the next few seconds of manipulation, like sliding a flat object to the edge of the table so it can be grasped more easily. While prior robot policies are often limited to reasoning about terse subtask prediction [3, 82], $\pi_1$’s reasoning and grounding pre-training allows us to employ more sophisticated reasoning at inference time. We structure $\pi_1$’s reasoning into three main elements: memory, *task-level* reasoning, and *motion-level* reasoning (see Fig. 4).

**Memory.** We follow MEM’s multi-modal memory design [82], which combines a short-horizon visual memory (see Sec. 3.2) with a long-horizon text-based memory. We expand upon MEM’s text-based memory by introducing (1) a plan section, in which the model keeps track of open and completed subtasks, and (2) a textual object memory, which lists task-relevant objects and summaries of their task-relevant state

---

## Page 7

#### Figure 5
> **Caption:** **Figure 5:** We conducted our diverse evaluations across 8 different unseen household and commercial environments which we set up to reflect realistic constraints our robots could face in deployment settings. These include a large number of diverse objects staged in realistically messy ways, which greatly increases the burden on our policies to precisely reason about what task they need to perform and focus only on the necessary aspects of the environment.

**Visual Description (2×4 photo grid of the 8 unseen evaluation environments):**
- Row 1: `KITCHEN` (stainless refrigerator, sink, dish rack, counters, cabinets), `BATHROOM` (cluttered counter, makeup bags, drawer organizer, sink), `PACKING STATION` (cardboard boxes, tape rolls, foam pouches, shelves), `OFFICE DESK` (notebooks, folders, zipper pouches, stationery, bookshelves).
- Row 2: `CLASSROOM` (student desk, TV, whiteboard, coat rack, teacher desk), `CAFE` (front service counter, cake stand, bussing bin, back counter, wall shelves), `DINING TABLE` (placemat, wine glasses, plates, napkins, cart, garbage can), `WORKBENCH` (pegboard with hanging tools/tape, drill bit case, gray tray, white drawer organizer).

**Body Text (Page 7, continued from Sec. 3.5):**
(e.g., `fridge: both doors closed`). Like in MEM, we condition $\pi_1$ on the last inference’s memory outputs and train it to predict an updated memory and plan, discarding any information that is no longer task relevant.

**Task-level reasoning.** Task-level reasoning keeps track of where the robot is in a long-horizon task and decides what to do next. It first describes the scene in terms of the task: where each relevant object is, what state it is in, and what each gripper holds. It then checks whether the most recent subtask was carried out and whether the active plan step is complete, citing visual evidence for each judgment. It also corrects the memory and plan wherever they disagree with the observation. Finally, it picks the next subtask after checking its preconditions, such as whether the target object is within reach and a gripper is free, and commits to it as a short language command.

**Motion-level reasoning.** Motion-level reasoning connects the current subtask to the low-level actions of the next few seconds. Following EgoLAP [4], it first describes the task-relevant state of the manipulated objects and their spatial and contact relations to the robot. It then states the goal for the next few seconds as a desired change in that state. Finally, it describes the motion of each hand, the base, and the torso that achieves this goal. The action expert is conditioned on the latest motion-level reasoning and generates finer-grained actions at a higher frequency.

**Real-time inference.** A core challenge of employing advanced test-time reasoning in robot policies is stringent latency requirements: too much delay between receiving an observation and deciding on the next action to take reduces the robot policy’s reactivity and, as a result, its performance, particularly on dexterous manipulation tasks. Thus, to enable real-time operation with $\pi_1$’s inference reasoning, we rely on three techniques. First, the need for reasoning is bursty: most timesteps continue an ongoing manipulation, while a few, for example after unexpected events, benefit from more thought. $\pi_1$ therefore predicts a reasoning-effort token that switches between fast, low-reasoning steps and slower, high-reasoning steps (allowing the model to decide on reasoning amount at deployment time). Second, since the two reasoning levels operate on different time scales, we run them at different rates, e.g., task-level reasoning every 1–2 s and motion-level reasoning every 250 ms. Finally, we use speculative decoding with a DFlash draft head [121] and serve task-level reasoning, motion-level reasoning, and action prediction asynchronously at their respective rates.

### 4 Evaluating Long-Horizon Robot Task Performance
As robot models advance from completing individual skills to reasoning through open-ended, long-horizon tasks, we need to evaluate them in new ways. An appropriate evaluation must test models on a wide variety of tasks with varying time horizons. We focus our evaluation on measuring the effective length of tasks that the

---

## Page 8

#### Figure 6
> **Caption:** **Figure 6:** We show 6 example tasks from our evaluation suite of over 300 tasks, ordered from a 12-second, single-step manipulation to a 21-minute, 103-step task in which the robot serves and clears a dish for two. Each card shows the environment, the time a human teleoperator takes to complete the task, the number of manipulation steps it requires (excluding base motion), and a summary of the task (bold) followed by its language instruction. Teleoperation time is the geometric mean over successful teleoperated episodes for the task.

**Extracted Card Contents (6 task cards left-to-right):**
1. **BATHROOM** — `12 sec` · `1 step` — **Tidy the bathroom organizer**: *Close the organizer's bottom drawer*
2. **OFFICE DESK** — `30 sec` · `2 steps` — **Pack the push pins for a bulletin board job**: *Put the box of push pins in the open pink extra large zipper pouch*
3. **KITCHEN** — `1 min` · `3 steps` — **Unload the dish rack**: *Move the Priority Chef small mixing bowl from the dish rack to the open upper cabinet directly above the sink, then close the cabinet door*
4. **CLASSROOM** — `3.3 min` · `10 steps` — **Clean up the student desk next to the TV after math class**: *Take the calculator out of the clear storage bin and put it into the black mesh tray on the right end of the desk, slide the emptied bin along the desk to the middle of the back edge, put the green pencil…*
5. **PACKING STATION** — `13 min` · `22 steps` — **Tidy the packing table at the end of the shift**: *Put the red and blue tape rolls flat side by side in the shallow box at the back right with the foam pouch laid flat on top and close it by folding its top flaps down, move the red tape dispenser, the Green Saran…*
6. **DINING TABLE** — `21 min` · `103 steps` — **Serve a party of two drinks and snacks and then dinner**: *Bus the table once they leave, by dropping the cherry stick from the placemat in the garbage can and lay the reserved sign from it flat on the cart's top shelf, stand the small clear wine glass from the…*

**Body Text (Page 8, continued from Sec. 4):**
robot can carry out, particularly for tasks that are novel, dexterous, and semantically or physically complex.

Inspired by the METR Time Horizon study [5], which shows how the duration of software engineering tasks AI agents can complete has grown exponentially across model generations, we designed an evaluation with over 300 diverse prompts across 8 different cluttered, realistic environments. None of the environments were seen during training and they span a number of household and commercial settings. Specifically, we consider a home kitchen, an elementary school classroom, a café, a warehouse packing station, a garage workbench, a home office desk, a restaurant dining table, and a home bathroom counter, as visualized in Fig. 5. Our environments are staged with realistic clutter, matching real deployments. Cluttered environments impose a significantly greater reasoning burden on robot models, as they must precisely understand what aspects of the environment are relevant to the task. Additionally, messy environments make even simple tasks much more difficult. For example, in some of our evaluations even simple tasks like picking up a plate required moving other dishes out of the way first. The objects in each environment were newly purchased and used only for evaluation.

The prompts in our set of evaluation tasks are synthetically generated, with the aim of providing diverse coverage of both tasks and durations. A task’s duration is defined using expert human teleoperation speed, and it does not allow repetition, meaning a task that requires folding 100 T-shirts only counts as folding one shirt. This ensures that tasks also get more complex as they get longer. Then, we define a model’s *physical task horizon* as the length of tasks for which its estimated probability of making meaningful task progress is 50%. Here, we define meaningful task progress as completing more than 50% of the steps involved in the task.

Our training dataset is large and diverse, so it is impossible to ensure that all evaluation prompts are completely new. However, a post-hoc analysis showed that as tasks became longer, most of the prompts were indeed unseen in training. We sorted the 300+ evaluation tasks into quartiles by duration (8–30 s, 30–60 s, 1.0–2.5 min, and 2.5–32 min) and checked for semantically similar prompts in the training set. In the shortest quartile, 49% of tasks matched a semantically similar training example. In the second quartile, 21% matched, and in the third, only 3% (2 of 75) matched. None of the 75 tasks in the longest quartile matched.

Fig. 6 visualizes examples of the commands provided to our policy for a number of different task durations. These range from very short tasks that can be completed in a few seconds, such as closing a desk organizer, to tasks that take more than 20 minutes with over a hundred individual steps, such as serving and clearing a dish. We evaluate all methods across all of our 300 tasks, so each robot model is evaluated on over 300 trials in physical experiments.

### 5 Experiments
The goal of our experimental evaluation is to measure the performance of $\pi_1$ along crucial performance axes for robot models including generalization and throughput. We also ablate the effect of core elements of the $\pi_1$ training recipe.

---

## Page 9

#### Figure 7
> **Caption:** **Figure 7:** With over 600 hours of evaluations, we measure how well $\pi_1$ generalizes to unseen, long-horizon manipulation tasks in terms of achieved task horizon by fitting the task progress as a function of task duration (top). Note, in the top-left plot we display bucketed averages as small dots for brevity and illustrative purposes, though the fits are derived from all episodes. We show task progress (bottom-left) and success throughput (bottom-right) to capture both overall progress and the speed through the task. Our successive model generations can achieve 50% task progress on exponentially longer tasks, and can solve significantly longer tasks than models such as GPT-6.2 Astra or Fable 5.2. Note that the x-axis in the top-left plot and y-axis in the top-right plot are in log scale. Similarly, our models achieve a significantly higher success throughput than previous models, nearly 3.1 times higher than $\pi_{0.7}$ or 6.7 times higher than GPT-6.2 Astra.

**Visual Description & Extracted Chart Values (2×2 grid):**
1. **Top-left (`Task progress score` [0–100%] vs. `Task duration (expert teleop time)` [log scale: 10 s, 1 min, 10 min]):**
   - Fitted logistic decay curves for 9 models ($\pi_0$, $\pi_{0.5}$, $\pi_{0.6}$, $\pi_{0.7}$, $\pi_1\text{-dev1}$, $\pi_1\text{-dev2}$, Fable 5.2, GPT-6.2 Astra, $\pi_1$), small dots showing bucketed empirical averages, and large circles highlighting each curve's intersection with the 50% horizontal line.
   - $\pi_1$ (orange curve) dominates across all durations, crossing 50% near ~7 min (`6 min 53 s`).
2. **Top-right (`50% task progress horizon (log)` [1s, 3s, 10s, 30s, 1m, 3m, 10m, 30m] vs. `Model date` [12/24–12/26]):**
   - Dashed exponential trendline across PI model releases showing steady log-linear growth with confidence intervals:
     - $\pi_0$ (12/24): ~7 s (visual estimate from plot)
     - $\pi_{0.5}$ (~5/25): **8 s** (exact from text)
     - $\pi_{0.6}$ (~11/25): ~25 s (visual estimate from plot)
     - $\pi_{0.7}$ (~4/26): **39 s** (exact from text)
     - $\pi_1\text{-dev1}$ (~8/26): **1 min 11 s** (71 s, exact from text)
     - $\pi_1\text{-dev2}$ (~11/26): **2 min 10 s** (130 s, exact from text)
     - $\pi_1$ (12/26): **6 min 53 s** (413 s, exact from text)
   - Frontier API models plotted at 12/26: `Astra 6.2` = **32 s** (exact from text), `Fable 5.2` = **20 s** (exact from text).
3. **Bottom-left (`Task progress score` [0–100%] vs. `Model date` [12/24–12/26]):**
   - Step curve across PI models with error bars (visual values): $\pi_0$ (~22%), $\pi_{0.5}$ (~27%), $\pi_{0.6}$ (~44%), $\pi_{0.7}$ (~54%), $\pi_1\text{-dev1}$ (~62%), $\pi_1\text{-dev2}$ (~65%), $\pi_1$ (~81%).
   - Frontier API models at 12/26: `Astra 6.2` (~51%), `Fable 5.2` (~42%).
4. **Bottom-right (`Successes / hour` [0–40] vs. `Model date` [12/24–12/26]):**
   - Step curve across PI models with error bars: $\pi_0$ (~2), $\pi_{0.5}$ (**3.3** exact), $\pi_{0.6}$ (~5.5), $\pi_{0.7}$ (**9.9** exact), $\pi_1\text{-dev1}$ (~16.5), $\pi_1\text{-dev2}$ (~20.5), $\pi_1$ (**30.6** exact).
   - Frontier API models at 12/26: `Astra 6.2` (**4.6** exact), `Fable 5.2` (**2.3** exact).

### 5.1 $\pi_1$ generalizes to unseen long-horizon manipulation tasks with increased complexity
To measure the ability of various models to complete unseen, complex tasks, in unseen environments using the diverse evaluation protocol described in Sec. 4, we ran over ten thousand episodes and 600 hours of evaluations. We visualize each model’s effective physical task horizon and throughput in Fig. 7. We find that $\pi_1$ can achieve a physical task horizon of 6 min 53 seconds, meaning that it achieves 50% task progress on tasks that require an expert human teleoperator about 7 minutes to complete. Comparisons with earlier prototypes of $\pi_1$, $\pi_1\text{-dev1}$ and $\pi_1\text{-dev2}$, which achieve a horizon of 1 min 11 seconds and 2 min 10 seconds, respectively, show that successive improvements to our action-native multi-modal pre-training recipe translate into exponentially longer physical task horizons.

For comparison, $\pi_{0.7}$ [6], our model from 8 months ago, achieves a physical task horizon of 39 seconds, and $\pi_{0.5}$ [3] has a task horizon of 8 seconds. This means that, on average, $\pi_1$ can complete tasks requiring about $10.6\times$ as much human work as our previous best model (while occasionally failing at some challenging shorter tasks and also succeeding at some much longer tasks). While substantial challenges remain before robots can carry out arbitrary user requests, this represents a major step toward general-purpose robotic capability.

In Fig. 8, we provide a more detailed picture of the breadth of tasks in our evaluation across both environments and task durations. Each cell provides an example of a task in the corresponding environment and duration, in addition to the average task progress achieved by $\pi_1$ across all tasks in that environment within the given

---

## Page 10

#### Figure 8
> **Caption:** **Figure 8:** Examples of tasks from our task horizon evaluation. Columns are the eight evaluation environments, and rows group tasks by duration, measured as the time a human teleoperator takes to complete the task: under 30 s, 30 s to 1 min, 1 min to 3 min, and 3 min to 32 min. Each cell shows one representative task from that environment and horizon, with a summary (bold), its language instruction, the number of manipulation steps (excluding base motion) and its teleoperation time. The percentage measures the average task progress of $\pi_1$ over all tasks in the cell, where a task’s progress is the fraction of subtasks completed successfully. We find that $\pi_1$ is able to complete tasks over a wide variety of horizons across a diverse set of environments, with performance degrading gracefully as task duration increases.

**Extracted Data Matrix (All 32 Cells — Average $\pi_1$ Task Progress & Representative Task):**

| Duration Bucket | Kitchen | Bathroom | Packing Station | Office Desk | Classroom | Cafe | Dining Table | Workbench |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Seconds (<30 sec)** | **78%** — *Stand the cinnamon bottle up* (3 steps · 18 sec): "Put the cinnamon upright inside the open cabinet" | **88%** — *Put the toothpaste away* (2 steps · 14 sec): "Move the toothpaste from the counter to the organizer's top tier" | **90%** — *Set up an empty shipping box at the packing corner* (1 step · 15 sec): "Slide the large box along the table to the front-left corner of the table" | **79%** — *Close up the desk supplies* (2 steps · 16 sec): "Close the paper clip box" | **95%** — *Tidy the student desk next to the TV after class* (2 steps · 25 sec): "Close the green spiral notebook on the desk" | **90%** — *Set the cake display back up for the pastry counter* (3 steps · 17 sec): "Stand the wooden cake display stand upright on its base on the front service counter" | **85%** — *Reset the table condiments* (3 steps · 18 sec): "Stand the pepper shaker back up in front of the standing menu" | **91%** — *Restock the pegboard* (2 steps · 18 sec): "Hang the yellow painter's tape roll on the empty leftmost peg in the lowest row of the pegboard" |
| **Under a minute (30 sec–1 min)** | **95%** — *Tidy a towel on the counter* (2 steps · 32 sec): "Fold the small square checkered towel on the counter in half" | **83%** — *Put the floss picks and toothpaste away* (5 steps · 33 sec): "Put the Small clear container with floss picks on the open top tier of the organizer set and the Colgate toothpaste into its open bottom drawer, then close that drawer" | **65%** — *Prep a box for packing* (8 steps · 32 sec): "Open all four flaps of the large box" | **65%** — *Fix a tipped-over bottle* (3 steps · 31 sec): "Stand the hand sanitizer back up" | **72%** — *Hang up a sweater* (2 steps · 42 sec): "Hang the beige sweater on the coat rack" | **86%** — *Reset the front counter after the morning rush* (11 steps · 1 min): "Slide the empty black bussing bin to the left end of the front service counter and put the brown paper coffee cup, the clear plastic cup and the cream plastic…" | **86%** — *Bus the table after a dinner for two* (12 steps · 44 sec): "Put the crumpled green napkin and the crumpled white and gold napkin into the large woven basket, stack the used small white plate on the used large plate and lay the dinner fork and the…" | **84%** — *Tidy the bench at the end of the day* (5 steps · 40 sec): "Put the teal crosshead screwdriver and the mini hacksaw in the gray tray, then close the open top-left drawer of the white drawer organizer" |
| **Minutes (1 min–3 min)** | **60%** — *Sort the kitchen tools* (13 steps · 2.4 min): "Move the small tongs and the ice cream scoop out of the top drawer just left of the range into the black utensil holder, put the black can opener and the lemon squeezer into the…" | **71%** — *Pack the makeup bag for an overnight trip* (14 steps · 1.6 min): "Put the Sky High mascara, the Vaseline rosy lips lip balm and the Full blush makeup brush from the White toothbrush holder into the open Red velvet makeup bag and zip it…" | **65%** — *Pack a red tape order and set the yellow caution tape aside* (8 steps · 1.7 min): "Move the roll of yellow caution tape to the front-right corner of the table, put the roll of red tape into the open shallow box on the left, then close the…" | **68%** — *Unpack after a work trip* (12 steps · 1.7 min): "Take the white charging block out of the pink zipper pouch to the back right of the table, close the solid black composition notebook, move the empty small square sticky note…" | **61%** — *Close up the teacher desk at the end of the school day* (12 steps · 2 min): "Take the solid black whiteboard eraser off the green spiral notebook and put it into the clear storage bin, close the notebook, move the Math Art book to…" | **62%** — *Clean up the back counter at closing* (22 steps · 1.1 min): "Put the white small plastic coffee cup, the metal tongs and the Clorox scrub brush in the back-of-house sink, then slide the empty Libman cleaning bucket along the counter into…" | **71%** — *Clear the drinks round after happy hour* (14 steps · 1.5 min): "Move the used silver tongs off the small white plate and then the plate and the empty large wine glass into the bussing bin, set the standing menu from the…" | **40%** — *Put the tools away after a drilling job* (12 steps · 2.3 min): "Move the green-grip adjustable wrench to the back right of the table, close the lid of the green drill bit case, take the yellow tape measure out of the gray tray to the back left…" |
| **Long-horizon (3 min–32 min)** | **47%** — *Unload the dry dishes from the dish rack* (71 steps · 22 min): "Put the yellow and sky blue small plates, the clear and purple diamond tumblers, the red and teal small ribbed bowls and the pink and tan baby food bowls in the upper cabinet directly above the dishwasher and close it, the dinner…" | **24%** — *Put the makeup away after getting ready* (26 steps · 3.6 min): "Pack the Neutrogena sunscreen, the Neutrogena hydro boost water cream container and the Small clear container with Neutrogena makeup toilet pads into the open Red velvet makeup bag, put the Defined crease…" | **52%** — *Tidy the packing table at the end of the shift* (22 steps · 13 min): "Put the red and blue tape rolls flat side by side in the shallow box at the back right with the foam pouch laid flat on top and close it by folding its top flaps down, move the red tape dispenser, the Green…" | **54%** — *File the meeting notes and reset the desk around them* (102 steps · 21 min): "File the white notepad inside the open red folder and the green notepad inside the open pastel green folder and close both over them, close the black and white and stellar notebooks and move the…" | **39%** — *Wipe the wall whiteboard and put the board and geometry supplies away* (37 steps · 30 min): "Wipe the three marker lines off the lower part of the wall whiteboard with the small whiteboard eraser from the teacher desk; put the eraser, the dry…" | **67%** — *Clear the back counter for the night* (12 steps · 5.1 min): "Put the clear plastic cup in the back-of-house sink, move the Nescafé Gold Espresso jar and the vanilla coffee creamer box from the top of the white cabinet to the bottom open wall shelf, then stand the Clorox all-purpose…" | **31%** — *Serve a party of two drinks and snacks and then dinner* (103 steps · 21 min): "Bus the table once they leave, by dropping the cherry stick from the placemat in the garbage can and lay the reserved sign from it flat on the cart's top shelf, stand the small clear wine glass from the…" | **39%** — *Pack up after a drilling job* (12 steps · 3.8 min): "Move the silver duct tape to the back left of the table, close the lid of the green drill bit case, take the Ryobi drill charger out of the gray tray to just right of the duct tape, stack the white masking tape roll flat on top of the…" |

**Body Text (Page 10, continued from Sec. 5.1):**
duration range. We find that $\pi_1$ can consistently make significant task progress on unseen open-ended tasks lasting multiple minutes, with performance degrading gracefully as duration increases.

We also measure the physical task horizon of GPT-6.2 Astra [52] and Fable 5.2 [53] in our evaluation, using the open-source inspect-robots [122] control harness. This harness has a tool-call that outputs setpoints in end-effector space that are linearly interpolated and translated to joint space motions via inverse kinematics. The harness further keeps the whole episode, including reasoning about it, in context, with image observations trimmed to the last three steps. We make minor additions to the harness to support *mobile* robot control. We find that GPT-6.2 Astra and Fable 5.2 achieve task horizons of 32 and 20 seconds, respectively, which are an order of magnitude shorter than $\pi_1$’s ($12.9\times$ and $20.6\times$). Qualitatively, we find that GPT-6.2 Astra and Fable 5.2 struggle most with the dexterous components of the tasks, especially in clutter.

Another key quality of robot policies is the *speed* at which they can complete a given task. Task progress alone does not capture how fast robot models are at completing tasks. Thus, we additionally report the *success throughput* of models in our evaluation, i.e., the number of successes per hour of walltime (Fig. 7, bottom-right). To achieve a high success throughput, models need to both be successful and move through the task quickly with few mistakes. $\pi_1$ achieves a success throughput of 30.6 successes/hour, compared to 3.3 successes/hour and 9.9 successes/hour for $\pi_{0.5}$ and $\pi_{0.7}$ respectively. This shows that improvements to our model generations increase not only the length of tasks they can complete successfully, but also the speed at which they do so. Models like GPT-6.2 Astra and Fable 5.2 achieve success throughputs of 4.6 successes/hour and 2.3 successes/hour, respectively. This is only partially driven by their high inference latency even when run at the fastest offered inference tiers as the performance of GPT-6.2 Astra and Fable 5.2 generally is much lower independent of inference speed as shown in Fig. 7 (bottom-left).

---

## Page 11

#### Figure 9
> **Caption:** **Figure 9:** $\pi_1$ reasoning in real-robot rollouts. Each panel shows the camera view when $\pi_1$ produces the reasoning (TRACE START) and the outcome of that reasoning (TRACE END). *Top, task-level reasoning:* $\pi_1$ uses memory of objects out of view to plan where to go next, recovers when an object slips from its gripper, and reorders steps when one would block another. *Bottom, motion-level reasoning:* $\pi_1$ reasons about dexterous motions based on object states, geometry and task constraints, and chooses effective motion strategies to carry them out.

**Extracted Reasoning Traces (2 rows × 3 panels, each with `TRACE START` and `TRACE END` camera frames and blue pointing-coordinate markers):**
- **Top Row — Task-level reasoning:**
  1. **Memory of out-of-view objects:**
     - *task:* `set the used mixing dishes in the sink to soak and put the Dawn dish soap … away…`
     - *trace:* “…The `upper cabinet (219, 750)` above the sink is open.… **I remember the blue dish soap bottle is upright on the countertop to the right of the sink.** … that area is not directly in front of me for a clear grasp. My grippers are empty, so **I will move to that countertop before picking up the bottle…**”
  2. **Failure recovery after dropped object:**
     - *task:* `tidy the stove counter after cooking by … moving the wooden circular spoon… to the black utensil holder…`
     - *trace:* “…My last instruction was to `"place the wooden circular spoon (638, 471) in the black utensil holder"`, and **it has not been carried out; the spoon has slipped from my right gripper onto the counter.** … neither gripper holds it, so **I must recover it before attempting placement again.**”
  3. **Intelligent step reordering (precondition reasoning):**
     - *task:* `put the sandwich spreads away after lunch by moving the peanut butter jar and the strawberry jelly jar… to the open upper cabinet…`
     - *trace:* “…the `strawberry jelly jar (650, 758)` lies on its side on the countertop below.… My last instruction was to `"close the left cabinet door"`… **however, closing it now would block the unfinished jelly placement.** … **I will pick up the jar rather than close the door prematurely.**”
- **Bottom Row — Motion-level reasoning:**
  1. **Edge-sliding strategy for flat object:**
     - *subtask:* `put the clear round protractor in the clear bin`
     - *trace:* “…**The protractor needs to slide toward the table’s front edge while remaining supported**, leaving its rim accessible for pickup. The left hand should move down and backward… **to draw the rim along the tabletop rather than attempting a lift.**”
  2. **Coaxial bimanual alignment:**
     - *subtask:* `cap the black pen`
     - *trace:* “…**To cap the pen, the cap's open end must meet the tip coaxially so the tip can enter the cap.** Hold the left gripper steady around the barrel so **the tip stays fixed in space while the cap approaches.** Move the right gripper slightly up and roll it counterclockwise…”
  3. **Bimanual stabilization while folding:**
     - *subtask:* `close the red folder`
     - *trace:* “…**the left cover must be lifted and folded rightward while the right cover is held down.** Move the left gripper up and right and tilt up to lift the left cover off the table… **Keep the right gripper pressing down on the right cover, preventing the spine from sliding rightward…**”

**Body Text (Page 11):**
Finally, we provide visualizations of the task-level and motion-level reasoning $\pi_1$ performs as part of the evaluation rollouts in Fig. 9. At the task level, they show how $\pi_1$ remembers where it had seen out of view objects, adapts plans to recover from failure, and reorders plans intelligently. At the motion level, $\pi_1$ reasons about subtle manipulations needed to achieve its immediate goal, like sliding a flat protractor to the table edge to make it easier to pick up, or stabilizing a folder with one hand while closing it with the other so it does not slip away. This highlights how reasoning can support effective robot task execution beyond the purview of standard task planning, and help generalize much lower-level, dexterous manipulation capabilities.

### 5.2 $\pi_1$ performs realistic, long-horizon tasks with complex prompts
Our physical task horizon study from Sec. 5.1 provides a quantitative evaluation of a model’s general-purpose capabilities across a broad distribution of tasks in unseen environments. In this section, we test whether $\pi_1$ enables robots to perform more challenging, long-horizon tasks that reflect practical real-world use cases, ranging from industrial applications, such as assembling wire harnesses and kitting, to everyday household activities, like cooking or tidying up a bedroom, as seen in Fig. 10. We evaluate $\pi_1$ in two complementary settings: generalization to unseen environments and customization within broader task families (unpacking groceries, preparing a dish, and putting away laundry), and specialization to uniquely challenging tasks (dialing in an espresso shot, kitting for manufacturing, and making a wire harness). In the first setting, we fine-tune $\pi_1$ on datasets tailored to the relevant task families, while holding out the specific task, environments and objects to assess generalization. In the second setting, we fine-tune $\pi_1$ on task-specific data and test in seen environments and task requirements. Below, we describe the tasks in detail:

- **Unpacking groceries:** the robot is given a tightly packed shopping bag filled with 12 everyday grocery items and told where each type of item should be placed in the kitchen. The task is evaluated in an unseen

---

## Page 12

#### Figure 10
> **Caption:** **Figure 10:** Rollouts of $\pi_1$ on challenging long-horizon tasks. $\pi_1$ combines reasoning with dexterous manipulation to break complex tasks like assembling a wire harness into the required steps and execute them (top row), follow complex prompts like where to stow each type of laundry (bottom row) or which objects to assemble in a given kitting task (second row), and recover from failures with common sense, like discarding dropped pieces of food or removing superfluous items during kit assembly (middle two rows). Each row comprises the prompt and sample frames from an example $\pi_1$ trial on the corresponding task. The wall-clock duration of that trial is shown in the top-right corner of the row.

**Extracted Rollout Strips (4 rows × 6 sequential frames):**
1. **Build a wire harness** (`Long-horizon, dexterous` | `14 min`)
   - *Prompt:* `"create wire harness with xt60f with five inch red 18 awg wire on positive pin and five inch black 18 awg wire on negative pin"`
   - *Frames:* `Cut the wires` → `Strip the wire ends` → `Clamp the connector` → `Tin the wire ends` → `Tin the connector pins` → `Solder each wire to its pin`
2. **Pack a hardware kit** (`Recovers from mistakes` | `8 min`)
   - *Prompt:* `"… fill it from the black tray one category at a time … one bubble level at about 2.75 g … Use the settled scale reading to determine how many pieces are on the wedge before each pour, then seal the filled bag, weigh it on the scale, and deliver it …"`
   - *Frames:* `Count 2 large screws: 25.95 g` → **`A drill bit falls on the table`** *(red)* → **`Pick it up, back to the tray`** *(green)* → **`2 levels on the wedge: 5.40 g`** *(red)* → **`Lift the extra level off`** *(green)* → `Seal and deliver the bag`
3. **Cook a sheet-pan dinner** (`Recovers from mistakes` | `27 min`)
   - *Prompt:* `"Put the zucchini on the cutting board, take the knife from its holster, cut off both ends and compost them, slice the zucchini into 1-inch pieces … Add olive oil, salt, and pepper … Pour the vegetables onto the sheet pan … Put the pan in the oven and close the oven door."`
   - *Frames:* `Slice the zucchini` → **`A piece falls off the board`** *(red)* → **`Pick it up and compost it`** *(green)* → `Drizzle olive oil` → `Pour onto the sheet pan` → `Put the pan in the oven`
4. **Fold and put away laundry** (`Follows detailed prompts` | `16 min`)
   - *Prompt:* `"… Fold each item on the bed. Put the folded jeans in the middle drawer of the dresser, the folded T-shirt in the top drawer, and shorts in the bottom drawer. … Put all items on the chair into the laundry basket after folding all the clean items. Then take the AirPods off the bed and put them on top of the nightstand next to the bed."`
   - *Frames:* `Fold the jeans` → `Jeans → middle drawer` → `T-shirt → top drawer` → `Shorts → bottom drawer` → `Chair items → basket` → `AirPods → nightstand`

**Body Text (Page 12, continued from Sec. 5.2):**
kitchen and with a prompt not seen in training. The robot needs to open and close drawers, cabinets, and refrigerator doors, handle a wide range of items, and correctly ground the instructions. Policy performance is measured as the percentage of items properly placed.

- **Preparing a dish:** the robot is given instructions for preparing a roasted vegetable dish, which requires preparing ingredients, slicing or unpackaging specific vegetables, seasoning and mixing them in a bowl, and then placing them in the oven to bake. The task must be done in a new kitchen, with an unseen recipe, and requires both dexterity and common-sense recoveries from mistakes. Policy performance is measured by task progress determined by task-specific conditions including cutting and placing each vegetable correctly, adding the required seasoning, the correct use of knife, spatula and bowls, and putting the sheet pan into the oven.
- **Putting away the laundry:** the robot is given a basket of clean laundry and instructions for where each type of laundry should be stowed away. It must correctly fold and put away each laundry item, then fill the basket with any dirty laundry it finds in the bedroom. This requires the robot to not only be able to fold each item of clothing, but to correctly put it away in accordance with the instruction, keep track of

---

## Page 13

#### Figure 11
> **Caption:** **Figure 11:** Performance on challenging long-horizon tasks. On laundry, kitting, wire harness, dish preparation, and grocery, $\pi_1$ has higher average task progress or more items placed correctly than $\pi_{0.7}$ and GPT-6.2 Astra, and on espresso it has a lower pull-time error. For some tasks such as dish preparation, $\pi_1$ outperforms them by as much as 3x. Times in parentheses ($\sim n$ minutes) are a rough estimate of task length based on the median wall-clock duration of successful or near-successful $\pi_1$ trials in these evaluations.

**Verified Extracted Bar Chart Values (Figure 11):**

| Task (Median $\pi_1$ Wall-Clock Time) | Metric | GPT-6.2-Astra | $\pi_{0.7}$ | $\pi_1$ |
| :--- | :--- | :---: | :---: | :---: |
| **Unpacking groceries** (~20 min) | Task progress (↑) | 12% ($n=11$) | 44% ($n=9$) | **76%** ($n=11$) |
| **Preparing a dish** (~22 min) | Task progress (↑) | 0% ($n=10$) | 21% ($n=10$) | **77%** ($n=10$) |
| **Putting away the laundry** (~26 min) | Task progress (↑) | 20% ($n=5$) | 39% ($n=17$) | **61%** ($n=18$) |
| **Kitting for manufacturing** (~6 min) | Task progress (↑) | 0% ($n=19$) | 55% ($n=21$) | **92%** ($n=21$) |
| **Making a wire harness** (~23 min) | Task progress (↑) | 4% ($n=10$) | 22% ($n=10$) | **52%** ($n=10$) |
| **Dialing in espresso** (~9 min) | Pull-time error, capped at 12 s (↓) | 12.0 s ($n=5$) | 11.4 s ($n=10$) | **2.1 s** ($n=10$) |

**Body Text (Page 13, continued from Sec. 5.2):**
which clothes are clean or dirty, correct mistakes, refold items when needed, and generalize to an entirely new bedroom. Policy performance is measured by task progress determined by task-specific conditions including if each garment is folded and put into the correct drawer, and if dirty items are put into the laundry basket.

- **Dialing in an espresso shot:** the robot is asked to achieve a user-specified espresso pull time, where the pull time is the amount of time it takes to draw a shot of a specific volume. The pull time depends on many external variables including the grind size of the beans, how they have been prepared, tamping quality and more. The robot must read the coffee grinder screen and adjust it using analog dials and buttons. It must carry a filled portafilter, tamp it, and pull a shot of espresso. Then, it must reason about how to adjust grind size based on the pull time displayed by the espresso machine. During this process, the robot must also clean up the cafe, perceiving issues such as a puck that was not knocked out. The pull times at evaluation time are in-distribution of the fine-tuning data, and policy performance is measured by error from target pull time, capped at 12 seconds even if the policy does not pull a single shot.
- **Kitting for manufacturing:** the robot must assemble a kit of materials that includes a specific number of screws, washers, and tools, which must all be placed inside a plastic bag and sealed. At the end, the robot has to check that the final kit has the correct weight as a quality assurance step. This requires reading a scale, grasping small parts, and keeping track of all the steps of the task. Policy performance is measured by task progress determined by task-specific conditions including if the correct number of parts are packed in the bag, and if the plastic bag is properly handled and sealed.
- **Making a wire harness:** the robot is tasked with assembling an entire wire harness from scratch. Using professional tools, the robot must measure out and cut wires, strip them, and solder them to a connector, according to a prompt that specifies the connector type and the wire length, color, and gauge. Wire harness assembly is challenging even for humans, as certain steps must be completed quickly and require high precision. Policy performance is measured by task progress determined by task-specific conditions including if the correct wires are cut and the correct connectors are picked up, the tools (ruler, cutter, stripper, soldering iron, and helping hand) are properly used, the wires are stripped, tinned and soldered.

A key property of these tasks is customization: the task prompts specify *how* the task should be completed, modeling user preferences on item placement, and industrial applications that require meeting specific constraints. For example, the user might specify a specific amount of material for a task or which specific clothing items need to go into which specific drawer as depicted in Fig. 10 (top and bottom row). These

---

## Page 14

#### Figure 12
> **Caption:** **Figure 12:** Unseen embodiments for $\pi_1$. We test $\pi_1$’s ability to generalize to unseen embodiments on a variety of simulated robots (left) and real robots (right). In simulation we test on a FANUC CRX-5iA (single-arm and bimanual), Flexiv Rizon 4 (single-arm and bimanual), Kinova Gen3, Rethink Sawyer, UFactory Lite 6, and Dexmate Vega-1P. In the real world we test on a Dexmate Vega-1P and a FANUC CRX-30iA.

**Visual Description (Two-part robot gallery):**
- **Left (`Simulation`, 3×3 grid):**
  - Row 1: `ARX` (`SEEN` badge, bimanual), `Fanuc CRX-5iA` (`UNSEEN`), `Flexiv Rizon 4` (`UNSEEN`).
  - Row 2: `Kinova Gen3` (`UNSEEN`), `Rethink Sawyer` (`UNSEEN`), `UFactory Lite 6` (`UNSEEN`).
  - Row 3: `Fanuc CRX-5iA Bimanual` (`UNSEEN`), `Flexiv Rizon 4 Bimanual` (`UNSEEN`), `Dexmate Vega-1P` (`UNSEEN`).
- **Right (`Real world unseen platforms`, 2×2 grid):**
  - Top-left: `Dexmate Vega-1P` — *Close the laptop* (humanoid-torso mobile manipulator at office desk).
  - Top-right: `Dexmate Vega-1P` — *Place headphone on notebook*.
  - Bottom-left: `Fanuc CRX-30iA` — *Stack the tape rolls* (large white industrial cobot arm on workbench).
  - Bottom-right: `Fanuc CRX-30iA` — *Put tea box in the white tray*.

**Body Text (Page 14, continued from Sec. 5.2):**
specifications require the policies to not only accurately parse precise instructions into long, multi-step processes, but also understand how the task is progressing to potentially recover from mistakes along the way. As shown in Fig. 10 (middle rows), $\pi_1$ exhibits strong recovery behaviors such as removing too many drill bits from the wedge on the scale or discarding dropped vegetable pieces in the compost bin.

In quantitative evaluations, $\pi_1$ outperforms $\pi_{0.7}$ and GPT-6.2 Astra on our task metrics across all six tasks (Fig. 11). Notably, $\pi_1$ achieves more than $3\times$ task progress on the preparing a dish task compared to $\pi_{0.7}$, where GPT-6.2 Astra makes no task progress. On the cafe task, which requires both complex reasoning and fine-grained manipulation, the resulting average pull-time error is less than 20% of the baselines. We provide GPT-6.2 Astra four times the normal timeout to account for inference latency on all tasks except for the grocery task (for which we set a 40-minute timeout), but we find that it still encounters significant difficulties with these tasks and cannot make meaningful progress.

### 5.3 $\pi_1$ improves zero-shot transfer to new embodiments
Motivated by the improved generalization capabilities shown above, here we investigate whether $\pi_1$ can generalize not only to new tasks and environments, but to *entirely unseen embodiments*. Despite not being explicitly optimized for this type of generalization, $\pi_1$ shows significant improvements over $\pi_{0.7}$ in zero-shot generalization to robot platforms never seen in training.

We study this property on a variety of unseen robot platforms in both photorealistic simulation (Fig. 12, left) and real world (Fig. 12, right) environments. In simulation, we evaluate eight novel embodiments on three tasks of varying difficulty: placing an object into a bin, inserting pencils into a cup, and stacking four blocks. In the real world we evaluate on two novel embodiments in unseen environments. With a Dexmate Vega-1P mobile manipulator we test two office tidying tasks: closing a laptop and placing headphones on a notebook. On a FANUC CRX-30iA industrial arm robot, we test a kitchen-tidying task, placing a teabox in a tray, and a workbench task, stacking rolls of tape by color. Per method / robot / task we run 100 trials in simulation, and

---

## Page 15

#### Figure 13
> **Caption:** **Figure 13:** Generalization to unseen embodiments with $\pi_1$. $\pi_1$ generalizes zero-shot to embodiments entirely absent from the training mix, a large improvement over $\pi_{0.7}$, on both simulated (left) and real (right) robot platforms. Whereas $\pi_{0.7}$ loses over 90% of its performance when moving from the in-distribution ARX robot to an unseen platform, $\pi_1$, in particular with thinking, exhibits a much smaller drop.

**Verified Extracted Bar Chart Values (Figure 13 — Average Task Progress %):**
*(Note: Real-world unseen platform bars compare $\pi_{0.7}$ and $\pi_1 + \text{thinking}$ only; $\pi_1$ without thinking is plotted for simulation platforms only.)*

| Regime | Robot Platform | $\pi_{0.7}$ | $\pi_1$ | $\pi_1$ + thinking |
| :--- | :--- | :---: | :---: | :---: |
| **Simulation, seen platform** | ARX Bimanual | 77% | **96%** | 94% |
| **Simulation, unseen platforms** | Fanuc CRX-5iA | 6% | 55% | **65%** |
| **Simulation, unseen platforms** | Flexiv Rizon 4 | 4% | 65% | **69%** |
| **Simulation, unseen platforms** | Kinova Gen3 | 4% | 63% | **69%** |
| **Simulation, unseen platforms** | Rethink Sawyer | 2% | 68% | **86%** |
| **Simulation, unseen platforms** | UFactory Lite 6 | 1% | **63%** | 57% |
| **Simulation, unseen platforms** | Fanuc CRX-5iA Bimanual | 8% | 66% | **80%** |
| **Simulation, unseen platforms** | Flexiv Rizon 4 Bimanual | 3% | 44% | **62%** |
| **Simulation, unseen platforms** | Dexmate Vega-1P | 11% | 59% | **72%** |
| **Simulation, unseen platforms** | **Sim Average** | **5%** | **60%** | **70%** |
| **Real world, unseen platforms** | Dexmate Vega-1P | 42% | — | **94%** |
| **Real world, unseen platforms** | Fanuc CRX-30iA | 20% | — | **96%** |
| **Real world, unseen platforms** | **Real Average** | **31%** | — | **95%** |

**Body Text (Page 15, continued from Sec. 5.3):**
10 trials in the real world. Both real world embodiments pose substantial generalization challenges: the Vega-1P has a morphology entirely different from any platform $\pi_1$ has seen in training, and the CRX-30iA is significantly larger than any arm in training. For all embodiment transfer experiments, we measure the average task progress of $\pi_1$, with and without thinking, compared to $\pi_{0.7}$, where both output relative end-effector actions.

In both simulation and real-world experiments, $\pi_1$ is far more successful than $\pi_{0.7}$ at transferring to new embodiments. In simulation, all methods are effective on the in-distribution platform seen in training. However, on unseen platforms, $\pi_{0.7}$ drops to near-zero performance, whereas $\pi_1$, and in particular $\pi_1$ with thinking, suffers a much smaller relative drop from seen to unseen embodiments: 25% for $\pi_1$ with thinking versus over 90% for $\pi_{0.7}$ (Fig. 13, left). On the novel real-world embodiments, $\pi_1$ again significantly outperforms $\pi_{0.7}$ (Fig. 13, right), with an average task progress of over 90% for both embodiments. These results suggest that not only is the low-level dexterity of $\pi_1$ improved over the previous generation, but including reasoning at training and inference provides a generalizing bridge between the common-sense understanding of what to do for a task and how it should be achieved. Finally, while $\pi_1$ shows strong performance in these relatively simple manipulation tasks, consistent zero-shot cross-embodiment transfer in long-horizon, dexterous tasks such as those studied in Sec. 5.1 remains an open challenge.

### 5.4 $\pi_1$ is a generally capable VLM

**Evaluation setup.** We conduct a comprehensive evaluation of $\pi_1$ on 38 public and 18 in-house VLM benchmarks (Tab. 1). The public benchmarks fall into seven categories, spanning task planning, spatial understanding, pointing and grounding, multi-view reasoning, embodied question answering and composite robot benchmarks, together with general vision-language benchmarks for knowledge, OCR, video understanding and hallucination. The in-house benchmarks are built from held-out robot episodes and cover four core robot capabilities: estimating the state of objects and grippers, recognizing objects, reasoning about spatial relations, and reasoning about the task, from tracking its progress over multi-camera video to deciding the next step. For comparisons, we benchmark frontier models by calling their APIs: Gemini 4 Carbon, GPT-6.2 Astra and Fable 5.2, and their previous versions Gemini 3.6 Flash, GPT-6 Astra, Fable 5.1 and GPT-5.6 Sol, and we host the open models Qwen3.6-27B [123] and Qwen3.5-9B [124] ourselves.

---

## Page 16

#### Table 1
> **Caption:** **Table 1:** Evaluation benchmarks for testing $\pi_1$’s general VLM capabilities.

| Suite | Category | Benchmarks |
| :--- | :--- | :--- |
| **Public (38)** | Task planning (5) | RoboProcessBench [125], RoboInter-VQA [126], RoboFAC [127], EgoPlan-2 [128], FineBench [129] |
| **Public (38)** | Spatial understanding (5) | VSI-Bench [130], RoboSpatial [131], CV-Bench [132], EmbSpatial [133], SAT [134] |
| **Public (38)** | Pointing and grounding (9) | VABench-Point [135], Where2Place [136], PartAfford [137], PIO [138], RefSpatial [139], RoboRefIt [140], PointBench [141], CrossPoint, CrossPoint-Grounding [142] |
| **Public (38)** | Multi-view reasoning (5) | MindCube [143], ViewSpatial [144], BLINK [145], 3DSR [146], MMSI [147] |
| **Public (38)** | Embodied QA (4) | ERQA+ [148], EgoTaskQA [149], ERQA [150], PAI-Bench-U [151] |
| **Public (38)** | Composite (4) | RoboFine [152], ERIQ [153], RoboBench [154], PCA-Bench [155] |
| **Public (38)** | General VLM (6) | POPE [156], TimeBlind [157], HallusionBench [158], OCRBench [159], Video-MME [160], MMMU-Pro [161] |
| **In-house (18)** | State estimation (8) | Embodiment state (2), event state (2), environment state (4) |
| **In-house (18)** | Object recognition (4) | Perception (2), detection (2) |
| **In-house (18)** | Spatial reasoning (3) | Affordance (1), relations (2) |
| **In-house (18)** | Task reasoning (3) | Progress (1), planning (2) |

#### Figure 14
> **Caption:** **Figure 14:** We evaluate $\pi_1$ on general VLM benchmarks and compare to frontier API models and open models. From left to right: average score over all 56 benchmarks, the 18 in-house benchmarks and the 38 public benchmarks, each computed as the unweighted mean of per-benchmark scores; VLA performance as successes per hour for $\pi_1$ and for GPT-6.2 Astra and Fable 5.2 controlling the robot directly; and median latency per question on a log scale (lower is better).

**Verified Extracted Bar Chart Values (Figure 14):**

| Model | Overall (56 benchmarks) | In-house (18 benchmarks) | Public (38 benchmarks) | VLA (successes/hour) | Median Latency / question (↓) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gemini 4 Carbon** | 84.6% | 90.0% | 82.1% | — | 4.1 s |
| **GPT-6.2 Astra** | 83.5% | 88.6% | 81.1% | 4.6 | 1.9 s |
| **Fable 5.2** | 79.0% | 84.8% | 76.3% | 2.3 | 1.2 s |
| **GPT-6 Astra** | 77.5% | 81.5% | 75.6% | — | 2.1 s |
| **$\pi_1$ (8B)** | **76.0%** (#5) | **86.1%** (#3) | **71.2%** (#5) | **30.6** (#1) | **77 ms** (#2) |
| **Qwen3.6-27B** | 64.0% | 74.2% | 59.2% | — | 211 ms |
| **Qwen3.5-9B** | 58.3% | 69.4% | 53.0% | — | **75 ms** (#1) |

### 5.4.1 VLM benchmark results

**Overall performance.** $\pi_1$ performs well on both in-house and public benchmarks despite its small size (Fig. 14). With only 8B parameters, it ranks third on the in-house benchmarks and fifth on the public benchmarks. It also outperforms the Qwen family (we use the Qwen3 language-only model as initialization for our backbone), leading Qwen3.5-9B by 17.7 points on average and Qwen3.6-27B, which has more than three times $\pi_1$’s parameters, by 12.0 points on overall performance.

**In-house and public benchmarks.** On the in-house benchmarks, $\pi_1$ comes close to the best frontier models across the four robot capabilities (Fig. 15). Among the categories, $\pi_1$ is strongest in perception, in particular in estimating the state from multiple camera views, where it is within 3.3 points of the best model. On the public benchmarks, $\pi_1$ is strongest in the capabilities a robot policy relies on most directly (Fig. 15): it ranks second in task planning, only 0.7 points behind Gemini 4 Carbon, and third in both spatial understanding and pointing and grounding, ahead of Fable 5.2 and GPT-6 Astra in all three; it also outperforms both Qwen models in every embodied category.

We further compare $\pi_1$ with 15 publicly-available embodied VLMs ranging from 4B to 122B parameters, as originally reported by their authors (Tab. 2). $\pi_1$ performs consistently well against them: among all API models and open-source VLMs, it places in the top five on all ten benchmarks and first on four, including the spatial reasoning benchmarks RoboSpatial, VSI-Bench and MindCube. $\pi_1$ outperforms other similarly-sized models, beating all models with fewer than 10B parameters on nine of the ten benchmarks. Embodied models up to 15 times larger outperform it in only two out of ten benchmarks. $\pi_1$ mainly trails the frontier Gemini

---

## Page 17

#### Figure 15
> **Caption:** **Figure 15:** Results by robot capability and benchmark category. The first four panels show the in-house benchmark categories, and the remaining six show the embodied categories of the public benchmarks. Each panel reports the unweighted mean over the benchmarks it contains.

**Verified Extracted Bar Chart Values (Figure 15 — 10 Categories × 7 Models, pixel-RGB verified):**

| Category (Suite · # Benchmarks) | Gemini 4 Carbon | GPT-6.2 Astra | Fable 5.2 | GPT-6 Astra | $\pi_1$ | Qwen3.6-27B | Qwen3.5-9B | $\pi_1$ Rank |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **State estimation** (In-house · 8) | 89.5 | 87.0 | 81.0 | 77.9 | **86.2** | 70.2 | 66.5 | #3 |
| **Object recognition** (In-house · 4) | 90.0 | 91.4 | 88.3 | 81.6 | **88.3** | 84.0 | 80.1 | #3 (tie) |
| **Spatial reasoning** (In-house · 3) | 93.2 | 90.3 | 91.1 | 84.9 | **89.3** | 66.3 | 60.0 | #4 |
| **Task reasoning** (In-house · 3) | 88.0 | 87.4 | 83.9 | 87.6 | **79.9** | 79.7 | 72.5 | #5 |
| **Task planning** (Public · 5) | 78.3 | 77.0 | 73.9 | 74.9 | **77.6** | 65.2 | 58.6 | #2 |
| **Spatial understanding** (Public · 5) | 85.9 | 84.5 | 76.9 | 80.2 | **83.6** | 75.1 | 75.2 | #3 |
| **Pointing and grounding** (Public · 9) | 86.7 | 83.9 | 73.7 | 72.9 | **82.1** | 52.1 | 37.1 | #3 |
| **Multi-view reasoning** (Public · 5) | 78.4 | 78.9 | 77.8 | 74.1 | **68.5** | 52.1 | 49.2 | #5 |
| **Embodied QA** (Public · 4) | 88.5 | 86.3 | 80.5 | 82.1 | **63.4** | 58.6 | 54.1 | #5 |
| **Composite** (Public · 4) | 81.5 | 81.8 | 80.3 | 75.9 | **64.2** | 62.1 | 58.8 | #5 |

**Body Text (Page 17, continued from Sec. 5.4.1):**
and GPT models on grounding benchmarks such as PartAfford [137], PIO [138] and RefSpatial [139] that require locating object parts or regions described in open-ended language where the broader knowledge of much larger models is likely an advantage.

### 5.4.2 Vision encoder probe results
We evaluate our $\pi_1$ vision encoder trained in-house on 7 general visual understanding probes [162–168] and 6 robot-specific probes [169–172]. The probes measure performance on image classification, video understanding, orientation estimation, segmentation, depth estimation, VQA, visual correspondence, point tracking, object affordances, wrist-camera understanding, and action prediction. For each probe, we freeze the vision encoder and train a task-specific prediction head on the visual features. The probe datasets are held out during training for the vision encoder.

In Fig. 16 we compare the performance of the $\pi_1$ ViT with the Qwen3-VL ViT [173] and SigLIPv2 [174]. Our $\pi_1$ ViT outperforms Qwen3-VL on 5 out of 7 general semantic probes and achieves similar performance to SigLIP2. On robot-specific probes, the $\pi_1$ ViT achieves the strongest overall performance, including the lowest $\ell_1$ action prediction error on held-out robot data.

### 5.5 Ablations
In this section, we ablate multiple key design decisions of $\pi_1$. Concretely, we compare the following versions of our model:
- **“no video co-training”:** removes the video prediction loss in the generation expert at training time, while retaining VAE latents as inputs, to evaluate the contribution from video co-training.
- **“no reasoning”:** removes advanced inference-time reasoning and directly maps from instruction to subtask to action, akin to $\pi_{0.5}$ [3].
- **“no advantage”:** sets the inference-time advantage quantile to $q = 0$, mimicking a standard behavior cloning policy without advantage conditioning, to evaluate the contribution from RL.
- **“Qwen3-VL base”:** fine-tunes the off-the-shelf Qwen3-VL VLM [173] of the same size as $\pi_1$ as opposed

---

## Page 18

#### Figure 16
> **Caption:** **Figure 16:** Vision encoder probe results for SigLIPv2, Qwen3-VL, and $\pi_1$ ViT. The probes are trained on top of the frozen visual features on held-out datasets.

**Verified Extracted Bar Chart Values (Figure 16 — 13 Frozen-Feature Probes):**

| Group | Probe Dataset | Task | Metric | SigLIPv2 | Qwen3-VL | $\pi_1$ ViT |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **General visual understanding (7)** | ImageNet-1K | Classification | Top-1 acc. (↑) | **87** | 82 | 80 |
| **General visual understanding (7)** | SSv2 | Video | Top-1 acc. (↑) | **60** | 54 | **60** |
| **General visual understanding (7)** | ImageNet3D | Orientation | Orient. $\le 30^\circ$ (↑) | **60** | 52 | 55 |
| **General visual understanding (7)** | ADE20K | Segmentation | mIoU (↑) | 43 | 28 | **46** |
| **General visual understanding (7)** | NYU Depth v2 | Depth | Depth $\delta_1$ (↑) | 78 | 71 | **87** |
| **General visual understanding (7)** | VQAv2 | VQA | VQA acc. (↑) | **62** | 60 | 61 |
| **General visual understanding (7)** | SPair-71k | Correspondence | PCK (↑) | **41** | 38 | 36 |
| **Robot-specific understanding (6)** | IIT-AFF | Affordance | mIoU (↑) | 64 | 27 | **71** |
| **Robot-specific understanding (6)** | UMD | Affordance | mIoU (↑) | 65 | 40 | **68** |
| **Robot-specific understanding (6)** | RobbyVLA | Depth | Depth $\delta_1$ (↑) | 61 | 43 | **75** |
| **Robot-specific understanding (6)** | RoboTAP | Tracking | PCK (↑) | **67** | 52 | 66 |
| **Robot-specific understanding (6)** | Gripper state | Wrist camera | Top-1 acc. (↑) | 72 | 69 | **95** |
| **Robot-specific understanding (6)** | Action prediction | Action prediction | $\ell_1$-error (↓, lower is better) | 0.117 | 0.121 | **0.109** |

#### Figure 17
> **Caption:** **Figure 17:** Ablations of key design decisions. We ablate the performance of $\pi_1$ by removing key algorithmic components both at pre-training (video co-training, base VLM) and inference-time (reasoning, advantage conditioning) on both short-horizon and long-horizon tasks. Our results show the model improves with each addition.

**Verified Extracted Bar Chart Values (Figure 17):**

| Variant | Short-Horizon: Successes / Hour | Short-Horizon: Task Progress Score | Longer-Horizon: Successes / Hour | Longer-Horizon: Task Progress Score |
| :--- | :---: | :---: | :---: | :---: |
| **Qwen3-VL base** | 36.4 | 73% | 3.4 | 59% |
| **No reasoning** | 41.7 | 78% | 6.5 | 71% |
| **No video co-training** | 44.0 | 76% | — | — |
| **No advantage** | 44.8 | 79% | — | — |
| **$\pi_1$ (Full)** | **49.9** | **83%** | **9.8** | **79%** |

**Body Text (Page 18, continued from Sec. 5.5):**
to our own action-native VLM training recipe, keeping all other components of $\pi_1$ intact. This corresponds to a more conventional VLA training recipe in terms of starting from an already trained VLM, though it includes all of the other components of $\pi_1$, such as video co-training, RL, and multilevel reasoning to ensure a fair comparison. This ablation measures the impact of our action-native multi-modal pre-training phase on final policy performance.

In all cases, we match the number of robot training data samples seen during training. To minimize variance in these evaluations, we first evaluate all models on a set of shorter-horizon *subtasks*, taken from the long-horizon tasks in our task-horizon evaluation. We then evaluate the ablations with the most significant effects in a second round of longer-horizon evaluations. The results of our ablation study in Fig. 17 show that all design decisions contribute to $\pi_1$’s final progress and throughput. Note that throughput measures both the speed of the policies and their tendency to avoid mistakes: since stronger policies often recover from mistakes such as missed grasps at the cost of execution time, more capable policies that make fewer mistakes will end up with higher throughput.

### 6 Discussion
We introduced $\pi_1$, an action-native multi-modal model that can perform significantly longer tasks and reason at multiple levels of abstraction. By treating robotic actions as a first-class modality from the beginning of multi-modal pre-training, $\pi_1$ provides a qualitatively more capable generalist policy. By tightly integrating a robot-grounded vision encoder, joint action–video flow matching, and asynchronous task- and motion-level reasoning, $\pi_1$ bridges high-level semantic understanding and real-time dexterous control.

---

## Page 19

#### Table 2
> **Caption:** **Table 2:** $\pi_1$ compared with frontier API models and embodied VLMs from other labs on ten public benchmarks. Bold indicates the highest score among the models we evaluated. Results from other labs are taken from the cited sources and may use different evaluation splits or metrics.

*(Note: In the PDF header of Table 2, `PartAfford` cites `[170]`, whereas Table 1 on Page 16 cites `[137]`; exact PDF citations are preserved verbatim below.)*

| Model | RoboSpatial [131] | MindCube-Tiny [143] | VSI-Bench [130] | VABench-Point [135] | Where2Place [136] | RefSpatial [139] | PartAfford [170] | PIO (S1+S2) [138] | RoboRefIt [140] | PointBench [141] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$\pi_1$ (8B)** | **83.6** | **93.0** | **75.8** | **75.9** | 81.0 | 76.2 | 90.5 | 78.5 | 89.6 | 78.7 |
| *API models (evaluated by us)* | | | | | | | | | | |
| Gemini 4 Carbon | 81.7 | 84.9 | 72.4 | 69.8 | **86.6** | **92.9** | 91.4 | 86.7 | 90.4 | **84.8** |
| GPT-6.2 Astra | 76.2 | 87.7 | 73.6 | 67.6 | 73.8 | 80.1 | **92.2** | **88.7** | 90.0 | 83.1 |
| Fable 5.2 | 74.5 | 92.1 | 37.5 | 67.3 | 57.4 | 71.6 | 68.1 | 76.3 | 83.2 | 70.3 |
| GPT-6 Astra | 70.4 | 81.7 | 62.9 | 65.5 | 64.8 | 67.1 | 81.3 | 66.8 | 68.5 | 72.2 |
| Fable 5.1 | 68.9 | 67.9 | 38.6 | 50.9 | 37.0 | 30.0 | 73.8 | 49.3 | 81.5 | 62.2 |
| Gemini 3.6 Flash | 59.7 | 51.6 | 42.0 | 54.6 | 65.8 | 53.8 | 84.4 | 71.0 | **91.0** | 79.5 |
| GPT-5.6 Sol | 59.5 | 56.6 | 47.0 | 1.3 | 51.1 | 46.6 | 59.6 | 2.5 | 0.4 | 68.3 |
| *Other labs, $\le 10$B (reported)* | | | | | | | | | | |
| PhysBrain-1.5 8B [175] | 73.9 | 86.2 | 61.9 | 65.2 | 72.1 | 50.9 | 84.0 | 68.3 | 89.6 | 64.3 |
| Embodied-R1.5 8B [176] | 69.7 | – | 56.1 | 73.7 | 74.0 | 54.2 | 82.9 | 62.6 | 88.4 | 74.6 |
| MiMo-Embodied 7B [177] | 61.8 | – | 48.5 | 46.9 | 63.6 | 48.0 | 65.5 | – | 82.3 | – |
| Vesta 8B [178] | 57.8 | 80.9 | 64.5 | – | 68.3 | 59.9 | – | – | – | 63.2 |
| Molmo2-ER 4B [2] | – | 57.0 | 74.5 | – | 54.0 | 52.5 | – | – | – | 77.3 |
| RynnBrain-1.1 9B [179] | 69.1 | 86.9 | 74.9 | – | – | 67.2 | – | – | – | – |
| ACE-Brain-0.5 8B [180] | 60.1 | 86.3 | 62.2 | – | – | 55.6 | – | – | – | – |
| RoboBrain-2.5 8B-NV [181] | 73.0 | – | – | – | – | 60.5 | – | – | – | – |
| SenseNova-SI-1.5 8B [182, 183] | – | 92.1 | 67.3 | – | – | – | – | – | – | – |
| RoboSpatialBrain 8B [184] | 80.9 | – | – | – | – | – | – | – | – | – |
| *Other labs, $>10$B (reported)* | | | | | | | | | | |
| HY-Embodied-1.0 30B-A3B [185] | 69.4 | 70.0 | 58.9 | 59.7 | 65.0 | 53.4 | 63.7 | 65.3 | 88.2 | 71.7 |
| Capek-0.5 35B-A3B [186] | 72.8 | 69.9 | 70.7 | 59.3 | 73.5 | – | – | 71.6 | 86.0 | 81.2 |
| ME-VLM 35B-A3B [187] | 74.0 | 91.1 | 71.2 | 75.4 | – | 63.4 | – | – | – | – |
| Isaac-0.5 36B-A2.5B [66] | 72.3 | – | 65.0 | – | 65.1 | 65.0 | – | – | – | – |
| RynnBrain-1.1 122B-A10B [179] | 70.3 | 89.6 | 75.0 | – | – | 79.1 | – | – | – | – |

**Body Text (Page 19, continued from Sec. 6):**
Empirically, $\pi_1$ delivers strong VLM spatial reasoning, zero-shot transfer to unseen robot embodiments, and an order-of-magnitude leap in terms of its physical task horizon on a range of complex real-world tasks.

Pushing these capabilities toward multi-hour autonomy and everyday real-world deployment will depend on continual learning from deployment experience, richer long-horizon memory, and robust recovery in complex and changing environments. By uniting action-native pre-training, diverse multi-modal data, and multi-level reasoning in a single model, $\pi_1$ shows a scalable path toward this goal, where robots can reliably perceive, reason, and act across open-ended and complex physical environments.

### Contributors
In alphabetical order:

Ali Amin, Jon Anderson, Raichelle Aniceto, Gregory Arruiza, Felix Bailey, Ashwin Balakrishna, Greg Balke, Allan Bishop, Kevin Black, George Bokinsky, Jackie Brosamer, Jack Brown, Sam Butera, Shihao Cao, Chris Cashman, Cecilia Casquino, Thomas Charbonnier, Will Chen, Sung Cheong, Yoon Choi, Vedant Choudhary, Ryan Co, Foster Collins, Ken Conley, Grace Connors, Julian Cross, Yeira De Ita, Joshua Del Rosario, Karan Dhabalia, Maitrayee Dhaka, Jared Di Carlo, Katie Douglass, Danny Driess, Michael Equi, Adnan Esmail, Yunhao Fang, Alex Finch, Chelsea Finn, Adán Flores-Ramírez, Kevin Fu, Nick Gallery, Thomas Godden, Camille Gomez, Ivan Goryachev, Nico Grande, John Gratson, Lachy Groom, Kevin Guenthner, Shiven Gupta, Haroun Habeeb, Xiaochuang Han, Hunter Hancock, Comus Hardman, Karol Hausman, Patrick Hermann, Michael Hicks, Ricky Hoang, Gashon Hussein, Victor Hwang, Brian Ichter, Charwin Idolyantes, Connor Jacobsen, Szymon Jakubczak, Sourish Jasti, Rowan Jen, Donald Jewkes, Tim Jones, Gregg Kammerer, Tim Kanarsky, Ben Katz, Kay Ke, Mairbek Khadikov, Shahan Khan, Wilhelm Klopp, Anirudh Kotamraju, Chandra Kuchi, Jesse La Salle, Marinda Lamb, Devin LeBlanc, Brendon LeCount, Kobe Lee, Sergey Levine, Xinyu Li, Zhihao Li, Adrian Li-Bell, Vladislav Lialin, Zhonglin Liang, Michael Lim, Wallace Lim, Katherine Liu, Alex Lopez, Shawn Lorenzo, Yao Lu, Spencer Lund, Enyu Luo, Peter Malolepszy, Vishnu Mano, Luisa Mao, Nandan Marwaha, Thaddeus McCracken, Steve McLaughlin, Mario Melo, Suvir Mirchandani, Ashin Modak, Aikys Mongush, Jenny Morin, Riis Motta, Philip Mullins, Kyle Munoz, Liam Murphy, Cameron Myers, Suraj Nair, Raya North, Aditya Oberai, Harnoor Oberoi, Corrie O’Brien, Theo Ogbebor, Andrew Origel, Juan Ortega, Jenny Pan, Sundar Pandian, Seohong Park, Tyler Patterson, Jeremy Pavlakovich, Gerald


---

## Page 20

### Contributors (continued)

Peralta, Mark Peralta, Nathan Perez, Karl Pertsch, Shiedo Pidlaoan, Ian Rackow, Roshan Rajan, Adhitya Narayan Rajkumar, Daniel Ratner, Ben Ray, Nick Reiser, Allen Ren, Seth Robles, Alexander Rodriguez, Owen Salamunovich, Garima Sangwan, Gavin Schelske, Charvi Sharma, Bodhi Shartner, Steve Shepard, Baifeng Shi, Lucy Shi, Souvik Sil, Charles Sim, Axel Simon, Luke Simonson, Cassandra Sin, Liam Sky, Jeffrey Smith, Laura Smith, Jost Tobias Springenberg, Kyle Stachowicz, Kevin Sullivan, Sim Sun, Benjamin Swanson, Ninette Tan, Jimmy Tanner, Stone Tao, Shalom Tekeste, Anthony Theis, Dan Ton, Siam Tonmoy, Anna Tsoi, Brian Tuan, Arun Vinayak, Quan Vuong, Andrew Wagenmaker, Anna Walling, Haohuan Wang, Jason Wang, Renhao Wang, XuDong Wang, Yang Wang, Yue Wang, Adam Wei, Nathan Wenger, Chris Whalen, Sam Whitmore, Blake Williams, Keith Williams, Max Williams, Megan Winagle, Jonathan Wong, Qing Xu, Jingyun Yang, Sha Yi, Kiv Yildiz, Xi Yin, Sukwon Yoo, Kayla Young, Jeffrey Yu, Mayra Zamudio, Lihan Zha, Andy Zhang, Daniel Zhang, Junyi Zhang, Wuming Zhang, Zilin Zhang, JiaBao Zhen, Yushen Zheng, Sergio Zurita

### Acknowledgements

We thank our robot operators for data collection, evaluations, logistics, and video recording, and our technicians for robot maintenance and repair.

### References

- [1] Michał Zawalski, William Chen, Karl Pertsch, Oier Mees, Chelsea Finn, and Sergey Levine. Robotic control via embodied chain-of-thought reasoning. arXiv preprint arXiv:2407.08693, 2024.
- [2] Haoquan Fang, Jiafei Duan, Donovan Clay, Sam Wang, Shuo Liu, Weikai Huang, Xiang Fan, Wei-Chuan Tsai, Shirui Chen, Yi Ru Wang, et al. Molmoact2: Action reasoning models for real-world deployment. arXiv preprint arXiv:2605.02881, 2026.
- [3] Kevin Black, Noah Brown, James Darpinian, Karan Dhabalia, Danny Driess, Adnan Esmail, Michael Robert Equi, Chelsea Finn, Niccolo Fusai, Manuel Y Galliker, et al. $\pi_{0.5}$: a vision-language-action model with open-world generalization. In 9th Annual Conference on Robot Learning, 2025.
- [4] Lihan Zha, Shresth Grover, Tenny Yin, Samuel M. Bateman, Hengkai Pan, Mengchao Zhang, Aykut Onol, Allen Z. Ren, Dhruv Shah, and Anirudha Majumdar. Egolap: Learning from egocentric human data through language-action reasoning. arXiv preprint arXiv:2610.08726, 2026.
- [5] METR. Measuring ai ability to complete long software tasks. https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/, 03 2025.
- [6] Physical Intelligence, Bo Ai, Ali Amin, Raichelle Aniceto, Ashwin Balakrishna, Greg Balke, Kevin Black, George Bokinsky, Shihao Cao, Thomas Charbonnier, et al. $\pi_{0.7}$: a steerable generalist robotic foundation model with emergent capabilities. CoRL, 2026.
- [7] Anthony Brohan, Noah Brown, Justice Carbajal, Yevgen Chebotar, Joseph Dabis, Chelsea Finn, Keerthana Gopalakrishnan, Karol Hausman, Alex Herzog, Jasmine Hsu, et al. Rt-1: Robotics transformer for real-world control at scale. arXiv preprint arXiv:2212.06817, 2022.
- [8] Scott Reed, Konrad Zolna, Emilio Parisotto, Sergio Gómez Colmenarejo, Alexander Novikov, Gabriel Barth-maron, Mai Giménez, Yury Sulsky, Jackie Kay, Jost Tobias Springenberg, et al. A generalist agent. Transactions on Machine Learning Research, 2022.
- [9] Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai, Lachy Groom, Karol Hausman, Brian Ichter, et al. $\pi_0$: A vision-language-action flow model for general robot control. arXiv preprint arXiv:2410.24164, 2024.

---

## Page 21

### References (continued)

- [10] Songming Liu, Lingxuan Wu, Bangguo Li, Hengkai Tan, Huayu Chen, Zhengyi Wang, Ke Xu, Hang Su, and Jun Zhu. Rdt-1b: a diffusion foundation model for bimanual manipulation. In International Conference on Learning Representations, volume 2025, pages 29982–30009, 2025.
- [11] Johan Bjorck, Fernando Castañeda, Nikita Cherniadev, Xingye Da, Runyu Ding, Linxi Fan, Yu Fang, Dieter Fox, Fengyuan Hu, Spencer Huang, et al. Gr00t n1: An open foundation model for generalist humanoid robots. arXiv preprint arXiv:2503.14734, 2025.
- [12] Gemini Robotics Team, Saminda Abeyruwan, Joshua Ainslie, Jean-Baptiste Alayrac, Montserrat Gonzalez Arenas, Travis Armstrong, Ashwin Balakrishna, Robert Baruch, Maria Bauza, Michiel Blokzijl, et al. Gemini robotics: Bringing ai into the physical world. arXiv preprint arXiv:2503.20020, 2025.
- [13] Generalist AI. GEN-0: Embodied foundation models that scale with physical interaction. https://generalistai.com/blog/nov-04-2025-GEN-0, November 2025. Blog post.
- [14] Generalist AI. GEN-1: Scaling embodied foundation models to mastery. https://generalistai.com/blog/gen-1, April 2026. Blog post.
- [15] Brianna Zitkovich, Tianhe Yu, Sichun Xu, Peng Xu, Ted Xiao, Fei Xia, Jialin Wu, Paul Wohlhart, Stefan Welker, Ayzaan Wahid, et al. Rt-2: Vision-language-action models transfer web knowledge to robotic control. In Conference on Robot Learning, pages 2165–2183. PMLR, 2023.
- [16] Abby O’Neill, Abdul Rehman, Abhiram Maddukuri, Abhishek Gupta, Abhishek Padalkar, Abraham Lee, Acorn Pooley, Agrim Gupta, Ajay Mandlekar, Ajinkya Jain, et al. Open x-embodiment: Robotic learning datasets and rt-x models: Open x-embodiment collaboration 0. In 2024 IEEE International Conference on Robotics and Automation (ICRA), pages 6892–6903. IEEE, 2024.
- [17] Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj Nair, Rafael Rafailov, Ethan Foster, Grace Lam, Pannag Sanketi, et al. Openvla: An open-source vision-language-action model. arXiv preprint arXiv:2406.09246, 2024.
- [18] Sunday Robotics. ACT-1: A robot foundation model trained on zero robot data. https://www.sunday.ai/journal/no-robot-data, November 2025. Blog post.
- [19] Sunday Robotics. ACT-2 preview: Generalizing reliability. https://www.sunday.ai/blog/act-2-preview, 2026. Blog post.
- [20] Octo Model Team, Dibya Ghosh, Homer Walke, Karl Pertsch, Kevin Black, Oier Mees, Sudeep Dasari, Joey Hejna, Tobias Kreiman, Charles Xu, et al. Octo: An open-source generalist robot policy. arXiv preprint arXiv:2405.12213, 2024.
- [21] Lirui Wang, Xinlei Chen, Jialiang Zhao, and Kaiming He. Scaling proprioceptive-visual learning with heterogeneous pre-trained transformers. In Neurips, 2024.
- [22] Ria Doshi, Homer Walke, Oier Mees, Sudeep Dasari, and Sergey Levine. Scaling cross-embodied learning: One policy for manipulation, navigation, locomotion and aviation. In Conference on Robot Learning, 2024.
- [23] Generalist AI. GEN-1.5: Embodied foundation models are one-shot learners. https://generalistai.com/blog/gen-1.5, 2026. Blog post.
- [24] Physical Intelligence. $\pi_{0.6}^\star$: a vla that learns from experience. arXiv preprint arXiv:2511.14759, 2025.
- [25] Lihan Zha, Asher J Hancock, Mingtong Zhang, Tenny Yin, Yixuan Huang, Dhruv Shah, Allen Z Ren, and Anirudha Majumdar. Lap: Language-action pre-training enables zero-shot cross-embodiment transfer. arXiv preprint arXiv:2602.10556, 2026.
- [26] Michael Piseno, Guy Tevet, and C. Karen Liu. Cloak: Zero-shot cross-embodiment manipulation by masking the end-effector from the vla. arXiv preprint arXiv:2606.22836, 2026.

---

## Page 22

### References (continued)

- [27] Dream Labs. Zero-shot to new robots: Introducing dream-1, 2026. URL https://dreamlabs.ai/research/dream-1.
- [28] Karl Pertsch, Kyle Stachowicz, Brian Ichter, Danny Driess, Suraj Nair, Quan Vuong, Oier Mees, Chelsea Finn, and Sergey Levine. FAST: Efficient action tokenization for vision-language-action models. Robotics: Science and Systems, 2025.
- [29] Yicheng Liu, Zibin Dong, Baijun Ye, Tianyuan Yuan, Tao Jiang, Anqi Yang, Shicheng Cao, Haonan Liu, Yue Sun, Zihan Guo, Xiao Liu, Dong Ke, Changxun Pan, Chenru Wu, Tailai Cheng, Xiaoshu Ren, Xinlei Zhang, Jianning Cui, Zijie Zhao, Haoyu Zhang, Kaiming Xu, Haodong Yang, Bowen Zhang, Jiahui Niu, Shaoting Zhu, Shiduo Zhang, and Hang Zhao. G0.5: One autoregressive stream for robot reasoning and action. arXiv preprint arXiv:2608.11739, 2026. URL https://arxiv.org/abs/2608.11739.
- [30] Danny Driess, Jost Tobias Springenberg, Brian Ichter, Lili Yu, Adrian Li-Bell, Karl Pertsch, Allen Z Ren, Homer Walke, Quan Vuong, Lucy Xiaoyang Shi, et al. Knowledge insulating vision-language-action models: Train fast, run fast, generalize better. In Proceedings of the 37th Conference on Neural Information Processing Systems (NeurIPS), 2025.
- [31] Wei Wu, Fan Lu, Yunnan Wang, Shuai Yang, Shi Liu, Fangjing Wang, Qian Zhu, He Sun, Yong Wang, Shuailei Ma, et al. A pragmatic vla foundation model. arXiv preprint arXiv:2601.18692, 2026.
- [32] Rui Cai, Jun Guo, Xinze He, Piaopiao Jin, Jie Li, Bingxuan Lin, Futeng Liu, Wei Liu, Fei Ma, Kun Ma, et al. Xiaomi-robotics-0: An open-sourced vision-language-action model with real-time execution. arXiv preprint arXiv:2602.12684, 2026.
- [33] Jinliang Zheng, Jianxiong Li, Zhihao Wang, Dongxiu Liu, Xirui Kang, Yuchun Feng, Yinan Zheng, Jiayin Zou, Yilun Chen, Jia Zeng, et al. X-vla: Soft-prompted transformer as scalable cross-embodiment vision-language-action model. arXiv preprint arXiv:2510.10274, 2025.
- [34] Johan Bjorck et al. Gr00t n1: An open foundation model for generalist humanoid robots. arXiv preprint arXiv:2503.14734, 2025.
- [35] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer. Journal of Machine Learning Research, 21(140):1–67, 2020. URL http://jmlr.org/papers/v21/20-074.html.
- [36] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen Krueger, and Ilya Sutskever. Learning transferable visual models from natural language supervision. In International Conference on Machine Learning (ICML), volume 139, pages 8748–8763, 2021.
- [37] Yilun Du, Mengjiao Yang, Bo Dai, Hanjun Dai, Ofir Nachum, Joshua B. Tenenbaum, Dale Schuurmans, and Pieter Abbeel. Learning universal policies via text-guided video generation. Advances in Neural Information Processing Systems (NeurIPS), 2023.
- [38] Hongtao Wu, Ya Jing, Chilam Cheang, Guangzeng Chen, Jiafeng Xu, Xinghang Li, Minghuan Liu, Hang Li, and Tao Kong. Unleashing large-scale video generative pre-training for visual robot manipulation. International Conference on Learning Representations (ICLR), 2024.
- [39] Chi-Lam Cheang, Guangzeng Chen, Ya Jing, Tao Kong, Hang Li, Yifeng Li, Yuxiao Liu, Hongtao Wu, Jiafeng Xu, Yichu Yang, Hanbo Zhang, and Minzhao Zhu. Gr-2: A generative video-language-action model with web-scale knowledge for robot manipulation. arXiv preprint arXiv:2410.06158, 2024.
- [40] Yuqi Wang, Xinghang Li, Wenxuan Wang, Junbo Zhang, Yingyan Li, Yuntao Chen, Xinlong Wang, and Zhaoxiang Zhang. Unified vision-language-action model. In International Conference on Learning Representations, volume 2026, pages 80929–80944, 2026.

---

## Page 23

### References (continued)

- [41] Chuning Zhu, Raymond Yu, Siyuan Feng, Benjamin Burchfiel, Paarth Shah, and Abhishek Gupta. Unified world models: Coupling video and action diffusion for pretraining on large robotic datasets. arXiv preprint arXiv:2504.02792, 2025.
- [42] Yanjiang Guo, Haodong Yan, Zhide Zhong, Zhongru Zhang, Qingyuan Yang, Qingzhou Lu, Xiaoyu Chen, Yen-Jen Wang, Shuying Deng, Chenghan Yang, et al. Video prediction policy 2: Predict better, act better. arXiv preprint arXiv:2610.10270, 2026.
- [43] Yue Liao, Pengfei Zhou, Siyuan Huang, Donglin Yang, Shengcong Chen, Yuxin Jiang, Yue Hu, Si Liu, Jianlan Luo, Liliang Chen, et al. Genie envisioner: A unified world foundation platform for robotic manipulation. In International Conference on Learning Representations, volume 2026, pages 88446–88463, 2026.
- [44] Seonghyeon Ye, Yunhao Ge, Kaiyuan Zheng, Shenyuan Gao, Sihyun Yu, George Kurian, Suneel Indupuru, You Liang Tan, Chuning Zhu, Jiannan Xiang, et al. World action models are zero-shot policies. arXiv preprint arXiv:2602.15922, 2026.
- [45] Zhaochong An, Fei Zhang, Menglin Jia, Duncan Frost, Zijian Zhou, Yikai Wang, Xudong Wang, Aditya Patel, Belinda Zeng, Tao Xiang, et al. Native action-prior learning from videos for world action models. arXiv preprint arXiv:2610.03391, 2026.
- [46] Qihang Zhang, Lin Li, Luyao Zhang, Shuai Yang, Yiming Luo, Shuaiting Li, Ruilin Wang, Junke Wang, Jiahao Shao, Gangwei Xu, et al. Native video-action pretraining for generalizable robot control. arXiv preprint arXiv:2607.08639, 2026.
- [47] Jacky Liang, Wenlong Huang, Fei Xia, Peng Xu, Karol Hausman, Brian Ichter, Pete Florence, and Andy Zeng. Code as policies: Language model programs for embodied control. In 2023 IEEE International Conference on Robotics and Automation (ICRA), pages 9493–9500. IEEE, 2023.
- [48] Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Danfei Xu, Jonathan Tremblay, Dieter Fox, Jesse Thomason, and Animesh Garg. Progprompt: Generating situated robot task plans using large language models. In 2023 IEEE International Conference on Robotics and Automation (ICRA), pages 11523–11530. IEEE, 2023.
- [49] Sai Vemprala, Rogerio Bonatti, Arthur Bucker, and Ashish Kapoor. Chatgpt for robotics: Design principles and model abilities. IEEE Access, 2024.
- [50] OpenAI. GPT-6 Astra system card. Technical report, OpenAI, September 2026. URL https://deploymentsafety.openai.com/gpt-6-astra.
- [51] Anthropic. Claude Fable 5.1 & Claude Mythos 5.1 system card. Technical report, Anthropic, September 2026. URL https://www.anthropic.com/claude-fable-5-1-mythos-5-1-system-card.
- [52] OpenAI. Introducing GPT-6.2 Astra and Sol, 2026. URL https://openai.com/index/introducing-gpt-6-2-astra-sol/.
- [53] Anthropic. Claude Fable 5.2 and Mythos 5.2, November 2026. URL https://www.anthropic.com/claude-fable-and-mythos-5-2.
- [54] Koray Kavukcuoglu. Introducing Gemini 4 Neon. Google Blog, November 2026. URL https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/.
- [55] Teyun Kwon, Norman Di Palo, and Edward Johns. Language models as zero-shot trajectory generators. arXiv preprint arXiv:2310.11604, 2023.
- [56] Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Li Fei-Fei, Guanya Shi, Jiajun Wu, S. Shankar Sastry, Yuke Zhu, Ken Goldberg, and Linxi Fan. CaP-X: A framework for benchmarking and improving coding agents for robot manipulation. In International Conference on Machine Learning (ICML), 2026.

---

## Page 24

### References (continued)

- [57] Wenlong Huang, Chen Wang, Ruohan Zhang, Yunzhu Li, Jiajun Wu, and Li Fei-Fei. Voxposer: Composable 3d value maps for robotic manipulation with language models. arXiv preprint arXiv:2307.05973, 2023.
- [58] Wenlong Huang, Chen Wang, Yunzhu Li, Ruohan Zhang, and Li Fei-Fei. Rekep: Spatio-temporal reasoning of relational keypoint constraints for robotic manipulation. arXiv preprint arXiv:2409.01652, 2024.
- [59] Fangchen Liu, Kuan Fang, Pieter Abbeel, and Sergey Levine. Moka: Open-vocabulary robotic manipulation through mark-based visual prompting. In First Workshop on Vision-Language Models for Navigation and Manipulation at ICRA 2024, 2024.
- [60] Michael Ahn, Anthony Brohan, Noah Brown, Yevgen Chebotar, Omar Cortes, Byron David, Chelsea Finn, Chuyuan Fu, Keerthana Gopalakrishnan, Karol Hausman, et al. Do as I can, not as I say: Grounding language in robotic affordances. arXiv preprint arXiv:2204.01691, 2022.
- [61] Lucy Xiaoyang Shi, Brian Ichter, Michael Equi, Liyiming Ke, Karl Pertsch, Quan Vuong, James Tanner, Anna Walling, Haohuan Wang, Niccolo Fusai, et al. Hi robot: Open-ended instruction following with hierarchical vision-language-action models. arXiv preprint arXiv:2502.19417, 2025.
- [62] Gemini Robotics Team. Gemini robotics 1.5: Pushing the frontier of generalist robots with advanced embodied reasoning, thinking, and motion transfer. arXiv preprint arXiv:2510.03342, 2025.
- [63] Wenbo Zhang, Kaixuan Wang, Yutao Ouyang, Xiaoyu Huang, Liyang Li, Kailun Su, Weiyang Jin, Wenhao Chai, Haotian Liang, Zhiyang Dou, et al. An unexpected robot policy: Early evaluations of gpt-6 astra on robodojo and beyond. arXiv preprint arXiv:2609.24170, 2026.
- [64] Tianyuan Yuan, Zibin Dong, Yicheng Liu, and Hang Zhao. Fast-wam: Do world action models need test-time future imagination? arXiv preprint arXiv:2603.16666, 2026.
- [65] Niket Agarwal, Arslan Ali, Jon Allen, Martin Antolini, Adeline Aubame, Alisson Azzolini, Junjie Bai, Maciej Bala, Yogesh Balaji, Josh Bapst, et al. Cosmos 3: Omnimodal world models for physical ai. arXiv preprint arXiv:2606.02800, 2026.
- [66] Perceptron. Isaac 0.5: Percepts Scale Control, 2026. URL https://pub-d90b81cad7254a1aa6b148ac18153c0c.r2.dev/isaac-0.5.pdf. Technical report.
- [67] FAR Technical Staff. Far-1: A robotics-native omni-model. arXiv preprint arXiv:2612.06623, 2026. URL https://arxiv.org/abs/2612.06623.
- [68] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837, 2022.
- [69] Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. Large language models are zero-shot reasoners. In Advances in Neural Information Processing Systems (NeurIPS), 2022.
- [70] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally can be more effective than scaling parameters for reasoning. In International Conference on Learning Representations (ICLR), 2025.
- [71] Niklas Muennighoff, Zitong Yang, Weijia Shi, Xiang Lisa Li, Li Fei-Fei, Hannaneh Hajishirzi, Luke Zettlemoyer, Percy Liang, Emmanuel Candès, and Tatsunori Hashimoto. s1: Simple test-time scaling. arXiv preprint arXiv:2501.19393, 2025.
- [72] Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed El-Kishky, Aiden Low, Alec Helyar, Aleksander Madry, Alex Beutel, Alex Carney, et al. Openai o1 system card. arXiv preprint arXiv:2412.16720, 2024.

---

## Page 25

### References (continued)

- [73] Daya Guo, Dejian Yang, Haowei Zhang, et al. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 645:633–638, 2025. doi: 10.1038/s41586-025-09422-z.
- [74] Suneel Belkhale, Tianli Ding, Ted Xiao, Pierre Sermanet, Quan Vuong, Jonathan Tompson, Yevgen Chebotar, Debidatta Dwibedi, and Dorsa Sadigh. Rt-h: Action hierarchies using language. arXiv preprint arXiv:2403.01823, 2024.
- [75] Qingqing Zhao, Yao Lu, Moo Jin Kim, Zipeng Fu, Zhuoyang Zhang, Yecheng Wu, Zhaoshuo Li, Qianli Ma, Song Han, Chelsea Finn, et al. Cot-vla: Visual chain-of-thought reasoning for vision-language-action models. Computer Vision and Pattern Recognition (CVPR), 2025.
- [76] Chi-Pin Huang, Yueh-Hua Wu, Min-Hung Chen, Yu-Chiang Frank Wang, and Fu-En Yang. ThinkAct: Vision-language-action reasoning via reinforced visual latent planning. In Advances in Neural Information Processing Systems (NeurIPS), 2025.
- [77] Marcel Torne, Andy Tang, Yuejiang Liu, and Chelsea Finn. Learning long-context diffusion policies via past-token prediction. arXiv preprint arXiv:2505.09561, 2025.
- [78] Hao Shi, Bin Xie, Yingfei Liu, Lin Sun, Fengrong Liu, Tiancai Wang, Erjin Zhou, Haoqiang Fan, Xiangyu Zhang, and Gao Huang. Memoryvla: Perceptual-cognitive memory in vision-language-action models for robotic manipulation. arXiv preprint arXiv:2508.19236, 2025.
- [79] Max Sobol Mark, Jacky Liang, Maria Attarian, Chuyuan Fu, Debidatta Dwibedi, Aviral Kumar, and Dhruv Shah. BPP: Long-context robot imitation learning by focusing on key history frames. arXiv preprint arXiv:2602.15010, 2026.
- [80] Abhinav Agarwal, Adam Wei, Taylan Kargin, Michael Zeng, Cole Becker, Arif Kerem Dayi, Pablo Parrilo, Asuman Ozdaglar, and Russ Tedrake. Training and evaluating diffusion policies with long context lengths, 2026. URL https://arxiv.org/abs/2606.16447.
- [81] Michael Zeng, Abhinav Agarwal, Ajay Bati, Brian Lee, Siddharth Ancha, and Russ Tedrake. Revisiting open-loop execution in robotics: Toward reactive, higher-performing policies. arXiv preprint arXiv:2608.15938, 2026.
- [82] Marcel Torne, Karl Pertsch, Homer Walke, Kyle Vedder, Suraj Nair, Brian Ichter, Allen Z Ren, Haohuan Wang, Jiaming Tang, Kyle Stachowicz, et al. Mem: Multi-scale embodied memory for vision language action models. arXiv preprint arXiv:2603.03596, 2026.
- [83] Yunhai Feng, Jiaming Han, Zhuoran Yang, Xiangyu Yue, Sergey Levine, and Jianlan Luo. Reflective planning: Vision-language models for multi-stage long-horizon robotic manipulation. In Conference on Robot Learning (CoRL), volume 305 of PMLR, 2025.
- [84] Wenlong Huang, Fei Xia, Ted Xiao, Harris Chan, Jacky Liang, Pete Florence, Andy Zeng, Jonathan Tompson, Igor Mordatch, Yevgen Chebotar, et al. Inner monologue: Embodied reasoning through planning with language models. In Conference on Robot Learning (CoRL), 2022.
- [85] Aviral Kumar, Anikait Singh, Frederik Ebert, Mitsuhiko Nakamoto, Yanlai Yang, Chelsea Finn, and Sergey Levine. Pre-training for robots: Offline reinforcement learning enables learning new tasks from a handful of trials. In Proceedings of Robotics: Science and Systems (RSS), 2023. doi: 10.15607/RSS.2023.XIX.019.
- [86] Yevgen Chebotar, Quan Vuong, Alex Irpan, Karol Hausman, Fei Xia, Yao Lu, Aviral Kumar, Tianhe Yu, Alexander Herzog, Karl Pertsch, Keerthana Gopalakrishnan, Julian Ibarz, Ofir Nachum, Sumedh Sontakke, Grecia Salazar, Huong T Tran, Jodilyn Peralta, Clayton Tan, Deeksha Manjunath, Jaspiar Singh, Brianna Zitkovich, Tomas Jackson, Kanishka Rao, Chelsea Finn, and Sergey Levine. Q-transformer: Scalable offline reinforcement learning via autoregressive q-functions. In Proceedings of the 7th Conference on Robot Learning (CoRL), 2023.

---

## Page 26

### References (continued)

- [87] Mitsuhiko Nakamoto, Yuexiang Zhai, Anikait Singh, Max Sobol Mark, Yi Ma, Chelsea Finn, Aviral Kumar, and Sergey Levine. Cal-ql: Calibrated offline rl pre-training for efficient online fine-tuning. In Advances in Neural Information Processing Systems (NeurIPS), volume 36, 2023. doi: 10.52202/075280-2719.
- [88] Jingyun Yang, Max Sobol Mark, Brandon Vu, Archit Sharma, Jeannette Bohg, and Chelsea Finn. Robot fine-tuning made easy: Pre-training rewards and policies for autonomous real-world reinforcement learning. In Proceedings of the 2024 IEEE International Conference on Robotics and Automation (ICRA), 2024. doi: 10.1109/ICRA57147.2024.10610421.
- [89] Konstantinos Bousmalis, Giulia Vezzani, Dushyant Rao, Coline Devin, Alex X Lee, Maria Bauza, Todor Davchev, Yuxiang Zhou, Agrim Gupta, Akhil Raju, et al. Robocat: A self-improving foundation agent for robotic manipulation. arXiv preprint arXiv:2306.11706, 2023.
- [90] Guanxing Lu, Wenkai Guo, Chubin Zhang, Yuheng Zhou, Haonan Jiang, Zifeng Gao, Yansong Tang, and Ziwei Wang. Vla-rl: Towards masterful and general robotic manipulation with scalable reinforcement learning. arXiv preprint, arXiv:2505.18719, 2025.
- [91] Haozhan Li, Yuxin Zuo, Jiale Yu, Yuhao Zhang, Zhaohui Yang, Kaiyan Zhang, Xuekai Zhu, Yuchen Zhang, Tianxing Chen, Ganqu Cui, Dehui Wang, Dingxiang Luo, Yuchen Fan, Youbang Sun, Jia Zeng, Jiangmiao Pang, Shanghang Zhang, Yu Wang, Yao Mu, Bowen Zhou, and Ning Ding. Simplevla-rl: Scaling vla training via reinforcement learning. arXiv preprint arXiv:2509.09674, 2025.
- [92] Kang Chen, Zhihao Liu, Tonghe Zhang, Zhen Guo, Si Xu, Hao Lin, Hongzhi Zang, Quanlu Zhang, Zhaofei Yu, Guoliang Fan, Tiejun Huang, Yu Wang, and Chao Yu. $\pi_{\text{rl}}$: Online rl fine-tuning for flow-based vision-language-action models. arXiv preprint, arXiv:2510.25889, 2025.
- [93] Seyed Kamyar Ghasemipour, Ayzaan Wahid, Jonathan Tompson, Pannag Sanketi, and Igor Mordatch. Self-improving embodied foundation models. arXiv preprint arXiv:2509.15155, 2025.
- [94] Andrew Wagenmaker, Mitsuhiko Nakamoto, Yunchu Zhang, Seohong Park, Waleed Yagoub, Anusha Nagabandi, Abhishek Gupta, and Sergey Levine. Steering your diffusion policy with latent space reinforcement learning. In Proceedings of the 9th Conference on Robot Learning (CoRL), 2025.
- [95] Max Sobol Mark, Tian Gao, Georgia Gabriela Sampaio, Mohan Kumar Srirama, Archit Sharma, Chelsea Finn, and Aviral Kumar. Policy-agnostic rl: Offline rl and online rl fine-tuning of any class and backbone. arXiv preprint arXiv:2412.06685, 2024.
- [96] Mitsuhiko Nakamoto, Oier Mees, Aviral Kumar, and Sergey Levine. Steering your generalists: Improving robotic foundation models via value guidance. In Conference on Robot Learning, pages 4996–5013. PMLR, 2025.
- [97] Dongchi Huang, Zhirui Fang, Tianle Zhang, Yihang Li, Lin Zhao, and Chunhe Xia. Co-rft: Efficient fine-tuning of vision-language-action models through chunked offline reinforcement learning. arXiv preprint, arXiv:2508.02219, 2025.
- [98] Michal Korniak, Marco Bagatella, Ralf Römer, Michal Nauman, Yarden As, Pranav Vignesh, Manan Agarwal, Leander Diaz-Bone, Piotr Zalewski, Mikołaj Czarnecki, Lenart Treven, Shashwat Saxena, Sreyas Venkataraman, Sarvesh Patil, Zhiyuan Zhou, Daniel Marta, Oier Mees, Nur Muhammad Mahi Shafiullah, Carmelo Sferrazza, Bhavya Sukhija, Angela P. Schoellig, Andreas Krause, Max Simchowitz, and Andrew Wagenmaker. Reinforcement learning enables scaling generalist robot policy improvement, 2026. URL https://arxiv.org/abs/2611.06905.
- [99] Aviral Kumar, Xue Bin Peng, and Sergey Levine. Reward-conditioned policies. CoRR, abs/1912.13465, 2019.

---

## Page 27

### References (continued)

- [100] Lili Chen, Kevin Lu, Aravind Rajeswaran, Kimin Lee, Aditya Grover, Michael Laskin, Pieter Abbeel, Aravind Srinivas, and Igor Mordatch. Decision transformer: Reinforcement learning via sequence modeling. In Advances in Neural Information Processing Systems (NeurIPS), volume 34, 2021.
- [101] Jakub Grudzien Kuba, Pieter Abbeel, and Sergey Levine. Advantage-conditioned diffusion: Offline rl via generalization, 2023.
- [102] Kevin Frans, Seohong Park, Pieter Abbeel, and Sergey Levine. Diffusion guidance is a controllable policy improvement operator. arXiv preprint arXiv:2505.23458, 2025.
- [103] Mingxuan Yan, Litian Gong, Dihong Huang, Zhixu Li, Tianyu Zhang, Wenqian Zhang, Hefeifei Jiang, Peihao Li, Jian Zhang, Mengfei Zhao, et al. What matters in quality-aware vla pretraining: A benchmark and empirical study. arXiv preprint arXiv:2610.18869, 2026.
- [104] Rushuai Yang, Zhiyuan Feng, Tianxiang Zhang, Kaixin Wang, Chuheng Zhang, Li Zhao, Xiu Su, Yi Chen, and Jiang Bian. Discover, learn, and reinforce: Scaling vision-language-action pretraining with diverse rl-generated trajectories, 2025. URL https://arxiv.org/abs/2511.19528.
- [105] Tinghao Yi, Quantao Yang, and Enhong Chen. Actionx: pre-training action experts with reinforcement learning for vision-language action models. Frontiers in Neurorobotics, 2026.
- [106] Yi Wang, Xinchen Li, Pengwei Xie, Pu Yang, Buqing Nie, Yunuo Cai, Qinglin Zhang, Chendi Qu, Jeffrey Wu, Jianheng Song, Xinlin Ren, Jingshun Huang, Mingjie Pan, Siyuan Feng, Zhi Chen, and Jianlan Luo. Learning while deploying: Fleet-scale reinforcement learning for generalist robot policies, 2026. URL https://arxiv.org/abs/2605.00416.
- [107] An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao, Chengen Huang, Chenxu Lv, et al. Qwen3 technical report. arXiv preprint arXiv:2505.09388, 2025.
- [108] Weixin Liang, Lili Yu, Liang Luo, Srinivasan Iyer, Ning Dong, Chunting Zhou, Gargi Ghosh, Mike Lewis, Wen-tau Yih, Luke Zettlemoyer, et al. Mixture-of-transformers: A sparse and scalable architecture for multi-modal foundation models. arXiv preprint arXiv:2411.04996, 2024.
- [109] Xiaohua Zhai, Alexander Kolesnikov, Neil Houlsby, and Lucas Beyer. Scaling vision transformers. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 12104–12113, 2022.
- [110] Mostafa Dehghani, Basil Mustafa, Josip Djolonga, Jonathan Heek, Matthias Minderer, Mathilde Caron, Andreas Steiner, Joan Puigcerver, Robert Geirhos, Ibrahim Alabdulmohsin, Avital Oliver, Piotr Padlewski, Alexey Gritsenko, Mario Lučić, and Neil Houlsby. Patch n’ pack: Navit, a vision transformer for any aspect ratio and resolution, 2023. URL https://arxiv.org/abs/2307.06304.
- [111] Jiahui Yu, Zirui Wang, Vijay Vasudevan, Legg Yeung, Mojtaba Seyedhosseini, and Yonghui Wu. Coca: Contrastive captioners are image-text foundation models, 2022. URL https://arxiv.org/abs/2205.01917.
- [112] Yuvan Sharma, Dantong Niu, Anirudh Pai, Zekai Wang, Zhuoyang Liu, Baifeng Shi, Stefano Saravalle, Boning Shao, Ruijie Zheng, Jing Wang, Konstantinos Kallidromitis, Yusuke Kato, Fabio Galasso, Yuke Zhu, Danfei Xu, Linxi Jim Fan, Jitendra Malik, Trevor Darrell, and Roei Herzig. Contrastive action-image pre-training for visuomotor control. arXiv preprint arXiv:2606.17256, 2026. URL https://arxiv.org/abs/2606.17256.
- [113] Guangxuan Xiao, Yuandong Tian, Beidi Chen, Song Han, and Mike Lewis. Efficient streaming language models with attention sinks, 2024. URL https://arxiv.org/abs/2309.17453.
- [114] Zichuan Fu, Wentao Song, Yejing Wang, Xian Wu, Yefeng Zheng, Yingying Zhang, Derong Xu, Xuetao Wei, Tong Xu, and Xiangyu Zhao. Sliding window attention training for efficient large language models, 2025. URL https://arxiv.org/abs/2502.18845.

---

## Page 28

### References (continued)

- [115] Team Wan, Ang Wang, Baole Ai, Bin Wen, Chaojie Mao, Chen-Wei Xie, Di Chen, Feiwu Yu, Haiming Zhao, Jianxiao Yang, et al. Wan: Open and advanced large-scale video generative models. arXiv preprint arXiv:2503.20314, 2025.
- [116] Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matthew Le. Flow matching for generative modeling. In The Eleventh International Conference on Learning Representations, 2023. URL https://openreview.net/forum?id=PqvMRDCJT9t.
- [117] Moo Jin Kim, Yihuai Gao, Tsung-Yi Lin, Yen-Chen Lin, Yunhao Ge, Grace Lam, Percy Liang, Shuran Song, Ming-Yu Liu, Chelsea Finn, et al. Cosmos policy: Fine-tuning video models for visuomotor control and planning. arXiv preprint arXiv:2601.16163, 2026.
- [118] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze Xie, Zhongdao Wang, James Kwok, Ping Luo, Huchuan Lu, and Zhenguo Li. Pixart-\alpha: Fast training of diffusion transformer for photorealistic text-to-image synthesis. In International conference on learning representations, volume 2024, pages 57611–57640, 2024.
- [119] J Su, Y Lu, S Pan, A Murtadha, B Wen, and Y Liu Roformer. Enhanced transformer with rotary position embedding., 2021. DOI: https://doi. org/10.1016/j. neucom, 2023.
- [120] Hila Chefer, Patrick Esser, Dominik Lorenz, Dustin Podell, Vikash Raja, Vinh Tong, Antonio Torralba, and Robin Rombach. Self-supervised flow matching for scalable multi-modal synthesis. arXiv preprint arXiv:2603.06507, 2026.
- [121] Jian Chen, Yesheng Liang, and Zhijian Liu. Dflash: Block diffusion for flash speculative decoding. arXiv preprint arXiv:2602.06036, 2026.
- [122] Robocurve. Inspect robots: The open-source evaluation framework for physical ai, 2026. URL https://github.com/robocurve/inspect-robots.
- [123] Qwen Team. Qwen3.6-27B: Flagship-level coding in a 27B dense model, April 2026. URL https://qwen.ai/blog?id=qwen3.6-27b.
- [124] Qwen Team. Qwen3.5: Towards native multimodal agents, February 2026. URL https://qwen.ai/blog?id=qwen3.5.
- [125] Dayu Xia, Yue Shi, Yao Mu, Huiting Ji, Chaofan Ma, Yingjie Zhou, Jiezhang Cao, Hua Chen, Yang Liu, and Guangtao Zhai. Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation. arXiv preprint arXiv:2606.13040, 2026.
- [126] Hao Li, Zi-han Ding, Shuai Yang, Yilun Chen, Yang Tian, Xiaolin Hu, Tai Wang, Dahua Lin, Feng Zhao, Si Liu, et al. Robointer: A holistic intermediate representation suite towards robotic manipulation. In International Conference on Learning Representations, volume 2026, pages 113314–113381, 2026.
- [127] Zewei Ye, Weifeng Lu, Minghao Ye, Tao Lin, Shuo Yang, Junchi Yan, and Bo Zhao. RoboFAC: A Comprehensive Framework for Robotic Failure Analysis and Correction. arXiv preprint arXiv:2505.12224, 2025.
- [128] Lu Qiu, Yi Chen, Yuying Ge, Yixiao Ge, Ying Shan, and Xihui Liu. EgoPlan-Bench2: A Benchmark for Multimodal Large Language Model Planning in Real-World Scenarios. arXiv preprint arXiv:2412.04447, 2024.
- [129] Gueter Josmy Faure, Min-Hung Chen, Jia-Fong Yeh, Hung-Ting Su, and Winston H. Hsu. FineBench: Benchmarking and Enhancing Vision-Language Models for Fine-grained Human Activity Understanding. arXiv preprint arXiv:2605.19846, 2026.
- [130] Jihan Yang, Shusheng Yang, Anjali W Gupta, Rilyn Han, Li Fei-Fei, and Saining Xie. Thinking in space: How multimodal large language models see, remember, and recall spaces. In 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages 10632–10643. IEEE, 2025.

---

## Page 29

### References (continued)

- [131] Chan Hee Song, Valts Blukis, Jonathan Tremblay, Stephen Tyree, Yu Su, and Stan Birchfield. Robospatial: Teaching spatial understanding to 2d and 3d vision-language models for robotics. In 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages 15768–15780. IEEE, 2025.
- [132] Shengbang Tong, Ellis Brown, Penghao Wu, Sanghyun Woo, Manoj Middepogu, Sai Charitha Akula, Jihan Yang, Shusheng Yang, Adithya Iyer, Xichen Pan, Ziteng Wang, Rob Fergus, Yann LeCun, and Saining Xie. Cambrian-1: A Fully Open, Vision-Centric Exploration of Multimodal LLMs. arXiv preprint arXiv:2406.16860, 2024.
- [133] Mengfei Du, Binhao Wu, Zejun Li, Xuanjing Huang, and Zhongyu Wei. EmbSpatial-Bench: Benchmarking Spatial Understanding for Embodied Tasks with Large Vision-Language Models. arXiv preprint arXiv:2406.05756, 2024.
- [134] Arijit Ray, Jiafei Duan, Ellis Brown, Reuben Tan, Dina Bashkirova, Rose Hendrix, Kiana Ehsani, Aniruddha Kembhavi, Bryan A. Plummer, Ranjay Krishna, Kuo-Hao Zeng, and Kate Saenko. SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models. arXiv preprint arXiv:2412.07755, 2024.
- [135] Yifu Yuan, Haiqin Cui, Yibin Chen, Zibin Dong, Fei Ni, Longxin Kou, Jinyi Liu, Pengyi Li, Yan Zheng, and Jianye Hao. From seeing to doing: Bridging reasoning and decision for robotic manipulation. In International Conference on Learning Representations, volume 2026, pages 129927–129960, 2026.
- [136] Wentao Yuan, Jiafei Duan, Valts Blukis, Wilbert Pumacay, Ranjay Krishna, Adithyavairavan Murali, Arsalan Mousavian, and Dieter Fox. RoboPoint: A Vision-Language Model for Spatial Affordance Prediction for Robotics. arXiv preprint arXiv:2406.10721, 2024.
- [137] Chao Xu, Yixin Chen, He Wang, Song-Chun Zhu, Yixin Zhu, and Siyuan Huang. PartAfford: Part-level Affordance Discovery from 3D Objects. arXiv preprint arXiv:2202.13519, 2022.
- [138] Haotian Xue, Yunhao Ge, Yu Zeng, Zhaoshuo Li, Ming-Yu Liu, Yongxin Chen, and Jiaojiao Fan. Point-It-Out: Benchmarking Embodied Reasoning for Vision Language Models in Multi-Stage Visual Grounding. arXiv preprint arXiv:2509.25794, 2025.
- [139] Enshen Zhou, Jingkun An, Cheng Chi, Yi Han, Shanyu Rong, Chi Zhang, Pengwei Wang, Zhongyuan Wang, Tiejun Huang, Lu Sheng, and Shanghang Zhang. RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics. arXiv preprint arXiv:2506.04308, 2025.
- [140] Yuhao Lu, Yixuan Fan, Beixing Deng, Fangfu Liu, Yali Li, and Shengjin Wang. VL-Grasp: a 6-Dof Interactive Grasp Policy for Language-Oriented Objects in Cluttered Indoor Scenes. arXiv preprint arXiv:2308.00640, 2023.
- [141] Long Cheng, Jiafei Duan, Yi Ru Wang, Haoquan Fang, Boyang Li, Yushan Huang, Elvis Wang, Ainaz Eftekhar, Jason Lee, Wentao Yuan, Rose Hendrix, Noah A. Smith, Fei Xia, Dieter Fox, and Ranjay Krishna. PointArena: Probing Multimodal Grounding Through Language-Guided Pointing. arXiv preprint arXiv:2505.09990, 2025.
- [142] Yipu Wang, Yuheng Ji, Yuyang Liu, Enshen Zhou, Ziqiang Yang, Yuxuan Tian, Ziheng Qin, Yue Liu, Huajie Tan, Cheng Chi, Zhiyuan Ma, Daniel Dajun Zeng, and Xiaolong Zheng. Towards Cross-View Point Correspondence in Vision-Language Models. arXiv preprint arXiv:2512.04686, 2025.
- [143] Qineng Wang, Baiqiao Yin, Pingyue Zhang, Jianshu Zhang, Kangrui Wang, Zihan Wang, Jieyu Zhang, Keshigeyan Chandrasegaran, Han Liu, Ranjay Krishna, Saining Xie, Jiajun Wu, Li Fei-Fei, and Manling Li. MindCube: Spatial Mental Modeling from Limited Views. arXiv preprint arXiv:2506.21458, 2025.

---

## Page 30

### References (continued)

- [144] Dingming Li, Hongxing Li, Zixuan Wang, Yuchen Yan, Hang Zhang, Siqi Chen, Guiyang Hou, Shengpei Jiang, Wenqi Zhang, Yongliang Shen, Weiming Lu, and Yueting Zhuang. ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models. arXiv preprint arXiv:2505.21500, 2025.
- [145] Xingyu Fu, Yushi Hu, Bangzheng Li, Yu Feng, Haoyu Wang, Xudong Lin, Dan Roth, Noah A. Smith, Wei-Chiu Ma, and Ranjay Krishna. BLINK: Multimodal Large Language Models Can See but Not Perceive. arXiv preprint arXiv:2404.12390, 2024.
- [146] Wufei Ma, Haoyu Chen, Guofeng Zhang, Yu-Cheng Chou, Jieneng Chen, Celso M de Melo, and Alan Yuille. 3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark. arXiv preprint arXiv:2412.07825, 2024.
- [147] Sihan Yang, Runsen Xu, Yiman Xie, Sizhe Yang, Mo Li, Jingli Lin, Chenming Zhu, Xiaochen Chen, Haodong Duan, Xiangyu Yue, Dahua Lin, Tai Wang, and Jiangmiao Pang. MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence. arXiv preprint arXiv:2505.23764, 2025.
- [148] Hong Yang and Basura Fernando. ERQA-Plus: A Diagnostic Benchmark for Reasoning in Embodied AI. arXiv preprint arXiv:2606.17639, 2026.
- [149] Baoxiong Jia, Ting Lei, Song-Chun Zhu, and Siyuan Huang. EgoTaskQA: Understanding Human Tasks in Egocentric Videos. arXiv preprint arXiv:2210.03929, 2022.
- [150] Gemini Robotics Team. Gemini Robotics: Bringing AI into the Physical World. arXiv preprint arXiv:2503.20020, 2025.
- [151] Fengzhe Zhou, Jiannan Huang, Jialuo Li, Deva Ramanan, and Humphrey Shi. PAI-Bench: A Comprehensive Benchmark For Physical AI. arXiv preprint arXiv:2512.01989, 2025.
- [152] Xintong Hu, Xuhong Huang, Jinyu Zhang, Yutong Yao, Yuchong Sun, Qiuyue Wang, Mingsheng Li, Sicheng Xie, Yitao Liu, Junhao Chen, Yixuan Chen, Yingming Zheng, Shuai Bai, and Tao Yu. FineVLA: Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies. arXiv preprint arXiv:2605.27284, 2026.
- [153] Yi Liu, Sukai Wang, Dafeng Wei, Xiaowei Cai, Linqing Zhong, Jiange Yang, Guanghui Ren, Jinyu Zhang, Maoqing Yao, Chuankang Li, Xindong He, Liliang Chen, and Jianlan Luo. Unified Embodied VLM Reasoning with Robotic Action via Autoregressive Discretized Pre-training. arXiv preprint arXiv:2512.24125, 2025.
- [154] Yulin Luo, Chun-Kai Fan, Menghang Dong, Jiayu Shi, Xiangju Mi, Mengdi Zhao, Bo-Wen Zhang, Cheng Chi, Jiaming Liu, Gaole Dai, Rongyu Zhang, Ruichuan An, Kun Wu, Zhengping Che, Shaoxuan Xie, Guocai Yao, Zhongxia Zhao, Pengwei Wang, Guang Liu, Zhongyuan Wang, Tiejun Huang, and Shanghang Zhang. Robobench: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models as Embodied Brain. arXiv preprint arXiv:2510.17801, 2025.
- [155] Liang Chen, Yichi Zhang, Shuhuai Ren, Haozhe Zhao, Zefan Cai, Yuchi Wang, Peiyi Wang, Xiangdi Meng, Tianyu Liu, and Baobao Chang. PCA-Bench: Evaluating Multimodal Large Language Models in Perception-Cognition-Action Chain. arXiv preprint arXiv:2402.15527, 2024.
- [156] Yifan Li, Yifan Du, Kun Zhou, Jinpeng Wang, Wayne Xin Zhao, and Ji-Rong Wen. Evaluating Object Hallucination in Large Vision-Language Models. arXiv preprint arXiv:2305.10355, 2023.
- [157] Baiqi Li, Kangyi Zhao, Ce Zhang, Chancharik Mitra, Jean de Dieu Nyandwi, and Gedas Bertasius. TimeBlind: A Spatio-Temporal Compositionality Benchmark for Video LLMs. arXiv preprint arXiv:2602.00288, 2026.

---

## Page 31

### References (continued)

- [158] Tianrui Guan, Fuxiao Liu, Xiyang Wu, Ruiqi Xian, Zongxia Li, Xiaoyu Liu, Xijun Wang, Lichang Chen, Furong Huang, Yaser Yacoob, Dinesh Manocha, and Tianyi Zhou. HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models. arXiv preprint arXiv:2310.14566, 2023.
- [159] Ling Fu, Zhebin Kuang, Jiajun Song, Mingxin Huang, Biao Yang, Yuzhe Li, Linghao Zhu, Qidi Luo, Xinyu Wang, Hao Lu, et al. Ocrbench v2: An improved benchmark for evaluating large multimodal models on visual text localization and reasoning. Advances in Neural Information Processing Systems, 38, 2026.
- [160] Chaoyou Fu, Yuhan Dai, Yongdong Luo, Lei Li, Shuhuai Ren, Renrui Zhang, Zihan Wang, Chenyu Zhou, Yunhang Shen, Mengdan Zhang, Peixian Chen, Yanwei Li, Shaohui Lin, Sirui Zhao, Ke Li, Tong Xu, Xiawu Zheng, Enhong Chen, Caifeng Shan, Ran He, and Xing Sun. Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis. arXiv preprint arXiv:2405.21075, 2024.
- [161] Xiang Yue, Tianyu Zheng, Yuansheng Ni, Yubo Wang, Kai Zhang, Shengbang Tong, Yuxuan Sun, Botao Yu, Ge Zhang, Huan Sun, Yu Su, Wenhu Chen, and Graham Neubig. MMMU-Pro: A More Robust Multi-discipline Multimodal Understanding Benchmark. arXiv preprint arXiv:2409.02813, 2024.
- [162] Olga Russakovsky, Jia Deng, Hao Su, Jonathan Krause, Sanjeev Satheesh, Sean Ma, Zhiheng Huang, Andrej Karpathy, Aditya Khosla, Michael Bernstein, Alexander C. Berg, and Li Fei-Fei. ImageNet Large Scale Visual Recognition Challenge. International Journal of Computer Vision, 115(3):211–252, 2015. doi: 10.1007/s11263-015-0816-y. URL https://doi.org/10.1007/s11263-015-0816-y.
- [163] Raghav Goyal, Samira Ebrahimi Kahou, Vincent Michalski, Joanna Materzyńska, Susanne Westphal, Heuna Kim, Valentin Haenel, Ingo Freund, Peter Yianilos, Moritz Mueller-Freitag, Florian Hoppe, Christian Thurau, Ingo Bax, and Roland Memisevic. The “something something” video database for learning and evaluating visual common sense. In Proceedings of the IEEE International Conference on Computer Vision (ICCV), pages 5843–5851, 2017. doi: 10.1109/ICCV.2017.622. URL https://doi.org/10.1109/ICCV.2017.622.
- [164] Wufei Ma, Guofeng Zhang, Qihao Liu, Guanning Zeng, Adam Kortylewski, Yaoyao Liu, and Alan Yuille. ImageNet3D: Towards general-purpose object-level 3D understanding. In Advances in Neural Information Processing Systems, volume 37, pages 96127–96149, 2024. doi: 10.52202/079017-3046. URL https://doi.org/10.52202/079017-3046.
- [165] Bolei Zhou, Hang Zhao, Xavier Puig, Sanja Fidler, Adela Barriuso, and Antonio Torralba. Scene parsing through ADE20K dataset. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), pages 5122–5130, 2017. doi: 10.1109/CVPR.2017.544. URL https://doi.org/10.1109/CVPR.2017.544.
- [166] Nathan Silberman, Derek Hoiem, Pushmeet Kohli, and Rob Fergus. Indoor segmentation and support inference from RGBD images. In Computer Vision – ECCV 2012, volume 7576 of Lecture Notes in Computer Science, pages 746–760. Springer, 2012. doi: 10.1007/978-3-642-33715-4_54. URL https://doi.org/10.1007/978-3-642-33715-4_54.
- [167] Yash Goyal, Tejas Khot, Douglas Summers-Stay, Dhruv Batra, and Devi Parikh. Making the V in VQA matter: Elevating the role of image understanding in visual question answering. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), pages 6325–6334, 2017. doi: 10.1109/CVPR.2017.670. URL https://doi.org/10.1109/CVPR.2017.670.
- [168] Juhong Min, Jongmin Lee, Jean Ponce, and Minsu Cho. Hyperpixel flow: Semantic correspondence with multi-layer neural features. In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV), pages 3394–3403, 2019. doi: 10.1109/ICCV.2019.00349. URL https://doi.org/10.1109/ICCV.2019.00349.

---

## Page 32

### References (continued)

- [169] Anh Nguyen, Dimitrios Kanoulas, Darwin G. Caldwell, and Nikos G. Tsagarakis. Object-based affordances detection with convolutional neural networks and dense conditional random fields. In Proceedings of the IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), pages 5908–5915, 2017. doi: 10.1109/IROS.2017.8206484. URL https://doi.org/10.1109/IROS.2017.8206484.
- [170] Austin Myers, Ching L Teo, Cornelia Fermüller, and Yiannis Aloimonos. Affordance detection of tool parts from geometric features. In 2015 IEEE international conference on robotics and automation (ICRA), pages 1374–1381. IEEE, 2015.
- [171] Bin Tan, Changjiang Sun, Xiage Qin, Hanat Adai, Zelin Fu, Tianxiang Zhou, Han Zhang, Yinghao Xu, Xing Zhu, Yujun Shen, and Nan Xue. Masked depth modeling for spatial perception. In Computer Vision – ECCV 2026, volume 17009 of Lecture Notes in Computer Science, pages 453–470. Springer, 2026. doi: 10.1007/978-3-032-37035-8_25. URL https://doi.org/10.1007/978-3-032-37035-8_25.
- [172] Mel Vecerik, Carl Doersch, Yi Yang, Todor Davchev, Yusuf Aytar, Guangyao Zhou, Raia Hadsell, Lourdes Agapito, and Jon Scholz. Robotap: Tracking arbitrary points for few-shot visual imitation. In 2024 IEEE International Conference on Robotics and Automation (ICRA), pages 5397–5403. IEEE, 2024.
- [173] Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui Chen, Zesen Cheng, Lianghao Deng, Wei Ding, Chang Gao, Chunjiang Ge, et al. Qwen3-vl technical report. arXiv preprint arXiv:2511.21631, 2025.
- [174] Michael Tschannen, Alexey Gritsenko, Xiao Wang, Muhammad Ferjad Naeem, Ibrahim Alabdulmohsin, Nikhil Parthasarathy, Talfan Evans, Lucas Beyer, Ye Xia, Basil Mustafa, Olivier Hénaff, Jeremiah Harmsen, Andreas Steiner, and Xiaohua Zhai. SigLIP 2: Multilingual vision-language encoders with improved semantic understanding, localization, and dense features. arXiv preprint arXiv:2502.14786, 2025. URL https://arxiv.org/abs/2502.14786.
- [175] DeepCybo Team, Yu Bin, Haipeng Cao, Zheng Chang, Kai Chen, Youning Chen, Kailin Deng, Yichao Du, Xiaotong Fu, Haoyang Ge, Yunlong Guo, Chenliu Hao, Jiyan He, Xuguo He, Yakun Hou, Kai Hu, Cong Huang, Tuopusen Huang, Yu Huang, Hong Li, Peize Li, Shijie Lian, Xiaopeng Lin, Yun Lin, Haibao Liu, Haochen Liu, Qiuzhi Liu, Shengcai Liu, Zhiqiang Liu, Tao Luo, Peng Ren, Shuo Ren, Chaoyi Ruan, Zhaolong Shen, Yukun Shi, Qiyuan Su, Yuxuan Tian, Yining Wang, Changti Wu, Hao Wu, Xueyin Xu, Ruoqi Yang, Zhaoyang Yang, Hang Yuan, Zhaoyang Zeng, Hanwen Zhang, Ruimeng Zhang, Yao Zhang, Yibo Zhang, Yuxiang Zhang, Zhirui Zhang, Ziyi Zhang, Zubin Zheng, and Zishen Zhuang. PhysBrain 1.5: From Vision-Language Models to Physical Foundation Models, 2026. URL https://arxiv.org/abs/2609.14973.
- [176] Yifu Yuan, Yaoting Huang, Xianze Yao, Yutong Li, Shuoheng Zhang, Linqi Han, Pengyi Li, Jiangeng Sun, Wenting Jia, Zhao Zhang, Yuhao Liu, Ruihao Liao, Yucheng Hu, Qiyu Wu, Yuxiao Li, Zibin Dong, Fei Ni, Yan Zheng, Shuyang Gu, Yi Ma, Hongyao Tang, Han Hu, and Jianye Hao. Embodied-R1.5: Evolving Physical Intelligence via Embodied Foundation Models, 2026. URL https://arxiv.org/abs/2606.11324.
- [177] Xiaoshuai Hao, Lei Zhou, Zhijian Huang, Zhiwen Hou, Yingbo Tang, Lingfeng Zhang, Guang Li, Zheng Lu, Shuhuai Ren, Xianhui Meng, et al. Mimo-embodied: X-embodied foundation model technical report. arXiv preprint arXiv:2511.16518, 2025.
- [178] Johan Bjorck, Zhiqi Li, Yunze Man, Jing Wang, An-Chieh Cheng, Sifei Liu, Shihao Wang, Zhiding Yu, Abhishek Badki, Stan Birchfield, Valts Blukis, Yevgen Chebotar, Siyi Chen, Sicong Leng, Yu-Cheng Chou, Tianli Ding, Boyi Li, Zhengyi Luo, Hang Su, Jonathan Tremblay, Tingwu Wang, Bowen Wen, Jimmy Wu, Xianghui Xie, Hanrong Ye, Hongxu Yin, K. R. Zentner, Liangyan Gui, Yu-Xiong Wang, Yuke Zhu, Linxi "Jim" Fan, and Jan Kautz. Vesta: A Generalist Embodied Reasoning Model, 2026. URL https://arxiv.org/abs/2606.20905.

---

## Page 33

### References (continued)

- [179] Kehan Li, Bohan Hou, Minghao Zhu, Tianyi Zhang, Zesen Cheng, Zhikai Wang, Sicong Leng, Xin Li, Xiao Lin, Biying Yao, Minghua Zeng, Jiangpin Liu, Ronghao Dang, Jiayan Guo, Siteng Huang, Haoyu Zhao, Heng Ping, Yaxi Zhao, Tong Zhao, Kexiang Wang, Tong Lu, Shengke Xue, Jiahao Tang, Yulei Wang, Zejing Wang, Jianwei Gao, Shijian Lu, Chengju Liu, Jianfei Yang, Mingxiu Chen, and Deli Zhao. RynnBrain 1.1: Towards More Capable and Generalizable Embodied Foundation Model, 2026. URL https://arxiv.org/abs/2607.17977.
- [180] Brain Team, Ziyang Gong, Haoming Gu, Zehang Luo, Tianyi Zhang, Tao Tao, Yixiao Chi, Zhe Liu, Lingsi Zhu, Jingyuan Liu, Anke Tang, Songze Li, Yilun Kong, Ningjing Liu, Tianyu Zhu, Yunpeng Qing, Shuang Luo, Xiang Liu, Shi Fu, Dawei Nie, Sixiang Liu, Zhexi Wen, Feng Pan, Xiaofeng Wang, Zhi Hou, Chunxiao Liu, Xue Yang, Junchi Yan, Hengshuang Zhao, Dacheng Tao, and Xiaogang Wang. ACE-Brain-0.5: A Unified Embodied Foundational Model for Physical Agentic AI, 2026. URL https://arxiv.org/abs/2607.04426.
- [181] Huajie Tan, Enshen Zhou, Zhiyu Li, Yijie Xu, Yuheng Ji, Xiansheng Chen, Cheng Chi, Pengwei Wang, Huizhu Jia, Yulong Ao, Mingyu Cao, Sixiang Chen, Zhe Li, Mengzhen Liu, Zixiao Wang, Shanyu Rong, Yaoxu Lyu, Zhongxia Zhao, Peterson Co, Yibo Li, Yi Han, Shaoxuan Xie, Guocai Yao, Songjing Wang, Leiduo Zhang, Xi Yang, Yance Jiao, Donghai Shi, Kunchang Xie, Shaokai Nie, Chunlei Men, Yonghua Lin, Zhongyuan Wang, Tiejun Huang, and Shanghang Zhang. RoboBrain 2.5: Depth in Sight, Time in Mind, 2026. URL https://arxiv.org/abs/2601.14352.
- [182] Zhongang Cai, Ruisi Wang, Chenyang Gu, Fanyi Pu, Junxiang Xu, Yubo Wang, Wanqi Yin, Zhitao Yang, Chen Wei, Tongxi Zhou, et al. Scaling spatial intelligence with multimodal foundation models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 7879–7890, 2026.
- [183] SenseTime. SenseNova-SI-1.5-InternVL3-8B. Hugging Face model card, 2026. URL https://huggingface.co/sensenova/SenseNova-SI-1.5-InternVL3-8B.
- [184] Yuxiang Xie, Qi Lv, Jianming Xing, Zijian Hong, Xiang Deng, Weili Guan, and Liqiang Nie. Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning, 2026. URL https://arxiv.org/abs/2606.31645.
- [185] Ziyi Wang, Xumin Yu, Yongming Rao, Yonggen Ling, Yunheng Li, Oran Wang, Mingqi Gao, Yuchen Zhou, Yves Liang, Zuyan Liu, Yani Zhang, Rui Huang, Xiaoran Xu, Bowen Yuan, Yifu Yuan, Xu Tan, He Zhang, Yufei Huang, Shenghao Zhang, Hongsheng Wu, Han Hu, and Zhengyou Zhang. Hy-Embodied-VLM-1.0: Efficient Physical-World Agents, 2026. URL https://arxiv.org/abs/2607.12894.
- [186] Ying Chen, Weizhen Li, Zhe Hu, Zhenjiang Li, Rui Jiang, Zhifeng Gu, Lihuang Fang, Jiangping Liu, Lei Yi, and Jie Chen. Capek 0.5: An Execution-Centric Vision-Language Model for Embodied Intelligence, 2026. URL https://arxiv.org/abs/2608.06756.
- [187] Foundation Model Team, Li Auto Inc. ME-VLM: A Unified VLM for Embodied Cognition and Agent Coordination, 2026. URL https://arxiv.org/abs/2609.24526.

---

> **Note on Appendices:** This 33-page technical report contains **no appendices**. Main text spans Pages 1–19, Contributors & Acknowledgements span Pages 19–20, and References `[1]`–`[187]` span Pages 20–33.
