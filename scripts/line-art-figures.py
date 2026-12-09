"""Draws the landing page's Line Art figures into public/line-art/, and the
knowledge base's fused-lines figure into public/kb/images/line-art/.

    python3 scripts/line-art-figures.py

From two traces of the same noodle bowl drawing, made by VTracer 2: the
Graphic engine's filled outlines and the Line Art engine's centerline strokes
(the XSVG, where each stroke is one path). And from a screen recording of a
traced bird being edited. Needs ffmpeg for the video.
"""
import io
import os
import random
import re
import subprocess

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/kb-sources/images/line-art")
OUT = os.path.join(ROOT, "public/line-art")

BRAND = "#0088f7"
# The canvas of the vector editor in the bird video, so the slider and that
# clip read as the same editor, and the figure is not a white glare on the
# dark page. The ink sits a step darker, to show through between the wires.
CANVAS = "#e6eaed"
GHOST = "#c4c9d0"
BG = "#0a0a0a"
# Five colors far enough apart that neighbouring splines never blur together.
SPLINE_COLORS = ["#ff5a5f", "#ffb400", "#2ec4b6", "#3a86ff", "#b15cff"]

# The parsley sprig in the middle of the bowl, framed 16:9.
WINDOW = (603, 452, 384, 216)


def read(name):
    with open(os.path.join(SRC, name)) as fh:
        return fh.read()


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(content)
    print(f"{name}: {len(content.encode()) / 1024:.0f} KB")


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def paths(svg):
    """Each <path>'s attributes as a dict."""
    return [dict(re.findall(r'([\w:-]+)="([^"]*)"', p)) for p in re.findall(r"<path [^>]*/>", svg)]


def points(d):
    nums = list(map(float, re.findall(r"-?[\d.]+", d)))
    return list(zip(nums[0::2], nums[1::2]))


def anchors(d):
    """The on-curve points: each M, and the end of each cubic."""
    out = []
    for cmd, args in re.findall(r"([MCLZh])([^MCLZh]*)", d):
        nums = list(map(float, re.findall(r"-?[\d.]+", args)))
        if cmd in "ML":
            out.append((nums[0], nums[1]))
        elif cmd == "C":
            out += [(nums[i + 4], nums[i + 5]) for i in range(0, len(nums), 6)]
    return out


def near(pts, pad=12, window=WINDOW):
    x, y, w, h = window
    return any(x - pad <= px <= x + w + pad and y - pad <= py <= y + h + pad for px, py in pts)


def wireframe(name, src, filled):
    """The trace in a light grey, with its paths drawn over it as an editor
    shows them selected: a hairline along each curve and a square at each
    anchor. Only the paths in the window are kept, which keeps the file small."""
    x, y, w, h = WINDOW
    kept = [p for p in paths(read(src)) if near(points(p["d"]))]
    if filled:
        # A stacked trace: dark ink shapes, with the white paper inside them
        # laid on top. The ink goes grey; the paper takes the canvas color.
        ghost = "".join(
            f'<path fill="{CANVAS if p["fill"] == "rgb(255,255,255)" else GHOST}" d="{p["d"]}"/>'
            for p in kept
        )
    else:
        ghost = "".join(f'<path stroke-width="{p["stroke-width"]}" d="{p["d"]}"/>' for p in kept)
        ghost = f'<g fill="none" stroke="{GHOST}" stroke-linecap="round" stroke-linejoin="round">{ghost}</g>'
    wire = "".join(f'<path d="{p["d"]}"/>' for p in kept)
    s = 2.2
    dots = "".join(
        f'<rect x="{f(ax - s / 2)}" y="{f(ay - s / 2)}" width="{s}" height="{s}"/>'
        for p in kept
        for ax, ay in anchors(p["d"])
        if near([(ax, ay)], pad=4)
    )
    write(
        name,
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CANVAS}"/>{ghost}'
        f'<g fill="none" stroke="{BRAND}" stroke-width="1.25" vector-effect="non-scaling-stroke">{wire}</g>'
        f'<g fill="{CANVAS}" stroke="{BRAND}" stroke-width="1" vector-effect="non-scaling-stroke">{dots}</g></svg>',
    )


