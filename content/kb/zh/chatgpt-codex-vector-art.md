---
title: 如何用 ChatGPT Codex 生成矢量图
description: 用你自己 ChatGPT 套餐里的 OpenAI Codex 生成作品，再在 VTracer 中描摹成 SVG。工作原理、画风、草图，以及什么会发到哪里。
published: 2026-11-22
---

**Codex** 是 OpenAI 的编程智能体，包含在 ChatGPT 套餐中，它也能生成图片。VTracer 的 [Gen AI 实验室](/kb/gen-ai-lab)可以用你的 Codex 来作画，再在你自己的电脑上把它描摹成 SVG 矢量图。与实验室的本地模型不同，Codex 在 OpenAI 的云端运行：不需要下载任何东西，也不需要 GPU，但你的提示词会发送给 OpenAI，生成也会占用你 ChatGPT 套餐的额度。

## Codex 一览 {#codex-at-a-glance}

| | |
| --- | --- |
| 出品方 | OpenAI |
| 图像模型 | gpt-image-2，Codex 内置的图像生成 |
| 运行位置 | OpenAI 的云端 |
| 账号 | 你自己的 ChatGPT 套餐，在 Codex 中登录 |
| 费用 | 计入你的 Codex 使用额度 |
| 下载与内存 | 无：除了描摹，本地什么都不运行 |
| 图片尺寸 | 在我们的测试回合中约 1,250 × 1,250 像素，有时是竖版或横版 |
| 图生图 | 支持：草图和参考图 |
| 什么会离开你的机器 | 你的提示词，以及任何草图或参考图 |

