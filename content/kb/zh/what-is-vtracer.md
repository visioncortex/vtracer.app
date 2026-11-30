---
title: 什么是 VTracer？
description: VTracer 在你自己的设备上，把创意、草图和位图变成干净、可编辑的 SVG 矢量图。从最初的想法到完成的矢量图，完整流程一览。
published: 2026-11-21
---

VTracer 是一款矢量化工具：它把 PNG、JPEG、WebP 等位图转换成 SVG 矢量图。有了 VTracer 2，它覆盖了一件矢量作品的全部旅程：从最初的想法，无论是输入的提示词还是画在纸上的草图，一直到设计软件里干净、可编辑的形状。一切都在你自己的设备上运行。

## 从想法到矢量图 {#from-idea-to-vector}

![一排四个步骤：一段文字提示词和一张铅笔草图；一张像素图片；同一个形状的矢量版本，带有锚点；以及在编辑器中被拆开并重新上色的各个形状。](/kb/images/what-is-vtracer/workflow.svg "1 一个想法，可以是提示词，也可以是草图。2 一张图片。3 描摹结果。4 编辑形状。")

### 1. 从一个想法、一张草图或一张图片开始 {#1-start-from-an-idea-a-sketch-or-an-image}

你可以从手头已有的图片开始：标志、剪贴画、插画、一幅画的照片。也可以只从一个想法开始：

- **从提示词到矢量图。** 在 [Gen AI 实验室](/kb/gen-ai-lab)里输入你想要的内容。图像生成模型在应用内、在你的设备上运行，引导式提示词会把它们引向便于描摹的画面。
- **[从铅笔草图到矢量图](/kb/pencil-to-vector)。** 给铅笔草图拍张照，拖进来就行。VTracer 会把你的线条从纸面上提取出来，去掉纸张、阴影和污渍。强度调低，它把草图整理成干净的线稿；调高，则变成完整的彩色作品。

![左边是一只坐着微笑的卡通柯基，已描摹为矢量图；右边是生成它的提示词：柯基、坐着、微笑。](/kb/images/what-is-vtracer/prompt-to-vector.svg "从提示词到矢量图：输入三个词，得到一个完成的 SVG。这只柯基就是应用原样输出的结果，背景已去除。")

<!-- The chips in the figure are the prompt as typed, in English. corgi.svg is the Gen AI lab's own output; prompt-to-vector.svg is drawn from it by scripts/kb-diagrams.py. -->

![一张手机拍摄的铅笔草图照片，画的是一只坐着、尾巴蓬松的狐狸，配上提示词狐狸、坐着、微笑，最终得到同一只狐狸的彩色矢量作品：橙色皮毛，白色胸口和尾尖，深色的腿。](/kb/images/what-is-vtracer/pencil-to-vector.svg "从铅笔草图到矢量图：输入一张手机拍的草图和一句简短的提示词，得到完整的彩色作品，姿态和细节都保留下来。")

### 2. 让图片做好描摹准备 {#2-get-the-image-ready-to-trace}

大多数图片原样拿来并不适合描摹。它们要么太小，要么存成了带压缩噪点的 JPEG，要么充满平滑的颜色过渡。VTracer 2 的深度学习引擎会在描摹任何一条曲线之前，先清理并放大图片，还原原本就有的内容，而不凭空捏造细节。[从 VTracer 1 到 VTracer 2](/kb/vtracer-1-vs-vtracer-2) 解释了这为什么重要。

### 3. 描摹 {#3-trace}

描摹分三个阶段把像素变成形状：把像素归并成颜色区域，把这些区域分层组合成形状，再为它们的轮廓拟合平滑曲线。[矢量描摹的工作原理](/kb/how-vector-tracing-works)会逐一介绍每个阶段。

![VTracer 2 桌面应用正在对比描摹好的老虎吉祥物与原图，侧边栏里是模型、聚合、合成和曲线拟合等参数。](/vtracer2-app-dark.png "VTracer 2 应用：原图和描摹结果并排显示，右侧是描摹设置。")

### 4. 编辑和使用 {#4-edit-and-use}

得到的结果是标准的 SVG。你可以在 Illustrator、Figma、Inkscape 或 Affinity 中打开，也可以直接发送给刻字机、激光切割机或 3D 工具。在**堆叠**模式下，形状是层层叠放的，而不是彼此切割，所以每个形状都保持完整，便于选中、移动和改色。参见[堆叠与镂空](/kb/stacked-vs-cutout)。

![矢量编辑器中一只描摹好的卡通狐狸，它的形状被拖开，可以看到几个完整的堆叠形状。](/pencil/vector-layers.mp4 "矢量编辑器中的堆叠形状：每个都完整，彩色形状下方是一块实色底层。")

## 你能得到什么 {#what-you-get-out}

- **SVG**，可调节曲线简化程度和路径精度。
- **线性、径向和网格渐变**，平滑的颜色依然平滑。
- **堆叠**合成（无孔洞）或**镂空**合成（无接缝）。
- **去除背景**，得到透明画布上的作品。

## VTracer 1 和 VTracer 2 {#vtracer-1-and-vtracer-2}

| | VTracer 1 | VTracer 2 |
| --- | --- | --- |
| 是什么 | 开源的描摹引擎 | 新一代引擎，内置于桌面应用 |
| 怎么用 | 命令行，以及 Rust、Python 和 Node 的库 | macOS、Windows 和 Linux 应用 |
| 描摹之前 | 按图片原样描摹 | 深度学习清理并放大，最高 8 倍 |
| 渐变 | 平涂的颜色区域 | 描摹为渐变 |
| 另外还有 | | Gen AI 实验室、从铅笔草图到矢量图、去除背景 |
| 许可 | MIT，可免费用于任何用途，包括商业用途 | 免费下载；在应用内激活 VTracer 2，可免费试用 |

VTracer 1 将继续开源、免费。如果你要在自己的软件或脚本中描摹图片，它就是可以依托的引擎。用 `cargo install vtracer-cli`、`pip install vtracer` 或 `npm i @visioncortex/vtracer` 安装。

## 一切都留在你的设备上 {#everything-stays-on-your-device}

描摹在本地运行，在 macOS 上由 Metal 加速，在 Windows 和 Linux 上由 Vulkan 加速。你的图片、描摹结果和提示词从不上传，生成模型只需下载一次，保存在你的机器上。描摹不需要联网。

## 接下来去哪里 {#where-to-go-next}

- 刚接触矢量图？从[什么是矢量图？](/kb/what-are-vector-graphics)开始。
- 想知道矢量图能用来做什么？[为什么要把 JPEG 或 PNG 转成矢量图？](/kb/why-convert-images-to-vector)
- 好奇描摹是怎么工作的？[矢量描摹的工作原理](/kb/how-vector-tracing-works)
