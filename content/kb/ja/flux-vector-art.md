---
title: "FLUX でベクターアートを生成する方法：FLUX.1 schnell と FLUX.2 klein"
description: Black Forest Labs のオープンな FLUX モデルを手元で動かして SVG に。FLUX.1 schnell と FLUX.2 klein の違いと使い方。
published: 2026-11-22
---

**FLUX** は、初代 Stable Diffusion を手がけた研究者たちが設立した Black Forest Labs の画像モデルファミリーです。そのオープンモデルのうち 2 つが、VTracer の [Gen AI ラボ](/kb/gen-ai-lab)で、あなたのコンピューター上で動きます。最も繊細な線を描く大型の初代モデル **FLUX.1 schnell** と、コンパクトで速い新しいモデル **FLUX.2 klein** です。FLUX.2 klein は、画像から始めるとき、つまりあなたのスケッチや、参照で編集したい絵から始めるときに、ラボで最も優れたモデルです。どちらも *plain white background* のような指示によく従います。それこそが、クリーンなベクターアートに必要なことです。

## 2 つのモデルの概要 {#the-two-models-at-a-glance}

| | FLUX.1 schnell | FLUX.2 klein 4B |
| --- | --- | --- |
| 開発元 | Black Forest Labs | Black Forest Labs |
| リリース | 2024 年 8 月 | 2026 年 1 月 |
| モデル | 120 億パラメータの rectified flow トランスフォーマー | 40 億パラメータの rectified flow トランスフォーマー |
| 蒸留 | Latent adversarial diffusion distillation | ステップとガイダンスを蒸留 |
| テキストエンコーダー | T5-XXL と CLIP | Qwen3-4B |
| 推奨ステップ数 | 1〜4 | 4 |
| 参照画像 | 非対応 | 対応 |
| ダウンロード | 12.4 GB | 5.1 GB |
| 必要なメモリ | 16 GB | 8 GB |
| ダウンロード元 | [city96/FLUX.1-schnell-gguf](https://huggingface.co/city96/FLUX.1-schnell-gguf) と [city96/t5-v1_1-xxl-encoder-gguf](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf)（[black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) とその T5 エンコーダーの量子化版）。CLIP は [comfyanonymous/flux_text_encoders](https://huggingface.co/comfyanonymous/flux_text_encoders)、オートエンコーダーは [second-state/FLUX.1-schnell-GGUF](https://huggingface.co/second-state/FLUX.1-schnell-GGUF) から | [leejet/FLUX.2-klein-4B-GGUF](https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF)（[black-forest-labs/FLUX.2-klein-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) の量子化版）。テキストエンコーダーは [unsloth/Qwen3-4B-GGUF](https://huggingface.co/unsloth/Qwen3-4B-GGUF) から |
| ライセンス | Apache 2.0 | Apache 2.0 |

VTracer はこれらのモデルを配布していません：あなたがインストールしたときに、アプリが上記のリポジトリからダウンロードし、あなたはライセンスに同意します。これはあなたと Black Forest Labs との間のものです。どちらも Apache 2.0 で、商用利用が認められています。klein 9B や FLUX.2 [dev] など、ほかの FLUX.2 モデルは非商用ライセンスのため、ラボには入っていません。

FLUX モデルは、ノイズを直線的な経路で画像へと動かす**フローマッチング**で学習されています。また、画像モデルに、テキストエンコーダーとして大規模言語モデルを組み合わせているので、長く正確なプロンプトを理解します。出典：[FLUX.1 schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) と [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) のモデルカード、Black Forest Labs による [FLUX.1](https://bfl.ai/announcements/24-08-01-bfl) と [FLUX.2 klein](https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence) の発表。

## VTracer で FLUX を使ってベクターアートを生成する方法 {#how-to-generate-vector-art-with-flux-in-vtracer}

![このマシン タブを開いたモデル ウィンドウ（番号 1）。モデルはローカルで動き、ダウンロードは提供元から行われ、ライセンスを受けるのはあなたであると説明している。FLUX の下の 3 つのモデルに番号 2：インストール済みでアンインストール ボタンのある FLUX.2 klein 4B（4.8 GB）と、それぞれにインストール ボタンのある 2 つのサイズの FLUX.1 schnell（8.1 GB と 11.6 GB）。](/kb/images/gen-ai-lab/install-flux.svg "このマシン タブ（1）と FLUX のモデル（2）。インストール済みの FLUX.2 klein と、インストールできる 2 つのサイズの FLUX.1 schnell。")

1. **Gen AI** タブで、**モデル**セクションのメニューの横にある歯車、**設定**ボタンをクリックします。**モデル**ウィンドウの**このマシン**タブで、**FLUX.2 klein** の横にある**インストール**をクリックします。おすすめはこちらです。ダウンロードは FLUX.1 schnell の半分以下、メモリも半分で済み、画像から始めるときはラボでいちばんのモデルです。アプリが Hugging Face からダウンロードしてインストールします。**FLUX.1 schnell** は、その細かな線が欲しいときだけ追加でインストールしてください。ラボで最も大きなダウンロードで、16 GB のメモリが必要です。
2. ウィンドウを閉じ、モデルメニューから **FLUX.2 klein** を選びます。
3. **主題**と必要な**ディテール**を入力し、[画風](/kb/art-styles)を選びます。
4. **生成**。画像はデバイス上で生成され、VTracer 2 が背景を除去してトレースします。
5. FLUX.2 klein なら、左側の列でラウンドの **⋯** メニューをクリックして**参照画像として使う**を選び、変更内容を書いてもう一度生成します。次のラウンドには、そのキャラクターやスタイルが引き継がれます。[参照画像を使ってベクターアートを編集する方法](/kb/edit-with-a-reference-image)を参照してください。

## FLUX.2 klein：image-to-image に最適 {#flux2-klein-the-best-for-image-to-image}

![FLUX.2 klein によるトレース結果 2 点：目を閉じて満足げに微笑みながら座っているカートゥーンのキツネ（74 パス）と、パステルカラーのショートヘアにやわらかい陰影の、微笑むアニメの少女（320 パス）。](/kb/images/flux-vector-art/flux-2-klein.svg "FLUX.2 klein のトレース結果：キツネ（74 パス、37 KB）と、メッシュグラデーションでトレースした 1990 年代の少女漫画風の少女（320 パス、173 KB）。")

- **コンパクトな SVG。** クリーンでフラットな形状に、くっきりした輪郭。キツネは 74 パスで、[比較](/kb/ai-models-for-vector-art)のアニメ風テストプロンプトでは、トレース結果は平均 130 パスでした。
- **やわらかい陰影は、やわらかいまま。** 比較の *1990s shoujo anime* プロンプトによる少女は、パステル調のセル陰影と頬の赤みを持ち、メッシュグラデーションでトレースされています。その頬の赤みがどう保存されているかは、[メッシュグラデーションとは？](/kb/mesh-gradients#mesh-gradients-in-vtracer-2)で紹介しています。
- **英語以外も読める。** Qwen3 テキストエンコーダーは中国語をそのまま読みます：*红狐*（赤いキツネ）だけのプロンプトも、書いたとおりにモデルに届きます。
- **絵に従いつつ、自由に描く。** [鉛筆スケッチからベクターへ](/kb/pencil-to-vector)ではスケッチのポーズや表情を保ちますが、ただ線の内側を塗るのではありません：あくまで自分なりに絵を描きます。
- **速い。** テストでは、生成とトレースを合わせて 1 ラウンド約 22 秒でした。

プロンプトだけから始めるなら、[Z-Image Turbo](/kb/z-image-vector-art) のほうが良い結果になります。画像から始めるときは FLUX.2 klein を選びましょう。

### 画像編集に最適なモデル {#the-best-model-for-image-editing}

新しい絵を作るのではなく、絵を変えたいときに使うのが FLUX.2 klein です。ラウンドの結果を**参照画像**として渡し、変更内容を書けば、キャラクター、色、ポーズは保ったまま、求めたところだけを変えます。次の例では、上のキツネを *smiling, mouth open, open eyes* というプロンプトとともに渡しました：

![左は、目を閉じて満足げに微笑んでいるカートゥーンのキツネ。中央はプロンプトの言葉 smiling、mouth open、open eyes。右は、色も模様もポーズも尻尾も同じキツネが、口を開けてにっこり笑い、片目でウインクしている。](/kb/images/text-to-image-and-image-to-image/reference.svg "FLUX.2 klein で参照画像を使った編集：同じキツネに、新しい表情。")

耳、模様、ポーズ、尻尾はほぼそのまま引き継がれ、変わるのは表情だけです。マスコットに新しい表情やポーズを与えたり、一貫したセットを作ったりするのに使えます。参照画像の仕組みは、[text-to-image と image-to-image の違い](/kb/text-to-image-and-image-to-image#reference-images)を参照してください。

## FLUX.1 schnell：繊細な線 {#flux1-schnell-fine-line-work}

![FLUX.1 schnell によるトレース済みのイラスト 3 点：座っているコーギー、カートゥーンのモルモット、ヴィンテージのオートバイ。パス数は 150〜1,009。](/kb/images/flux-vector-art/flux-1-schnell.svg "FLUX.1 schnell のトレース結果：コーギー、カートゥーンの画風のモルモット、ヴィンテージのオートバイ。")

- **細かなディテール。** 毛並み、ひげ、クロムメッキ、スポークが、指示どおり無地の背景の上にきれいに描かれます。
- **ディテールが増えれば、パスも増える。** コーギーとモルモットは 150〜213 パス、部品の多いオートバイは 1,009 パスです。
- **サイズと速度。** ダウンロードもメモリも最大で、テストでは 1 ラウンド約 40 秒でした。

## プロンプトのコツ {#prompt-tips}

- **普通の文で説明する。** どちらも言語モデルでプロンプトを読むので、*a red fox sitting, orange and white fur, flat colors* のような書き方がうまくいきます。
- **フラットさを求める。** 形状を少なく大きくしたいときは *flat colors, no shading* を加えます。特に FLUX.1 はすぐに陰影を付けます。
- **セットには参照を使う。** FLUX.2 klein で最初のキャラクターを生成し、それを各バリエーションの参照に使います。

## 向いている用途 {#best-for}

FLUX.2 klein：鉛筆スケッチからベクターへでのスケッチなど、画像から始めるもの全般、参照画像による編集、キャラクターのセットやマスコット。FLUX.1 schnell：精密なイラスト、線画やインク調のスタイル、大きく印刷するアートワーク。ほかのモデルとの比較は、[ベクターアートに最適な画像生成 AI モデルは？](/kb/ai-models-for-vector-art)をご覧ください。
