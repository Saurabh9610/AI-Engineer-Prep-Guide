import json, re, os, html, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))
DROP = {18: "Python variable|List|Tuple|Set|Dictionary|Counter|Strong typing".split("|"),
 19: "Class|Object|self|cls|Command|State|Decorator|Factory|Builder|Proxy".split("|"),
 20: "return|with|yield|Wrapper|async with|async for".split("|"),
 21: "Program|Process|Thread|Event|Condition|Barrier|Task|Producer|Consumer|Timeout|Lock|Future|await|Cancellation|Starvation".split("|"),
 22: "Shape|View|Copy|Mean|Median|Norm|Axis 0|Axis 1|Flatten".split("|"),
 24: "Quarantine|Preprocessing".split("|")}
MANUAL23 = [
 ("Pandas", [], "Python library for structured data manipulation and analysis built around the Series and DataFrame objects.", "pandas"),
 ("DataFrame", [], "Two-dimensional labelled table of columns that can hold different data types.", "dataframe"),
 ("Series", [], "One-dimensional labelled array, equivalent to a single DataFrame column.", "series"),
 ("GroupBy", [], "Split-apply-combine operation that groups rows by key columns and aggregates or transforms each group.", "groupby"),
 ("Pivot table", [], "Summary table that aggregates values across row and column categories.", "pivot"),
 ("Parquet", [], "Columnar file format suited to large analytical datasets.", "parquet"),
 ("Resampling", [], "Changing the frequency of a time series, for example from daily to monthly, with an aggregation.", "resampl"),
 ("Rolling window", ["Moving average"], "A fixed-size window that slides over a series to compute statistics such as a moving average.", "rolling"),
 ("Merge", ["Join"], "Combining DataFrames on key columns or indexes, similar to a SQL join.", "merge"),
 ("Wide to long", ["melt"], "Reshaping columns into rows, typically with melt().", "wide"),
 ("Boolean masking", [], "Selecting rows with a True/False condition array.", "filter"),
 ("Method chaining", [], "Writing a sequence of DataFrame operations as one readable pipeline.", "chain"),
]
for n in range(18, 25):
    d = json.load(open(os.path.join(ROOT, "tools", "_tmp", "ch%02d.json" % n), encoding="utf-8"))
    txt = ""
    for suf in "abcd":
        f = os.path.join(ROOT, "content", "chapters", "ch%02d-%s.html" % (n, suf))
        if os.path.exists(f): txt += open(f, encoding="utf-8").read()
    secs = []
    for m in re.finditer(r'<h2 id="(s\d+-\d+)"><span class="sec-num">[^<]*</span> (.*?)</h2>(.*?)(?=<h2 id=|\Z)', txt, re.S):
        secs.append((m.group(1), plain(m.group(2)).lower(), plain(m.group(3)).lower()))
    if n == 23:
        out = []
        cid = [x[0] for x in secs if "revision cheat" in x[1]][0]
        for term, al, df, key in MANUAL23:
            ref = next((x[0] for x in secs if key in x[1] and "cheat" not in x[1]), None) or next((x[0] for x in secs if key in x[2] and "cheat" not in x[1] and "priorit" not in x[1]), cid)
            out.append({"term": term, "aliases": [a for a in al if len(a) >= 3], "def": df, "ref": ref, "cs": False})
        json.dump(out, open(os.path.join(ROOT, "content", "glossary", "ch23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(n, len(out)); continue
    cheat_id = [s[0] for s in secs if "revision cheat" in s[1]][0]
    out = []; seen = set()
    for r in d["cheat"]:
        if len(r) < 2: continue
        raw = r[0].strip()
        tick = raw.startswith("`")
        term = raw.strip("`").strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 /\-'+&.]*", term) and not (tick and re.fullmatch(r"[A-Za-z_]{5,}", term)):
            continue
        if len(term) < 3 or term.lower() in seen or term in DROP.get(n, []): continue
        seen.add(term.lower())
        parts = [re.sub(r"`", "", c).strip() for c in r[1:] if c.strip()]
        df = "; ".join(parts)
        df = df.rstrip(".")
        df = "%s: %s%s." % (term, df[0].lower() if df[:2].upper() != df[:2] else df[0], df[1:])
        key = term.lower()
        ref = next((s[0] for s in secs if key in s[1] and "cheat" not in s[1]), None) or \
              next((s[0] for s in secs if key in s[2] and "cheat" not in s[1] and "priorit" not in s[1]), cheat_id)
        cs = term.isupper() and len(term) >= 2 or (tick and "_" in term) or tick
        out.append({"term": term, "aliases": [], "def": df, "ref": ref, "cs": bool(cs)})
    json.dump(out, open(os.path.join(ROOT, "content", "glossary", "ch%02d.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, len(out))
