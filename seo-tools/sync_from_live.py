# -*- coding: utf-8 -*-
"""One-time capture of the live yacht-page copy before the 2026-12 template rebuild.

The committed yacht pages carried hand edits made after their last build (extra links, reworded answers,
a New Year's line), so the generator data was stale. This reads every text block from the live HTML into
seo-tools/data/yacht_copy.json, which the rebuilt template renders from. Nothing is rewritten or dropped.

    python3 seo-tools/sync_from_live.py          # refuses to run once the pages use the new template
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ia import FLEET, PAGES, REPO

OUT = Path(__file__).parent / "data" / "yacht_copy.json"


def sect(s, sid):
    m = re.search(rf'<section id="{sid}">(.*?)</section>', s, re.S)
    return m.group(1) if m else ""


def lis(block):
    return [x.strip() for x in re.findall(r"<li>(.*?)</li>", block, re.S)]


def main():
    out = {}
    for b in FLEET:
        s = (REPO / PAGES[b["old"]]["file"]).read_text(encoding="utf-8")
        if 'class="myc-yhero"' not in s:
            sys.exit(f"{b['old']}: already on the new template; yacht_copy.json is the source now")
        d = {}
        d["h1"] = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1).strip()
        d["lede"] = re.search(r'<p class="myc-lede">(.*?)</p>', s, re.S).group(1).strip()
        ov = sect(s, "overview")
        d["overview_title"] = re.search(r"<h2>(.*?)</h2>", ov, re.S).group(1).strip()
        d["overview_html"] = ov.split("</h2>", 1)[1].strip()
        pr = sect(s, "pricing")
        d["tier_note"] = re.search(r'<span class="n">(.*?)</span>', pr, re.S).group(1).strip()
        d["included"] = lis(re.search(r'<ul class="myc-check">(.*?)</ul>', pr, re.S).group(1))
        d["pricing_notes_html"] = re.sub(r"<!--.*?-->", "", pr.split("</ul>", 1)[1], flags=re.S).strip()
        sp = sect(s, "specifications")
        d["specs"] = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", sp, re.S)
        ob = sect(s, "on-board")
        d["onboard_title"] = re.search(r"<h2>(.*?)</h2>", ob, re.S).group(1).strip()
        body = ob.split("</h2>", 1)[1]
        d["onboard_html"] = body.split("<h3>", 1)[0].strip()
        d["amenities"] = lis(re.search(r'<ul class="myc-check">(.*?)</ul>', body, re.S).group(1))
        d["onboard_after_html"] = body.split("</ul>", 1)[1].strip()
        it = sect(s, "itinerary")
        d["itinerary_title"] = re.search(r"<h2>(.*?)</h2>", it, re.S).group(1).strip()
        d["itinerary_intro_html"] = it.split("</h2>", 1)[1].split("<ol", 1)[0].strip()
        d["itinerary"] = re.findall(r'<li><span class="t">(.*?)</span><strong>(.*?)</strong><p>(.*?)</p></li>', it, re.S)
        d["itinerary_after_html"] = it.split("</ol>", 1)[1].strip()
        oc = sect(s, "occasions")
        d["occasions_title"] = re.search(r"<h2>(.*?)</h2>", oc, re.S).group(1).strip()
        d["occasions"] = re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', oc, re.S)
        d["occasions_after_html"] = oc.split("</ul>", 1)[1].strip()
        fq = sect(s, "faq")
        blocks = []
        for m in re.finditer(r'<div class="myc-faq-item">\s*<h3>(.*?)</h3>\s*(.*?)\s*</div>|(<p>.*?</p>)', fq.split("</h2>", 1)[1], re.S):
            if m.group(1):
                blocks.append({"q": m.group(1).strip(), "a_html": m.group(2).strip()})
            else:
                blocks.append({"html": m.group(3).strip()})
        d["faq"] = blocks
        w = re.search(r'<p class="myc-widget-note">(.*?)</p>', s, re.S)
        d["widget_note"] = w.group(1).strip() if w else ""
        band = re.search(r'<div class="myc-cta-band">\s*<h2>(.*?)</h2>\s*<p>(.*?)</p>', s, re.S)
        d["band"] = [band.group(1).strip(), band.group(2).strip()] if band else None
        sim = re.search(r'<section class="myc-section myc-section-ivory" id="similar">(.*?)</section>', s, re.S).group(1)
        d["similar_extra_html"] = "".join(re.findall(r"\n\s*(<p>.*?</p>)", re.sub(r'<div class="myc-cards">.*?</div>\n\s*</div>', "", sim, flags=re.S), re.S))
        # JSON-LD blocks are kept verbatim (order preserved)
        d["jsonld"] = re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', s, re.S)
        d["title"] = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
        d["og_alt"] = re.search(r'<meta property="og:image:alt" content="([^"]*)">', s).group(1)
        out[b["old"]] = d
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", OUT.relative_to(REPO), len(out), "yachts")


if __name__ == "__main__":
    main()
