---
title: "从 VTracer 1 到 VTracer 2：噪点、分辨率与渐变"
description: VTracer 1 难以应对 JPEG 噪点、低分辨率和平滑渐变。VTracer 2 的深度学习引擎如何解决这三个问题，且不臆造细节。
published: 2026-11-22
---

VTracer 1 忠实地描摹给它的每一个像素。在干净的作品上，这是它的长处；在其他一切图片上，这又成了它的短处：像素有噪点、数量太少或带有平滑的明暗时，它会把这些问题也一并描摹下来。VTracer 2 在描摹之前加了一步，先把图片修好，再把平滑的颜色描摹成渐变。

![三组局部特写，每组依次是原图、VTracer 1 的描摹结果和 VTracer 2 的描摹结果。一只来自重度压缩 JPEG 的柯基：VTracer 1 在眼睛里留下色斑，毛发边缘参差不齐，VTracer 2 则很干净。一枚来自 144 像素 PNG 的狮子徽章：VTracer 1 的轮廓坑坑洼洼、呈灰色，VTracer 2 的轮廓平滑、呈黑色。一片夕阳天空：VTracer 1 把它涂成一整块平淡的桃色，VTracer 2 保留了渐变。](/kb/images/vtracer-1-vs-vtracer-2/comparison.svg "同样三张图片，分别由 VTracer 1 和 VTracer 2 描摹：一张压缩过的 JPEG、一张小尺寸 PNG 和一片平滑渐变。")

## VTracer 1 的三个局限 {#three-limits-of-vtracer-1}

### JPEG 噪点 {#jpeg-noise}

JPEG 压缩会在边缘周围留下色块和波纹，还会让平涂区域里的颜色漂移。在 VTracer 1 的[聚类](/kb/color-clustering)看来，这些都是真实的颜色变化，于是它们变成色斑、杂点和参差的边缘，每一个都是文件里的一个形状。上面的柯基就是例子：VTracer 1 在眼睛里留下色斑，毛发边缘参差不齐，写出了 305 个形状，而 VTracer 2 只写了 204 个。

### 低分辨率 {#low-resolution}

小图片的每条边缘上只有寥寥几个像素。在上面那枚 144 像素的狮子徽章里，一缕鬃毛只有两三个像素宽，抗锯齿的边缘像素是灰色的。VTracer 1 几乎无迹可循：轮廓坑坑洼洼，灰色的边缘像素还各自变成了灰色形状。[曲线拟合](/kb/curve-fitting)可以把阶梯状的锯齿抹平，却无法还原像素本身没有描述出来的形状。

### 平滑渐变 {#smooth-gradients}

聚类把像素归入一块块平涂颜色的区域，渐变因此无处安放：它要么变成一条条色带，要么像上面的夕阳一样，并成一整块平涂颜色。一片天空、脸颊上的明暗、一轮发光的太阳，描摹之后丢掉的恰恰是让它们好看的那部分。

## VTracer 2 做了什么 {#what-vtracer-2-does}

VTracer 2 在描摹之前加入了一个深度学习引擎。在拟合任何一条曲线之前，它会：

- **去除噪点。** 压缩色块、波纹和颗粒都被清理掉，根本到不了聚类那一步。
- **放大。** 图片被重建到最高 8 倍大小，每条边缘都有足够多的像素可循，细小的细节变成形状，而不是一团模糊。
- **把渐变描摹成渐变。** 平滑的颜色以线性、径向或[网格渐变](/kb/mesh-gradients)输出，而不是一条条色带。[渐变步距](/kb/gradient-step)就是决定平滑颜色如何描摹的设置。

模型很小，约 450 万参数，完全在你的设备上运行，在 macOS 上由 Metal 加速，在 Windows 和 Linux 上由 Vulkan 加速。你的图片从不上传。

## 放大，但不臆造 {#upscaling-without-hallucination}

大多数放大模型的训练目标是让图片看起来可信，而它们的做法是编造：在平涂区域加上纹理，多画一缕头发，生出原本没有的细节。对照片来说也许还过得去。对描摹来说却是个问题，因为每一处编造的细节都会变成你 SVG 里一个编造的形状。

VTracer 2 的引擎专门设计成不这样做。它还原图片里本来就有的东西，也就是像素所描述的边缘、颜色和形状，而不会往你的作品里臆造物体、纹理或细节。

## 代价：时间 {#the-cost-time}

这一切比 VTracer 1 的线性流程工作量更大，所以在 VTracer 2 中第一次描摹会更慢，大图更是如此。应用会保留耗时那部分的结果，因此之后再调整设置依然很快。[硬件与性能](/kb/hardware-and-performance)介绍了怎样让它更快。

## 该用哪一个 {#which-to-use}

VTracer 1 依然开源、免费，对于干净、高分辨率的平涂作品，它的结果可能就已足够。它也是你在自己的软件中做二次开发的基础引擎。其他一切都交给 VTracer 2：真实世界里的 JPEG、小图片、AI 生成的作品，以及任何带明暗的图片。参见[什么是 VTracer？](/kb/what-is-vtracer)

<!-- The VTracer 1 traces come from scripts/kb-traces.py (vt1_vs_vt2); the VTracer 2 traces are the landing page's and the lion badge figure's. -->
