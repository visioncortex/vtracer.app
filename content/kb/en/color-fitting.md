---
title: "Color fitting: limited-color SVGs for screen printing and 3D printing"
description: Convert an image to an SVG in your own palette or a set number of colors, for screen printing and multi-color 3D printing, and how VTracer 2 picks each color.
section: how-tracing-works
order: 50
published: 2026-11-30
---

A vector trace in full color can easily hold a hundred or more colors. A screen printer has one screen per ink, and a multi-color 3D printer only holds a few filaments. **Color fitting** paints every vector shape in the SVG with a color from a short list: either a palette you choose, or a number of colors VTracer 2 picks from the image. The result is limited-color vector art, ready for print.

![The same surfing corgi traced three times by VTracer 2. In full color, with a strip of its many colors below. With the Filament (4) palette of off-white, teal, red and near-black: the fur turns white, the shirt red, the shorts and the wave teal. With Automatic and three colors, which it picked from the image as white, tan and cyan: the fur and the board turn tan, the shorts, the wave and the outlines cyan.](/kb/images/color-fitting/palettes.svg "One image, three SVGs: full color; the Filament (4) palette; and Automatic with Max Colors 3, a duo-tone. Below each, its colors.")

## Two ways to fit the colors

The **Color Fitting** section of the VT2 tab has two modes:

- **Fixed Palette** paints each shape in the closest color of a palette you choose. Use it when the colors are decided before you trace: the filaments loaded in your printer, the inks for a print run, a brand's colors.
- **Automatic** picks the colors from the image, up to the number you set in **Max Colors**. Use it when you only know how many colors you can afford. Leave Max Colors empty for no limit: the trace keeps all its colors, as it always has.

Either way, each shape in the SVG is painted in one solid color, so **Gradient Step** and **Mesh Gradient** are turned off while color fitting is on. A gradient would bring back the in-between colors the palette is there to avoid.

## What it is for

| Use | Why a fixed set of colors |
| --- | --- |
| Screen printing | Each ink is one screen. Four colors is four screens, and each screen is simply the vector shapes of one color |
| Multi-color 3D printing | Each color is one filament, and a printer holds only a few. Filament (4) and Filament (8) match a four- or eight-color printer |
| Risograph and duo-tone posters | Two inks on white paper, as in the duo-tone corgi above |
| Vinyl and paper crafts | One sheet per color, cut from the SVG |
| Embroidery | One thread per color |
| Brand artwork | A vector logo in only the brand's own colors, exact to the hex code |

For screen printing on white, keep white in the palette and simply do not print it: those areas are the shirt or the paper. The duo-tone corgi needs two screens, not three.

## How to reduce to a number of colors

![The VTracer app on the VT2 tab, comparing the duo-tone trace of the surfing corgi, on the left, with the full-color source, on the right. In the Color Fitting section, the Automatic button is marked 1, and the Max Colors field below it, set to 3, is marked 2.](/kb/images/color-fitting/automatic.svg "Automatic with Max Colors 3: the duo-tone corgi, beside its source.")

1. In the **Color Fitting** section of the VT2 tab, choose **Automatic**.
2. Enter a number in **Max Colors**. The trace updates with the colors Automatic picked. Click **×** to empty the field and go back to full color.

The duo-tone corgi above is Max Colors 3. Automatic found the three largest fills of the source, the white and tan fur and the cyan wave, and painted everything else in the closest of them.

## How to trace to a palette

