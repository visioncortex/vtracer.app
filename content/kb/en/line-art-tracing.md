---
title: "Line art tracing: centerline SVG strokes for inked illustrations"
description: Trace an inked drawing into centerline SVG strokes, one vector path per line, with fewer curves and variable width. How the Line Art engine in VTracer 2 works.
section: vtracer-2
order: 32
published: 2026-11-30
updated: 2026-12-09
---

An inked drawing is made of lines. Traced the usual way, each line becomes a long, thin filled shape: the vector path runs around the line, along both of its edges. The **Line Art engine**, new in VTracer 2, traces down the middle of each line instead, the way it was inked. Each line becomes one **stroke**: a single vector path with a width. This is also known as a **centerline trace** or a skeletal trace, and it gives you artistic control over every line in a smaller, simpler SVG. Fitting each stroke's width as it swells and tapers keeps the artistic quality of inked illustrations.

![The parsley in a drawing of a bowl of noodles, traced twice and shown with every path selected, as in a vector editor. On the left, traced as outlines: each line is drawn as two blue edges with a row of anchor points along each, and the file is 144 KB. On the right, traced by the Line Art engine as strokes: one blue path down the middle of each line, with far fewer anchors, and the file is 92 KB.](/kb/images/line-art/outlines-vs-strokes.svg "The same drawing as outlines (left) and as strokes (right), with every path selected. Below each, the size of the SVG for the whole drawing.")

For the whole drawing, the outline trace takes 3,192 Bézier curves and 144 KB. The Line Art engine's trace takes 1,134 curves and 92 KB: about a third of the curves, for the same lines.

## Outlines or strokes

| | Outlines (Graphic) | Strokes (Line Art) |
| --- | --- | --- |
| A line is | A filled shape with two edges | One path with a stroke width |
| To make a line thicker | Move both edges apart | Change its width |
| To reshape a line | Move two edges and keep them in step | Move its anchors |
| A pen plotter, a laser or an embroidery machine | Goes round each line, along both edges | Follows each line once |
| Solid black areas | Filled shapes | Filled shapes, in a layer of their own in XSVG |
| Color | Any | Black on white, or the outlines of a VTracer color trace |

