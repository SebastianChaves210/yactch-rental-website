# -*- coding: utf-8 -*-
"""Spanish and Portuguese versions of the hand-edited pages (rebuild 1.4).

The English page stays the single source. Its <main> is cut into text segments (the inner HTML of every
element that holds only inline markup), each segment is looked up in a per-language dictionary
(seo-tools/i18n/pages.<lang>.json: masked English segment -> translation) and put back in place. The header,
footer, sticky bar, booking modal and pop-up are rendered by chrome.py in that language.

    python3 seo-tools/i18n_pages.py extract     # writes i18n/segments.en.json (what still needs translating)
    python3 seo-tools/build_site.py i18n        # builds es/... and pt/... for every fully translated page

Tags inside a segment are masked as <a1>...</a1>, <x2/> so translators never touch attributes.
"""
import html as H
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ia
from ia import PAGES, REPO, FLEET

HERE = Path(__file__).parent
INLINE = {"a", "strong", "em", "b", "i", "span", "br", "sup", "sub", "small", "u", "svg", "path", "circle", "rect", "abbr", "cite", "time", "wbr"}
VOID = {"br", "img", "input", "hr", "meta", "link", "source", "wbr", "path", "circle", "rect"}
SKIP_INSIDE = {"script", "style", "template", "svg", "select"}   # select: options are handled as their own segments
TOKEN = re.compile(r"<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9]*)\b([^<>]*?)(/?)>", re.S)
ATTRS = ("alt", "aria-label", "placeholder")
SKIP_PAGES = {"404", "privacy-policy", "terms", "cancellation-policy", "alquiler-de-yates-miami", "fiesta-en-yate-miami", "aluguel-de-iate-em-miami"}
KEEP = {b["name"] for b in FLEET} | {"Miami Yacht Collective", "WhatsApp", "Instagram", "EN", "ES", "PT"}


def pages():
    """Hand-edited English pages (the yacht pages and /yachts have their own translated templates)."""
    import yacht_tpl  # noqa: F401
    done = {b["old"] for b in FLEET} | {"yacht"}
    return [k for k, p in PAGES.items() if p["lang"] == "en" and k not in done and k not in SKIP_PAGES]


def main_span(s):
    a = s.index(">", s.index("<main")) + 1
    return a, s.index("</main>")


def needs(text):
    t = re.sub(r"<[^>]+>|&[a-z#0-9]+;", " ", text)
    return bool(re.search(r"[A-Za-zÀ-ÿ]{2,}", t)) and t.strip() not in KEEP


def mask(inner):
    """(masked, tags): every tag becomes a numbered placeholder; an svg (with its children) is one placeholder."""
    tags = []
    inner = re.sub(r"<svg\b.*?</svg>", lambda m: (tags.append(m.group(0)), f"<x{len(tags)}/>")[1], inner, flags=re.S)

    def one(m):
        if m.group(0).startswith("<x") and re.fullmatch(r"<x\d+/>", m.group(0)):
            return m.group(0)
        if m.group(0).startswith("<!--"):
            tags.append(m.group(0)); return f"<x{len(tags)}/>"
        close, name = m.group(1), m.group(2).lower()
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    n = stack.pop(i)[1]
                    return f"</{name[0]}{n}>"
            return m.group(0)
        tags.append(m.group(0))
        n = len(tags)
        if name in VOID or m.group(4):
            return f"<x{n}/>"
        stack.append((name, n))
        return f"<{name[0]}{n}>"
    stack = []
    masked = TOKEN.sub(one, inner)
    return re.sub(r"\s+", " ", masked).strip(), tags


def unmask(translated, tags):
    def one(m):
        return tags[int(m.group(2)) - 1] if not m.group(1) else None
    out = re.sub(r"<x(\d+)/>", lambda m: tags[int(m.group(1)) - 1], translated)
    out = re.sub(r"<([a-z])(\d+)>", lambda m: tags[int(m.group(2)) - 1], out)
    names = {str(i + 1): re.match(r"<([a-zA-Z0-9]+)", t).group(1) for i, t in enumerate(tags) if t.startswith("<") and not t.startswith("<!--") and re.match(r"<([a-zA-Z0-9]+)", t)}
    return re.sub(r"</([a-z])(\d+)>", lambda m: f"</{names.get(m.group(2), m.group(1))}>", out)