根据 OpenAI 的文档，Codex 的[内置图像生成](https://developers.openai.com/codex/image-generation)使用 gpt-image-2，并计入你的 Codex 总体使用额度；平均而言，生成图片消耗额度的速度是不含图片的对话轮次的 **3 到 5 倍**，具体取决于质量和尺寸。Codex 包含在 ChatGPT 的 Free、Go、Plus、Pro、Business、Edu 和 Enterprise 套餐中；哪些套餐包含图像生成、额度用完后会怎样，参见 [Codex 定价](https://developers.openai.com/codex/pricing)。


## 在 VTracer 中设置 Codex {#set-up-codex-in-vtracer}

只需设置一次。VTracer 不会替你登录 OpenAI：Codex 有它自己的登录，VTracer 在你的机器上运行它。

1. 在 **Gen AI** 标签页中，点击**设置**按钮，也就是**模型**区域里菜单旁边的齿轮。
2. 在**模型**窗口中，打开**供应商**标签页，按照其中的说明操作：安装 [Codex CLI](https://developers.openai.com/codex/cli)，并用你的 ChatGPT 账号登录。如果你把 Codex 装在了标准位置以外的地方，请在 **OpenAI Codex** 下方的输入框里填入其 `codex` 程序的路径。找到 Codex 并登录后，它的名称旁会显示一个绿点，以及你的账号、Codex 版本和你的套餐；右侧的按钮可以重新检查。
3. 打开模型菜单。**OpenAI Codex** 现在列在**供应商**下面，标着**已登录**。选择它。

![VTracer 应用的 Gen AI 标签页，模型菜单已展开。菜单旁边的设置按钮标记为 1。菜单中，在 Stable Diffusion、FLUX 和 Z-Image 下方，供应商分组列出了 OpenAI Codex，标着已登录，并标记为 3。](/kb/images/chatgpt-codex-vector-art/model-menu.svg "第 1 步：模型菜单旁边的设置按钮。第 3 步：菜单中已登录的 OpenAI Codex。")

![模型窗口的供应商标签页，标记为 2。上面说明生成在供应商那里进行，通过它自己的工具和你自己的账号，你的提示词会离开这台机器。下方，OpenAI Codex 显示一个绿点、Codex 版本和套餐，下面的输入框里是 codex 程序的路径；这张卡片标记为 2。](/kb/images/chatgpt-codex-vector-art/codex-settings.svg "第 2 步：供应商标签页，Codex 已登录。输入框里是 Codex 的路径，用于安装在标准位置以外的情况。账号的电子邮箱在这里做了模糊处理。")

## 如何在 VTracer 中用 Codex 生成矢量图 {#how-to-generate-vector-art-with-codex-in-vtracer}

1. 在 **Gen AI** 标签页中，从模型菜单选择 **OpenAI Codex**。
2. 输入一个**主体**和任意**细节**，并选一种[画风](/kb/art-styles)。全部八种画风都可以用于 Codex。
3. **生成。** VTracer 把提示词发送给 Codex，收到图片后，在你的设备上用 VTracer 2 描摹，背景会被去除。

![左边是 Codex 生成的一只卡通红狐，1254 × 1254 像素，张嘴微笑。右边是同一只狐狸，描摹成 42 条路径的 SVG。](/kb/images/chatgpt-codex-vector-art/round.svg "一个回合：Codex 返回的图片，以及 VTracer 2 在你的设备上从中描摹出的 SVG。")

Codex 返回的图片比本地模型的更大，所以 VTracer 在描摹前放大得更少。在我们的测试中，一个回合约 50 秒，快慢取决于 OpenAI 的服务器，而不是你的硬件。

## Codex 的各种画风 {#the-art-styles-with-codex}

下面是 Codex 以八种画风生成并描摹的 *a single red fox sitting*（一只坐着的红狐）：

![两排共八只描摹后的红狐，每只都标有编号、画风、路径数和 SVG 大小：墨线、扁平设计、剪贴画、卡通、镂版、低多边形、麻胶版画和线稿。](/kb/images/chatgpt-codex-vector-art/styles.svg "一只坐着的红狐，八种画风，由 Codex 生成。每张下方：SVG 中的路径数及其大小。")

- **忠于画风。** Codex 紧跟风格指令：镂版是一个只有 10 条路径的单一剪影，扁平设计和剪贴画的狐狸都不到 30 条。
- **需要时细节丰富。** 墨线、低多边形、麻胶版画和线稿都画得很精细，有数百条路径。想要小巧、可编辑的 SVG，就选更简单的画风。
- **图片更大，细节更多。** Codex 的图片约 1,250 像素，比本地模型的 512 像素图片包含更多细节。

可以把这些与 Z-Image Turbo 画的同一主体对比，见[画风](/kb/art-styles)。

## 从草图开始 {#from-a-sketch}

Codex 也能从你的画出发。和所有草图回合一样，VTracer 先清理照片，把你的铅笔线条从纸面上提取成干净的墨线，随你的提示词一起发送给 Codex 的，正是这幅干净的线稿：

![一张铅笔草图的照片，画的是灰色纸上的三只猫；同一张草图被清理成白底上清晰的黑色墨线；然后是描摹成 SVG 的 Codex 结果：三只猫分别涂成橙色、灰色和黑白相间，每只的姿势都与草图相同。](/kb/images/chatgpt-codex-vector-art/sketch.svg "三只猫：照片、VTracer 从中提取的干净墨线，以及 Codex 以它为参考生成的结果。")

Codex 保留了画中的姿势、眨眼、条纹尾巴和斑块，并为每只猫上了各自的颜色。草图和参考图有何区别，参见[文生图与图生图](/kb/text-to-image-and-image-to-image)。

## 隐私与权利 {#privacy-and-rights}

- **发送给 OpenAI 的：** 你的提示词，以及你使用的草图或参考图。这是 Gen AI 实验室中唯一会让数据离开你机器的生成方式；使用本地模型时，什么都不会离开。
- **留在你设备上的：** 描摹、你的 SVG，以及 VTracer 中的其他一切。
- **你的图片：** 你可以如何使用 Codex 生成的内容，受 OpenAI 的[使用条款](https://openai.com/policies/terms-of-use/)约束。


## 最适合 {#best-for}

已经有 ChatGPT 套餐的人、没有强力 GPU 的电脑，以及能受益于 Codex 的提示词遵循能力和更大图片的作品。想让一切都留在你的设备上，请使用本地模型：参见[哪个 AI 图像模型最适合做矢量图？](/kb/ai-models-for-vector-art)