Use the **Line Art** engine for drawings made of lines: ink illustrations, comics, coloring pages, hand lettering and line logos. Use the **Graphic** engine for color artwork and flat shapes, and whenever you want each line as a shape to fill or cut out, as for vinyl or stickers. For color artwork with black outlines, you can have both: trace it with the Graphic engine, then trace the SVG with the Line Art engine to turn its outlines into strokes. See [Outlines of a color trace](#outlines-of-a-color-trace).

## How to trace line art

![The VTracer app on the VT2 tab, comparing the line art trace of a drawing of birds with its source. In the right panel, the Line Art button under Model is marked 1, the Resolution buttons Coarse, Medium and Fine are marked 2, the Max Stroke Width slider is marked 3, the Variable Width Stroke checkbox is marked 4, and the Simplify slider is marked 5.](/kb/images/line-art/app.svg "Line Art (1) and its settings: Resolution (2), Max Stroke Width (3), Variable Width Stroke (4) and Simplify (5).")

1. Open your drawing and, on the **VT2** tab, choose the **Line Art** engine under **Model**. It works on black lines on white. The **Clustering** section says when the image already is; otherwise it is reduced to black and white first.
2. Choose a **Resolution**. Medium suits most drawings; try Fine for small, finely detailed ones.
3. Set **Max Stroke Width**: how thick a line can be and still be traced as a stroke. Anything thicker is a solid area, and is traced as a filled shape.
4. Leave **Variable Width Stroke** on for strokes that swell and taper along their length, as the drawing does. Turn it off for one even width per stroke.
5. Set **Simplify**, as for any trace: higher gives fewer, smoother curves, lower follows the drawing more closely. See [Curve fitting](/kb/curve-fitting).

Then **Save as SVG**, or **Save as XSVG** from the menu below it to keep the widths exactly. See [SVG or XSVG](#svg-or-xsvg) below.

## One line, one stroke

The Line Art engine follows each line from one end to the other and fits it with as few Bézier curves as it needs. A line is one vector path, not a chain of fragments, so you select it, move it or restyle it in one click.

![The parsley from the bowl of noodles on black, every stroke drawn in one of five colors, with no two touching strokes in the same color. The stem of the parsley is one long blue stroke from top to bottom, and each of its veins is a stroke of its own that ends against the stem.](/line-art/splines.svg "Each color is one stroke. The stem is a single stroke from end to end; each vein is another.")

Where lines meet, as the veins meet the stem here, one line runs through as a stroke and the others end against it, so a branching drawing stays a handful of long strokes.

Lines that touch are kept apart, too. Here the bottom of a loop runs into the line below it, and the ink fuses into one thick band. The Line Art engine still finds two lines in it and traces two curves, each down the middle of its own line:

![Two views of the same spot in the noodle drawing. On the left, the outline trace: the bottom of a loop and the line beneath it run together into one thick band of black ink. On the right, the same ink in grey, with the Line Art engine's strokes drawn thin over it: a red curve along the bottom of the loop and a purple curve along the line beneath, two separate strokes through the one band.](/kb/images/line-art/fused-lines.svg "Left, where two lines touch, the ink is one band, and the outline trace one shape. Right, the Line Art engine's two strokes through it, red and purple.")

## Variable-width strokes

A pen line is seldom one width: it swells under pressure and thins as the pen lifts. In SVG, a stroke has one `stroke-width` along its whole length. **XSVG** adds a width at every anchor, the `x:w` attribute, so one path can swell and taper as the line does.

![On the left, a gently curving blue path with an anchor at each end. The anchor on the right is circled in gold to show a width of 30; the anchor on the left has a width of 2, too small to circle. An arrow leads to the right, where the same curve is one filled shape that starts as a fine point and swells to a thick, rounded end.](/kb/images/line-art/stroke-widths.svg "A taper, from the XSVG examples. Left, the path as written: two anchors, with widths 2 and 30. Right, the filled outline it compiles to.")

In XSVG, that taper is one path with two widths, one for each anchor:

```xml
<path d="M40 130 C120 60 190 170 300 100" x:w="2 30"
      fill="none" stroke="#1657b5" stroke-linecap="round"/>
```

The width changes evenly along the curve from one anchor to the next, so a long stroke with a width at each of its anchors can swell and thin all along its length, as a pen line does. The Line Art engine writes its strokes this way, with a `stroke-width` as well, for viewers that do not read XSVG, which simply draw the stroke at that one width.

### SVG or XSVG

- **Save as SVG** writes plain SVG, which opens in every app. Each SVG stroke has one width, so where a stroke's width changes, it is saved as a few pieces in a group, each with its own width.
- **Save as XSVG** keeps each stroke as one path with its widths in `x:w`, and keeps the solid areas in a layer of their own. [XSVG](https://xsvg.visioncortex.org/) is an open format from Vision Cortex, the team behind VTracer; compiling an XSVG turns each variable-width stroke into one filled outline that any SVG app can show.

## Edit every detail

Because each line is a single path, editing the trace is like editing the drawing. Drag an anchor to reshape a beak, pull a handle to bend a curve, change a width to give a line more weight. You have artistic control over every detail, and the line keeps its inked character. With outlines, the same change means moving two edges and keeping them parallel.

![The Stylus window with a traced bird open. The tip of its beak is dragged forward by its anchors, then Stroke Width is turned on in the toolbar and a small circle beside an anchor is dragged, which makes the lines of the beak thicker. The line over the head is thickened the same way.](/kb/images/line-art/stylus-stroke-width.mp4 "Editing a Line Art trace in Stylus: reshaping the beak, then thickening its lines and the line over the head.")

In Stylus, a vector editor with VTracer built in, the Direct select tool moves anchors and handles, and its Stroke Width option sets the thickness at each anchor. See its [guide to Select and Direct select](https://stylus.dev/kb/select-and-direct-select).

## Outlines of a color trace

The Line Art engine also traces a color SVG that VTracer made, such as a cartoon from the Graphic engine or the [Gen AI lab](/kb/gen-ai-lab). It redraws the black outlines as strokes and keeps every colored shape as it was. The artwork looks the same, but its lines are now strokes you can edit.

In a stacked trace, the black outline is not a line of its own. It is the dark silhouette at the bottom, showing between the colored shapes laid over it. To give a line more weight, you would have to reshape the silhouette and the colors around it. After the Line Art engine, each line is one stroke over the colors.

![The head of a grey and white cartoon cat, from a color trace of three cats, shown twice with its outline selected. On the left, the color trace: the black outline is one filled shape, the whole silhouette of the cat under its colors, selected along its outer edge, with a row of anchors around the head and every whisker. On the right, after the Line Art engine: the outline is a few strokes down the middle of the lines, with far fewer anchors, and each whisker is a stroke of its own. The colors, eyes and mouth are the same in both.](/kb/images/line-art/color-trace.svg "Left, the color trace: the outline is the silhouette under the colors. Right, after the Line Art engine: strokes down the middle of the lines, over the same colors.")

To trace a color SVG:

![The VTracer app on the VT2 tab, with out.svg open, a color trace of three cats from the Gen AI lab. The Line Art button under Model is marked 1, the file name out.svg above the image is marked 2, and Ink Color, set to #000000, and Ink Tolerance, set to 80, under Clustering are marked 3.](/kb/images/line-art/color-trace-app.svg "Line Art (1), an SVG from VTracer (2), and Ink Color and Ink Tolerance (3).")

1. On the **VT2** tab, choose the **Line Art** engine under **Model**.
2. Drop in an SVG or XSVG that VTracer made, such as one from the Gen AI lab.
3. Under **Clustering**, set the **Ink Color** of the outlines, and the **Ink Tolerance**: how close to that color a shape must be to count as ink. The default ink color is black, which suits most color traces.

The other settings work as they do for a drawing; see [How to trace line art](#how-to-trace-line-art).

Only the ink becomes strokes. Small solid shapes, such as the eyes and mouth here, stay filled shapes, and the colors are not traced again.

Each line then edits like any other Line Art stroke. Here the tip of an ear is reshaped by its anchors, then the whiskers are selected and moved:

![The orange cat from the same color trace, after the Line Art engine, in a vector editor. The anchors of its outline are selected and the tip of the ear on the right is dragged into a new shape; then the whiskers on the right are selected and moved.](/kb/images/line-art/color-trace-edit.mp4 "Editing a color trace after the Line Art engine: reshaping an ear, then moving the whiskers.")

## What it is for

- **Illustration and comics.** Inks as editable vector strokes: recolor them, change the line weight, or color underneath them on a layer of their own.
- **Coloring pages and activity sheets.** Clean, closed lines that print sharp at any size.
- **Pen plotters, laser scoring and engraving, CNC and embroidery.** The machine follows each line once, down its middle, instead of going round both its edges. See [Why convert a JPEG or PNG to vector?](/kb/why-convert-images-to-vector)
- **Web and animation.** A small SVG whose lines can be restyled with CSS, and drawn on screen line by line with the classic `stroke-dasharray` animation, which needs strokes, not filled shapes.

## Tips

- **Start from clean ink.** A scan or a crisp digital drawing traces best. For a pencil sketch photographed on paper, see [Pencil to vector](/kb/pencil-to-vector).
- **One width for machines.** A plotter pen or a laser draws one width, so turn **Variable Width Stroke** off when the SVG is going to a machine.
- **Solid areas stay solid.** Filled-in areas, such as a black wing or a shadow, are traced as filled shapes rather than scribbled in with strokes. Raise **Max Stroke Width** if thick lines come out as shapes; lower it if solid areas come out as strokes.
- **Fewer anchors for editing.** Raise **Simplify** for a trace you will edit by hand; lower it for one that must match the drawing closely.
