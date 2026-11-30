---
title: 哪个 AI 图像模型最适合做矢量图？
description: SD-Turbo、SDXL-Turbo、FLUX.1 schnell、FLUX.2 klein、Z-Image Turbo 同题转 SVG 矢量图：质量、大小、速度与许可对比。
published: 2026-11-22
---

并不是每个图像生成器都擅长生成可以描摹的作品。矢量图需要平涂的颜色、干净的边缘、单一的主体和纯色背景；很多模型放任不管的话，会加上纹理、场景和明暗，描摹后变成成千上万个细小的形状。我们把相同的提示词交给 VTracer [Gen AI 实验室](/kb/gen-ai-lab)里的五个模型，并用 VTracer 2 描摹每个结果，看看哪个模型做出的矢量图最好。

## 相同的提示词，五个模型 {#same-prompts-five-models}

每条提示词先描述一种风格，结尾都是同样的指令：*of a girl with short hair, pure white background, centered, simple composition*（一个短发女孩，纯白背景，居中，构图简单）。每个模型都以 512 × 512 和默认步数运行，大多使用同一个种子。

![一组描摹后的插画：三条提示词，分别是 Q 版贴纸、1950 年代美式漫画和日漫墨线画，每条都由 SD-Turbo、SDXL-Turbo、FLUX.1 schnell、FLUX.2 klein 和 Z-Image Turbo 生成，下方标有路径数和 SVG 大小。SD-Turbo 和 SDXL-Turbo 的结果用背景和细节填满了画面，路径数以百计；FLUX 和 Z-Image 的结果是白底上的单个人物，路径从几十条到几百条不等。](/kb/images/ai-models-for-vector-art/compared.svg "六条测试提示词中的三条，描摹后的结果。每张下方：SVG 中的路径数及其大小。")

在全部六条提示词中，每个模型的典型描摹结果：

| 模型 | 典型路径数 | 典型 SVG 大小 | 是否遵循 *pure white background*？ | 每回合耗时 |
| --- | --- | --- | --- | --- |
| SD-Turbo | 730 | 210 KB | 很少 | 约 8 秒 |
| SDXL-Turbo | 1,260 | 350 KB | 很少 | 约 35 秒 |
| FLUX.1 schnell | 190 | 80 KB | 是 | 约 40 秒 |
| FLUX.2 klein | 130 | 47 KB | 是 | 约 22 秒 |
| Z-Image Turbo | 70 | 29 KB | 是 | 约 38 秒 |

<!-- Medians over the six prompts (scripts/kb-sources/gen-ai/samples.json). Times are generation plus tracing, on our test Mac. -->

## 对比结果说明了什么 {#what-the-comparison-shows}

- **2023 年的模型忽略了一半提示词。** SD-Turbo 和 SDXL-Turbo 吸收了风格词，却没理会 *pure white background* 或 *simple composition*：它们画出了场景、边框、多余的角色和错乱的文字。这些笔触每一笔都会变成形状，所以它们的描摹结果要重好几倍。
- **语言模型文本编码器带来了差别。** 三个较新的模型用大型语言模型读取提示词，它们照着要求做了：一个人物，居中，白色背景。
- **Z-Image Turbo 最适合从提示词到矢量图。** 它能驾驭实验室里的所有画风和大量插画风格，结果最平整、最简洁，通常只有 70 条路径、不到 30 KB，接近插画师亲手画出的效果。偶尔它也会过于克制：有一张动漫肖像出来时苍白褪色。从图片出发时它就没那么强：它紧贴草图，留给自己发挥的余地较少。
- **FLUX.2 klein 最适合图生图。** 在“从铅笔草图到矢量图”中，它保留草图的姿势和表情，同时仍按自己的方式来画；用参考图修改现有图片，它也是最强的。在我们的测试中，它还是现代模型里最快的，但只用提示词时，结果不如 Z-Image Turbo。
- **FLUX.1 schnell 的线条最精细，** 细节和明暗比另外两个现代模型更多，代价是文件更大、下载体积最大、回合最慢。

## 该选哪个 {#which-to-choose}

| 如果你想要 | 选择 |
| --- | --- |
| 从提示词生成作品，支持所有画风，SVG 最干净、最小：从这里开始 | [Z-Image Turbo](/kb/z-image-vector-art) |
| 从你的草图生成作品，或借助参考图编辑现有图片 | [FLUX.2 klein](/kb/flux-vector-art) |
| 精细插画和细腻线条 | [FLUX.1 schnell](/kb/flux-vector-art) |
| 丰富的绘画感细节，可以接受更大的文件 | [SDXL-Turbo](/kb/stable-diffusion-vector-art) |
| 在普通硬件上最快出图 | [SD-Turbo](/kb/stable-diffusion-vector-art) |

## 许可协议 {#licenses}

许可协议约束的是模型，多数情况下也约束你可以用它生成的图片做什么：

| 模型 | 许可协议 | 商业用途 |
| --- | --- | --- |
| SD-Turbo、SDXL-Turbo | [Stability AI Community License](https://stability.ai/license) | 个人以及年收入低于 100 万美元的企业可以商用；超过这一规模，需要向 Stability AI 申请企业许可 |
| FLUX.1 schnell | Apache 2.0 | 允许 |
| FLUX.2 klein 4B | Apache 2.0 | 允许 |
| Z-Image Turbo | Apache 2.0 | 允许 |

VTracer 不分发这些模型：当你选择某个模型时，应用会从 Hugging Face 下载它，你需要接受它的许可协议，这是你与发布方之间的协议。在把它用于商业作品之前，请阅读许可协议原文；这张表只是摘要，不构成法律建议。

## 本地模型之外 {#beyond-the-local-models}

实验室还可以用 **OpenAI Codex** 生成，它在 OpenAI 的云端运行，用的是你自己的 ChatGPT 套餐（[如何用 ChatGPT Codex 生成矢量图](/kb/chatgpt-codex-vector-art)）；也可以把生成任务交给你自己部署的 **sd-server**，它可以运行它支持的任何模型。参见 [Gen AI 实验室](/kb/gen-ai-lab)。

想了解这些模型为何表现如此不同，参见 [AI 图像生成器如何工作](/kb/diffusion-models)。
