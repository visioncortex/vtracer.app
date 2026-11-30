---
title: "AI 图像生成器如何工作：扩散模型详解"
description: 扩散模型把噪声一步步变成图片。它如何工作，文本编码器、潜变量和步数是什么，Stable Diffusion、FLUX 等模型系列又有何不同。
published: 2026-11-22
---

如今几乎所有在用的 AI 图像生成器，从 Stable Diffusion 到 FLUX，都是**扩散模型**。原理说起来很简单：从纯噪声开始，每次去掉一点，直到只剩下一幅图。图里画的是什么，由你的提示词引导。弄懂这个过程，生成作品时看到的大多数现象就都说得通了：为什么同一个提示词每次给出的图都不一样，为什么有的模型只要四步、有的要五十步，为什么有的模型比别的更听指令。

## 从噪声到图片 {#from-noise-to-a-picture}

扩散模型的训练任务很简单。拿一张真实的图片，往上面加一些随机噪声，然后让模型预测这些噪声，以便把它们再去掉。在数百万张图片上、在从淡淡的颗粒到满屏雪花的各种噪声强度下反复训练，模型就学会了图片在被噪声掩埋的每个阶段是什么样子。[Ho、Jain 和 Abbeel 在 2020 年](https://arxiv.org/abs/2006.11239)证明了这种方法能生成高质量的图片。

生成时，这个过程倒过来运行。模型从随机噪声出发，一步一步预测并去掉其中一部分。每一步都会显露出更多结构：先是大致布局，然后是形状和颜色，最后是细节。

![一排五个方块：先是纯彩色雪花噪点，然后一只狐狸从噪声中隐约浮现，一个比一个清晰，最后是白底上一只干净的卡通狐狸。](/kb/images/diffusion-models/denoising.svg "去噪示意：每一步去掉一部分噪声，直到只剩下图片。真实的模型处理的是图片的压缩版本，而不是这里显示的像素。")

这个过程起始的随机噪声由**随机种子**决定。种子、提示词和模型都相同，得到的图片就相同；换一个种子，就是一张新图。所以 [Gen AI 实验室](/kb/gen-ai-lab)会显示每个回合的种子。

## 模型的组成部分 {#the-parts-of-a-model}

一个现代的文生图模型，其实是三个模型协同工作：

- **文本编码器**读取你的提示词，把它变成图像模型能用的数字。较早的模型使用 CLIP，它的训练目标是把图片和说明文字配对；较新的模型使用完整的语言模型，比如 T5 或 Qwen3，能理解更长、更精确的指令。
- **去噪器**负责生成。较早的模型使用 **UNet**，一种专为图像设计的网络。较新的模型使用**扩散 Transformer**，与语言模型同类的架构，扩展性更好，也更贴合提示词。
- **自编码器**，常被称为 VAE。直接处理全尺寸像素会很慢，所以去噪器处理的是图片的一个小型压缩版本，称为**潜变量**（latent），再由自编码器把完成的潜变量转回像素。这正是 Stable Diffusion 背后的思路，由 [Rombach 等人以“潜在扩散”之名提出](https://arxiv.org/abs/2112.10752)。

## 步数、引导与 Turbo 模型 {#steps-guidance-and-turbo-models}

经典的扩散模型需要 25 到 50 **步**，每一步都完整运行一次去噪器，并且使用**无分类器引导**（classifier-free guidance）：每步运行两次模型，一次带提示词、一次不带，再把结果推向提示词的方向（[Ho 和 Salimans](https://arxiv.org/abs/2207.12598)）。这样很准确，但很慢。

**Turbo** 模型和**蒸馏**模型经过训练，能用少得多的步数完成同样的工作，通常是 1 到 8 步，而且不需要单独的引导过程。一个慢而准的教师模型，训练出一个能直接跳到好结果的快速学生模型。SD-Turbo 和 SDXL-Turbo 背后的[对抗扩散蒸馏](https://arxiv.org/abs/2311.17042)（Adversarial Diffusion Distillation）是最早做到单步生成的方法之一。正是蒸馏模型让在笔记本电脑上生成变得可行，Gen AI 实验室运行的也正是它们。

在 Gen AI 实验室中，步数是一项设置。每个模型都从适合它的值开始，你可以调高以获得更多细化，也可以调低以提升速度；对蒸馏模型来说，超出它训练时那几步之后，收益就很有限了。

许多较新的模型，包括 FLUX，用**流匹配**（flow matching，也称整流，rectified flow）训练，学习沿一条直线路径把噪声推向图片，因此所需步数更少（[Lipman 等人](https://arxiv.org/abs/2210.02747)、[Liu 等人](https://arxiv.org/abs/2209.03003)）。

## 在你自己的设备上运行模型 {#running-models-on-your-own-device}

这些模型的完整版本很大：最大的有几十 GB。为了在普通电脑上运行，每个部分都要经过**量化**：用更少的位数存储其中的数字，8 位或 4 位而不是 16 位，这样下载体积和所需内存都会缩小，质量只略有损失。Gen AI 实验室里的模型都经过这样的量化，最小的约 2 GB，最大的约 12 GB。

## 模型系列 {#the-model-families}

Gen AI 实验室运行来自三个系列的五个模型：

| 模型 | 出品方 | 发布时间 | 去噪器 | 文本编码器 | 下载大小 | 所需内存 |
| --- | --- | --- | --- | --- | --- | --- |
| [SD-Turbo](/kb/stable-diffusion-vector-art) | Stability AI | 2023 年 11 月 | UNet，从 Stable Diffusion 2.1 蒸馏而来 | CLIP | 2.0 GB | 4 GB |
| [SDXL-Turbo](/kb/stable-diffusion-vector-art) | Stability AI | 2023 年 11 月 | UNet，从 SDXL 1.0 蒸馏而来 | 两个 CLIP 编码器 | 4.1 GB | 6 GB |
| [FLUX.1 schnell](/kb/flux-vector-art) | Black Forest Labs | 2024 年 8 月 | 12B 扩散 Transformer | T5-XXL 和 CLIP | 12.4 GB | 16 GB |
| [FLUX.2 klein 4B](/kb/flux-vector-art) | Black Forest Labs | 2026 年 1 月 | 4B 扩散 Transformer | Qwen3-4B | 5.1 GB | 8 GB |
| [Z-Image Turbo](/kb/z-image-vector-art) | 阿里巴巴 Tongyi-MAI | 2025 年 11 月 | 6B 扩散 Transformer | Qwen3-4B | 6.5 GB | 8 GB |

**所需内存**是在 512 × 512 下生成时需要的空闲内存：在 Apple 芯片上是统一内存，在独立 GPU 上是显存，显存不够时可以回退到系统内存。模型本身大约占用其下载大小，再加上运算所需的空间。参见[硬件与性能](/kb/hardware-and-performance)。

<!-- Download: the quantized files the app installs (SD-Turbo and SDXL-Turbo at 8 bits, the others at 4 bits, with an 8-bit T5 for FLUX.1), from the app's model index. -->

实验室也可以用 **OpenAI Codex** 生成，它在 OpenAI 的云端运行 gpt-image-2，用的是你自己的 ChatGPT 套餐，无需下载任何东西：参见[如何用 ChatGPT Codex 生成矢量图](/kb/chatgpt-codex-vector-art)。

### 模型从哪里来 {#where-the-models-come-from}

VTracer 不制作也不分发这些模型。当你在 Gen AI 实验室中选择一个模型时，应用会直接从 Hugging Face 下载它（来自发布方自己的仓库，或社区对发布方模型的量化版本），并安装到你的设备上。下载之前，你需要接受该模型的许可协议，这是你与发布方之间的协议。每个模型的指南都附有其来源和许可协议的链接。

几代模型之间的规律很清楚。2023 年的 Stability 模型小而快，但它们的 CLIP 文本编码器对提示词的理解比较粗略。较新的 Transformer 模型把去噪器与真正的语言模型搭配在一起，对*纯白背景*或*平涂，不要渐变*这类指令的遵循要忠实得多；当图片要拿去描摹时，这一点非常重要。[哪个 AI 图像模型最适合做矢量图？](/kb/ai-models-for-vector-art)用相同的提示词对比了全部五个模型。

## 从文字出发，还是从图片出发 {#from-text-or-from-an-image}

以上描述的都是**文生图**：从噪声和提示词生成。扩散模型也可以从一张现有的图片出发，比如你的草图：先给它加一些噪声，再从那里开始去噪。这就是**图生图**，[从铅笔草图到矢量图](/kb/pencil-to-vector)就是这样工作的。参见[文生图与图生图](/kb/text-to-image-and-image-to-image)。
