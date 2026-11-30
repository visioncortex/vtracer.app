"""Draws the landing page's Line Art figures into public/line-art/.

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


def near(pts, pad=12):
    x, y, w, h = WINDOW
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


def splines(name):
    """Every stroke of the Line Art trace in a color of its own, so each reads
    as the one unbroken spline it is. Strokes that touch never share a color."""
    x, y, w, h = WINDOW
    strokes = [p for p in paths(read("noodles-line-art.xsvg")) if near(points(p["d"]))]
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

    body = "".join(
        f'<path stroke="{SPLINE_COLORS[col[i]]}" stroke-width="{p["stroke-width"]}" d="{p["d"]}"/>'
        for i, p in enumerate(strokes)
    )
    write(
        name,
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BG}"/>'
        f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>',
    )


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
video()
