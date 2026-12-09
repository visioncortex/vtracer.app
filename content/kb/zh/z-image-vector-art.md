---
title: 如何用 Z-Image Turbo 生成矢量图
description: Z-Image Turbo 是从提示词到矢量图的最佳模型：支持所有画风和多种动漫风格，SVG 最干净。如何在 VTracer 中运行，附示例。
published: 2026-11-22
---

**Z-Image Turbo** 是阿里巴巴 Tongyi-MAI 实验室推出的开放图像生成模型，也是 VTracer [Gen AI 实验室](/kb/gen-ai-lab)中把提示词变成矢量图的最佳模型。它能驾驭所有画风，从单色镂版到低多边形和麻胶版画，能适应多种动漫和插画风格，画出的作品也最便于描摹：平涂的颜色、简单的形状和纯色背景，得到的 SVG 路径少、文件小。它在你自己的电脑上运行，并且可以免费商用。

## Z-Image Turbo 一览 {#z-image-turbo-at-a-glance}

| | |
| --- | --- |
| 出品方 | 阿里巴巴 Tongyi-MAI |
| 发布时间 | 2025 年 11 月 |
| 模型 | 60 亿参数的扩散 Transformer，从 Z-Image 蒸馏而来以提升速度 |
| 文本编码器 | Qwen3-4B，一个语言模型，因此能遵循详细的指令 |
| 推荐步数 | 8 |
| 下载大小 | 6.5 GB |
| 所需内存 | 8 GB |
| 下载来源 | [leejet/Z-Image-Turbo-GGUF](https://huggingface.co/leejet/Z-Image-Turbo-GGUF)，[Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) 的量化版本；文本编码器来自 [unsloth/Qwen3-4B-GGUF](https://huggingface.co/unsloth/Qwen3-4B-GGUF)，自编码器来自 [second-state/FLUX.1-schnell-GGUF](https://huggingface.co/second-state/FLUX.1-schnell-GGUF) |
| 许可协议 | Apache 2.0：允许商用 |

VTracer 不分发该模型：当你安装它时，应用会从上面的仓库下载，你需要接受它的许可协议，这是你与发布方之间的协议。

它的架构是单流扩散 Transformer：文本和图像在同一个共享序列中处理。Z-Image 还经过训练，能在图中渲染中文和英文文字，它的语言模型文本编码器也能读懂这两种语言。资料来源：[模型卡](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)和 [Z-Image 论文](https://arxiv.org/abs/2511.22699)。

## 如何在 VTracer 中用 Z-Image Turbo 生成矢量图 {#how-to-generate-vector-art-with-z-image-turbo-in-vtracer}

![模型窗口的本机标签页，标记为 1。上面说明模型在本机运行，下载来自发布方，你是许可的被授权人。Z-Image 下的 Z-Image-Turbo（6.1 GB）标记为 2；它已经安装，所以按钮显示为卸载。](/kb/images/gen-ai-lab/install-z-image.svg "本机标签页（1）和 Z-Image Turbo（2）。点击安装即可下载模型；装好之后，按钮会变成卸载。")

1. 打开 **Gen AI** 标签页，点击**设置**按钮，也就是**模型**区域里菜单旁边的齿轮。在**模型**窗口的**本机**标签页中，点击 **Z-Image Turbo** 旁边的**安装**。应用会从 Hugging Face 下载并安装它：约 6.5 GB。之后它可以离线运行。
2. 关闭窗口，从模型菜单中选择 **Z-Image Turbo**。
3. 输入一个**主体**，比如*一只坐着的红狐*，再加上任意**细节**。
4. 选一种[画风](/kb/art-styles)。Z-Image Turbo 支持所有画风。
5. **生成。** 实验室在你的设备上生成图片，并用 VTracer 2 描摹，背景会被去除。
6. 多试几个**随机种子**，给喜欢的回合加星，然后保存 SVG。

## 所有画风 {#every-art-style}

Z-Image Turbo 能忠实遵循实验室里的每一种[画风](/kb/art-styles)。画风一览图就是用它做的：一条提示词 *a red fox sitting*（一只坐着的红狐），一个种子，九种画风。

![Z-Image Turbo 生成并描摹的九只红狐，标有编号和名称：无、墨线、扁平设计、剪贴画、卡通、镂版、低多边形、麻胶版画和线稿。](/kb/images/art-styles/styles.svg "同一条提示词和种子，九种画风，全部由 Z-Image Turbo 生成。")

每种画风都呈现出截然不同的样貌，而不是同一种样子的变体，而且都便于描摹：从 2 条路径的单色镂版，到 90 条路径、细节丰富的墨线狐狸。

## 多种风格的动漫 {#anime-in-many-styles}

这种多面性同样适用于动漫和漫画。在提示词里描述风格，Z-Image Turbo 就会照着画：

![Z-Image Turbo 生成并描摹的四个短发动漫女孩：大头、平涂颜色的 Q 版；眼睛闪亮、粉彩色头发的少女漫画女孩；粗黑墨线的少年漫画女孩；以及粗轮廓、低饱和配色的复古赛璐璐动画女孩。路径数在 22 到 233 条之间。](/kb/images/z-image-vector-art/z-image-turbo.svg "Z-Image Turbo，描摹后：Q 版、少女漫画、少年漫画墨线和复古赛璐璐动画风格，主体和种子都相同。")

| 风格 | 提示词开头 | 路径数 | SVG 大小 |
| --- | --- | --- | --- |
| Q 版 | *chibi anime style, cute, big head, flat colors* | 22 | 18 KB |
| 少女漫画 | *shoujo manga illustration, big sparkling eyes, flowing hair, flat pastel colors* | 215 | 88 KB |
| 少年漫画 | *shonen manga style, dynamic ink, bold lines, black and white* | 233 | 72 KB |
| 复古动画 | *vintage anime cel art, flat colors, thick outlines, muted palette* | 91 | 40 KB |

每条提示词后面都接着 *of a girl with short hair, pure white background, centered, simple composition*，种子也相同。

## 它擅长什么 {#what-it-does-well}

- **多才多艺。** 所有画风和各种插画风格，每种都画得各具特色。
- **形状最少。** 在[我们的对比](/kb/ai-models-for-vector-art)中的测试提示词上，它的描摹结果平均 70 条路径、29 KB，是所有模型中最小的。
- **听从指令。** *纯白背景*、*居中*、*平涂*：提示词怎么说，它就怎么做，所以几乎不需要清理。
- **平涂、图形化的色彩。** 阴影只保留到风格所需的程度，而这正是能描摹成干净矢量形状的画面。

它的克制偶尔会过头：遇到非常柔和的粉彩风格提示词时，它有时会画得太淡，五官几乎消失。写明你想要的颜色，或者选一种更醒目的画风。

## 提示词技巧 {#prompt-tips}

- **写句子，而不是罗列标签。** Qwen3 文本编码器能理解自然语言，所以*一只坐着的红狐，橙白相间的毛*比一堆关键词效果更好。
- **写明颜色。** 除非另有要求，Z-Image 会让配色保持克制。
- **主体保持简单。** 单一主体，完整而居中，描摹效果最好。

## 最适合 {#best-for}

几乎所有从提示词开始的工作：标志、图标和吉祥物，贴纸和模切，指定风格的动漫和插画，切割机和激光加工，以及任何需要小巧、可编辑 SVG 的场合。如果不确定用哪个模型，就从这个开始。要从草图出发或编辑现有图片，请改用 [FLUX.2 klein](/kb/flux-vector-art)。可以在[哪个 AI 图像模型最适合做矢量图？](/kb/ai-models-for-vector-art)中把它与其他模型对比。

## 从草图开始 {#from-a-sketch}

Z-Image Turbo 也能在[从铅笔草图到矢量图](/kb/pencil-to-vector)中从你自己的画出发，但它紧贴草图，基本保持你的线条原样，留给模型发挥的余地较少。图生图选 [FLUX.2 klein](/kb/flux-vector-art) 更好。[强度对比](/kb/text-to-image-and-image-to-image#strength)展示了它在两种强度下对同一张草图的生成结果。
