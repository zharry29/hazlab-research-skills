#!/usr/bin/env python3
"""Screen a submission PDF for the things a chair checks without reading: page size, where the content ends,
small and hidden text, links, identifying strings, PDF metadata, telltale phrases. Needs pymupdf.

usage: screen_pdf.py paper.pdf [--content-pages 8] [--strings NAME ...] [--first-uncounted Limitations]

Exit status 1 if a hard problem is found (page size, length, missing Limitations, hidden text, identifying string)."""
import argparse, collections, re, sys
try:
    import pymupdf
except ImportError:
    import fitz as pymupdf
ap = argparse.ArgumentParser()
ap.add_argument("pdf"); ap.add_argument("--content-pages", type=int, default=8)
ap.add_argument("--strings", nargs="*", default=[], help="identifying strings that must not appear (username, surname, institution, lab)")
ap.add_argument("--first-uncounted", default="Limitations", help="heading of the first section that does not count toward the limit")
ap.add_argument("--size", default="A4", choices=["A4", "letter"])
a = ap.parse_args()
d = pymupdf.open(a.pdf); bad = []
want = (595, 842) if a.size == "A4" else (612, 792)
sizes = collections.Counter((round(p.rect.width), round(p.rect.height)) for p in d)
print(f"pages: {len(d)}; sizes: {dict(sizes)}")
if set(sizes) != {want}: bad.append(f"page size is not {a.size} {want}")
# headings
heads = {}
for i, p in enumerate(d):
    for b in p.get_text("blocks"):
        t = b[4].strip()
        for h in (a.first_uncounted, "Ethical Considerations", "Ethics Statement", "Impact Statement", "AI Disclosure Statement", "Acknowledg", "References"):
            if t.startswith(h) and len(t) < len(h) + 12 and h not in heads: heads[h] = (i + 1, round(b[1]))
for h, (pg, y) in heads.items(): print(f"  {h}: page {pg}, y={y}")
if a.first_uncounted not in heads:
    bad.append(f"no '{a.first_uncounted}' section found")
else:
    pg, y = heads[a.first_uncounted]
    end = pg if y > 90 else pg - 1
    print(f"content ends on page {end} (limit {a.content_pages})" + ("" if y <= 90 else f"; '{a.first_uncounted}' starts mid-page at y={y}, so that page is not full"))
    if end > a.content_pages: bad.append(f"content runs to page {end}, over the limit of {a.content_pages}")
if "Acknowledg" in heads: bad.append("an acknowledgements section is present")
# text sizes, hidden text, links
sizes_c = collections.Counter(); tiny = []; links = set()
for i, p in enumerate(d):
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for sp in l["spans"]:
                if not sp["text"].strip(): continue
                if sp["size"] < 3: tiny.append((i + 1, round(sp["size"], 1), sp["text"][:50]))
                if i < a.content_pages: sizes_c[round(sp["size"])] += len(sp["text"])
    for l in p.get_links():
        u = l.get("uri")
        if u and not re.search(r"arxiv\.org|doi\.org|aclanthology\.org", u): links.add((i + 1, u))
print("text sizes on content pages (pt: characters):", dict(sorted(sizes_c.items())))
if sizes_c and min(sizes_c) < 6: print("  NOTE: text below 6 pt on content pages; check that figures are readable in print")
if tiny: bad.append(f"text below 3 pt (hidden text?): {tiny[:5]}")
print("links other than arXiv, DOI, ACL Anthology (check each for anonymity):")
for pg, u in sorted(links): print(f"  p{pg} {u}" + ("   <-- NOT ANONYMOUS?" if re.search(r"github\.com/(?!google/|openai/|huggingface/)|drive\.google|dropbox|onedrive", u) else ""))
# strings
text = " ".join(p.get_text() for p in d); flat = re.sub(r"-\s*\n\s*(?:\d{3}\s*\n\s*)?", "", text); flat = re.sub(r"\s+", " ", flat)
for s in a.strings:
    for m in list(re.finditer(re.escape(s), flat, flags=re.I))[:3]:
        ctx = flat[max(0, m.start() - 60):m.start() + 60]
        print(f"identifying string '{s}': ...{ctx}..."); bad.append(f"string '{s}' appears (a third-person citation of your own paper is fine; check the context)")
for k in (r"\bour (previous|earlier|prior) (work|paper|study)", r"\bwe previously\b", r"in our (previous|earlier|prior)"):
    for m in list(re.finditer(k, flat, flags=re.I))[:3]: print("first-person self-reference?:", flat[max(0, m.start() - 60):m.start() + 80]); bad.append("first-person self-reference")
for k in (r"ignore (all|any|previous|the above)", r"\b(as an? )?(AI|LLM) reviewer", r"not fully documented", r"incompletely specified", r"no (exact )?record was kept", r"records? do(es)? not"):
    for m in list(re.finditer(k, flat, flags=re.I))[:2]: print("telltale phrase (read it):", flat[max(0, m.start() - 60):m.start() + 80])
md = {k: v for k, v in (d.metadata or {}).items() if k in ("author", "title", "subject", "keywords") and v}
print("PDF metadata:", md or "empty")
if md.get("author") and not re.search(r"anonym", md["author"], flags=re.I): bad.append(f"PDF author field: {md['author']}")
fonts = sorted({f[2] for p in d for f in p.get_fonts(full=True)}); print("font types:", fonts)
if "Type3" in fonts: print("  NOTE: Type 3 fonts present (not allowed at ICML; set matplotlib pdf.fonttype to 42)")
print("\nRESULT:", "no hard problem found" if not bad else "PROBLEMS:\n  - " + "\n  - ".join(dict.fromkeys(bad)))
sys.exit(1 if bad else 0)
