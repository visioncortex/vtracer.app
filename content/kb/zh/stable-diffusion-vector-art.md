---
title: "如何用 Stable Diffusion 生成矢量图：SD-Turbo 与 SDXL-Turbo"
description: 在你自己的电脑上运行 Stable Diffusion 的 Turbo 模型，并把结果描摹成 SVG。两者有何不同、如何在 VTracer 中使用，以及一些技巧。
published: 2026-11-22
---

**Stable Diffusion** 是把 AI 图像生成带到普通电脑上的模型系列，它的快速 **Turbo** 版本可以在 VTracer 的 [Gen AI 实验室](/kb/gen-ai-lab)中、在你自己的机器上运行。它们是实验室里最快的模型，下载体积也最小。不过它们也是这里设计最老的模型，对布局指令遵循得比较松散，所以要从它们得到干净的矢量图，需要多花一点心思。

## 两个模型一览 {#the-two-models-at-a-glance}

| | SD-Turbo | SDXL-Turbo |
| --- | --- | --- |
| 出品方 | Stability AI | Stability AI |
| 发布时间 | 2023 年 11 月 | 2023 年 11 月 |
| 模型 | UNet，从 Stable Diffusion 2.1 蒸馏而来 | UNet，从 SDXL 1.0 蒸馏而来 |
| 蒸馏方法 | 对抗扩散蒸馏（Adversarial Diffusion Distillation） | 对抗扩散蒸馏（Adversarial Diffusion Distillation） |
| 文本编码器 | CLIP | 两个 CLIP 编码器 |
| 推荐步数 | 1 到 4 | 1 到 4 |
| 原生尺寸 | 512 × 512 | 512 × 512 |
| 下载大小 | 2.0 GB | 4.1 GB |
| 所需内存 | 4 GB | 6 GB |
| 下载来源 | [Green-Sky/SD-Turbo-GGUF](https://huggingface.co/Green-Sky/SD-Turbo-GGUF)，[stabilityai/sd-turbo](https://huggingface.co/stabilityai/sd-turbo) 的量化版本 | [OlegSkutte/sdxl-turbo-GGUF](https://huggingface.co/OlegSkutte/sdxl-turbo-GGUF)，[stabilityai/sdxl-turbo](https://huggingface.co/stabilityai/sdxl-turbo) 的量化版本 |
| 许可协议 | Stability AI Community License | Stability AI Community License |

VTracer 不分发这些模型：当你安装它们时，应用会从上面的仓库下载，你需要接受许可协议，这是你与 Stability AI 之间的协议。[Stability AI Community License](https://stability.ai/license) 允许年收入低于 100 万美元的个人和机构商用；超过这一规模，Stability AI 要求申请企业许可。

两者都借助[对抗扩散蒸馏](https://arxiv.org/abs/2311.17042)提速，因而可以单步生成。它们的模型卡（[SD-Turbo](https://huggingface.co/stabilityai/sd-turbo)、[SDXL-Turbo](https://huggingface.co/stabilityai/sdxl-turbo)）指出，两者都无法生成清晰可读的文字，而且 SD-Turbo 对提示词的遵循不如 SDXL-Turbo 紧密。

## 如何在 VTracer 中用 Stable Diffusion 生成矢量图 {#how-to-generate-vector-art-with-stable-diffusion-in-vtracer}

![模型窗口的本机标签页，标记为 1。上面说明模型在本机运行，下载来自发布方，你是许可的被授权人。Stable Diffusion 下的 SD-Turbo（1.9 GB）和 SDXL-Turbo（3.8 GB）标记为 2；两者都已安装，所以按钮显示为卸载。](/kb/images/gen-ai-lab/install-stable-diffusion.svg "本机标签页（1）和 Stable Diffusion 模型（2）。点击安装即可下载模型；装好之后，按钮会变成卸载。")

1. 打开 **Gen AI** 标签页，点击**设置**按钮，也就是**模型**区域里菜单旁边的齿轮。在**模型**窗口的**本机**标签页中，点击 **SD-Turbo** 或 **SDXL-Turbo** 旁边的**安装**。应用会从 Hugging Face 下载并安装它。
2. 关闭窗口，从模型菜单中选择这个模型。
3. 输入一个简短的**主体**，并选一种[画风](/kb/art-styles)。**墨线**画风有粗轮廓和平涂的赛璐璐色块，是专为 SDXL-Turbo 设计的。
4. **生成。** 图片在你的设备上生成，并由 VTracer 2 描摹，背景会被去除。
5. 用不同的种子多生成几个回合，留下背景最干净的那个。

## SD-Turbo：速度优先 {#sd-turbo-speed-first}

![一只微笑的灰白色柴犬幼犬，坐着，用深色轮廓和平涂颜色绘制，由 SD-Turbo 生成并描摹为 86 条路径。](/kb/images/stable-diffusion-vector-art/sd-turbo.svg "一只坐着微笑的柴犬，由 SD-Turbo 生成，描摹后：86 条路径，57 KB。")

- **又快又轻。** 一个回合，生成加描摹，只需几秒钟；2 GB 的下载体积，在大模型跑不动的电脑上也能运行。
- **擅长简单主体。** 动物、吉祥物和物品会画成带轮廓、讨人喜欢的插画，就像上面的柴犬，不到 100 条路径。
- **对指令比较随意。** 给它复杂的场景或风格，它往往会加上背景、多余的角色或错乱的文字；在[我们的对比](/kb/ai-models-for-vector-art)中的动漫测试提示词上，它的描摹结果平均有 730 条路径。

## SDXL-Turbo：细节优先 {#sdxl-turbo-detail-first}

- **丰富的绘画感细节。** 毛发、羽毛、镀铬和反光，比 SD-Turbo 更接近完成的插画。
- **细节要用路径来换。** 每个高光和纹理都会变成形状：像摩托车这样细节丰富的主体可能超过 1,000 条路径，而简单的动物只需几百条。
- **背景会悄悄混进来。** 在[我们的对比](/kb/ai-models-for-vector-art)中的动漫测试提示词上，尽管写了 *pure white background*，它还是画出了完整的背景。

## 提示词技巧 {#prompt-tips}

- **提示词要短，风格词要强。** CLIP 读关键词比读句子更在行：*flat colors, thick outlines, sticker* 比一大段描述效果更好。
- **选择醒目的画风。** 镂版、扁平设计、剪贴画和墨线留给杂乱元素的空间最少。
- **多生成，少保留。** 每个回合都很快；把最好的点子交给更新的模型深化，或者当作草图用在[从铅笔草图到矢量图](/kb/pencil-to-vector)中。
- **描摹后再简化。** 如果 SVG 太重，调高 VTracer 的[渐变步距](/kb/gradient-step)，合并相近的色调。

## 最适合 {#best-for}

快速头脑风暴、简单的图标和剪影、不太在意文件大小的丰富插画，以及没有强力 GPU 的电脑。想要更干净的矢量图，参见 [Z-Image](/kb/z-image-vector-art) 和 [FLUX](/kb/flux-vector-art)，完整对比见[哪个 AI 图像模型最适合做矢量图？](/kb/ai-models-for-vector-art)
