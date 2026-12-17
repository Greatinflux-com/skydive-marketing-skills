#!/usr/bin/env python3
"""Find quick wins in a Google Search Console Queries.csv export. Runs offline."""
import argparse
import csv
import re
import statistics
import sys


def number(text):
    """Parse '1,234', '3.5%' or '8.2'."""
    return float(text.strip().rstrip("%").replace(",", ""))


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        raise ValueError("the file is empty")
    head = [h.strip().lower() for h in rows[0]]
    try:
        cols = [head.index(n) for n in ("clicks", "impressions", "position")]
    except ValueError:
        raise ValueError("need Clicks, Impressions and Position columns (English export)")
    out, skipped = [], 0
    for r in rows[1:]:
        try:
            clicks, imps, pos = (number(r[c]) for c in cols)
        except (ValueError, IndexError):
            skipped += 1
            continue
        if imps > 0:
            out.append({"query": r[0].strip(), "clicks": int(clicks),
                        "imps": int(imps), "ctr": clicks / imps, "pos": pos})
    return out, skipped


def is_brand(query, brands):
    return any(re.search(r"(?<!\w)" + re.escape(b) + r"(?!\w)", query.lower()) for b in brands)


def analyse(rows, min_imps):
    rows = [r for r in rows if r["imps"] >= min_imps]
    near = sorted((r for r in rows if 8 <= r["pos"] <= 20), key=lambda r: -r["imps"])
    low = []
    for r in rows:
        if not 1 <= r["pos"] < 8:
            continue
        # Compare with this site's other queries within one position, not an industry curve.
        peers = [p["ctr"] for p in rows if p is not r and abs(p["pos"] - r["pos"]) <= 1]
        if len(peers) < 5:
            continue
        median = statistics.median(peers)
        if r["ctr"] < median * 0.5:
            low.append(dict(r, median=median))
    low.sort(key=lambda r: -(r["median"] - r["ctr"]) * r["imps"])
    return near, low


def table(rows, extra=False):
    if not rows:
        return "None found.\n"
    lines = ["| Query | Impressions | Clicks | CTR | Position |" + (" Site median CTR |" if extra else ""),
             "|---|---|---|---|---|" + ("---|" if extra else "")]
    for r in rows:
        q = r["query"].replace("|", "\\|")
        line = f"| {q} | {r['imps']:,} | {r['clicks']:,} | {r['ctr']:.1%} | {r['pos']:.1f} |"
        lines.append(line + (f" {r['median']:.1%} |" if extra else ""))
    return "\n".join(lines) + "\n"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--brand", default="", help="comma-separated brand terms to leave out")
    p.add_argument("--min-impressions", type=int, default=100)
    p.add_argument("--top", type=int, default=15)
    a = p.parse_args()
    try:
        rows, skipped = load(a.csv)
    except (OSError, ValueError) as e:
        sys.exit(f"Cannot read {a.csv}: {e}")
    brands = [b.strip().lower() for b in a.brand.split(",") if b.strip()]
    kept = [r for r in rows if not is_brand(r["query"], brands)]
    near, low = analyse(kept, a.min_impressions)
    print(f"{len(rows)} queries read, {len(rows) - len(kept)} brand queries left out, "
          f"{skipped} unreadable rows skipped. Minimum {a.min_impressions} impressions.\n")
    print(f"## Near page one (position 8 to 20): {len(near)} found\n")
    print(table(near[:a.top]))
    print(f"## Low CTR for this site (position 1 to 7): {len(low)} found\n")
    print(table(low[:a.top], extra=True))


if __name__ == "__main__":
    main()
