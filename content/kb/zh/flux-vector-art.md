---
title: "如何用 FLUX 生成矢量图：FLUX.1 schnell 与 FLUX.2 klein"
description: 在你的电脑上运行 Black Forest Labs 的开放 FLUX 模型，并把结果描摹成 SVG。两个模型有何不同，又该如何使用。
published: 2026-11-22
---

**FLUX** 是 Black Forest Labs 的图像模型系列，这家公司由当初 Stable Diffusion 背后的研究者创立。它的两个开放模型可以在 VTracer 的 [Gen AI 实验室](/kb/gen-ai-lab)中、在你自己的电脑上运行：**FLUX.1 schnell**，体积庞大的初代模型，线条最精细；以及 **FLUX.2 klein**，一个小巧的新模型，速度快，而且从图片出发时是实验室里最好的，无论是你的草图，还是要借助参考图修改的图片。两者都能很好地遵循*纯白背景*这样的指令，而这正是干净的矢量图所需要的。

## 两个模型一览 {#the-two-models-at-a-glance}

| | FLUX.1 schnell | FLUX.2 klein 4B |
| --- | --- | --- |
| 出品方 | Black Forest Labs | Black Forest Labs |
| 发布时间 | 2024 年 8 月 | 2026 年 1 月 |
| 模型 | 120 亿参数的整流（rectified flow）Transformer | 40 亿参数的整流（rectified flow）Transformer |
| 蒸馏方法 | 潜在对抗扩散蒸馏 | 步数蒸馏与引导蒸馏 |
| 文本编码器 | T5-XXL 和 CLIP | Qwen3-4B |
| 推荐步数 | 1 到 4 | 4 |
| 参考图 | 不支持 | 支持 |
| 下载大小 | 12.4 GB | 5.1 GB |
| 所需内存 | 16 GB | 8 GB |
| 下载来源 | [city96/FLUX.1-schnell-gguf](https://huggingface.co/city96/FLUX.1-schnell-gguf) 和 [city96/t5-v1_1-xxl-encoder-gguf](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf)，即 [black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) 及其 T5 编码器的量化版本；CLIP 来自 [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders)，自编码器来自 [second-state/FLUX.1-schnell-GGUF](https://huggingface.co/second-state/FLUX.1-schnell-GGUF) | [leejet/FLUX.2-klein-4B-GGUF](https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF)，[black-forest-labs/FLUX.2-klein-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) 的量化版本；文本编码器来自 [unsloth/Qwen3-4B-GGUF](https://huggingface.co/unsloth/Qwen3-4B-GGUF) |
| 许可协议 | Apache 2.0 | Apache 2.0 |

VTracer 不分发这些模型：当你安装它们时，应用会从上面的仓库下载，你需要接受许可协议，这是你与 Black Forest Labs 之间的协议。两者都采用 Apache 2.0，允许商用。其他 FLUX.2 模型，比如 klein 9B 和 FLUX.2 [dev]，采用非商用许可，不在实验室中。

FLUX 模型用**流匹配**训练，沿一条直线路径把噪声推向图片，并把图像模型与作为文本编码器的大型语言模型搭配在一起，因此能理解又长又精确的提示词。资料来源：[FLUX.1 schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) 和 [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) 的模型卡，以及 Black Forest Labs 发布 [FLUX.1](https://bfl.ai/announcements/24-08-01-bfl) 和 [FLUX.2 klein](https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence) 的公告。

## 如何在 VTracer 中用 FLUX 生成矢量图 {#how-to-generate-vector-art-with-flux-in-vtracer}

![模型窗口的本机标签页，标记为 1。上面说明模型在本机运行，下载来自发布方，你是许可的被授权人。FLUX 下的三个模型标记为 2：已安装的 FLUX.2 klein 4B（4.8 GB），按钮为卸载；以及两种大小的 FLUX.1 schnell（8.1 GB 和 11.6 GB），各有一个安装按钮。](/kb/images/gen-ai-lab/install-flux.svg "本机标签页（1）和 FLUX 模型（2）：已安装的 FLUX.2 klein，以及两种大小、可以安装的 FLUX.1 schnell。")

1. 打开 **Gen AI** 标签页，点击**设置**按钮，也就是**模型**区域里菜单旁边的齿轮。在**模型**窗口的**本机**标签页中，点击 **FLUX.2 klein** 旁边的**安装**。我们推荐它：下载体积不到 FLUX.1 schnell 的一半，内存也只需一半，而且从图片出发时，它是实验室里最好的模型。应用会从 Hugging Face 下载并安装它。只有想要更精细的线条时，才需要另外安装 **FLUX.1 schnell**：它是实验室里下载体积最大的模型，需要 16 GB 内存。
2. 关闭窗口，从模型菜单中选择 **FLUX.2 klein**。
3. 输入一个**主体**和任意**细节**，并选一种[画风](/kb/art-styles)。
4. **生成。** 图片在你的设备上生成，并由 VTracer 2 描摹，背景会被去除。
5. 使用 FLUX.2 klein 时，在左侧那一栏中点击某个回合上的 **⋯** 菜单，选择**用作参考图**，然后描述你想要的改动，再生成一次。下一个回合会延续它的角色或风格。参见[如何用参考图编辑矢量图](/kb/edit-with-a-reference-image)。

## FLUX.2 klein：图生图的首选 {#flux2-klein-the-best-for-image-to-image}

![FLUX.2 klein 的两个描摹结果：一只坐着的卡通狐狸，闭着眼睛露出满足的微笑，74 条路径；以及一个微笑的动漫女孩，粉彩色短发，带柔和的阴影，320 条路径。](/kb/images/flux-vector-art/flux-2-klein.svg "FLUX.2 klein，描摹后：一只狐狸（74 条路径，37 KB），以及一个 1990 年代少女漫画风格的女孩，用网格渐变描摹（320 条路径，173 KB）。")

- **SVG 紧凑。** 干净平整的形状，轮廓清晰：这只狐狸只用了 74 条路径；在[我们的对比](/kb/ai-models-for-vector-art)中的动漫测试提示词上，它的描摹结果平均 130 条。
- **柔和的阴影，依然柔和。** 这个女孩来自对比中的 *1990s shoujo anime*（1990 年代少女动漫）提示词，带有粉彩色的赛璐璐阴影和腮红，用网格渐变描摹。[什么是网格渐变？](/kb/mesh-gradients#mesh-gradients-in-vtracer-2)展示了这抹腮红是如何存储的。
- **不只读得懂英语。** 它的 Qwen3 文本编码器能直接读懂中文：只写 *红狐* 两个字的提示词，会原样交给模型。
- **忠于你的草图，又有自己的发挥。** 在[从铅笔草图到矢量图](/kb/pencil-to-vector)中，它保留草图的姿势和表情，但不只是给你的线条填色：它仍然按自己的方式来画。
- **快。** 在我们的测试中，每个回合约 22 秒，生成加描摹。

只用提示词时，[Z-Image Turbo](/kb/z-image-vector-art) 的结果更好。从图片出发时，就选 FLUX.2 klein。

### 图像编辑的最佳模型 {#the-best-model-for-image-editing}

如果你想修改一张图，而不是画一张新的，FLUX.2 klein 就是该用的模型。把某个回合的结果作为**参考图**交给它，再描述改动：它会保留角色、颜色和姿势，只改你要求的部分。下面，把上面那只狐狸交回给它，提示词是 *smiling, mouth open, open eyes*（微笑，张嘴，睁眼）：

![左边是那只卡通狐狸，闭着眼睛，露出满足的微笑。中间是提示词 smiling、mouth open 和 open eyes。右边是同一只狐狸，颜色、花纹、姿势和尾巴都一样，现在张嘴咧笑，还眨着一只眼。](/kb/images/text-to-image-and-image-to-image/reference.svg "在 FLUX.2 klein 中用参考图编辑：同一只狐狸，新的表情。")

耳朵、花纹、姿势和尾巴几乎原样保留；只有表情变了。可以用它给吉祥物换新的表情或姿势，或者做一套风格统一的作品。参考图的工作原理见[文生图与图生图](/kb/text-to-image-and-image-to-image#reference-images)。

## FLUX.1 schnell：精细的线条 {#flux1-schnell-fine-line-work}

![FLUX.1 schnell 的三幅描摹插画：一只坐着的柯基、一只卡通豚鼠和一辆复古摩托车，路径数在 150 到 1,009 条之间。](/kb/images/flux-vector-art/flux-1-schnell.svg "FLUX.1 schnell，描摹后：一只柯基、一只卡通画风的豚鼠，以及一辆复古摩托车。")

- **细节精细。** 毛发、胡须、镀铬和辐条都清晰呈现，背景也如要求的一样干净。
- **细节越多，路径越多。** 柯基和豚鼠用了 150 到 213 条路径；摩托车零件众多，用了 1,009 条。
- **体积与速度。** 下载体积最大，内存占用最多，在我们的测试中每个回合约 40 秒。

## 提示词技巧 {#prompt-tips}

- **用平实的句子描述。** 两者都用语言模型读取提示词，所以*一只坐着的红狐，橙白相间的毛，平涂颜色*这样的写法效果很好。
- **要求平涂。** 想要更少、更大的形状时，加上*平涂，无阴影*；FLUX.1 尤其容易加阴影。
- **用参考图做成套作品。** 使用 FLUX.2 klein 时，先生成第一个角色，再把它作为每个变体的参考。

## 最适合 {#best-for}

FLUX.2 klein：任何从图片出发的工作，比如在“从铅笔草图到矢量图”中处理你的草图、用参考图编辑，以及成套角色和吉祥物。FLUX.1 schnell：精细插画、线稿和墨线风格，以及要大尺寸打印的作品。可以在[哪个 AI 图像模型最适合做矢量图？](/kb/ai-models-for-vector-art)中把它们与其他模型对比。
