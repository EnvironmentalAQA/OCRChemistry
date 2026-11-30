"""Download every OCR H432 (A-level Chemistry A) question paper, mark scheme,
examiners' report and the specification from ocr.org.uk into official-papers/.

Usage: python tools/fetch_ocr.py    (re-runnable: skips files already present)
"""
import os, re, sys, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.ocr.org.uk"
PAGE = BASE + "/qualifications/as-and-a-level/chemistry-a-h032-h432-from-2015/assessment/"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
PAPERS = {"periodic-table": "01", "synthesis": "02", "unified": "03"}
KINDS = [("question-paper", "QP"), ("mark-scheme", "MS"), ("examiners-report", "ER")]


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()


def manifest(html):
    rows, heading = [], ""
    for m in re.finditer(r'<h\d[^>]*>(.*?)</h\d>|<a[^>]+href="(/Images/[^"]+\.pdf)"[^>]*>(.*?)</a>', html, re.S):
        if m.group(1) is not None:
            heading = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip()
            continue
        href, txt = m.group(2), re.sub(r"<[^>]+>|\s+", " ", m.group(3)).strip()
        rows.append((heading, txt, href))
    out = []
    for heading, txt, href in rows:
        low = href.lower()
        if "h032" in low or "breadth" in low or "depth" in low:
            continue
        sm = re.match(r"(\d{4}) - (June|November) series", heading)
        if sm:
            series = ("JUN" if sm.group(2) == "June" else "NOV") + sm.group(1)[2:]
        elif heading.startswith("Sample assessment"):
            series = "SAM"
        else:
            continue
        paper = next((v for k, v in PAPERS.items() if k in low), None)
        kind = next((v for k, v in KINDS if k in low), None)
        if paper and kind:
            extra = "-CORR" if "correction" in low else ""
            name = f"OCR-H432-{paper}-{kind}-{series}{extra}.pdf"
        elif paper and series == "SAM":
            name = f"OCR-H432-{paper}-SAM.pdf"
        elif "data" in low and ("sheet" in low or "booklet" in low):
            name = f"OCR-H432-DATA-{series}.pdf"
        else:
            continue
        out.append({"name": name, "url": BASE + href, "label": txt, "series": series})
    # one data sheet is enough (keep the newest)
    seen, final = set(), []
    for r in out:
        if r["name"] in seen:
            continue
        seen.add(r["name"])
        final.append(r)
    return final


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace")
    rows = manifest(html)
    rows.append({"name": "OCR-H432-SPEC.pdf", "series": "SPEC", "label": "Specification",
                 "url": BASE + "/Images/171720-specification-accredited-a-level-gce-chemistry-a-h432.pdf"})
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        data = get(r["url"])
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["url"]); continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:40s} {len(data)//1024:6d} KB")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(rows, f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
