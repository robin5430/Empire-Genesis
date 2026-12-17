"""Konsolidiert die SOURCES-Tabellen aller raw/R_*.md in SOURCES.csv (reproduzierbar)."""
import re, csv, glob, os
base = os.path.join(os.path.dirname(__file__), "..")
out = []
for f in sorted(glob.glob(os.path.join(base, "raw", "R_*.md"))):
    strand = os.path.basename(f).split("_")[1]
    lines = open(f, encoding="utf-8").read().splitlines()
    starts = [i for i, l in enumerate(lines) if re.match(r"^#+ .*SOURCES", l, re.I)]
    if os.path.basename(f).startswith("R_I"):  # Eigene Recherche: mehrere Quellentabellen
        starts += [i-1 for i, l in enumerate(lines) if l.startswith("| Title | URL")]
    seen = set()
    block = []
    for st in starts:
        for x in lines[st+1:]:
            if x.startswith("#"): break
            block.append(x)
    for l in block:
        if l in seen: continue
        if not l.startswith("|") or re.match(r"^\|\s*-", l) or re.match(r"^\|\s*(#|Nr|ID|Title|Titel)\s*\|", l, re.I): continue
        seen.add(l)
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        url = next((c for c in cells if "http" in c), "")
        m = re.search(r"https?://[^\s\)\]>]+", url); url = m.group(0) if m else url
        rel = next((c for c in cells if re.search(r"\bE[123]\b", c)), "")
        # Korrektur: Alle Stränge meldeten, dass KEIN Seitenabruf gelang (Netzwerk-Allowlist). Nach Protokoll ist
        # dann jede Quelle E3 (Snippet), auch wenn ein Agent wegen offizieller Domain E1/E2 notierte.
        primary = bool(re.search(r"admin\.ch|fedlex|\.gov|europa\.eu|ch\.ch|easygov|ahv-iv|kbob|bfs|estv|zh\.ch|be\.ch|bs\.ch", url))
        out.append(dict(strand=strand, title=cells[0] if not cells[0].isdigit() else cells[1], url=url, cells=" | ".join(cells),
                        reliability=("E1" if strand=="J" else "E3"), agent_label=(re.search(r"E[123]", rel).group(0) if rel else "U"), primary_domain=primary))
with open(os.path.join(base, "SOURCES.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["source_id", "strand", "title", "url", "reliability", "agent_label", "primary_domain", "retrieved", "full_row"])
    for i, r in enumerate(out, 1):
        w.writerow([f"S{i:03d}", r["strand"], r["title"], r["url"], r["reliability"], r["agent_label"], r["primary_domain"], "2026-12-17", r["cells"]])
from collections import Counter
print(len(out), Counter(r["agent_label"] for r in out), "primary_domain:", sum(r["primary_domain"] for r in out), Counter(r["strand"] for r in out))
