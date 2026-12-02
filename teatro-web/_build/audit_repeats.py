#!/usr/bin/env python3
"""Repeat detector for the TEATRO pages.

Strips chrome (header / footer / nav), then reports any 4-word phrase that
appears more than once on a page. Run from teatro-web/:

    python3 _build/audit_repeats.py

Exit code is 1 when a duplicate phrase is found, so it can gate a release.
"""
import collections
import pathlib
import re
import sys

SKIP = {"dashboard", "kit", "offer", "qr"}


def text_of(html):
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    html = re.sub(r"<(header|footer|nav|noscript)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"&[a-z]+;|&#\d+;", " ", html)
    return re.sub(r"\s+", " ", html).strip()


def ngrams(text, n=4):
    words = text.split()
    return [" ".join(words[i:i + n]) for i in range(len(words) - n + 1)]


def main():
    pages = [
        p for p in sorted(pathlib.Path(".").glob("*.html"))
        if not p.name.startswith("TEATRO") and p.stem not in SKIP
    ]
    if not pages:
        print("run this from teatro-web/")
        return 2

    found = 0
    for page in pages:
        text = text_of(page.read_text(encoding="utf-8"))
        # glyph-only runs (the 5-star widget) are markup, not repeated copy
        text = re.sub(r"(?:[★☆✦·•]\s*){2,}", " ", text)
        counts = collections.Counter(ngrams(text))
        reps = [(g, n) for g, n in counts.most_common() if n > 1]
        print("\n### %s  (%d words)" % (page, len(text.split())))
        if not reps:
            print("   no repeated 4-word phrases")
            continue
        found += len(reps)
        for phrase, n in reps[:14]:
            print("   %dx %s" % (n, phrase[:78]))

    print("\n%d duplicate phrase(s)" % found)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
