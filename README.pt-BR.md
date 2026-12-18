# ARA 1738 · Golf Handicap Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Diferenciais de placar em colunas claras, índice de handicap em destaque.

## O que faz

Acompanhamento de handicap e tendências de placar no golfe — Python, local-first, trilingual interface (EN/PT/ES, English by default, preference saved in localStorage), dark premium UI: scorecard columns (accent `#22d3ee`).

## Demo (offline, determinística)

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

Diferencial = (placar − courseRating)·113/slope. Índice = média dos menores diferenciais entre as últimas 20 voltas (8 de 20; menos em históricos curtos, tabela estilo WHS no código), truncado a uma casa decimal. A tendência compara os últimos 5 diferenciais com os 5 anteriores. Estimativa simplificada — valem as regras oficiais da sua federação.

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

Zero dependências, só biblioteca padrão. O servidor escuta **somente** em `127.0.0.1:17380`.

```console
make demo      # deterministic offline demo
make serve     # http://127.0.0.1:17380/
make check     # tests + deterministic chart diff
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1738","porta":17380}`
- `GET /api/demo` → demo result JSON
- `POST /api/track` → analysis JSON (`metrics`, `rows`, `warnings`)

## Testes

`make check` runs the full suite (core math, validation, deterministic demo/chart, trilingual UI dictionaries with identical keys, README links) in a clean copy.

## Privacidade

Tudo roda localmente: sem nuvem, sem CDN, sem telemetria, sem chamadas externas. Seus dados nunca saem da sua máquina.

## Limites honestos

Apoio de planejamento com fórmulas fixas e documentadas e dados fictícios de demo (data de referência 2026-12-18). Não substitui treinador, regras oficiais da federação nem orientação médica — pare e procure cuidado profissional se sentir dor. Confira regras oficiais de placar/handicap na sua federação.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