def spline_colors(strokes):
    """A color for each stroke, from SPLINE_COLORS, so that strokes which
    touch never share one."""
    pts = [points(p["d"]) for p in strokes]

    # Strokes within R of each other are neighbours.
    R = 8
    grid = {}
    for i, ps in enumerate(pts):
        for px, py in ps:
            grid.setdefault((int(px // R), int(py // R)), set()).add(i)
    nb = [set() for _ in strokes]
    for (cx, cy), ids in grid.items():
        close = set()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                close |= grid.get((cx + dx, cy + dy), set())
        for i in ids:
            nb[i] |= close - {i}

    # DSATUR, then a min-conflicts repair for any clash it leaves.
    col = [None] * len(strokes)
    use = [0] * len(SPLINE_COLORS)
    left = set(range(len(strokes)))
    while left:
        i = max(left, key=lambda i: (len({col[j] for j in nb[i] if col[j] is not None}), len(nb[i])))
        taken = {col[j] for j in nb[i] if col[j] is not None}
        free = [c for c in range(len(SPLINE_COLORS)) if c not in taken] or list(range(len(SPLINE_COLORS)))
        col[i] = min(free, key=lambda c: use[c])
        use[col[i]] += 1
        left.discard(i)
    rng = random.Random(1)
    for _ in range(20000):
        bad = [i for i in range(len(strokes)) if any(col[i] == col[j] for j in nb[i])]
        if not bad:
            break
        i = rng.choice(bad)
        cost = [sum(1 for j in nb[i] if col[j] == c) for c in range(len(SPLINE_COLORS))]
        col[i] = rng.choice([c for c in range(len(SPLINE_COLORS)) if cost[c] == min(cost)])
    assert not any(col[i] == col[j] for i in range(len(strokes)) for j in nb[i]), "touching splines share a color"
    return [SPLINE_COLORS[c] for c in col]


def splines(name):
    """Every stroke of the Line Art trace in a color of its own, so each reads
    as the one unbroken spline it is. Strokes that touch never share a color."""
    x, y, w, h = WINDOW
    strokes = [p for p in paths(read("noodles-line-art.xsvg")) if near(points(p["d"]))]
    body = "".join(
        f'<path stroke="{c}" stroke-width="{p["stroke-width"]}" d="{p["d"]}"/>'
        for p, c in zip(strokes, spline_colors(strokes))
    )
    write(
        name,
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BG}"/>'
        f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>',
    )


# Where two lines of the noodles run together at the bottom of a loop, so the
# ink is one thick band, framed 4:3.
FUSED = (644, 584, 72, 54)


def fused_lines():
    """For the knowledge base: two lines that touch, fused into one band of
    ink. Left, the Graphic engine's outline trace (at Ultra resolution), one
    filled shape. Right, the
    same ink in grey with the Line Art engine's strokes drawn thin over it in
    their own colors: two curves, each down the middle of its own line."""
    x, y, w, h = FUSED
    # A stacked trace's ink can be one shape spanning the bowl, with none of
    # its points nearby, so outlines are kept by their bounding box.
    def overlaps(pts):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs) <= x + w and max(xs) >= x and min(ys) <= y + h and max(ys) >= y

    # The zoom shows the outline trace's edges at about 6x, so this one is
    # traced at Ultra resolution, which keeps them smooth that close.
    kept = [p for p in paths(read("noodles-outline-ultra.svg")) if overlaps(points(p["d"]))]

    def ink(dark):
        return "".join(
            f'<path fill="{CANVAS if p["fill"] == "rgb(255,255,255)" else dark}" d="{p["d"]}"/>' for p in kept
        )

    strokes = [p for p in paths(read("noodles-line-art.xsvg")) if near(points(p["d"]), 30, FUSED)]
    # The fused pair is the loop and the line under it; trading two colors
    # (which keeps touching strokes apart) makes them red and purple.
    swap = {"#ffb400": "#b15cff", "#b15cff": "#ffb400"}
    lines = "".join(
        f'<path stroke="{swap.get(c, c)}" stroke-width="{f(float(p["stroke-width"]) * 0.4)}" d="{p["d"]}"/>'
        for p, c in zip(strokes, spline_colors(strokes))
    )
    P, gap, pad = 420, 40, 30
    ph = P * h / w

    def panel(px, body):
        return (
            f'<svg x="{px}" y="{pad}" width="{P}" height="{f(ph)}" viewBox="{x} {y} {w} {h}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CANVAS}"/>{body}</svg>'
        )

    W = 2 * pad + 2 * P + gap
    H = 2 * pad + ph
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {f(H)}" width="{W}" height="{f(H)}">'
        f'<rect width="{W}" height="{f(H)}" fill="{BG}"/>'
        + panel(pad, ink("#111"))
        + panel(pad + P + gap, ink(GHOST) + f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{lines}</g>')
        + "</svg>"
    )
    out = os.path.join(ROOT, "public/kb/images/line-art/fused-lines.svg")
    with open(out, "w") as fh:
        fh.write(svg)
    print(f"kb/images/line-art/fused-lines.svg: {len(svg.encode()) / 1024:.0f} KB")


# The grey cat's head, in a color trace of three cats, framed 4:3.
CAT = (700, 572, 320, 240)


def is_ink(fill):
    """Near-black: the outlines, eyes and mouths of a color trace."""
    rgb = list(map(int, re.findall(r"\d+", fill or "")))
    return len(rgb) == 3 and max(rgb) < 40


def color_trace():
    """For the knowledge base: a color SVG traced by VTracer, and the Line Art
    engine's trace of it. Left, the cat's black outline as the Graphic engine
    traced it, one filled shape, selected: two edges with their anchors.
    Right, the same cat after Line Art, the outline now strokes down its
    middle, selected, and every other shape as it was. The selected line's
    ink is grey in both, so its paths show over it; the eyes and mouth, which
    stay filled shapes, stay black."""
    x, y, w, h = CAT

    def overlaps(pts, pad=0):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs) <= x + w + pad and max(xs) >= x - pad and min(ys) <= y + h + pad and max(ys) >= y - pad

    def art(src, line):
        """The trace, with its line ink (as `line` picks it) in grey."""
        kept = [p for p in paths(read(src)) if overlaps(points(p["d"]))]
        return kept, "".join(f'<path fill="{GHOST if line(p) else p.get("fill")}" d="{p["d"]}"/>' for p in kept)

    def selected(ps):
        wire = "".join(f'<path d="{p["d"]}"/>' for p in ps)
        s = 2.6
        dots = "".join(
            f'<rect x="{f(ax - s / 2)}" y="{f(ay - s / 2)}" width="{s}" height="{s}"/>'
            for p in ps
            for ax, ay in anchors(p["d"])
            if x - 4 <= ax <= x + w + 4 and y - 4 <= ay <= y + h + 4
        )
        return (
            f'<g fill="none" stroke="{BRAND}" stroke-width="1.5" vector-effect="non-scaling-stroke">{wire}</g>'
            f'<g fill="#fff" stroke="{BRAND}" stroke-width="1" vector-effect="non-scaling-stroke">{dots}</g>'
        )

    # Left: the source. Its outlines are the big ink shapes.
    def outline(p):
        return is_ink(p.get("fill")) and len(p["d"]) > 2000

    left, left_ink = art("cats-color.svg", outline)
    outlines = [p for p in left if outline(p)]
    # Right: the compiled trace for the ink, the XSVG's strokes for the paths.
    _, right_ink = art("cats-line-art.svg", lambda p: p.get("id", "").startswith("stroke-"))
    strokes = [p for p in paths(read("cats-line-art.xsvg")) if "x:w" in p and overlaps(points(p["d"]), 10)]

    P, gap, pad = 420, 40, 30
    ph = P * h / w

    def panel(px, body):
        return (
            f'<svg x="{px}" y="{pad}" width="{P}" height="{f(ph)}" viewBox="{x} {y} {w} {h}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/>{body}</svg>'
        )

    W = 2 * pad + 2 * P + gap
    H = 2 * pad + ph
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {f(H)}" width="{W}" height="{f(H)}">'
        f'<rect width="{W}" height="{f(H)}" fill="{BG}"/>'
        + panel(pad, left_ink + selected(outlines))
        + panel(pad + P + gap, right_ink + selected(strokes))
        + "</svg>"
    )
    out = os.path.join(ROOT, "public/kb/images/line-art/color-trace.svg")
    with open(out, "w") as fh:
        fh.write(svg)
    print(f"kb/images/line-art/color-trace.svg: {len(svg.encode()) / 1024:.0f} KB, "
          f"{sum(len(anchors(p['d'])) for p in outlines)} outline anchors, {len(strokes)} strokes")


