"""Gives every heading of a translated article the id of its English original.

    python3 scripts/kb-heading-ids.py          # write the ids
    python3 scripts/kb-heading-ids.py --check  # only report, exit 1 on a mismatch

A heading's id comes from its text, so a translated heading would get a
Chinese or Japanese id, and a link such as /kb/gen-ai-lab#seeds would miss
its section once it points at /zh/kb/gen-ai-lab#seeds. Translations keep the
English headings in the same order, so the nth ## or ### of a translation is
the nth of its original; this appends that heading's English id to it,
`## 种子 {#seeds}`, which src/kb/content.ts reads.

The English ids are worked out as src/kb/content.ts does (slugify, with -2,
-3 for repeats), from the heading's text with its Markdown taken out.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB = os.path.join(ROOT, "content/kb")
HEADING = re.compile(r"^(#{2,3}) (.*?)(?:\s*\{#[a-z0-9-]+\})?\s*$")


def body_lines(text):
    """The lines after the front matter, with fenced code blocks marked so
    a # inside one is not taken for a heading."""
    head = re.match(r"^---\r?\n[\s\S]*?\r?\n---\r?\n?", text)
    start = text[: head.end()] if head else ""
    lines = text[len(start):].split("\n")
    fenced = False
    out = []
    for line in lines:
        if line.lstrip().startswith("```"):
            fenced = not fenced
            out.append((line, False))
        else:
            out.append((line, not fenced))
    return start, out


def plain(md):
    """Heading text as the renderer's slugify sees it: inline Markdown gone."""
    md = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", md)  # links and images
    md = re.sub(r"`([^`]*)`", r"\1", md)
    md = re.sub(r"(\*\*|__|\*|_)(.+?)\1", r"\2", md)
    md = md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return md


def slugify(text):
    text = text.lower()
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"&[a-z0-9#]+;", "", text)
    text = re.sub(r"[^\w\s-]", "", text)  # \w is Unicode letters, digits and _
    text = text.replace("_", "")
    text = re.sub(r"\s+", "-", text.strip())
    return text or "section"


def english_ids(path):
    _, lines = body_lines(open(path).read())
    ids, out = set(), []
    for line, live in lines:
        m = HEADING.match(line) if live else None
        if not m:
            continue
        named = re.search(r"\{#([a-z0-9-]+)\}\s*$", line)
        base = named.group(1) if named else slugify(plain(m.group(2)))
        hid, n = base, 2
        while hid in ids:
            hid, n = f"{base}-{n}", n + 1
        ids.add(hid)
        out.append((m.group(1), hid))
    return out


def main(check):
    bad = 0
    for lang in sorted(os.listdir(KB)):
        folder = os.path.join(KB, lang)
        if lang == "en" or not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md"):
                continue
            original = os.path.join(KB, "en", name)
            if not os.path.exists(original):
                continue
            want = english_ids(original)
            path = os.path.join(folder, name)
            start, lines = body_lines(open(path).read())
            found = [(i, HEADING.match(l)) for i, (l, live) in enumerate(lines) if live and HEADING.match(l)]
            levels = [m.group(1) for _, m in found]
            if levels != [lvl for lvl, _ in want]:
                print(f"{lang}/{name}: headings differ from the English ({len(levels)} vs {len(want)}: {''.join(l[-1] for l in levels)} vs {''.join(l[-1] for l, _ in want)})")
                bad += 1
                continue
            changed = False
            for (i, m), (_, hid) in zip(found, want):
                line = f"{m.group(1)} {m.group(2)} {{#{hid}}}"
                if lines[i][0] != line:
                    lines[i] = (line, True)
                    changed = True
            if changed and not check:
                with open(path, "w") as fh:
                    fh.write(start + "\n".join(l for l, _ in lines))
                print(f"{lang}/{name}: ids written")
            elif changed:
                print(f"{lang}/{name}: ids missing or out of date")
                bad += 1
    return bad


if __name__ == "__main__":
    sys.exit(1 if main("--check" in sys.argv) else 0)
