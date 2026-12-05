#!/usr/bin/env python3
"""Check that every cited reference with an arXiv id exists on arXiv under the cited title, and list the cited
references that have no arXiv id (check those by DOI or venue page by hand).

usage: check_arxiv_refs.py main.tex refs.bib [more.bib ...]

Uses the public arXiv API; sends only the ids. Exit status 1 if an id is missing or a title does not match."""
import html, re, sys, urllib.request
tex = open(sys.argv[1]).read(); bib = "\n".join(open(f).read() for f in sys.argv[2:])
cited = {k.strip() for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", tex) for k in m.group(1).split(",")}
entries = {}
for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", bib):
    start = m.end(); depth = 1; i = start
    while i < len(bib) and depth:
        depth += bib[i] == "{"; depth -= bib[i] == "}"; i += 1
    entries[m.group(2)] = bib[start:i - 1]
def field(e, name):
    m = re.search(r"(?<![A-Za-z])" + name + r"\s*=\s*", e, flags=re.I)
    if not m: return ""
    j = m.end(); 
    if e[j] == "{":
        depth = 1; k = j + 1
        while k < len(e) and depth: depth += e[k] == "{"; depth -= e[k] == "}"; k += 1
        return e[j + 1:k - 1]
    if e[j] == '"': return e[j + 1:e.index('"', j + 1)]
    return re.match(r"[^,\n]*", e[j:]).group(0)
norm = lambda z: re.sub(r"[^a-z0-9]", "", re.sub(r"\\[a-zA-Z]+|[{}\\]", "", z).lower())
ids, rest, bad = {}, [], []
for k in sorted(cited):
    e = entries.get(k)
    if e is None: bad.append(f"{k}: cited but not in the bib files"); continue
    m = re.search(r"(?:arxiv\.org/abs/|arXiv[:.]\s*|eprint\s*=\s*\{?\s*)(\d{4}\.\d{4,5})", e, flags=re.I)
    (ids.__setitem__(k, (m.group(1), field(e, "title"))) if m else rest.append((k, field(e, "title")[:70], (field(e, "doi") or field(e, "url"))[:70])))
got = {}
if ids:
    q = ",".join(v[0] for v in ids.values())
    x = urllib.request.urlopen(f"http://export.arxiv.org/api/query?id_list={q}&max_results={len(ids) + 5}", timeout=90).read().decode()
    for e in re.findall(r"<entry>(.*?)</entry>", x, flags=re.S):
        i = re.search(r"<id>http://arxiv.org/abs/([\d.]+)", e); t = re.search(r"<title>(.*?)</title>", e, flags=re.S)
        if i and t: got[i.group(1)] = re.sub(r"\s+", " ", html.unescape(t.group(1)))
print(f"{len(cited)} cited keys; {len(ids)} with an arXiv id; {len(rest)} without")
for k, (i, t) in ids.items():
    g = got.get(i); ok = g is not None and norm(t)[:40] == norm(g)[:40]
    print(("OK    " if ok else "CHECK ") + f"{k} {i} | bib: {t[:50]} | arXiv: {(g or 'NOT FOUND')[:50]}")
    if not ok: bad.append(f"{k}: arXiv {i} " + ("not found" if g is None else "has another title"))
print("\nwithout an arXiv id (verify by DOI, ACL Anthology or the venue page):")
for k, t, u in rest: print(f"  {k} | {t} | {u}")
print("\nRESULT:", "all arXiv references resolve to the cited titles" if not bad else "PROBLEMS:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
