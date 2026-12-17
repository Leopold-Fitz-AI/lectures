# π₁: Expanding the Horizon of Physical Autonomy — Complete Blog Extraction

> **Purpose**: Faithful, exhaustive extraction of Physical Intelligence's official $\pi_1$ blog post (`https://www.pi.website/blog/pi1`) for use as a primary reference by $\pi_1$ Tutor module authors, complementing `pi1.pdf`.
>
> **Provenance & Extraction Fidelity**: Extracted 100% from a full SingleFile HTML snapshot saved directly from `https://www.pi.website/blog/pi1` on `2026-12-17 15:48:31 GMT+0800` (local source: `/Users/leopoldfitz/Downloads/π1： Expanding the Horizon of Physical Autonomy (17_12_2026 3：48：31 PM).html`, 2.77 MB). All prose, headings, anchors, links, WebVTT launch-film subtitles, interactive chart coordinates/bar heights/error bars, and poster frames present in the snapshot were parsed directly without guessing. Any collapsed/unmounted interactive tabs or video-only assets are explicitly marked in [Section 11: Snapshot Coverage & Inaccessible / Dynamic Assets](#11-snapshot-coverage--inaccessible--dynamic-assets).

---

## 0. Page Metadata & Citable Section Anchors

| Field | Exact Value |
|---|---|
| **Exact Page Title** | `π1: Expanding the Horizon of Physical Autonomy` |
| **Organization** | Physical Intelligence ($\pi$) |
| **Publication Date** | `December 16, 2026` (`datePublished` / `dateModified`: `2026-12-16`) |
| **Canonical URL** | `https://www.pi.website/blog/pi1` |
| **JSON-LD / OG URL** | `https://physicalintelligence.company/blog/pi1` |
| **OG / Twitter Subtitle** | `Action-native pre-training for long-horizon reasoning and dexterous control.` |
| **Meta Description** | `Physical Intelligence is bringing general-purpose AI into the physical world.` |
| **Linked Technical Paper** | `https://www.pi.website/download/pi1.pdf` (`π1.pdf`) |
| **Contact Email** | `research@physicalintelligence.company` |

### Exact Section Headings & Citable URLs (from page `<nav aria-label="Table of contents">`)

| # | Exact Section Heading | HTML Anchor ID | Direct Citable URL |
|---|---|---|---|
| 1 | Introduction | `pi1-introduction` | `https://www.pi.website/blog/pi1#pi1-introduction` |
| 2 | $\pi_1$: an architecture for general long-horizon control | `-an-architecture-for-general-long-horizon-control` | `https://www.pi.website/blog/pi1#-an-architecture-for-general-long-horizon-control` |
| 3 | How the physical task horizon grows over time | `how-the-physical-task-horizon-grows-over-time` | `https://www.pi.website/blog/pi1#how-the-physical-task-horizon-grows-over-time` |
| 4 | Enabling robots to tackle practical long horizon tasks | `enabling-robots-to-tackle-practical-long-horizon-tasks` | `https://www.pi.website/blog/pi1#enabling-robots-to-tackle-practical-long-horizon-tasks` |
| 5 | The vision-language capabilities of $\pi_1$ | `the-vision-language-capabilities-of-` | `https://www.pi.website/blog/pi1#the-vision-language-capabilities-of-` |
| 6 | Zero-shot generalization over robot embodiments | `zero-shot-generalization-over-robot-embodiments` | `https://www.pi.website/blog/pi1#zero-shot-generalization-over-robot-embodiments` |
| 7 | The future of general-purpose robot foundation models | `the-future-of-general-purpose-robot-foundation-models` | `https://www.pi.website/blog/pi1#the-future-of-general-purpose-robot-foundation-models` |

Additional interactive widget anchors in the DOM:
- `#pi1-article` — main article container
- `#pi1-challenge-tasks` — challenge task video switcher (in Introduction)
- `#pi1-ablations` — interactive 4-question ablation explorer (in Architecture)
- `#pi1-example-videos` — 13-task procedural-prompt example carousel (in Physical Task Horizon)

---

## 1. Launch Film: `π1 film` (Verbatim WebVTT Transcript)

- **Element**: `<video aria-label="π1 film">`, duration `3:21`, default quality label `Auto (1440p)`, poster dimensions `2560×1440`
- **Video Asset URL**: `https://website.pi-asset.com/pi-1/release/compressed-v1/pi1_main_compressed.mp4`
- **Visual inspection note**: The video stream itself is external (video-only), but the complete English closed-caption track (`<track kind="captions" srclang="en" label="English">`) was embedded as base64 WebVTT and decoded verbatim below:

> **`00:00.250–00:12.400`**: Today, we're introducing Pi-1. A new model that lets robots complete entire tasks like cooking a dish, dialing in espresso, and assembling electrical wiring.
>
> **`00:13.200–00:28.550`**: Existing models can only follow open-ended instructions for short, simple tasks — Pi-1 changes that. We've now enabled robots to follow complex, open-ended prompts to accomplish entire tasks from start to finish.
>
> **`00:29.450–00:47.950`**: Here, I've prompted the robot to put away the groceries, including where I want things to go. Pi-1 can precisely follow much more detailed prompts and apply them in new and complex situations. The robot wasn't explicitly trained for this prompt, and it has never seen this kitchen or these specific items before.
>
> **`00:48.550–01:11.050`**: Now, let's take this a step further and ask the robot to follow a new recipe to cook a dish using those groceries. To prepare the new recipe, the robot has to carry out dozens of steps. And as tasks get longer and more open-ended, there are more opportunities for failure. The robot needs to reason through unexpected situations and recover from mistakes without a person stepping in.
>
> **`01:12.450–01:41.950`**: By integrating reasoning and action, Pi-1 can do significantly longer tasks with greater generality. To test this, we measure the length of tasks the robot can complete across a wide range of prompts in diverse, unseen environments. We call this the physical task horizon. Compared to our previous models, Pi-1 can do tasks that are more than 10 times longer. For instance, this cooking task would take us around 20 minutes if we controlled the robot to do it.
>
> **`01:42.200–02:22.200`**: Pi-1 can also complete precise tasks independently, like assembling a wire harness used for connecting electronics. Here, I asked the robot to assemble a harness using 4-inch, 18-gauge wires, one red and one black, and an XT60F connector. Pi-1 is able to do long tasks by reasoning through each step, keeping track of what's already been done and thinking through what to do next. Wire harness assembly involves a long sequence of delicate, time-sensitive tasks that build on one another: measuring, cutting, stripping the wires, and soldering them to tiny connector pins.
>
> **`02:25.550–02:32.750`**: Pi-1 handles a variety of open-ended prompts. For example, it can follow small differences in where to put folded laundry items, like in a particular drawer.
>
> **`02:34.650–03:00.150`**: As Pi-1 does longer tasks, it needs to recover from mistakes. Here are some tricky situations that Pi-1 had to recover from when dialing in coffee or organizing assembly kits. The robot can identify when it's accidentally taken out too many washers and put one back. It can check if the grinds haven't all come out and continue trying to knock them into the trash. It can also recognize when it's turned the grinder dial too far and adjust it back to the intended setting.
>
> **`03:01.300–03:09.850`**: Pi-1 is a step towards a future where we are able to give a robot any task, no matter how detailed, and trust that it will take care of the rest.

---

## 2. Section 1: Introduction (`#pi1-introduction`)

### Verbatim Text

> Current robot models are getting proficient at individual skills: [folding a shirt](https://www.pi.website/blog/pi0), [peeling a vegetable](https://www.pi.website/blog/pi07), [striking a match](https://www.pi.website/research/real_time_chunking). But a general-purpose foundation model needs to be capable of more than just individual skills. It must generalize over complex and detailed prompts, translate them into long-horizon plans, and carry out these plans with both dexterity and common-sense reasoning: preparing dinner the way you want it, sorting and putting away your laundry in the right drawers, or assembling electronic parts according to spec.
>
> This presents a major challenge. Semantics and reasoning can be learned from images, videos, and text from the web, while robot experience is essential for mastering dexterous and precise physical behaviors. Conventionally, robotic control is layered on top of existing vision-language models, but this does not necessarily produce representations that fully integrate semantic reasoning with physical behavior.
>
> Our new model, $\pi_1$, addresses this challenge through action-native multi-modal pre-training, in which robotic actions are incorporated as a first-class modality alongside images, videos, and language. $\pi_1$ excels at both understanding the world and acting in it, with strong results on both VLM benchmarks and robotic control. It can carry out complex long-horizon tasks from detailed user instructions, integrating precise and dexterous motion with sophisticated reasoning and planning.
>
> How do we measure progress toward this kind of general-purpose robotic capability? Performance on individual tasks doesn’t capture the full generality of capabilities that we want. As the model becomes more general, we expect it to solve increasingly longer tasks across the full range of possible prompts. A better metric might be the duration of tasks that the model can carry out, evaluated across a broad range of novel, dexterous, and semantically or physically complex behaviors. We designed an evaluation with over 300 diverse procedurally generated instructions across a range of messy, realistic environments that were not seen in training. We then ran over ten thousand episodes and 600 hours of evaluation to test the final $\pi_1$ model, earlier versions of $\pi_1$ from development, and prior models across all of these tasks, and observed a rapid and accelerating improvement in task performance and throughput.

### Interactive Chart 1: Throughput (Successes per Hour) & Performance (Task Progress) Over Time

- **Panel A title**: `Throughput (successes per hour)` (Y-axis: `Successes per Hour`, ticks `0`, `10`, `20`, `30`; X-axis: `Model Date`, ticks `Dec '24`, `Jun '25`, `Dec '25`, `Jun '26`, `Dec '26`). Step-function frontier line (`stroke="#FBD45B"`) connects PI generations (`π0 → π0.5 → π0.6 → π0.7 → π1-dev1 → π1-dev2 → π1`).
- **Panel B title**: `Performance (task progress)` (Y-axis: `Task Progress`, ticks `20%`–`80%`; X-axis: `Model Date`).
- **Caption heading**: `Best model to date`
- **Caption text**: *"Across a wide range of synthetically generated prompts, $\pi_1$ completes more tasks, works faster, and makes fewer mistakes than prior models. Throughput growth is accelerating, with each new model generation adding more successes per hour than the last."*

**Exact numerical dataset recovered directly from linear SVG/CSS coordinates** (exact to 4 decimals; X-axis scale verified against all 5 date ticks with zero residual, Y-axis verified against all tick marks):

| Model | Plotted Model Date | Throughput (Successes / hr) | Average Task Progress (%) | Plotted Color |
|---|---|---|---|---|
| $\pi_0$ | `2024-10-31` | `2.089` | `21.95%` | `#C3D8A9` (light sage) |
| $\pi_{0.5}$ | `2025-04-22` | `3.344` | `26.85%` | `#ADC988` |
| $\pi_{0.6}$ | `2025-10-14` | `5.465` | `43.80%` | `#9CBE70` |
| $\pi_{0.7}$ | `2026-04-12` | `9.940` | `54.00%` | `#8CB359` |
| $\pi_1\text{-dev1}$ | `2026-07-29` | `16.340` | `62.65%` | `#7EA451` |
| $\pi_1\text{-dev2}$ | `2026-10-30` | `20.585` | `64.95%` | `#5A7C3E` (dark green) |
| Fable 5.2 | `2026-11-09` | `2.345` | `42.05%` | `#ECBBAB` (salmon) |
| GPT-6.2 Astra | `2026-11-17` | `4.585` | `51.55%` | `#808080` (gray) |
| **$\pi_1$** | **`2026-12-10`** | **`30.570`** | **`80.90%`** | `#FBD35B` (gold) |

*(Note: Hover tooltips on the 9 circle points (`data-state="closed"`) were not expanded in the static snapshot, so the exact numbers above are recovered mathematically from the plotted SVG/CSS coordinates.)*

### Verbatim Text (Following Chart 1)

> The final $\pi_1$ model solved more tasks and did so significantly faster and with fewer mistakes, compared to prior models and earlier versions of itself. We analyzed these results to determine the *duration* of tasks that each model could solve. Inspired by the [METR Time Horizon study](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), which shows how the duration of software engineering tasks AI agents can complete has grown over time, we estimated the *physical task horizon* for each model based on its task progress across the evaluation tasks.

### Interactive Chart 2: Task Progress by Task Duration & Horizon of Model Generations

- **Header callout**: *"To determine the physical task horizon, we fit the task progress as a function of task duration. Performance on longer tasks improves with each model generation, with $\pi_1$ attaining the best performance."*
- **Left panel**: `Task progress by task duration` (Y-axis: `Task Progress` `0%`–`100%` with dashed `50%` reference line; X-axis: `Task duration (expert teleop time)` `0`–`8 min`). Contains 9 smooth fitted curves (241 sampled points each).
- **Right panel**: `Horizon of model generations` (interactive `Linear Scale` / `Log Scale` toggle; Y-axis: `50% Task Progress Horizon` `0`–`10m`; X-axis: `Release date` `2025`, `2026`, `2027`), with purple dashed exponential trendline (`#7F7396`) and 3 clickable Y-axis reference task markers.
- **Exact fitted curves & 50% Task Progress Horizon values recovered from SVG coordinates** (all 50% crossings match the right-panel points to exact integer seconds and match every number cited in the prose):

| Model | Release Date (plotted) | Progress @ 30s | Progress @ 1m | Progress @ 2m | Progress @ 4m | Progress @ 6m | Progress @ 8m | **50% Task Progress Horizon** |
|---|---|---|---|---|---|---|---|---|
| $\pi_0$ | `2024-10-31` | 15.8% | 7.8% | 3.7% | 1.7% | 1.1% | 0.8% | **7s** |
| $\pi_{0.5}$ | `2025-04-22` | 25.1% | 15.8% | 9.6% | 5.6% | 4.1% | 3.2% | **8s** |
| $\pi_{0.6}$ | `2025-10-14` | 45.1% | 31.0% | 19.7% | 11.8% | 8.6% | 6.8% | **24s** |
| $\pi_{0.7}$ | `2026-04-12` | 55.3% | 41.4% | 28.8% | 18.7% | 14.3% | 11.7% | **39s** |
| $\pi_1\text{-dev1}$ | `2026-07-29` | 64.4% | 52.9% | 41.1% | 30.2% | 24.7% | 21.2% | **1m 11s** (71s) |
| $\pi_1\text{-dev2}$ | `2026-10-30` | 65.8% | 58.5% | 50.9% | 43.2% | 38.9% | 35.9% | **2m 10s** (130s) |
| Fable 5.2 | `2026-11-09` | 42.4% | 30.4% | 20.5% | 13.3% | 10.1% | 8.3% | **20s** |
| GPT-6.2 Astra | `2026-11-17` | 51.1% | 39.8% | 29.4% | 20.9% | 16.8% | 14.3% | **32s** |
| **$\pi_1$** | **`2026-12-10`** | **78.1%** | **71.8%** | **64.5%** | **56.5%** | **51.7%** | **48.2%** | **6m 53s** (413s) |

- **3 Reference Task Duration Pins on the Y-Axis** (expert teleop time, exact from SVG circle `cy`):
  - `Pack box for shipping`: **9m 30s** (`570s`)
  - `Organize workbench`: **7m 00s** (`420s`)
  - `Tidy bathroom counter`: **3m 49s** (`229s`)
- **Exponential Trendline Fit** (`stroke="#7F7396"` dashed curve): Exact constant-doubling-time exponential across the full chart span (`2024-09-01`: `3.17s` → `2027-04-22`: `495.90s`), corresponding to a **doubling time of 132.14 days ($\approx 4.34$ months)**.

### Verbatim Text (Following Chart 2)

> The *physical task horizon* of each model was estimated by fitting the task progress as a function of task duration (left), and taking the 50% point as the estimate (right), analogously to the 50% threshold used in the METR Time Horizon study. The duration of each task is the time that an expert teleoperator needs to perform the task with the same robot.
>
> The final $\pi_1$ model attains a physical task horizon of just under 7 minutes. [$\pi_{0.7}$](https://www.pi.website/blog/pi07), our model from 8 months ago, has a physical task horizon of 39 seconds, and [$\pi_{0.5}$](https://www.pi.website/blog/pi05) has a task horizon of 8 seconds. $\pi_1$ can complete tasks requiring 10 times as much human work as our previous best model. While substantial challenges remain before robots can carry out arbitrary user requests, this represents a major step toward general-purpose robotic capability.
>
> We then adapted $\pi_1$ to a number of exceedingly long-horizon tasks that require both reasoning and highly dexterous manipulation, with the aim of recreating a representative range of real-world challenges: cluttered environments, precise task specification, and delicate fine-grained manipulation. We show some examples below, with more discussion later in this post.

### Challenge Task Video Switcher (`#pi1-challenge-tasks`)

- **Interactive tabs (`role="group" aria-label="Select a challenge task"`)**:
  1. `Assemble wire harness` *(active in snapshot)*
  2. `Unpack groceries` *(inactive tab — prompt not mounted in static DOM; standalone video URL captured in Section 5)*
  3. `Cook a dish` *(inactive tab — prompt not mounted in static DOM; standalone video URL captured in Section 5)*
  4. `Put away laundry` *(inactive tab — prompt not mounted in static DOM; standalone video URL captured in Section 5)*
- **Active tab details (`Assemble wire harness` / `<figure aria-label="Making a wire harness">`)**:
  - **Video URL**: `https://website.pi-asset.com/pi-1/release/task-ios-v1/assemble-wire-harness-v2.mp4` (duration `0:54`, `1920×1080`, looping muted)
  - **Full prompt (verbatim)**: *"Create a wire harness with a xt60f connector with one four inch red 18 awg wire on the positive pin and one four inch black 18 awg wire on the negative pin."*

---

## 3. Section 2: $\pi_1$: an architecture for general long-horizon control (`#-an-architecture-for-general-long-horizon-control`)

### Verbatim Text

> Performing complex long-horizons tasks with dexterous and fluent movements requires high-level planning and reasoning, as well as an understanding of motion, dynamics, and physical interactions. $\pi_1$ has to determine *which* subgoal to tackle next for the task, *what* physical movements are needed for that subgoal, *how* to execute them, and how to make them *effective*. This presents a number of challenges:
>
> - The model needs to determine a subgoal based on the prompt and the current observation, and then translate this subgoal (e.g., “put the pencil in the drawer”) into a concrete sequence of physical actions (e.g., “move the right hand forward to grasp the pencil”).
> - The model needs to turn this sequence into actions corresponding to robot joint angles, gripper commands, and base velocity, leveraging both robot data and prior knowledge of motion and interaction.
> - The actions produced by the model need to be dexterous and proficient: rather than just emulating the behavior in the data, the model should determine which actions are the most effective for achieving each subgoal.
>
> $\pi_1$ addresses these challenges with three complementary components:
>
> - $\pi_1$ incorporates both task-level and motion-level reasoning to break down the task into subgoals, and then determine the physical movements needed to achieve this subgoal.
> - $\pi_1$ is trained for both action and video generation, allowing it to transfer knowledge about physical interactions and motion from videos to robotic actions.
> - Action generation in $\pi_1$ is conditioned on an advantage label derived from value function prediction, based on a new version of our [advantage-conditioned reinforcement learning](https://www.pi.website/blog/pistar06) approach.
>
> The diagram below shows a high-level overview of $\pi_1$:

### Architecture Diagram (`Mixture of Transformers` — Full DOM & Visual Extraction)

The blog renders an interactive architectural diagram showing **three parallel Mixture-of-Transformers (MoT) experts** operating side-by-side on a live grocery-unpacking example (`π ARM` bimanual mobile manipulator with 4 cameras):

1. **Column 1 — `VLM` (Vision-Language Understanding Backbone, 8B parameters)**:
   - **Inputs (bottom $\rightarrow$ VLM)**:
     - **`VIDEO` $\rightarrow$ `ViT`**: Current-timestep multi-view camera observations from 4 cameras:
       - `Base camera 0` (front overhead fisheye view of kitchen sink + tote bag; robot arm labeled `π ARM-4523` / `π ARM-123...` visible in frame)
       - `Base camera 1 (rear)`
       - `Left wrist camera`
       - `Right wrist camera`
     - **`RUNNING CONTEXT`** (structured XML-like tags fed into VLM):
       - `<plan>put the remaining boxes and paper supplies in the top drawer immediately to the left of the dishwasher</plan>`
       - `<memory>The red box was released inside the top drawer immediately to the left of the dishwasher, and the drawer was closed.</memory>`
     - **`GOAL`**: `"Can you unpack the grocery bag for me?"`
     - **`METADATA` + `ADVANTAGE`**:
       - `quality`: `★★★★★` (`Quality: 5 out of 5`)
       - `speed`: `★★★★☆` (`Speed: 4 out of 5`)
       - `ADVANTAGE` conditioning token/input
   - **Outputs (VLM $\rightarrow$ top, with autoregressive feedback loops)**:
     - **`task reasoning`**: `"The boxes remain inside the bag, so..."` *(truncated preview; hover tooltip `data-state="closed"`)*
     - **`motion reasoning`**: `"<think>Lower the right gripper beside the..."` *(truncated preview; hover tooltip `data-state="closed"`)*
     - **`discrete actions`**: integer action tokens, illustrated as `-17`, `142`

2. **Column 2 — `ACTION AND VIDEO GENERATION EXPERT` (Flow-Matching Generation Expert)**:
   - **Inputs (bottom $\rightarrow$ Expert)**:
     - **`VIDEO` (Future video, e.g., `4 seconds later` across all 4 cameras: Base 0, Base 1 rear, Left wrist, Right wrist) $\rightarrow$ `VAE`**: Encoded future video latents (used during training/flow-matching supervision).
     - **`NOISE`**: Noise tokens iteratively denoised via 4 dashed loopback arrows in the diagram (illustrating multi-step flow-matching integration).
   - **Outputs (Expert $\rightarrow$ top)**:
     - **`continuous actions`**: Continuous action vectors, illustrated as `-1.7`, `1.25`.
     - **`future video`**: Predicted future camera frames, illustrated as `Base camera 0, 1 second later` and `Base camera 0, 4 seconds later`.

3. **Column 3 — `VALUE EXPERT`**:
   - **Outputs (Value Expert $\rightarrow$ top)**:
     - **`values`**: `V` (state value function) and `Q` (action-value Q-function) used to compute advantage labels for reinforcement learning.

- **Diagram Caption (verbatim)**: *"The $\pi_1$ architecture consists of a Mixture of Transformers design with a vision-language model as the understanding backbone, a generation expert that is trained to generate actions and video frames with flow matching, and a value expert that predicts value functions and Q-functions for reinforcement learning. $\pi_1$ can perform complex reasoning at multiple levels of abstraction before generating actions at inference time."*

### Verbatim Text (Hierarchical Multi-Frequency Reasoning)

> $\pi_1$ solves complex robotic tasks by simultaneously reasoning at multiple levels of abstraction. It interprets the prompt, turns it into a plan based on the current observation, tracks progress for each step of the task, determines the next subgoal to complete, and then breaks up that subgoal into a concise textual description of the grounded actions before producing the actions themselves. Here is what this looks like:

### Interactive Parallel Reasoning Streams Demo (`wide_3`)

- **Example selector (`role="group" aria-label="Select an example"`)**:
  1. `Packing a box` *(inactive tab — not mounted in static DOM)*
  2. `Putting groceries away` *(inactive tab — not mounted in static DOM)*
  3. `Tidying a classroom desk` *(active in snapshot)*
- **Active Example — `Tidying a classroom desk`**:
  - **Task prompt**: `put the calculator into the black mesh tray on the right end of the desk`
  - **Clip length**: `0:17.2` (snapshot paused at `0:02.6`; playback speed controls: `0.3×`, `1×`, `2×`, `4×`)
  - **Camera streams (3 synchronized videos)**:
    - Main base view: `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk.mp4` (poster inspected: classroom teacher desk with a scientific calculator, two markers/highlighters, an "Earth" textbook, potted plant, and black mesh tray on the right end of the desk; bimanual robot visible in foreground)
    - Left wrist view: `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk-left-wrist.mp4`
    - Right wrist view: `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk-right-wrist.mp4`
  - **Three Parallel Asynchronous Streams** (rolling timeline `-4s`, `-3s`, `-2s`, `-1s`, `Now`, `+1s`):
    1. **`Task Reasoning`** *(lowest frequency — 2 blue update blocks visible in the >4s history window)*:
       - **Thinking**: *"I see the teacher desk directly in front of me, with the calculator resting near its front edge. … The calculator is accessible on the desk, my grippers are empty, and the tray is in front of me within reach, so I will pick up the calculator …"*
       - **Plan**: `• Put the calculator in the black mesh tray on the right end of the desk`
       - **Memory**:
         `Calculator: near the front edge of the desk.`
         `Black mesh tray: on the right end of the desk, empty.`
    2. **`Motion Reasoning`** *(medium frequency — 13 peach update blocks in the history window, roughly every ~0.2–0.5s)*:
       - *"… lowering the torso … the right gripper should move forward and rightward … advancing the open jaws directly over the calculator's lateral edges"*
    3. **`Action Expert`** *(asynchronous continuous chunk generation — 11 green execution markers in history + yellow forward chunk bar spanning `Now` to `+1.0s`, plotting 3 continuous trajectory waveforms)*
- **Caption (verbatim)**: *"Task-level and motion-level reasoning is performed at different frequency at inference time, with asynchronous action generation based on the latest reasoning outputs."*

### Verbatim Text & Interactive Ablations (`#pi1-ablations`)

> To evaluate the different parts of the $\pi_1$ recipe, we sought to answer the following questions:

All 4 ablation questions and verbatim blog explanations:

1. **Does the $\pi_1$ backbone improve performance?**
   > We swapped out the $\pi_1$ model for an open-weight vision-language model of similar size (Qwen3-VL), and then applied the same robot action training recipe on top of this baseline model. This baseline reflects a conventional vision-language-action (VLA) recipe, where a VLM is fine-tuned to produce actions end-to-end, but with the addition of the above components. The full $\pi_1$ model with action-native multi-modal pre-training significantly improves over using an off-the-shelf VLM.
2. **Does reasoning improve performance?**
   > $\pi_1$ uses task and motion-level reasoning to break tasks into subtasks, recover from failure, and steer the low-level motions of the robot. Across all tasks we find that removing reasoning reduces progress and throughput.
3. **Does advantage conditioning improve performance?**
   > Reinforcement learning via advantage conditioning allows $\pi_1$ to improve over standard imitation learning. Ablating advantage conditioning, we found that RL improved both task progress and throughput on short-horizon dexterous tasks.
4. **Does video co-training improve performance?**
   > We ablated video generation during model training. Predicting future video provides a dense supervision signal for contact, object dynamics, and task progress, and we found that co-training on video prediction improves both throughput and task progress on short-horizon dexterous tasks.

#### Complete Ablation Results Table (Displayed Values + Exact Bar/Error-Bar Values from DOM)

*(Note: `No RL` and `No video co-training` were evaluated on short-horizon tasks; `Off-the-shelf backbone` [Qwen3-VL] and `No reasoning` were evaluated on both long-horizon and short-horizon tasks.)*

| Variant | Long-Horizon: Successes / hr | Long-Horizon: Task Progress (%) | Short-Horizon: Successes / hr | Short-Horizon: Task Progress (%) |
|---|---|---|---|---|
| **Off-the-shelf backbone** (Qwen3-VL) | **3.4** (`3.40 ± 0.62`) | **58.8%** (`58.8 ± 2.7%`) | **36.4** (`36.40 ± 4.34`) | **73.2%** (`73.2 ± 2.7%`) |
| **No reasoning** | **6.5** (`6.53 ± 1.06`) | **71.3%** (`71.3 ± 2.6%`) | **41.7** (`41.70 ± 4.68`) | **78.3%** (`78.3 ± 2.7%`) |
| **No RL** (no advantage conditioning) | — *(not plotted)* | — *(not plotted)* | **44.8** (`44.80 ± 5.21`) | **79.2%** (`79.2 ± 2.5%`) |
| **No video co-training** | — *(not plotted)* | — *(not plotted)* | **44.0** (`44.00 ± 5.34`) | **76.2%** (`76.2 ± 2.7%`) |
| **$\pi_1$ (full)** | **9.8** (`9.82 ± 1.06`) | **78.7%** (`78.7 ± 1.7%`) | **49.9** (`49.90 ± 5.77`) | **83.4%** (`83.4 ± 2.2%`) |

---

## 4. Section 3: How the physical task horizon grows over time (`#how-the-physical-task-horizon-grows-over-time`)

### Verbatim Text

> Taking a page from the [METR Time Horizon study](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), we evaluated our model across a broad range of prompts, aiming to measure *general* capability, rather than performance on any single task. The 300 prompts in our evaluation are generated synthetically, providing diverse coverage of both task and duration. The duration of each task is established based on expert human teleoperation. The tasks are evaluated in scenes that are not in the training data, with objects that were newly purchased and used only for the evaluation. This is a challenging evaluation setup: while most robotic models are evaluated on benchmarks that emphasize simple behaviors, like picking up and moving objects, our tasks cover a broad range of physical interactions with complex prompts generated synthetically from a diverse distribution, in cluttered environments. Below are a few examples:

### Procedurally Generated Evaluation Example Carousel (`#pi1-example-videos`)

- **All 13 example task tabs in DOM (`role="group" aria-label="Select an example"`)**:
  1. `Paint cleanup`
  2. `Counter bussing`
  3. `Box flap opening`
  4. `Battery packing`
  5. `Sweater hanging` *(active in snapshot)*
  6. `Drill case closing`
  7. `Napkin fold`
  8. `Plate stacking`
  9. `Makeup bag unzip`
  10. `Dish putaway`
  11. `Sanitizer righting`
  12. `Tape order packing`
  13. `Desk supply putaway`
- **Active tab details (`Sweater hanging`)**:
  - **Video URL**: `https://website.pi-asset.com/pi-1/release/carousel-ios-v1/carousel-sweater-hanging.mp4` (`1920×1080`, looping)
  - **Full prompt (verbatim)**: `Hang the beige sweater on the coat rack`
  - **Teleop time**: `46s`
  - *(The other 12 tabs were dynamically rendered on click and not pre-mounted in the static snapshot.)*

### Verbatim Text (Post-Hoc Training-Set Novelty Analysis & Horizon Definition)

> Our dataset is large and diverse, so it was impossible to ensure that all of the prompts were completely new, but a post-hoc analysis showed that most were not seen in training. We sorted the 300+ evaluation tasks into quartiles by duration (8–30 s, 30–60 s, 1–2.5 min, and 2.5–32 min) and checked for semantically similar prompts in the training set. The proportion of tasks in each quartile that were seen in training was 49%, 21%, 3%, and 0% respectively, such that the longest quartile consisted entirely of novel tasks.
>
> We estimate the physical task horizon for each model analogously to the METR Time Horizon study, using task progress as the metric. Each episode is annotated based on which steps were performed successfully, and task progress represents the fraction of steps that were completed, such that 100% corresponds to full success. We fit the task progress for each model as a function of task duration, which is based on the time it takes an expert teleoperator to complete it, and estimate the physical task horizon as the duration of tasks with at least 50% estimated completion progress.

#### Post-Hoc Novelty Breakdown by Task Duration Quartile

| Duration Quartile (Expert Teleop Time) | Semantically Similar Prompts Seen in Training | Novel Prompts |
|---|---|---|
| Quartile 1: `8–30 s` | `49%` | `51%` |
| Quartile 2: `30–60 s` | `21%` | `79%` |
| Quartile 3: `1–2.5 min` | `3%` | `97%` |
| Quartile 4: `2.5–32 min` | **`0%`** | **`100%`** |

### Interactive Chart 3: Horizon of Model Generations (with $\pi_1$ Ablation Drops)

Repeats the 50% Task Progress Horizon chart (`Linear Scale` / `Log Scale` toggle, same 9 models + same 3 Y-axis reference task markers + same `132.14-day` doubling exponential curve) and overlays **two vertical ablation drop arrows** directly below $\pi_1$:

| Model / Ablation | Release Date (plotted) | 50% Task Progress Horizon | Delta vs. $\pi_1$ |
|---|---|---|---|
| $\pi_0$ | `2024-10-31` | `7s` | — |
| $\pi_{0.5}$ | `2025-04-22` | `8s` | — |
| $\pi_{0.6}$ | `2025-10-14` | `24s` | — |
| $\pi_{0.7}$ | `2026-04-12` | `39s` | — |
| $\pi_1\text{-dev1}$ | `2026-07-29` | `1m 11s` (71s) | — |
| $\pi_1\text{-dev2}$ | `2026-10-30` | `2m 10s` (130s) | — |
| Fable 5.2 | `2026-11-09` | `20s` | — |
| GPT-6.2 Astra | `2026-11-17` | `32s` | — |
| **$\pi_1$** | **`2026-12-10`** | **`6m 53s`** (`413s`) | baseline |
| **$\pi_1$ w/o reasoning** | `2026-12-10` | **`3m 40s`** (`220s`) | **`−3m 13s`** (`−193s`, −46.7%) |
| **$\pi_1$ w/ off-the-shelf backbone** | `2026-12-10` | **`1m 33s`** (`93s`) | **`−5m 20s`** (`−320s`, −77.5%) |

### Verbatim Text (Competitor Comparison & Inference Latency Caveat)

> As we developed each component of the $\pi_1$ recipe, we can see significant improvements in its physical task horizon over time. We can also compare $\pi_1$ to GPT-6.2 Astra and Fable 5.2, which have task horizons of 32 and 20 seconds, respectively. We found these models to understand language commands very well, but struggle with steps that require precision or dexterity, as [also noted by other researchers](https://robocurve.org/blog/six-easy-tasks/). This results in errors that compound rapidly over longer tasks. Note that although Astra and Fable have much longer inference times, resulting in episode durations that are 5x longer than $\pi_1$, this lower throughput does not impact our task horizon measurement. All models were evaluated on exactly the same set of tasks under the same conditions.

---

## 5. Section 4: Enabling robots to tackle practical long horizon tasks (`#enabling-robots-to-tackle-practical-long-horizon-tasks`)

### Part A — Adapted Target-Environment Workflows (Verbatim Text)

> In the next set of experiments, we adapted $\pi_1$ to tackle a number of realistic full-length tasks. We collected additional data for these tasks to cover the required skills, such as folding laundry or soldering wires, though the full prompts in our evaluation still required the model to sequence these skills, often in new ways. We begin with three workflows that require both dexterity and reasoning: dialing in espresso, kitting, and making a wire harness. For these three tasks, we collected data on the desired workflows in the target environments (watch with sound!).

#### Workflow Task Videos (`aria-label="Workflow task videos"`)

| Task Card Title | Video Title Card (from embedded poster JPG) | Preview Video URL | Visual / Transcript Notes |
|---|---|---|---|
| **Dialing in espresso** | `π₁ Café` | `https://www.pi.website/videos/pi1-title-previews/espresso.mp4?v=standalone-titles` | Poster shows commercial dual-group espresso machine, wooden-handled portafilter, black paper cup, and dual-arm robot gripper. Launch film VTT notes autonomous recovery: checking if coffee grinds haven't all come out and continuing to knock them into the trash; noticing when the grinder dial was turned too far and adjusting it back. |
| **Kitting for e-commerce** | `π₁ Kitting` | `https://www.pi.website/videos/pi1-title-previews/packing.mp4?v=standalone-titles` | Poster shows digital weighing scale and labeled ziplock parts bag containing bolts/washers/nuts held by robot gripper. Launch film VTT notes autonomous mistake recovery: identifying when it accidentally took out too many washers and putting one back. |
| **Making a wire harness** | `π₁ Wire Harness` | `https://www.pi.website/videos/pi1-title-previews/wireHarness.mp4?v=standalone-titles` | Poster shows yellow XT60F connector clamped in a bench vise fixture while robot manipulators operate the vise clamp and pins. Launch film VTT + Section 1 prompt specify 4-inch red & black 18 AWG wires soldered to positive/negative pins of an XT60F connector (measuring, cutting, stripping, soldering). |

*(Snapshot note: Each card has an expandable accordion `<button aria-expanded="false">` whose hidden `<div id="..."><p></p></div>` was empty in the static snapshot — see Section 11.)*

### Part B — Real Unseen Home Generalization (Verbatim Text)

> In the next set of experiments, we adapted $\pi_1$ to perform a variety of tasks in the home. We tested in a real, unseen home with objects we did not collect data with, on new prompts (e.g., cooking a dish by following a recipe involving a combination of ingredients never seen in training). These tasks take up to 30 minutes to complete, and require not only a repertoire of highly dexterous skills, but also the ability to handle many variations in the prompt, such as specific user instructions for where to put away different articles of clothing. Below, we show uncut footage of these tasks: unpacking groceries, preparing a dish, and putting away laundry.

#### Uncut Household Task Videos (`aria-label="Household task videos"`)

| Task Card Title | Expanded Video ARIA Label | Uncut Video URL | Notes from Blog & Launch Film VTT |
|---|---|---|---|
| **Unpacking groceries** | `Unpacking a full load of groceries based on specified preferences` | `https://website.pi-asset.com/pi-1/release/task-ios-v1/unpack-groceries-v3.mp4` | Unseen kitchen & unseen items; user specifies where items should go (architecture diagram also illustrates `<plan>put the remaining boxes and paper supplies in the top drawer immediately to the left of the dishwasher</plan>`). |
| **Preparing a dish** | `Preparing a dish of seasoned, roasted vegetables` | `https://website.pi-asset.com/pi-1/release/compressed-v1/pi1_cooking_standalone_compressed.mp4` | Follows a novel recipe combining ingredients never seen together in training across dozens of steps; launch film VTT states this cooking task would take ~20 minutes under human teleoperation. |
| **Putting away laundry** | `Folding, sorting, and putting away laundry` | `https://website.pi-asset.com/pi-1/release/task-ios-v1/fold-laundry-v2.mp4` | Follows fine-grained user preferences for sorting and placing different folded clothing items into specific drawers. |

*(Snapshot note: Full uncut video streams are external MP4s, and the 3 collapsed accordion `<p></p>` elements were empty in the static DOM — see Section 11.)*

---

## 6. Section 5: The vision-language capabilities of $\pi_1$ (`#the-vision-language-capabilities-of-`)

### Verbatim Text

> $\pi_1$ is trained jointly for vision-language understanding and action generation, with the aim of composing knowledge learned from multiple sources to enable generalizable physical intelligence. Though our goal is to build the more general and capable robot model, we can also evaluate the vision-language capabilities of $\pi_1$ separately from robotic control, to study its semantic and spatial understanding abilities. We evaluated $\pi_1$ on a suite of standardized vision-language benchmarks that measure semantic and spatial understanding, ranging from low-level tasks like grounding and object localization to embodied reasoning and high-level task planning.

### VLM Benchmark Results Chart (Exact Scores — 10 Models × 4 Categories)

- **Caption (verbatim)**: *"A comparison of $\pi_1$ with state-of-the-art vision-language models across a range of public benchmarks evaluating task planning, grounding, and spatial understanding."*
- **Exact benchmark suites listed in the chart**:
  - **Public**: `38 public benchmarks`
  - **Task planning**: `EgoPlan-2 · RoboInter · RoboProcess · FineBench · RoboFAC-Detect`
  - **Pointing and grounding**: `VABench-Point · Where2Place · PartAfford · PIO · RefSpatial · RoboRefIt · PointBench · CrossPoint · CrossPoint-Grounding`
  - **Spatial**: `RoboSpatial · VSI · SAT · CV-Bench · EmbSpatial`

| Model | Public (38 benchmarks) | Task Planning (5) | Pointing & Grounding (9) | Spatial (5) |
|---|---|---|---|---|
| Gemini 4 Carbon | **82.1** (#1) | **78.3** (#1) | **86.7** (#1) | **85.9** (#1) |
| GPT-6.2 Astra | 81.1 (#2) | 77.0 (#3) | 83.9 (#2) | 84.5 (#2) |
| **$\pi_1$ (8B backbone)** | **71.2 (#5)** | **77.6 (#2)** | **82.1 (#3)** | **83.6 (#3)** |
| Fable 5.2 | 76.3 (#3) | 73.9 (#5) | 73.7 (#4) | 76.9 (#5) |
| GPT-6 Astra | 75.6 (#4) | 74.9 (#4) | 72.9 (#5) | 80.2 (#4) |
| Fable 5.1 | 66.1 (#6) | 69.9 (#6) | 56.7 (#7) | 72.8 (#8) |
| Gemini 3.6 Flash | 65.0 (#7) | 64.9 (#8) | 71.4 (#6) | 66.3 (#10) |
| Qwen3.6-27B | 59.2 (#8) | 65.2 (#7) | 52.1 (#8) | 75.1 (#7) |
| GPT-5.6 Sol | 56.6 (#9) | 62.1 (#9) | 38.6 (#9) | 67.9 (#9) |
| Qwen3.5-9B | 53.0 (#10) | 58.6 (#10) | 37.1 (#10) | 75.2 (#6) |

*(Verified 1-to-1 against both accessible text labels and all 40 CSS bar `height` percentages.)*

### Verbatim Text (Following VLM Chart)

> The $\pi_1$ multi-modal understanding backbone has 8 billion parameters, orders of magnitude fewer than the leading prior models in our comparisons. Despite its size, $\pi_1$ is competitive on these benchmarks with Astra, Fable, and Gemini models, with especially strong results on benchmarks that emphasize grounding, spatial understanding, and task planning.

---

## 7. Section 6: Zero-shot generalization over robot embodiments (`#zero-shot-generalization-over-robot-embodiments`)

### Verbatim Text

> So far we examined how $\pi_1$ generalizes over tasks, environments, and objects. But can it generalize to entirely new robots? While we did not explicitly train $\pi_1$ to generalize to new robots, we found that it exhibits significant *emergent* zero-shot cross-embodiment generalization both in simulation and in the real world. We evaluated eight new robot types in simulation, including single-arm and bimanual FANUC and Flexiv setups, a Kinova Gen3, a Rethink Sawyer, a UFactory Lite 6, and a Dexmate Vega-1P. In the real world, we tested $\pi_1$ on two new robots, which were particularly different from any robot in the training set. The Dexmate Vega-1P is a mobile manipulator with a very different arm geometry from any of our training platforms, and the FANUC CRX-30iA is a large industrial arm that is heavier and longer than the robots $\pi_1$ was trained on.

### Cross-Embodiment Generalization Chart (Exact Values & Error Bars)

- **Caption (verbatim)**: *"$\pi_1$ generalizes to new robots that were not seen in training."*
- **Legend**:
  - Green (`#7EA451`): `π0.7`
  - Light gold (`#FCDE88`): `π1` *(without reasoning; evaluated in simulation only)*
  - Deep gold (`#F9BF2A`): `π1 + reasoning` *(evaluated in both simulation and real world)*
- **Exact task progress (%)** — showing displayed integer bar label alongside exact 1-decimal value ± error bar recovered from DOM CSS (`100%` tick = `90.909%` container height, i.e., `110%` full scale):

| Regime | Platform | $\pi_{0.7}$ | $\pi_1$ (no reasoning) | $\pi_1$ + reasoning |
|---|---|---|---|---|
| **Simulation, seen platform** | ARX Bimanual | **77** (`77.2 ± 1.5%`) | **96** (`96.3 ± 0.8%`) | **94** (`94.0 ± 1.1%`) |
| **Simulation, unseen platforms** | Fanuc CRX-5iA | **6** (`6.3 ± 1.1%`) | **55** (`55.1 ± 2.0%`) | **65** (`65.2 ± 1.7%`) |
| | Flexiv Rizon 4 | **4** (`3.7 ± 0.9%`) | **65** (`65.4 ± 1.9%`) | **69** (`68.8 ± 1.9%`) |
| | Kinova Gen3 | **4** (`4.0 ± 0.9%`) | **63** (`63.0 ± 1.8%`) | **69** (`68.5 ± 1.8%`) |
| | Rethink Sawyer | **2** (`1.8 ± 0.6%`) | **68** (`68.0 ± 1.8%`) | **86** (`86.1 ± 1.5%`) |
| | UFactory Lite 6 | **1** (`0.5 ± 0.3%`) | **63** (`63.3 ± 1.8%`) | **57** (`57.3 ± 1.8%`) |
| | Fanuc CRX-5iA Bimanual | **8** (`8.3 ± 1.3%`) | **66** (`66.2 ± 2.0%`) | **80** (`80.3 ± 1.8%`) |
| | Flexiv Rizon 4 Bimanual | **3** (`3.3 ± 0.9%`) | **44** (`43.8 ± 2.1%`) | **62** (`62.3 ± 2.0%`) |
| | Dexmate Vega-1P | **11** (`11.2 ± 1.5%`) | **59** (`59.1 ± 1.8%`) | **72** (`72.2 ± 1.6%`) |
| | **Sim Average (unseen)** | **5** (`4.9 ± 0.4%`) | **60** (`60.5 ± 0.7%`) | **70** (`70.1 ± 0.6%`) |
| **Real world, unseen platforms** | Dexmate Vega-1P | **42** (`41.6 ± 8.1%`) | — *(not plotted)* | **94** (`94.2 ± 4.2%`) |
| | Fanuc CRX-30iA | **20** (`19.9 ± 2.6%`) | — *(not plotted)* | **96** (`96.2 ± 2.0%`) |
| | **Real Average (unseen)** | **31** (`30.8 ± 4.3%`) | — *(not plotted)* | **95** (`95.2 ± 2.3%`) |

### Verbatim Text (Following Cross-Embodiment Chart)

> We see that $\pi_1$ attained much better performance on all of the unseen robots compared to $\pi_{0.7}$. We also see that $\pi_1$ with reasoning was significantly better at controlling new robots than without reasoning. In the real world, $\pi_1$ reached over 90% task progress across the test tasks on the Dexmate and FANUC robots. We show some examples of the real-world experiments on Dexmate `[here: interactive button "Dexmate examples", closed in snapshot]` and FANUC `[here: interactive button "FANUC examples", closed in snapshot]`.
>
> Although $\pi_1$ exhibits a surprisingly high level of emergent cross-embodiment generalization, consistent zero-shot performance for complex tasks remains a difficult problem, and we expect future models to improve even more on this metric.

---

## 8. Section 7: The future of general-purpose robot foundation models (`#the-future-of-general-purpose-robot-foundation-models`)

### Verbatim Text

> $\pi_1$ is a different kind of model compared to the [$\pi_0$ series](https://www.pi.website/blog/pi0): instead of adapting an existing vision-language model for robotic control, it integrates actions directly into multi-modal pre-training. Underlying this approach is the hypothesis that robot actions are a source of knowledge in their own right, one that should shape how the model perceives the world, understands objects, and plans behaviors. For such a model, robotic control is an integral part of the learning process, rather than just a downstream task.
>
> We believe that general-purpose physical intelligence will emerge from models that can combine knowledge acquired through language, vision, and physical interaction, allowing what they learn from one domain to inform how they act in another. A model trained on language, images, videos, and physical interactions together should be able to *compose* what it learns from different knowledge sources, leading to broader and deeper generalization than would be obtained by simply connecting a strong vision-language model to a separate low-level policy. While more work must be done to prove this out fully, the strong performance of $\pi_1$ on high-level planning and reasoning tasks, even compared to models that are orders of magnitude larger, provides encouraging evidence that this approach can produce rich representations that support both understanding and action.
>
> $\pi_1$ is still an early demonstration of what will be possible in the future. Scaling up our action-native multi-modal pre-training recipe is a natural next step. Our physical task horizon measurements suggest that robotic capability is accelerating rapidly, and with larger models and datasets, we expect this to continue. We are beginning to see robots powered by $\pi_1$ perform entire tasks, such as unloading groceries or preparing a dish, rather than just individual skills. In the future, users will be able to prompt robots in the same way as we prompt AI assistants or coding agents today, and $\pi_1$ represents a step toward models that would be able to follow such prompts with common sense and dexterity.
>
> We are making our models available to partners through our [API](https://www.pi.website/blog/api-beta). If you would like to get early access via our beta program, [apply here](https://www.pi.website/waitlist)!

---

## 9. Blog-Unique Insights, Demos & Framing Highlights

These insights, interactive details, and narrative framings from `https://www.pi.website/blog/pi1` directly enrich the technical paper and are especially useful for building intuition in tutorial modules:

1. **Core Paradigm Shift Framing ("Action-Native" vs. "VLM + Control Adapter")**:
   - Explicitly contrasts $\pi_1$ against the entire $\pi_0$ series (`π0`, `π0.5`, `π0.6`, `π0.7`) and conventional VLAs: rather than bolting robotic control onto an off-the-shelf VLM, $\pi_1$ treats **robotic actions as a first-class pre-training modality** and *"a source of knowledge in their own right"* that shapes perception, object understanding, and planning.
   - Connects this hypothesis directly to the empirical surprise that $\pi_1$'s **8B-parameter** backbone achieves #2 on Task Planning (`77.6` vs. Gemini 4 Carbon `78.3` and GPT-6.2 Astra `77.0`) and #3 on Pointing & Grounding (`82.1`) and Spatial (`83.6`) — competing with frontier models orders of magnitude larger, while crushing `Qwen3-VL` when swapped in as an off-the-shelf backbone (`−5m 20s` horizon drop, from `6m 53s` down to `1m 33s`).
2. **METR-Inspired "Physical Task Horizon" & Exponential Acceleration (~4.34-Month Doubling Time)**:
   - Frames evaluation around a single north-star metric analogous to the [METR Time Horizon study](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/): **50% Task Progress Horizon** measured in expert human teleoperation time across **300+ synthetically/procedurally generated instructions** in **unseen messy scenes with newly purchased evaluation-only objects**, backed by **>10,000 episodes and 600+ hours of robot evaluation**.
   - Shows concrete generation-by-generation scaling including internal checkpoints (`π0` 7s → `π0.5` 8s → `π0.6` 24s → `π0.7` 39s → `π1-dev1` 1m 11s → `π1-dev2` 2m 10s → **`π1` 6m 53s** — a **>10× jump over $\pi_{0.7}$ in 8 months**), following an exponential curve with a **132.1-day (~4.34-month) doubling time**.
   - Transparently reports post-hoc novelty by duration quartile (`49%` seen in 8–30s, `21%` in 30–60s, `3%` in 1–2.5 min, and **`0%` seen / 100% novel in 2.5–32 min**).
3. **Competitor Comparison Nuance (Throughput vs. Task Horizon vs. Dexterity Compounding)**:
   - Evaluates **GPT-6.2 Astra** (32s horizon, 4.59 succ/hr, 51.6% progress) and **Fable 5.2** (20s horizon, 2.35 succ/hr, 42.1% progress) on the exact same 300+ tasks.
   - Blog-specific diagnostic insight: both models understand language well but fail on precision/dexterity steps (citing `robocurve.org/blog/six-easy-tasks/`), causing errors to compound rapidly over long horizons. Crucially, the blog notes that Astra and Fable have **5× longer episode durations** due to slow inference (hurting throughput), yet clarifies that **task horizon is immune to inference latency** because horizon is defined by expert teleop duration, not wall-clock robot time.
4. **Concrete Prompt / Context / Reasoning Wire-Format & Asynchronous Execution**:
   - The interactive architecture diagram and parallel reasoning widget expose exact structured formats:
     - **Running context**: `<plan>...</plan>` and `<memory>...</memory>` fed back into the VLM.
     - **Conditioning metadata**: discrete quality/speed ratings (`quality ★★★★★`, `speed ★★★★☆`) alongside `ADVANTAGE`.
     - **Multi-level outputs**: high-level `task reasoning` (Thinking + Plan + Memory, lowest frequency) $\rightarrow$ mid-level grounded `motion reasoning` (`<think>Lower the right gripper...`, ~0.2–0.5s intervals) $\rightarrow$ `discrete actions` + asynchronous `Action and Video Generation Expert` emitting continuous ~1.0s action chunks (`Now` to `+1s`) and future video predictions (`+1s`, `+4s`) via iterative flow matching, paired with a `Value Expert` predicting `V` and `Q`.
   - **4-camera rig & custom hardware**: Architecture frames explicitly show 4 feeds (`Base camera 0`, `Base camera 1 (rear)`, `Left wrist camera`, `Right wrist camera`) on PI's bimanual mobile robot (`π ARM-4523` visible in frame).
5. **Concrete Failure-Recovery & Real-World Long-Horizon Demos (from Launch Film VTT & Section 4)**:
   - **Real-world mistake recovery anecdotes** (unique to the launch film transcript):
     1. *E-commerce kitting*: Detecting it accidentally picked up too many washers and putting the extra washer back.
     2. *Dialing in espresso (`π₁ Café`)*: Inspecting whether coffee grinds failed to fully clear the portafilter and repeatedly knocking them into the trash.
     3. *Dialing in espresso (`π₁ Café`)*: Recognizing it overshot the grinder dial setting and adjusting it back.
   - **Two-tier real-world evaluation**:
     - *Target-environment adapted workflows*: `π₁ Café` (espresso dialing), `π₁ Kitting` (hardware bagging with scale), `π₁ Wire Harness` (measuring, cutting, stripping, and soldering 4-inch red/black 18 AWG wires onto XT60F positive/negative pins in a bench vise).
     - *Unseen home tasks (up to 30 minutes)*: Unpacking groceries to user-specified locations, cooking a seasoned roasted-vegetable dish from a novel ingredient combination (~20 min expert teleop), and folding/sorting/putting away laundry into user-specified drawers.
6. **Emergent Zero-Shot Cross-Embodiment Insight (Reasoning Helps Transfer!)**:
   - Even without explicit cross-embodiment transfer training, $\pi_1$ jumps from `4.9%` ($\pi_{0.7}$) to `60.5%` ($\pi_1$) and **`70.1%` ($\pi_1$ + reasoning)** across 8 unseen sim platforms — notably showing that **adding reasoning boosts unseen-robot transfer by +9.6 pp** (and up to +18.1 pp on Rethink Sawyer and +18.5 pp on Bimanual Flexiv Rizon 4), while slightly trailing no-reasoning on the *seen* ARX Bimanual (`94.0%` vs. `96.3%`) and UFactory Lite 6 (`57.3%` vs. `63.3%`).
   - On unseen real-world robots (Dexmate Vega-1P mobile manipulator & heavy industrial FANUC CRX-30iA), $\pi_1$ + reasoning reaches **`94.2%`** and **`96.2%`** (`95.2%` average vs. `30.8%` for $\pi_{0.7}$).
7. **Deployment & Product Availability**:
   - $\pi_1$ is being released to partners via Physical Intelligence's **Pi API beta program** (`https://www.pi.website/blog/api-beta`, waitlist at `https://www.pi.website/waitlist`), framed as moving toward *"prompt[ing] robots in the same way as we prompt AI assistants or coding agents today."*

---

## 10. Complete External Links & Media Asset Directory

### Linked PI Blog Posts, Papers & External References

| Link Text in Blog | Destination URL | Context / Section |
|---|---|---|
| `π1.pdf` | `https://www.pi.website/download/pi1.pdf` | Article header (technical report) |
| `folding a shirt` / `π0 series` | `https://www.pi.website/blog/pi0` | Section 1 & Section 7 ($\pi_0$ post) |
| `π0.5` | `https://www.pi.website/blog/pi05` | Section 1 ($\pi_{0.5}$ post, 8s horizon) |
| `advantage-conditioned reinforcement learning` | `https://www.pi.website/blog/pistar06` | Section 2 ($\pi^*_{0.6}$ RL post) |
| `peeling a vegetable` / `π0.7` | `https://www.pi.website/blog/pi07` | Section 1 ($\pi_{0.7}$ post, 39s horizon) |
| `striking a match` | `https://www.pi.website/research/real_time_chunking` | Section 1 (Real-Time Chunking research) |
| `METR Time Horizon study` | `https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/` | Section 1 & Section 3 (inspiration for task horizon metric) |
| `also noted by other researchers` | `https://robocurve.org/blog/six-easy-tasks/` | Section 3 (dexterity/precision limits of GPT-6.2 Astra & Fable 5.2) |
| `API` | `https://www.pi.website/blog/api-beta` | Section 7 (Pi API beta announcement) |
| `apply here` | `https://www.pi.website/waitlist` | Section 7 (Pi API beta waitlist) |

### Embedded Video Asset URLs Found in DOM

- Main launch film (3:21): `https://website.pi-asset.com/pi-1/release/compressed-v1/pi1_main_compressed.mp4` *(full VTT transcript extracted in Section 1)*
- Challenge task (wire harness, 0:54): `https://website.pi-asset.com/pi-1/release/task-ios-v1/assemble-wire-harness-v2.mp4`
- Parallel reasoning demo (classroom desk, 3 views):
  - `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk.mp4`
  - `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk-left-wrist.mp4`
  - `https://website.pi-asset.com/pi-1/release/hierarchy-tidy-classroom-desk-right-wrist.mp4`
- Procedural prompt example (sweater hanging, teleop 46s): `https://website.pi-asset.com/pi-1/release/carousel-ios-v1/carousel-sweater-hanging.mp4`
- Workflow films:
  - `https://www.pi.website/videos/pi1-title-previews/espresso.mp4?v=standalone-titles`
  - `https://www.pi.website/videos/pi1-title-previews/packing.mp4?v=standalone-titles`
  - `https://www.pi.website/videos/pi1-title-previews/wireHarness.mp4?v=standalone-titles`
- Uncut household task films:
  - `https://website.pi-asset.com/pi-1/release/task-ios-v1/unpack-groceries-v3.mp4`
  - `https://website.pi-asset.com/pi-1/release/compressed-v1/pi1_cooking_standalone_compressed.mp4`
  - `https://website.pi-asset.com/pi-1/release/task-ios-v1/fold-laundry-v2.mp4`

---

## 11. Snapshot Coverage & Inaccessible / Dynamic Assets

Because the local source is a static SingleFile DOM snapshot (and direct HTTP access to `pi.website` is gated by a Vercel Security Checkpoint), **100% of visible prose, headings, anchors, chart datasets, VLM/ablation/embodiment numbers, error bars, links, and the full launch-film VTT transcript were extracted**, while the following dynamic/video-only elements were not expanded or playable inside the static HTML and are explicitly flagged (never guessed):

1. **Video streams (video-only visuals)**: All 14 linked `.mp4` videos are hosted externally; only embedded JPEG poster frames (`π₁ Café`, `π₁ Kitting`, `π₁ Wire Harness`, `Tidying a classroom desk`, and the 4-camera architecture diagram frames) and the full WebVTT subtitle track of `pi1_main_compressed.mp4` were inspected.
2. **Inactive interactive carousel tabs (unmounted in static React DOM)**:
   - `#pi1-challenge-tasks`: Full prompt text for the 3 inactive tabs (`Unpack groceries`, `Cook a dish`, `Put away laundry`) was not pre-rendered in the DOM (only the active `Assemble wire harness` prompt was mounted).
   - Parallel reasoning demo (`wide_3`): Live traces for `Packing a box` and `Putting groceries away` were not pre-rendered (only `Tidying a classroom desk` was mounted).
   - `#pi1-example-videos`: Full prompts and teleop times for the 12 inactive tabs (`Paint cleanup`, `Counter bussing`, `Box flap opening`, `Battery packing`, `Drill case closing`, `Napkin fold`, `Plate stacking`, `Makeup bag unzip`, `Dish putaway`, `Sanitizer righting`, `Tape order packing`, `Desk supply putaway`) were not pre-rendered (only `Sweater hanging` was mounted).
3. **Collapsed accordions & closed Radix tooltips/modals**:
   - The 6 expandable description panels beneath the 3 workflow videos and 3 household videos (`aria-expanded="false"`, `hidden=""`) contained empty `<p></p>` elements in the static snapshot (React dynamically populates their prose on click).
   - Two architecture diagram hover previews (`"The boxes remain inside the bag, so..."` and `"<think>Lower the right gripper beside the..."`) had closed Radix tooltips (`data-state="closed"`).
   - The two inline real-world cross-embodiment example triggers (`"Dexmate examples"` and `"FANUC examples"`) had `data-state="closed"` modals.
   - Chart hover tooltips (`data-state="closed"`) and the `Log Scale` view toggle were unclicked, though 100% of underlying numeric data points were mathematically recovered from the SVG/CSS coordinates.
