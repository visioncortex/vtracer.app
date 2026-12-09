---
title: "Z-Image Turbo でベクターアートを生成する方法"
description: Z-Image Turbo は、プロンプトからベクターを作るのに最適なモデル。すべての画風、多彩なアニメ調、最もクリーンな SVG。VTracer での使い方と作例。
published: 2026-11-22
---

**Z-Image Turbo** は、Alibaba の Tongyi-MAI ラボによるオープンな画像生成モデルで、VTracer の [Gen AI ラボ](/kb/gen-ai-lab)でプロンプトをベクターアートに変えるのに最適なモデルです。単色のステンシルからローポリ、リノカットまで、すべての画風に対応し、さまざまなアニメやイラストのスタイルに合わせられます。そして、トレースに最もクリーンなアートワークを作ります：フラットな色、シンプルな形、無地の背景によって、パスが少なくファイルの小さな SVG になります。あなたのコンピューター上で動き、商用利用も無料です。

## Z-Image Turbo の概要 {#z-image-turbo-at-a-glance}

| | |
| --- | --- |
| 開発元 | Tongyi-MAI、Alibaba |
| リリース | 2025 年 11 月 |
| モデル | 60 億パラメータの拡散トランスフォーマー。速度のため Z-Image から蒸留 |
| テキストエンコーダー | 言語モデルの Qwen3-4B。そのため細かい指示に従います |
| 推奨ステップ数 | 8 |
| ダウンロード | 6.5 GB |
| 必要なメモリ | 8 GB |
| ダウンロード元 | [leejet/Z-Image-Turbo-GGUF](https://huggingface.co/leejet/Z-Image-Turbo-GGUF)（[Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) の量子化版）。テキストエンコーダーは [unsloth/Qwen3-4B-GGUF](https://huggingface.co/unsloth/Qwen3-4B-GGUF)、オートエンコーダーは [second-state/FLUX.1-schnell-GGUF](https://huggingface.co/second-state/FLUX.1-schnell-GGUF) から |
| ライセンス | Apache 2.0：商用利用可 |

VTracer はこのモデルを配布していません：あなたがインストールしたときに、アプリが上記のリポジトリからダウンロードし、あなたはそのライセンスに同意します。これはあなたと提供元との間のものです。

アーキテクチャはシングルストリームの拡散トランスフォーマーで、テキストと画像をひとつの共有シーケンスで処理します。Z-Image は中国語と英語の文字を描くようにも学習されていて、言語モデルのテキストエンコーダーはその両方を読みます。出典：[モデルカード](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)と [Z-Image の論文](https://arxiv.org/abs/2511.22699)。

## VTracer で Z-Image Turbo を使ってベクターアートを生成する方法 {#how-to-generate-vector-art-with-z-image-turbo-in-vtracer}

![このマシン タブを開いたモデル ウィンドウ（番号 1）。モデルはローカルで動き、ダウンロードは提供元から行われ、ライセンスを受けるのはあなたであると説明している。Z-Image の下の Z-Image-Turbo（6.1 GB）に番号 2。インストール済みなので、ボタンはアンインストールになっている。](/kb/images/gen-ai-lab/install-z-image.svg "このマシン タブ（1）と Z-Image Turbo（2）。インストールでモデルをダウンロードします。インストール後は、ボタンがアンインストールに変わります。")

1. **Gen AI** タブで、**モデル**セクションのメニューの横にある歯車、**設定**ボタンをクリックします。**モデル**ウィンドウの**このマシン**タブで、**Z-Image Turbo** の横にある**インストール**をクリックします。アプリが Hugging Face からダウンロードしてインストールします（約 6.5 GB）。その後はオフラインで動きます。
2. ウィンドウを閉じ、モデルメニューから **Z-Image Turbo** を選びます。
3. *a red fox sitting* のような**主題**を入力し、必要に応じて**ディテール**を加えます。
4. [画風](/kb/art-styles)を選びます。Z-Image Turbo はすべての画風に対応しています。
5. **生成**。ラボがデバイス上で画像を生成し、VTracer 2 で背景を除去してトレースします。
6. **シード**をいくつか試し、気に入ったラウンドにスターを付けて、SVG を保存します。

## すべての画風に対応 {#every-art-style}

Z-Image Turbo は、ラボのすべての[画風](/kb/art-styles)に忠実に従います。画風の一覧もこのモデルで作りました：プロンプトは *a red fox sitting* ひとつ、シードもひとつで、画風は 9 種類です。

![Z-Image Turbo によるトレース済みの赤いキツネ 9 匹。番号と名前付きで、なし、インク、フラットデザイン、クリップアート、カートゥーン、ステンシル、ローポリ、リノカット、線画。](/kb/images/art-styles/styles.svg "1 つのプロンプトとシード、9 つの画風。すべて Z-Image Turbo による。")

どの画風も、ひとつの見た目のバリエーションではなく、はっきり異なる見た目になり、しかもトレースしやすいままです：2 パスの単色ステンシルから、90 パスの細かいインク調のキツネまで。

## さまざまなスタイルのアニメ {#anime-in-many-styles}

この多才さは、アニメや漫画にも及びます。プロンプトでスタイルを説明すれば、Z-Image Turbo がそのとおりに描きます：

![Z-Image Turbo による、ショートヘアのアニメの少女 4 人のトレース結果：頭が大きくフラットな色のちびキャラ、きらきらした瞳とパステルカラーの髪の少女漫画風、太い黒インクの少年漫画風、太い輪郭線と落ち着いた配色のレトロなアニメセル画風。パス数は 22〜233。](/kb/images/z-image-vector-art/z-image-turbo.svg "Z-Image Turbo のトレース結果：同じ主題とシードから、ちびキャラ、少女漫画、少年漫画のインク、レトロなアニメセル画のスタイル。")

| スタイル | プロンプトの書き出し | パス数 | SVG サイズ |
| --- | --- | --- | --- |
| ちびキャラ | *chibi anime style, cute, big head, flat colors* | 22 | 18 KB |
| 少女漫画 | *shoujo manga illustration, big sparkling eyes, flowing hair, flat pastel colors* | 215 | 88 KB |
| 少年漫画 | *shonen manga style, dynamic ink, bold lines, black and white* | 233 | 72 KB |
| レトロアニメ | *vintage anime cel art, flat colors, thick outlines, muted palette* | 91 | 40 KB |

どのプロンプトも、続けて *of a girl with short hair, pure white background, centered, simple composition* とし、シードは共通です。

## 得意なこと {#what-it-does-well}

- **多才。** すべての画風と幅広いイラストスタイルに対応し、それぞれをはっきり描き分けます。
- **形状が最も少ない。** [比較](/kb/ai-models-for-vector-art)のテストプロンプトでは、トレース結果は平均 70 パス、29 KB で、どのモデルよりも小さくなりました。
- **指示に従う。** *Pure white background*、*centered*、*flat colors*：プロンプトに書いたとおりにするので、後片付けがほとんど要りません。
- **フラットでグラフィックな色。** 陰影はそのスタイルに必要な分だけに抑えられ、それがクリーンなベクター形状へのトレースにつながります。

その控えめさが、ときに行き過ぎることもあります：とてもやわらかいパステル調のプロンプトでは、顔立ちがほとんど消えるほど淡いアートワークになることがあります。欲しい色を指定するか、よりはっきりした画風を選んでください。

## プロンプトのコツ {#prompt-tips}

- **タグの羅列ではなく、文で書く。** Qwen3 テキストエンコーダーは自然な言葉を理解するので、キーワードを積み上げるより *a red fox sitting, orange and white fur* のほうがうまくいきます。
- **色を指定する。** Z-Image は、指示がなければ配色を控えめにします。
- **主題はシンプルに。** ひとつの主題を、全体が収まるように中央に置くと、最もきれいにトレースできます。

## 向いている用途 {#best-for}

プロンプトから始めるものなら、ほぼ何でも：ロゴ、アイコン、マスコット、ステッカーやダイカット、選んだスタイルでのアニメやイラスト、カッティングマシンやレーザー加工、そして小さく編集しやすい SVG が重要なものすべて。どのモデルを使うか迷ったら、まずはこれから始めてください。スケッチから描いたり、既存の画像を編集したりするなら、代わりに [FLUX.2 klein](/kb/flux-vector-art) を使いましょう。ほかのモデルとの比較は、[ベクターアートに最適な画像生成 AI モデルは？](/kb/ai-models-for-vector-art)をご覧ください。

## スケッチから {#from-a-sketch}

Z-Image Turbo は[鉛筆スケッチからベクターへ](/kb/pencil-to-vector)で、あなた自身の絵から生成することもできます。ただしスケッチに忠実で、線をほぼそのまま残すため、モデルが自由に描く余地が少なくなります。image-to-image には [FLUX.2 klein](/kb/flux-vector-art) のほうが適しています。[強度の比較](/kb/text-to-image-and-image-to-image#strength)では、1 枚のスケッチをこのモデルで 2 つの強度で生成した例を紹介しています。
