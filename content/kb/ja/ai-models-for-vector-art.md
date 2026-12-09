---
title: "ベクターアートに最適な画像生成 AI モデルは？"
description: SD-Turbo から Z-Image Turbo まで、5 つの画像生成 AI を同じプロンプトで比較し SVG にトレース。品質、ファイルサイズ、速度、ライセンス。
published: 2026-11-22
---

どの画像生成 AI も、トレースできるアートワークを作るのが得意なわけではありません。ベクターアートに必要なのは、フラットな色、クリーンなエッジ、ひとつの主題、そして無地の背景です。多くのモデルは放っておくと質感や風景や陰影を描き込み、それがトレースすると何千もの小さな形状になってしまいます。そこで、VTracer の [Gen AI ラボ](/kb/gen-ai-lab)にある 5 つのモデルに同じプロンプトを与え、すべての結果を VTracer 2 でトレースして、最良のベクターを作るのはどれかを調べました。

## 同じプロンプト、5 つのモデル {#same-prompts-five-models}

各プロンプトはスタイルを指定し、最後を同じ指示で締めくくりました：*of a girl with short hair, pure white background, centered, simple composition*。どのモデルも 512 × 512、デフォルトのステップ数で実行し、ほとんどの場合シードも共通です。

![トレースされたイラストのグリッド。ちびキャラのステッカー、1950 年代のコミック、漫画のインク画という 3 つのプロンプトを、SD-Turbo、SDXL-Turbo、FLUX.1 schnell、FLUX.2 klein、Z-Image Turbo でそれぞれ生成し、各結果の下にパス数と SVG のサイズを記載。SD-Turbo と SDXL-Turbo の結果は背景やディテールで枠いっぱいに埋まり、パス数は数百。FLUX と Z-Image の結果は白地にひとりの人物だけで、パス数は数十から数百程度。](/kb/images/ai-models-for-vector-art/compared.svg "6 つのテストプロンプトのうち 3 つをトレースしたもの。それぞれの下に、SVG のパス数とサイズ。")

6 つのプロンプト全体での、各モデルの典型的なトレース結果：

| モデル | 典型的なパス数 | 典型的な SVG サイズ | *pure white background* に従ったか | 1 ラウンドの時間 |
| --- | --- | --- | --- | --- |
| SD-Turbo | 730 | 210 KB | ほとんど従わない | 約 8 秒 |
| SDXL-Turbo | 1,260 | 350 KB | ほとんど従わない | 約 35 秒 |
| FLUX.1 schnell | 190 | 80 KB | 従う | 約 40 秒 |
| FLUX.2 klein | 130 | 47 KB | 従う | 約 22 秒 |
| Z-Image Turbo | 70 | 29 KB | 従う | 約 38 秒 |

<!-- Medians over the six prompts (scripts/kb-sources/gen-ai/samples.json). Times are generation plus tracing, on our test Mac. -->

## 比較からわかること {#what-the-comparison-shows}

- **2023 年のモデルは、プロンプトの半分を無視します。** SD-Turbo と SDXL-Turbo はスタイルを表す言葉は拾ったものの、*pure white background* や *simple composition* は拾わず、風景、枠線、余計なキャラクター、崩れた文字を描きました。その筆跡のひとつひとつが形状になるので、トレース結果は何倍も重くなります。
- **違いを生むのは、言語モデルのテキストエンコーダーです。** 新しい 3 つのモデルは大規模言語モデルでプロンプトを読み、求められたとおりにしました：ひとりの人物を、中央に、白地の上に。
- **プロンプトからベクターへなら、Z-Image Turbo が最適です。** ラボのすべての画風と幅広いイラストスタイルに対応し、結果は最もフラットでシンプルでした。典型的には 70 パス、30 KB 未満で、イラストレーターが手で描くものに近い仕上がりです。ときに控えめすぎることもあり、あるアニメ風の肖像画は色が薄く、くすんだ仕上がりになりました。画像から始める場合はそれほど強くありません：スケッチに忠実すぎて、自分で描く自由が少なくなるからです。
- **image-to-image なら、FLUX.2 klein が最適です。** 鉛筆スケッチからベクターへでは、スケッチのポーズや表情を保ちながらも自分なりに描き、参照画像で既存の絵を変えるのも最も得意です。今回のテストでは最新モデルの中で最も速くもありましたが、プロンプトだけからの結果は Z-Image Turbo ほど良くありません。
- **FLUX.1 schnell は、最も繊細な線を描きます。** ほかの 2 つの最新モデルよりディテールと陰影が多い一方で、ファイルは大きく、ダウンロードは最大、ラウンドは最も遅くなります。

## どれを選ぶか {#which-to-choose}

| 目的 | 選ぶモデル |
| --- | --- |
| プロンプトからのアートワーク。すべての画風に対応し、最もクリーンで小さな SVG：まずはここから | [Z-Image Turbo](/kb/z-image-vector-art) |
| スケッチからのアートワーク、または既存の画像を参照で編集 | [FLUX.2 klein](/kb/flux-vector-art) |
| 精密なイラストと繊細な線 | [FLUX.1 schnell](/kb/flux-vector-art) |
| 豊かで絵画的なディテール。ファイルが重くなるのは許容 | [SDXL-Turbo](/kb/stable-diffusion-vector-art) |
| 控えめなハードウェアでの最速のラウンド | [SD-Turbo](/kb/stable-diffusion-vector-art) |

## ライセンス {#licenses}

ライセンスはモデルに適用され、多くの場合、その画像で何をしてよいかも定めています：

| モデル | ライセンス | 商用利用 |
| --- | --- | --- |
| SD-Turbo、SDXL-Turbo | [Stability AI Community License](https://stability.ai/license) | 個人と、年間売上 100 万米ドル未満の事業者は可。それを超える場合は Stability AI のエンタープライズライセンスが必要 |
| FLUX.1 schnell | Apache 2.0 | 可 |
| FLUX.2 klein 4B | Apache 2.0 | 可 |
| Z-Image Turbo | Apache 2.0 | 可 |

VTracer はこれらのモデルを配布していません：あなたがインストールしたときに、アプリが各モデルを Hugging Face からダウンロードし、あなたはそのライセンスに同意します。これはあなたと提供元との間のものです。商用の仕事で頼りにする前に、ライセンスそのものを読んでください。この表は要約であり、法的助言ではありません。

## ローカルモデル以外の選択肢 {#beyond-the-local-models}

ラボは、OpenAI のクラウドであなた自身の ChatGPT プランで動く **OpenAI Codex** で生成することもでき（[ChatGPT Codex でベクターアートを生成する方法](/kb/chatgpt-codex-vector-art)）、自分でホストする **sd-server** に生成を任せることもできます。sd-server は、対応するどのモデルでも動かせます。[Gen AI ラボ](/kb/gen-ai-lab)を参照してください。

モデルによって振る舞いがこれほど違う理由は、[画像生成 AI の仕組み](/kb/diffusion-models)で解説しています。