![The VTracer app on the VT2 tab, with the Manage palettes window open. On the right, in the Color Fitting section, the Fixed Palette button is marked 1, the palette menu showing Blue-orange is marked 2, and the settings button beside it is marked 3. In the window, a list of palettes on the left: Filament (4), Filament (8), CMYK, Black-white, Red-black, Blue-orange and Grayscale. The + button above the list and the editor on the right, with the palette's name, its two colors and the same colors as CSV, are marked 4.](/kb/images/color-fitting/manage-palettes.svg "Choosing a palette: Fixed Palette (1) and the palette menu (2). Managing palettes: the settings button (3) opens the Manage palettes window (4).")

1. In the **Color Fitting** section, choose **Fixed Palette**.
2. Choose a palette from the menu below it. The trace updates with the new colors.

## How to make, change or delete a palette

Click the **settings button** beside the palette menu, marked 3 above. The **Manage palettes** window opens, with your palettes on the left and the selected one's details on the right, marked 4.

- **To make a palette,** click **+** beside **Palettes**. Give it a name, then add its colors with the **+** beside **Colors**, or paste them as a list of hex codes into **Colors as CSV**, such as `#005DAB, #E1612D`. Click **Save**.
- **To change a palette,** select it in the list. Rename it, add colors, remove one with its **×**, or edit the list in **Colors as CSV**, then click **Save**.
- **To delete a palette,** select it in the list and click **Delete**.

Copying the colors from a filament maker's spec sheet or an ink swatch book makes the preview match the print.

## How a fixed palette picks each color

Each vector shape keeps the outline it was traced with; only its fill color in the SVG changes. VTracer 2 takes the shape's own color and finds the palette color closest to it.

"Closest" is measured in **OKLab**, a color space designed by Björn Ottosson in 2020 so that the distance between two colors follows how different they look. Distance in plain RGB does not: it counts a step in blue the same as an equal step in green, though the eye sees the green step far more easily. Measured in OKLab, light shapes go to light palette colors, dark to dark, and a muted red still finds the red.

The palette only replaces colors; it does not decide where they go. So if a part comes out in a color you did not expect, it is because no palette color was closer. Add one that is, or choose a palette whose colors span light and dark.

## How Automatic picks the colors

The classic way to reduce an image to a few colors is **median cut**: split the image's colors into groups and use each group's average. On artwork, that wastes colors. Every edge between two colors is smoothed by anti-aliasing into a ramp of blends, and median cut spends some of its few colors on those blends, or averages them into colors the artist never used.

Automatic votes instead, in two rounds:

![On the left, a grid of pixels: a light disc with a dark, one-pixel outline on a teal ground, with blended pixels along both edges of the outline. In the middle, the same grid, with the pixels that vote marked with a dot and the rest dimmed: only teal pixels away from the outline, and a few in the middle of the disc, vote. On the right, the resulting palette: teal and light, marked 1, and the dark ink of the outline, marked 2.](/kb/images/color-fitting/interior-vote.svg "Round 1: only pixels surrounded by their own color vote, so the blends along the outline never win a color. Round 2: the outline has no interior, and gets its ink from the remaining slots.")

1. **Fills vote.** A pixel votes for its color only if the 3 × 3 pixels around it all have that same color. Pixels on an edge, and the blends along it, never do. Colors that look almost the same pool their votes, and each group is represented by its most-voted color as it appears in the image, never an average. A color needs a small number of votes to count, one for every 20,000 pixels of the image, so specks do not.
2. **Inks fill the rest.** Outlines and hairlines are too thin to have an inside, so they get no votes in round 1. To find them, VTracer 2 looks across each line: a pixel whose neighbours on either side match each other but not it lies on a mark over a background. The mark's color, its **ink**, is taken from the image's most common colors, and it gets one of the remaining slots if it covers at least 1% of the image.

Then each shape is painted in the closest of the chosen colors, as with a fixed palette. The palette can come out smaller than the number you set: if an image only has three colors, Automatic gives you three rather than invent a fourth.

Fills come first. At Max Colors 3, the corgi's white fur, tan fur and cyan wave take all three slots in round 1, so no slot is left for the black outlines, and they are painted in the closest color, cyan. To keep an ink, leave room for it in Max Colors.

On flat illustration this makes a large difference. In VTracer's own benchmark, a flat-colored ginger cat reduced to four colors scores 0.80 for fidelity to the source, against 0.17 with median cut. On photos, which have few flat areas, the two are about even.

<!-- Benchmark figures from the vtracer CHANGELOG (vtracer-bench): ginger cat at 4 colors 0.17 → 0.80; gum tree at 8 colors 0.00 → 0.85. -->

## Tips

- **Cutout mode for printing.** In [stacked mode](/kb/stacked-vs-cutout), shapes lie on top of each other, which suits vinyl layers. For screen printing, and for 3D printing, where each color becomes a solid part, [cutout mode](/kb/stacked-vs-cutout) keeps the colors side by side with no overlap.
- **Fewer colors, fewer parts.** Every color is one more screen to burn or one more filament change. Try the smallest palette that still reads.
- **Outlines.** A near-black in the palette keeps outlines crisp. Without one, they take the closest color there is, as the cyan outlines of the duo-tone corgi do.
- **3D printing.** Import the SVG into a modelling app, extrude the shapes of each color as their own part and give it its filament. More in [Why convert a JPEG or PNG to vector?](/kb/why-convert-images-to-vector)
