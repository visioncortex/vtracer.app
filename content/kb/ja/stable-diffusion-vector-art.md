---
title: "Stable Diffusion でベクターアートを生成する方法：SD-Turbo と SDXL-Turbo"
description: Stable Diffusion のターボモデルを手元のコンピューターで動かし SVG にトレース。SD-Turbo と SDXL-Turbo の違い、使い方とコツ。
published: 2026-11-22
---

**Stable Diffusion** は、AI による画像生成を一般的なコンピューターにもたらしたモデルファミリーです。その高速な**ターボ**版は、VTracer の [Gen AI ラボ](/kb/gen-ai-lab)で、あなたのマシン上で動きます。ラボで最も速く、ダウンロードも最も小さいモデルです。一方で、ここでは最も古い設計でもあり、レイアウトの指示への従い方が緩いため、クリーンなベクターアートを得るには少し工夫が要ります。

## 2 つのモデルの概要 {#the-two-models-at-a-glance}

| | SD-Turbo | SDXL-Turbo |
| --- | --- | --- |
| 開発元 | Stability AI | Stability AI |
| リリース | 2023 年 11 月 | 2023 年 11 月 |
| モデル | UNet、Stable Diffusion 2.1 から蒸留 | UNet、SDXL 1.0 から蒸留 |
| 蒸留 | Adversarial Diffusion Distillation | Adversarial Diffusion Distillation |
| テキストエンコーダー | CLIP | CLIP エンコーダー 2 つ |
| 推奨ステップ数 | 1〜4 | 1〜4 |
| ネイティブサイズ | 512 × 512 | 512 × 512 |
| ダウンロード | 2.0 GB | 4.1 GB |
| 必要なメモリ | 4 GB | 6 GB |
| ダウンロード元 | [Green-Sky/SD-Turbo-GGUF](https://huggingface.co/Green-Sky/SD-Turbo-GGUF)（[stabilityai/sd-turbo](https://huggingface.co/stabilityai/sd-turbo) の量子化版） | [OlegSkutte/sdxl-turbo-GGUF](https://huggingface.co/OlegSkutte/sdxl-turbo-GGUF)（[stabilityai/sdxl-turbo](https://huggingface.co/stabilityai/sdxl-turbo) の量子化版） |
| ライセンス | Stability AI Community License | Stability AI Community License |

VTracer はこれらのモデルを配布していません：あなたがインストールしたときに、アプリが上記のリポジトリからダウンロードし、あなたはライセンスに同意します。これはあなたと Stability AI との間のものです。[Stability AI Community License](https://stability.ai/license) は、年間売上が 100 万米ドル未満の個人と組織に商用利用を認めています。それを超える場合、Stability AI はエンタープライズライセンスを求めています。

どちらも [Adversarial Diffusion Distillation](https://arxiv.org/abs/2311.17042) で高速化されていて、1 ステップで生成できます。モデルカード（[SD-Turbo](https://huggingface.co/stabilityai/sd-turbo)、[SDXL-Turbo](https://huggingface.co/stabilityai/sdxl-turbo)）には、どちらも読める文字は描けないこと、そして SD-Turbo は SDXL-Turbo ほどプロンプトに忠実に従わないことが記されています。

## VTracer で Stable Diffusion を使ってベクターアートを生成する方法 {#how-to-generate-vector-art-with-stable-diffusion-in-vtracer}

![このマシン タブを開いたモデル ウィンドウ（番号 1）。モデルはローカルで動き、ダウンロードは提供元から行われ、ライセンスを受けるのはあなたであると説明している。Stable Diffusion の下の SD-Turbo（1.9 GB）と SDXL-Turbo（3.8 GB）に番号 2。どちらもインストール済みなので、ボタンはアンインストールになっている。](/kb/images/gen-ai-lab/install-stable-diffusion.svg "このマシン タブ（1）と Stable Diffusion のモデル（2）。インストールでモデルをダウンロードします。インストール後は、ボタンがアンインストールに変わります。")

1. **Gen AI** タブで、**モデル**セクションのメニューの横にある歯車、**設定**ボタンをクリックします。**モデル**ウィンドウの**このマシン**タブで、**SD-Turbo** または **SDXL-Turbo** の横にある**インストール**をクリックします。アプリが Hugging Face からダウンロードしてインストールします。
2. ウィンドウを閉じ、モデルメニューからそのモデルを選びます。
3. 短い**主題**を入力し、[画風](/kb/art-styles)を選びます。太い輪郭線とフラットなセル調の色の**インク**は、SDXL-Turbo のために設計されたものです。
4. **生成**。画像はデバイス上で生成され、VTracer 2 が背景を除去してトレースします。
5. シードを変えて何ラウンドか生成し、背景が最もすっきりしたものを残します。

## SD-Turbo：スピード重視 {#sd-turbo-speed-first}

![グレーと白の柴犬の子犬が座って笑っている。暗い輪郭線とフラットな色で描かれ、SD-Turbo の結果を 86 パスでトレースしたもの。](/kb/images/stable-diffusion-vector-art/sd-turbo.svg "SD-Turbo による、座って笑う柴犬のトレース結果：86 パス、57 KB。")

- **速くて軽い。** 生成とトレースを合わせて 1 ラウンド数秒。2 GB のダウンロードは、大きなモデルが動かない環境でも動きます。
- **シンプルな主題が得意。** 動物、マスコット、物体は、上の柴犬のような親しみやすい輪郭付きのイラストになり、100 パス未満に収まります。
- **指示には緩い。** 複雑な場面やスタイルを与えると、背景や余計なキャラクター、崩れた文字を加えがちです。[比較](/kb/ai-models-for-vector-art)のアニメ風テストプロンプトでは、トレース結果は平均 730 パスでした。

## SDXL-Turbo：ディテール重視 {#sdxl-turbo-detail-first}

- **豊かで絵画的なディテール。** 毛並み、羽、クロムメッキ、映り込みなど、SD-Turbo よりも完成したイラストに近い仕上がりです。
- **ディテールはパスを増やす。** ハイライトや質感のひとつひとつが形状になります：オートバイのような細かい主題は 1,000 パスを超えることがあり、シンプルな動物なら数百パスです。
- **背景が入り込む。** [比較](/kb/ai-models-for-vector-art)のアニメ風テストプロンプトでは、*pure white background* と指定しても背景全体を描き込みました。

## プロンプトのコツ {#prompt-tips}

- **短いプロンプトに、強いスタイルの言葉を。** CLIP は文章よりキーワードをよく読みます：長い説明より *flat colors, thick outlines, sticker* のほうがうまくいきます。
- **はっきりしたスタイルを選ぶ。** ステンシル、フラットデザイン、クリップアート、インクは、ごちゃつく余地が最も少なくなります。
- **たくさん生成して、少しだけ残す。** 1 ラウンドは短時間です。いちばん良いアイデアは、新しいモデルでさらに発展させるか、[鉛筆スケッチからベクターへ](/kb/pencil-to-vector)でスケッチとして使いましょう。
- **トレース後に簡略化する。** SVG が重すぎるときは、VTracer の[グラデーションの刻み](/kb/gradient-step)を上げて、似た色合いをまとめます。

## 向いている用途 {#best-for}

すばやいブレインストーミング、シンプルなアイコンやシルエット、ファイルサイズがそれほど問題にならない豊かなイラスト、そして高性能な GPU のないコンピューター。よりクリーンなベクターには [Z-Image](/kb/z-image-vector-art) と [FLUX](/kb/flux-vector-art) を、全体の比較は[ベクターアートに最適な画像生成 AI モデルは？](/kb/ai-models-for-vector-art)をご覧ください。