def segments(html_text):
    """[(start, end, kind)] ranges of `html_text` to translate: inner HTML of maximal inline-only elements,
    bare text in mixed containers, and alt / aria-label / placeholder values."""
    out = []
    stack = []   # [name, inner_start, has_block_child, has_text, skip]
    pos = 0
    skip_depth = 0

    def text(a, b):
        if skip_depth == 0 and stack and html_text[a:b].strip():
            stack[-1][3] = True
            stack[-1][5].append((a, b))

    for m in TOKEN.finditer(html_text):
        text(pos, m.start())
        pos = m.end()
        if m.group(0).startswith("<!--"):
            continue
        close, name, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if not close:
            if skip_depth == 0:
                for at in ATTRS:
                    am = re.search(rf'\b{at}="([^"]+)"', attrs)
                    if am and needs(am.group(1)):
                        a0 = m.start() + m.group(0).index(am.group(0)) + len(at) + 2
                        out.append((a0, a0 + len(am.group(1)), "attr"))
            if name in VOID or selfc:
                if name not in INLINE and stack:
                    stack[-1][2] = True
                continue
            if name in SKIP_INSIDE and name != "svg":
                skip_depth += 1
            elif name == "svg":
                skip_depth += 1
            stack.append([name, m.end(), False, False, name in SKIP_INSIDE, [], m.start()])
        else:
            while stack and stack[-1][0] != name:
                stack.pop()
            if not stack:
                continue
            el = stack.pop()
            if el[4]:
                skip_depth -= 1
                if name == "select":
                    pass
                if stack and name != "svg":
                    stack[-1][2] = True
                continue
            inline_only = not el[2]
            if name in INLINE and stack and not stack[-1][4]:
                # inline element: its text belongs to the parent
                stack[-1][3] = stack[-1][3] or el[3]
                stack[-1][2] = stack[-1][2] or el[2]
                stack[-1][5].append(("inline", el[6], m.end(), el[3]))
                continue
            if stack:
                stack[-1][2] = True
            if skip_depth:
                continue
            if inline_only and el[3]:
                out.append((el[1], m.start(), "html"))
            elif el[3]:
                for item in el[5]:
                    if item[0] == "inline":
                        if item[3]:
                            out.append((item[1], item[2], "html"))
                    else:
                        out.append((item[0], item[1], "text"))
    return sorted(set(out))


def option_segments(html_text):
    return [(m.start(1), m.end(1), "html") for m in re.finditer(r"<option\b[^>]*>([^<]+)</option>", html_text)]


def page_segments(old):
    s = (REPO / PAGES[old]["file"]).read_text(encoding="utf-8")
    a, b = main_span(s)
    main = s[a:b]
    segs = [x for x in segments(main) + option_segments(main) if needs(main[x[0]:x[1]])]
    # drop segments nested in another one
    segs.sort(key=lambda x: (x[0], -x[1]))
    keep, end = [], -1
    for x in segs:
        if x[0] >= end:
            keep.append(x); end = x[1]
    return s, a, main, keep


def head_fields(s):
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)">', s).group(1)
    return title, desc


def extract():
    """All unique masked segments across the pages, with the pages' titles and descriptions."""
    uniq = {}
    for old in pages():
        s, a, main, segs = page_segments(old)
        for x0, x1, kind in segs:
            raw = main[x0:x1]
            key = mask(raw)[0] if kind == "html" else re.sub(r"\s+", " ", raw).strip()
            uniq.setdefault(key, old)
        t, d = head_fields(s)
        uniq.setdefault("TITLE:" + t, old); uniq.setdefault("DESC:" + d, old)
    return uniq


def load_dict(lang):
    d = {}
    for f in sorted((HERE / "i18n").glob(f"pages.{lang}*.json")):
        d.update(json.loads(f.read_text(encoding="utf-8")))
    return d


def translate_page(old, lang, d):
    """Translated full document for `old`, or (None, missing) when segments lack a translation."""
    import chrome, yacht_tpl
    s, a, main, segs = page_segments(old)
    missing, out, pos = [], [], 0
    for x0, x1, kind in segs:
        raw = main[x0:x1]
        if kind == "html":
            key, tags = mask(raw)
            tr = d.get(key)
            new = unmask(tr, tags) if tr else None
        else:
            key = re.sub(r"\s+", " ", raw).strip()
            tr = d.get(key)
            new = (raw[:len(raw) - len(raw.lstrip())] + tr + raw[len(raw.rstrip()):]) if tr else None
        if new is None:
            missing.append(key); continue
        out.append(main[pos:x0]); out.append(new); pos = x1
    out.append(main[pos:])
    title, desc = head_fields(s)
    tt, dd = d.get("TITLE:" + title), d.get("DESC:" + desc)
    if not tt or not dd:
        missing += [k for k, v in (("TITLE:" + title, tt), ("DESC:" + desc, dd)) if not v]
    if missing:
        return None, missing
    doc = s[:a] + yacht_tpl.localize("".join(out), lang) + s[a + len(main):]
    doc = re.sub(r'<html([^>]*)lang="[^"]*"', lambda m: f'<html{m.group(1)}lang="{lang}"', doc, count=1)
    for pat, val in ((r"<title>.*?</title>", f"<title>{tt}</title>"),
                     (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{dd}">'),
                     (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{tt}">'),
                     (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{tt}">'),
                     (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{dd}">'),
                     (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{dd}">')):
        doc = re.sub(pat, lambda m: val, doc, count=1, flags=re.S)
    locale = {"es": "es_US", "pt-BR": "pt_BR"}[lang]
    doc = re.sub(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{locale}">', doc, count=1)
    return doc, []


if __name__ == "__main__":
    if sys.argv[1:] == ["extract"]:
        u = extract()
        (HERE / "i18n" / "segments.en.json").write_text(json.dumps(sorted(u), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
        print(len(u), "segments,", sum(len(k) for k in u), "characters, pages:", len(pages()))
