#!/usr/bin/env python3
"""Section + wording audit for every TEATRO page.

Checks two different things, because "no repetition" means both:

1. SECTIONS  — no page may contain two headings that say the same thing, and
   every section must carry a distinct idea.
2. WORDS     — the same word may not carry the same meaning twice inside one
   page's main content. Chrome (top bar / header / footer) is excluded because
   navigation is allowed to repeat.

Usage (from the repo root):

    python3 _build/audit_sections.py

Exit code 1 if anything is flagged, so it can gate a release.
"""
import collections
import pathlib
import re
import sys

SKIP = {"dashboard", "kit", "offer", "qr"}
# Category names are the menu's structure, not repeated prose — a menu page is
# supposed to say "breakfast" wherever breakfast items live.
STRUCTURAL = {
    "مشروبات", "الفطار", "الطعام", "الشيشة", "بيض", "قهوة", "شاي", "عصائر", "حلو",
    "مقبلات", "شوربات", "حلويات", "ميكس", "كلاسيك", "فواكه", "الخدمة", "سفرة",
    "drinks", "breakfast", "food", "hookah", "coffee", "tea", "juices", "sweet",
}
# English function words and item-label fragments ("Light", "House" as in House
# Special / House Mix) carry no prose meaning — ignore them for the word budget.
ARTICLES = {"the", "and", "with", "for", "our", "your", "this", "that", "from", "into"}
STOP = {
    "في", "من", "على", "عن", "مع", "إلى", "الى", "اللي", "التي", "الذي", "ان", "أن",
    "هو", "هي", "ده", "دي", "كل", "بس", "ولا", "أو", "او", "و", "ثم", "كما",
    "the", "and", "for", "with", "that", "this", "you", "your", "our", "are", "was",
    "one", "two", "not", "but", "all", "from", "into", "when", "what", "how",
}


def main_html(html):
    """Main content only — chrome is legitimately repetitive."""
    m = re.search(r"<main[^>]*>(.*?)</main>", html, re.S | re.I)
    body = m.group(1) if m else html
    body = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    return body


def plain(html):
    t = re.sub(r"<[^>]+>", " ", html)
    t = re.sub(r"&[a-z]+;|&#\d+;", " ", t)
    t = re.sub(r"(?:[★☆✦·•]\s*){2,}", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def headings(html):
    out = []
    for tag, inner in re.findall(r"<(h1|h2|h3|h4)[^>]*>(.*?)</\1>", html, re.S | re.I):
        out.append((tag, plain(inner)))
    return out


def main():
    pages = [
        p for p in sorted(pathlib.Path(".").glob("*.html"))
        if not p.name.startswith("TEATRO") and p.stem not in SKIP
    ] + [
        p for p in sorted(pathlib.Path("en").glob("*.html"))
        if p.stem not in SKIP
    ]
    if not pages:
        print("run this from the site root")
        return 2

    problems = 0

    for page in pages:
        html = page.read_text(encoding="utf-8")
        body = main_html(html)
        hs = headings(body)
        words = [w for w in plain(body).split() if len(w) > 2 and w not in STOP]

        print("\n" + "=" * 62)
        print("%s   %d words   %d headings" % (page, len(words), len(hs)))
        print("=" * 62)

        for tag, text in hs:
            print("   %-3s %s" % (tag.upper(), text[:58]))

        # 1) two headings that share a distinctive word = same idea twice
        seen = collections.defaultdict(list)
        for tag, text in hs:
            for w in {x for x in text.split() if len(x) > 3 and x not in STOP}:
                seen[w].append(text)
        clashes = {w: t for w, t in seen.items() if len(t) > 1}
        if clashes:
            problems += len(clashes)
            print("\n   ⚠ same idea in two headings:")
            for w, t in clashes.items():
                print('      "%s" → %s' % (w, " | ".join(x[:34] for x in t)))

        # 2) words over-used in the body
        c = collections.Counter(words)
        hot = [(w, n) for w, n in c.most_common()
               if n >= 4 and w not in STRUCTURAL and w.lower() not in ARTICLES
               and w.lower() not in STRUCTURAL]
        if hot:
            problems += len(hot)
            print("\n   ⚠ heavy words:")
            print("      " + ", ".join("%s×%d" % (w, n) for w, n in hot[:8]))
        else:
            print("\n   ✓ no word used 4× or more")

    print("\n%d issue(s)" % problems)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
