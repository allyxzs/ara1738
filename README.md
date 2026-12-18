# ARA 1738 · Golf Handicap Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Score differentials in neat columns, handicap index up front.

## What it does

Golf handicap and scoring trends tracker — Python, local-first, trilingual interface (EN/PT/ES, English by default, preference saved in localStorage), dark premium UI: scorecard columns (accent `#22d3ee`).

## Demo (offline, deterministic)

```console
$ ./bin/ara1738 demo
{
  "agent": "ara1738",
  "headline": "Handicap index 12.1 from the lowest 3 of 10 differentials; trend -0.6 (last 5 vs previous 5).",
  "metrics": {
    "m1": "12.1",
    "m2": "10",
    "m3": "-0.6"
  },
```

Input example ([exemplo/voltas.json](exemplo/voltas.json)):

```json
{
 "rounds": [
  {
   "date": "2026-08-02",
   "courseRating": 71.2,
   "slope": 128,
   "score": 88
  },
  {
   "date": "2026-08-16",
   "courseRating": 70.5,
   "slope": 121,
   "score": 86
  },
  {
   "date": "2026-08-30",
   "courseRating": 72.1,
   "slope": 133,
   "score": 90
  },
  {
   "date": "2026-09-13",
   "courseRating": 69.8,
   "slope": 118,
   "score": 84
  },
  {
   "date": "2026-09-27",
   "courseRating": 71.2,
   "slope": 128,
   "score": 85
  },
  {
   "date": "2026-10-11",
   "courseRating": 70.9,
   "slope": 125,
   "score": 87
  },
  {
   "date": "2026-10-25",
   "courseRating": 72.4,
   "slope": 136,
   "score": 91
  },
  {
   "date": "2026-11-08",
   "courseRating": 70.5,
   "slope": 121,
   "score": 83
  },
  {
   "date": "2026-11-22",
   "courseRating": 71.6,
   "slope": 130,
   "score": 86
  },
  {
   "date": "2026-12-06",
   "courseRating": 70.1,
   "slope": 119,
   "score": 84
  }
 ]
}
```

```console
$ ./bin/ara1738 track exemplo/voltas.json
```

Differential = (score − courseRating)·113/slope. Index = average of the lowest differentials among the last 20 rounds (8 of 20; fewer for shorter histories, WHS-style table in the code), truncated to one decimal. Trend compares the last 5 differentials with the previous 5. Simplified estimate — your federation's official index rules prevail.

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

Zero dependencies, standard library only. The server binds **only** to `127.0.0.1:17380`.

```console
make demo      # deterministic offline demo
make serve     # http://127.0.0.1:17380/
make check     # tests + deterministic chart diff
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1738","porta":17380}`
- `GET /api/demo` → demo result JSON
- `POST /api/track` → analysis JSON (`metrics`, `rows`, `warnings`)

## Tests

`make check` runs the full suite (core math, validation, deterministic demo/chart, trilingual UI dictionaries with identical keys, README links) in a clean copy.

## Privacy

Everything runs locally: no cloud, no CDN, no telemetry, no external network calls. Your data never leaves your machine.

## Honest limits

Planning aid with fixed, documented formulas and fictional demo data (reference date 2026-12-18). It does not replace a coach, official federation rules, or medical advice — stop and seek professional care if you feel pain. Verify official scoring/handicap rules with your federation.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