def cats_video():
    """For the knowledge base: the orange cat of the color trace, after the
    Line Art engine, edited in a vector editor: an ear's anchors dragged
    higher, then the whiskers selected and moved. Seconds 1 to 9 of the
    recording, cropped to a 16:9 part of the editor's canvas, the size of the
    bird clip, as H.264, with a poster from the moment the ear is pulled up,
    which the knowledge base pairs with the clip by name (-poster.webp)."""
    src = os.path.join(SRC, "cats-edit.mov")
    out = os.path.join(ROOT, "public/kb/images/line-art")
    mp4 = os.path.join(out, "color-trace-edit.mp4")
    # The canvas spans x 51-1438, y 101-869 of the 1442 x 902 recording, with
    # the tool palette and its shadow over its left edge, up to x 140. The cat
    # spans x 299-967 and starts at y 183: 16:9 of the canvas, centered on the
    # cat across, from just above its ears down past its whiskers.
    crop = "crop=976:549:145:140"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-to", "9", "-i", src, "-an",
                    "-vf", f"{crop},scale=960:540:flags=lanczos,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-movflags", "+faststart", mp4], check=True)
    frame = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", "3", "-i", mp4, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
        check=True, capture_output=True,
    ).stdout
    Image.open(io.BytesIO(frame)).save(os.path.join(out, "color-trace-edit-poster.webp"), quality=82)
    print(f"kb/images/line-art/color-trace-edit.mp4: {os.path.getsize(mp4) / 1024:.0f} KB")

def video():
    """The bird edit at twice the speed, as H.264, with a poster from the
    moment the beak's anchors are showing."""
    src = os.path.join(SRC, "birds-edit.mov")
    mp4 = os.path.join(OUT, "bird-edit.mp4")
    run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
    run("-i", src, "-an", "-vf", "setpts=PTS/2,fps=30,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-movflags", "+faststart", mp4)
    # Homebrew's ffmpeg has no WebP encoder, so the frame goes through Pillow.
    frame = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", "6", "-i", mp4, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
        check=True, capture_output=True,
    ).stdout
    Image.open(io.BytesIO(frame)).save(os.path.join(OUT, "bird-edit-poster.webp"), quality=82)
    print(f"bird-edit.mp4: {os.path.getsize(mp4) / 1024:.0f} KB")


wireframe("outlines.svg", "noodles-outlines.svg", filled=True)
wireframe("strokes.svg", "noodles-line-art.xsvg", filled=False)
splines("splines.svg")
fused_lines()
color_trace()
cats_video()
video()
