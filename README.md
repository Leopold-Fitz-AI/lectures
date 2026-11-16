# Spring 2026 CS336 Lectures

Stanford **CS336: Language Modeling from Scratch** 的课程讲义。仓库包含两类材料：

- `lecture_XX.py`：**可执行讲义**。不仅包含文字和代码，还记录每一步的变量值，可在浏览器中逐行调试。
- `lecture_XX.pdf`：普通 PDF 讲义，可直接阅读。

本仓库已经配置为使用 `uv` 管理 Python 环境、使用 edtrace + Vite 展示讲义。无需 GPU 即可阅读已生成的执行轨迹。

## 1. 快速开始

### 环境要求

- Python >= 3.11
- [uv](https://docs.astral.sh/uv/)
- Git
- Node.js >= 20 和 npm

在仓库根目录执行：

```bash
# 安装锁定版本的 Python 依赖（自动创建 .venv）
uv sync

# 获取讲义浏览器（已存在时跳过）
test -d edtrace || git clone https://github.com/percyliang/edtrace

# 安装前端依赖
npm run frontend:install
```

启动本地讲义浏览器：

```bash
npm run dev
```

打开第一课：

**<http://localhost:5173/?trace=var/traces/lecture_01.json>**

也可以打开 <http://localhost:5173>，按 `g`，输入 `lecture_01`。仓库已包含可执行讲义的预生成轨迹，因此只阅读时不必重新执行 Python 文件。

## 2. 如何高效学习

建议对每一课采用以下流程，而不是只把文字读一遍：

1. **先了解全局**：阅读讲义文字，记录本课要回答的 2–3 个核心问题。
2. **逐行跟踪**：在浏览器中执行代码，观察右侧/行内的变量值、shape、dtype 和内存变化。
3. **先预测再单步**：按下一步之前，先预测变量值或计算结果，再用执行轨迹验证。
4. **脱离轨迹复现**：在自己的 `notes.md` 或新 Python 文件中写出关键公式和最小实现。
5. **修改并验证**：复制原讲义后修改参数或算法，重新生成轨迹，比较结果。

例如，复制第一课进行实验，不直接改动原始课程材料：

```bash
cp lecture_01.py my_lecture_01.py
uv run python -m edtrace.execute -m my_lecture_01
```

然后访问：

```text
http://localhost:5173/?trace=var/traces/my_lecture_01.json
```

### 推荐顺序

| 阶段 | 材料 | 重点 |
| --- | --- | --- |
| 基础 | `lecture_01` | Tokenizer、UTF-8、BPE，理解压缩率与词表的权衡 |
| 基础 | `lecture_02` | 张量、FLOPs、显存、算术强度、训练资源估算 |
| 系统 | `lecture_06` | GPU、benchmark/profile、Triton、算子融合与 tiling |
| 系统 | `lecture_07` | 集合通信、数据/张量/流水线并行 |
| 推理 | `lecture_10` | KV cache、量化、投机采样、continuous batching |
| 评估 | `lecture_12` | Perplexity、能力/安全评估、评估有效性 |
| 数据 | `lecture_13` | 数据来源、版权、Common Crawl 与数据集案例 |
| 数据 | `lecture_14` | 文本转换、过滤、MinHash 去重、数据混合 |
| 拓展 | `lecture_17` | CLIP、LLaVA、Qwen-VL 等多模态模型 |

编号不连续的 PDF 课程可穿插阅读。每课后尝试回答：“这个设计减少了什么资源开销，又付出了什么代价？”

### 浏览器快捷键

| 按键 | 操作 |
| --- | --- |
| `l` / `→` | 前进一步，会进入函数 |
| `h` / `←` | 后退一步 |
| `j` / `Shift + →` | 向前单步跳过，不进入函数细节 |
| `k` / `Shift + ←` | 向后单步跳过 |
| `u` | 执行到离开当前函数 |
| `R` | 显示/隐藏原始代码 |
| `e` | 显示/隐藏行内变量值 |
| `E` | 显示/隐藏全局变量面板 |
| `N` | 显示/隐藏笔记 |
| `A` | 开关逐步动画 |
| `g` | 跳转到另一份执行轨迹 |

代码中的 `# @inspect variable` 表示记录变量；`# @stepover` 表示默认跳过该行内部细节。学习自己编写的代码时也可以添加这些标记。

## 3. 重新生成讲义

以第一课为例：

```bash
uv run python -m edtrace.execute -m lecture_01
```

输出位于：

```text
var/traces/lecture_01.json
```

生成其他课程只需替换模块名，**不要加 `.py`**：

```bash
uv run python -m edtrace.execute -m lecture_02
uv run python -m edtrace.execute -m lecture_14
```

也可以在 URL 中使用省略路径的简写形式：

```text
http://localhost:5173/?trace=lecture_02
```

> 注意：`lecture_06`、`lecture_07` 等课程涉及 CUDA、多 GPU 或 profiling。普通电脑可能无法完整重新执行，但可以直接学习仓库已提供的 JSON 轨迹。需要远程 GPU 时可参考 `modal_execute.py`；使用 Modal 前需自行安装、登录并配置额度。

## 4. 常见问题

### `uv sync` 在 Intel Mac 上提示没有 PyTorch wheel

`pyproject.toml` 已为 Intel macOS 约束 PyTorch < 2.3，并配套 NumPy < 2；其他平台仍使用锁文件中的新版 PyTorch。修改依赖后执行：

```bash
uv lock
uv sync
```

可用下面的命令检查张量与 NumPy 是否正常工作：

```bash
uv run python -c "import torch; print(torch.arange(6).reshape(2, 3).numpy())"
```

### npm 缓存出现 `EACCES`

不要修改全局目录权限，改用项目内缓存：

```bash
cd edtrace/frontend && npm ci --cache ../../.npm-cache
```

`.npm-cache/`、`.venv/` 和 `node_modules/` 均已被 Git 忽略。

### 页面打开但提示找不到 JSON

确认：

1. 在**仓库根目录**运行 `npm run dev`；
2. URL 使用 `?trace=var/traces/lecture_01.json`，而不是原示例中不存在的 `sample.json`；
3. 对应文件存在于 `var/traces/`；若不存在，先重新生成讲义。

## 5. 发布到网站（可选）

以下步骤只用于更新静态网站，不影响本地学习：

```bash
mkdir -p dist
(cd dist && ln -sfn ../var var && ln -sfn ../images images)
export VITE_EDTRACE_BASE_DIR=/$(basename "$PWD")
export VITE_EDTRACE_DIST_DIR=$PWD
npm run build

git add index.html assets
git commit -m "Update lecture website"
git push
```
