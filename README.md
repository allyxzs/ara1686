# ARA 1686 · Nuclear Physics Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Radioactivity notebook: exponential decay, remaining activity and decayed fraction after any number of half-lives.

## What it does

A(t) = A0 · 0.5^(t/T½). Shielding design needs measured data, not this page.

- Initial activity (Bq): `1000000`
- Half-life (days): `30`
- Elapsed time (days): `90`

Demo inputs `[1000000, 30, 90]` → **Remaining activity = 125000 Bq**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Run it

```sh
make serve   # http://127.0.0.1:16860
./bin/ara1686 demo
./bin/ara1686 calc exemplo/entrada.json
./bin/ara1686 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1686","porta":16860}` · `GET /api/demo` · `POST /api/calc` with `{"x":…,"y":…,"z":…}`.

## Tests

```sh
make check   # tests + demo + grafico diff + example
```
Tests cover the core formula, the trilingual page (EN/PT/ES dictionaries with identical keys, selector, saved preference) and the three READMEs.

## Privacy

Local-first and private: binds only to `127.0.0.1:16860`, standard library only, zero dependencies, no CDN, no telemetry, no account. The demo is deterministic and offline (fixed reference date 2026-12-18, fictional inputs).

## Honest limits

Educational notebook only — it does not replace radiation-protection professionals or official regulators. Simplified educational model — inputs are not validated against real instruments and results carry the uncertainty of the stated factors.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
