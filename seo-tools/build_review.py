# -*- coding: utf-8 -*-
"""Refresh the boat slug -> display name map inside review.html (the post-trip Google review page).

The page reads ?boat=<slug> from the text-message link and needs the yacht's display name. The names
come from FLEET in seo-tools/ia.py, the same list the yacht pages use, so a fleet change only needs:

    python3 seo-tools/build_review.py

Idempotent. Only the block between the rv-boats markers is rewritten; the rest of review.html is hand-written.
Keys: the yacht page slug (50-isabella) and the short FLEET key (isabella). Value: the yacht name without
its feature suffix ("85' Empire II with Jacuzzi" -> "85' Empire II"), which is how the draft names the boat.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ia  # noqa: E402

PAGE = ia.REPO / "review.html"
BLOCK_RE = re.compile(r"(<!-- rv-boats:start[^>]*-->\n).*?(\n<!-- rv-boats:end -->)", re.S)


def boat_map():
    out = {}
    for b in ia.FLEET:
        name = b["name"].split(" with ")[0].strip()
        out[b["slug"]] = name
        out[b["old"]] = name
    return out


def main():
    s = PAGE.read_text(encoding="utf-8")
    data = json.dumps(boat_map(), ensure_ascii=False, sort_keys=True).replace("</", "<\\/")
    new, n = BLOCK_RE.subn(lambda m: m.group(1) + f'<script type="application/json" id="rv-boats">{data}</script>' + m.group(2), s)
    assert n == 1, "rv-boats markers not found in review.html"
    if new != s:
        PAGE.write_text(new, encoding="utf-8")
        print(f"review.html: boat map updated ({len(boat_map())} keys)")
    else:
        print("review.html: boat map already current")


if __name__ == "__main__":
    main()
