---
title: "How to edit vector art with a reference image"
description: Give the Gen AI lab your own artwork as a reference, describe the change, and get the same character in a new pose as a vector SVG. Step by step in VTracer.
section: tutorials
order: 10
published: 2026-11-22
---

You have a vector character you like, and now you want it jumping, or waving, or smiling. Generating from a prompt alone gives you a different character every time. Give the model the picture as a **reference image** instead: it keeps the character, its outline, colors and details, and changes only what you ask for. VTracer then traces the result, so the new pose comes back as vector art, an SVG like the original.

![On the left, a cute ginger cat walking, with dark purple outlines, orange stripes and a red collar with a bell. On the right, the same cat in mid-air, one paw raised and its legs tucked, with the same outlines, stripes, collar and bell, and a soft shadow on the ground below it.](/kb/images/edit-with-a-reference-image/own-image-edit.svg "The cat as vector art traced by VTracer, and the same cat made to jump by FLUX.2 klein with it as the reference, traced again to SVG. Both have their backgrounds removed.")

The cat on the left is vector art, traced to SVG with VTracer. With its original image as the reference, and the prompt *Make the cat jump in the air with all four paws off the ground. Keep the same art style, outline, colors and collar.*, FLUX.2 klein drew the cat on the right. The stripes, the purple outline, the closed happy eyes and the collar with its bell all carried over; only the pose is new. Both SVGs are small and clean: 66 paths for the original, 48 for the jump.

The reference can be your own image, as here, or a round you generated earlier in the [Gen AI lab](/kb/gen-ai-lab).

## Before you start

You need a model that supports reference images. In the Gen AI lab, that is **FLUX.2 klein**, which runs on your device, or **OpenAI Codex**, which runs in the cloud. Choose it from the **Model** menu at the top of the right panel. See [How to generate vector art with FLUX](/kb/flux-vector-art) and [How to generate vector art with ChatGPT Codex](/kb/chatgpt-codex-vector-art).

## Edit your own image

![The VTracer app on the Gen AI tab, showing the jumping cat on a transparent canvas, with earlier rounds of it in the Rounds column. In the right panel, the Sketch panel holds the original cat on its yellow background, with Original selected above it; both are marked 1. Reference, below the sketch, is marked 2. In the Prompt section, Raw is selected and the raw prompt reads Make the cat jump in the air with all four paws off the ground, keep the same art style, outline, colors and collar; both are marked 3. The Generate button is marked 4.](/kb/images/edit-with-a-reference-image/own-image.svg "Steps 1 to 4: the image in the Sketch panel, Reference, a raw prompt, and Generate.")

1. **Put your image in the Sketch panel.** Drop it onto the **Sketch** panel on the right, and choose **Original** above it, so the model sees your picture as it is, in color.
2. **Choose Reference** under the image, not **Reimagine**.
3. **Write the change as a raw prompt.** Choose **Raw** in the **Prompt** section and describe the edit in a sentence. A raw prompt is sent to the model as written, with no art style or wrapper added, which suits an instruction better than a subject and details.
4. Click **Generate**.

The new round is generated and traced to SVG like any other, with the background removed, ready to open in Illustrator, Figma or Inkscape. The model drew the jumping cat on the same yellow as the original, and the lab took it away as it traced.

## Edit a round you generated

To edit a round from the Gen AI lab, start from the round itself.

1. Point to the round in the **Rounds** column on the left, click its **⋯** menu at the top right, and choose **Use as reference image**.

   ![The VTracer app on the Gen AI tab. In the Rounds column on the left, the menu of round 1 is open, and its first item, Use as reference image, is marked 1. The canvas shows a cartoon red fox. The right panel shows the model, FLUX.2 klein 4B, and the prompt, with the Generate button below it marked 3.](/kb/images/edit-with-a-reference-image/round-menu.svg "Open the round's ⋯ menu and choose Use as reference image. The Generate button, marked 3, is for the last step.")

2. A new round appears at the top of the column, marked **Pending**. Check that the round's image is in the **Sketch** panel and that **Reference** is selected under it.

   ![The same window after step 1. A new round 3, marked Pending, is at the top of the Rounds column. In the right panel, the fox is in the Sketch panel and the Reference button below it is selected; all three are marked 2. The Subject and Details of the prompt are marked 3.](/kb/images/edit-with-a-reference-image/pending-round.svg "The pending round, with the image in the Sketch panel and Reference selected, and the prompt.")

3. Describe the change and click **Generate**. A raw prompt works as above; with the guided prompt, keep the **Subject** and change the **Details**.

Here a fox kept its subject, *fox*, and the details asked for *smiling, mouth open, open eyes*:

![On the left, a cartoon fox sitting with its eyes closed in a contented smile. In the middle, the prompt words smiling, mouth open and open eyes. On the right, the same fox, with the same colors, markings, pose and tail, now grinning with its mouth open and one eye winking.](/kb/images/text-to-image-and-image-to-image/reference.svg "The reference on the left and the edited round on the right, traced. Only the expression changed.")

## Writing the edit

- **Say what changes, then what stays.** *Make the cat jump…* is the change; *Keep the same art style, outline, colors and collar* names what the model must not touch. Name the details you care about most, such as a collar or a logo.
- **Change one thing at a time.** A pose or an expression on its own keeps the character closest to the reference. For several changes, chain them: a round made from a reference can itself be the next reference.
- **Try a few seeds.** The same reference and prompt give different takes with different [seeds](/kb/gen-ai-lab#seeds). The jumping cat took several rounds over two seeds; the one above is seed 7.

## Tips

- **Build a set from one reference.** For a mascot in several poses or expressions, such as a set of SVG stickers or icons, use the same original as the reference for each variation, so they all match it rather than drifting.
- **Remove what you do not want afterwards.** The model added a shadow under the jumping cat. It is a separate vector shape in the SVG, so you can delete it in your design app.
- **If the result ignores the reference,** check that Reference is selected and that the model is FLUX.2 klein or Codex.

## How it works

A reference image is not the starting point of the generation. The model starts from noise, as with a prompt alone, and looks at the reference while it draws, the way it reads your prompt. That is why it can change a pose or an expression without fighting what is already in the picture. [Text-to-image vs image-to-image](/kb/text-to-image-and-image-to-image#reference-images) explains the difference.
