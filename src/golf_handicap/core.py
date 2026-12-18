"""ARA 1738 Golf Handicap Tracker — core. Stdlib only.

Score differential = (score - courseRating) * 113 / slope.
Handicap index (simplified WHS-style): average of the lowest differentials
among the most recent 20 rounds, counting 8 when 20 rounds exist and fewer
for shorter histories (see COUNT_TABLE); truncated to one decimal.
"""
import json, math
AGENT = "ara1738"; PORT = 17380; VERSION = "1.0.0"
DEMO = json.loads('{\n "rounds": [\n  {\n   "date": "2026-08-02",\n   "courseRating": 71.2,\n   "slope": 128,\n   "score": 88\n  },\n  {\n   "date": "2026-08-16",\n   "courseRating": 70.5,\n   "slope": 121,\n   "score": 86\n  },\n  {\n   "date": "2026-08-30",\n   "courseRating": 72.1,\n   "slope": 133,\n   "score": 90\n  },\n  {\n   "date": "2026-09-13",\n   "courseRating": 69.8,\n   "slope": 118,\n   "score": 84\n  },\n  {\n   "date": "2026-09-27",\n   "courseRating": 71.2,\n   "slope": 128,\n   "score": 85\n  },\n  {\n   "date": "2026-10-11",\n   "courseRating": 70.9,\n   "slope": 125,\n   "score": 87\n  },\n  {\n   "date": "2026-10-25",\n   "courseRating": 72.4,\n   "slope": 136,\n   "score": 91\n  },\n  {\n   "date": "2026-11-08",\n   "courseRating": 70.5,\n   "slope": 121,\n   "score": 83\n  },\n  {\n   "date": "2026-11-22",\n   "courseRating": 71.6,\n   "slope": 130,\n   "score": 86\n  },\n  {\n   "date": "2026-12-06",\n   "courseRating": 70.1,\n   "slope": 119,\n   "score": 84\n  }\n ]\n}')
COUNT_TABLE = [(20,8),(19,7),(17,6),(15,5),(12,4),(9,3),(7,2),(5,1),(3,1)]
def differential(r):
    return (r["score"] - r["courseRating"]) * 113.0 / r["slope"]
def counted(n):
    for lo, k in COUNT_TABLE:
        if n >= lo: return k
    return 0
def analyze(data):
    rounds = (data or {}).get("rounds")
    if not isinstance(rounds, list) or len(rounds) < 3:
        raise ValueError("need at least 3 rounds to estimate a handicap index")
    for r in rounds:
        if not (55 <= r.get("slope", 0) <= 155): raise ValueError("slope must be 55-155")
        if not (60 <= r.get("courseRating", 0) <= 80): raise ValueError("courseRating must be 60-80")
        if not (50 <= r.get("score", 0) <= 200): raise ValueError("score must be 50-200")
        if not r.get("date"): raise ValueError("each round needs a date")
    recent = sorted(rounds, key=lambda r: r["date"])[-20:]
    diffs = [differential(r) for r in recent]
    k = counted(len(recent))
    best = sorted(diffs)[:k]
    index = math.floor(sum(best)/k*10)/10.0
    last5 = diffs[-5:]; prev5 = diffs[-10:-5]
    trend = (sum(last5)/len(last5) - sum(prev5)/len(prev5)) if prev5 else 0.0
    rows = [{"label": r["date"], "value": round(d,1),
             "note": f"score {r['score']} · rating {r['courseRating']} · slope {r['slope']}"}
            for r, d in zip(recent, diffs)]
    warnings = []
    if len(recent) < 20: warnings.append(f"Only {len(recent)} rounds: index uses the lowest {k} differential(s); 20 rounds give the full picture.")
    if trend > 1: warnings.append("Recent differentials are rising — check practice/equipment before blaming the index.")
    return {"agent": AGENT,
      "headline": f"Handicap index {index:.1f} from the lowest {k} of {len(recent)} differentials; trend {trend:+.1f} (last 5 vs previous 5).",
      "metrics": {"m1": f"{index:.1f}", "m2": str(len(recent)), "m3": f"{trend:+.1f}"},
      "rows": rows, "warnings": warnings}
def grafico_svg():
    r = analyze(DEMO); mx = max([1.0]+[abs(x["value"]) for x in r["rows"]])
    h = 90 + len(r["rows"])*34
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}"><rect width="760" height="{h}" fill="#0a0e14"/>',
         f'<text x="28" y="42" font-family="sans-serif" font-size="24" font-weight="bold" fill="#e8eef6">ARA 1738 · Golf Handicap Tracker (differentials)</text>']
    for i, row in enumerate(r["rows"]):
        y = 70 + i*34; w = int(abs(row["value"])/mx*340)
        s.append(f'<text x="28" y="{y+16}" font-family="sans-serif" font-size="15" fill="#a9b8ca">{row["label"]}</text>')
        s.append(f'<rect x="300" y="{y}" width="{w}" height="20" rx="7" fill="#22d3ee"/>')
        s.append(f'<text x="{308+w}" y="{y+16}" font-family="sans-serif" font-size="15" fill="#e8eef6">{row["value"]:.1f}</text>')
    s.append("</svg>"); return "\n".join(s) + "\n"
