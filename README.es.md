# ARA 1738 · Golf Handicap Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Diferenciales en columnas claras, índice de hándicap al frente.

## Qué hace

Seguimiento de hándicap y tendencias de marcador en golf — Python, local-first, trilingual interface (EN/PT/ES, English by default, preference saved in localStorage), dark premium UI: scorecard columns (accent `#22d3ee`).

## Demo (sin conexión, determinista)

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

Diferencial = (marcador − courseRating)·113/slope. Índice = promedio de los diferenciales más bajos entre las últimas 20 vueltas (8 de 20; menos en historiales cortos, tabla estilo WHS en el código), truncado a un decimal. La tendencia compara los últimos 5 diferenciales con los 5 anteriores. Estimación simplificada: prevalecen las reglas oficiales de tu federación.

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

Cero dependencias, solo biblioteca estándar. El servidor escucha **solo** en `127.0.0.1:17380`.

```console
make demo      # deterministic offline demo
make serve     # http://127.0.0.1:17380/
make check     # tests + deterministic chart diff
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1738","porta":17380}`
- `GET /api/demo` → demo result JSON
- `POST /api/track` → analysis JSON (`metrics`, `rows`, `warnings`)

## Pruebas

`make check` runs the full suite (core math, validation, deterministic demo/chart, trilingual UI dictionaries with identical keys, README links) in a clean copy.

## Privacidad

Todo funciona localmente: sin nube, sin CDN, sin telemetría, sin llamadas externas. Tus datos nunca salen de tu máquina.

## Límites honestos

Ayuda de planificación con fórmulas fijas y documentadas y datos ficticios de demo (fecha de referencia 2026-12-18). No sustituye a un entrenador, las reglas oficiales de la federación ni el consejo médico: detente y busca atención profesional si sientes dolor. Verifica las reglas oficiales de marcador/hándicap con tu federación.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
