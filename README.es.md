# ARA 1686 · Cuaderno de Física Nuclear

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Cuaderno de radiactividad: decaimiento exponencial, actividad restante y fracción decaída tras cualquier número de vidas medias.

## Qué hace

A(t) = A0 · 0,5^(t/T½). El blindaje exige datos medidos, no esta página.

- Actividad inicial (Bq): `1000000`
- Vida media (days): `30`
- Tiempo transcurrido (days): `90`

Entradas de la demo `[1000000, 30, 90]` → **Actividad restante = 125000 Bq**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make serve   # http://127.0.0.1:16860
./bin/ara1686 demo
./bin/ara1686 calc exemplo/entrada.json
./bin/ara1686 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1686","porta":16860}` · `GET /api/demo` · `POST /api/calc` con `{"x":…,"y":…,"z":…}`.

## Pruebas

```sh
make check   # pruebas + demo + diff del gráfico + ejemplo
```
Las pruebas cubren la fórmula central, la página trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada) y los tres README.

## Privacidad

Local y privado: escucha solo en `127.0.0.1:16860`, solo biblioteca estándar, cero dependencias, sin CDN, sin telemetría, sin cuenta. La demo es determinista y offline (fecha de referencia fija 2026-12-18, entradas ficticias).

## Límites honestos

Cuaderno educativo — no sustituye a profesionales de radioprotección ni a reguladores oficiales. Modelo educativo simplificado — las entradas no se validan contra instrumentos reales y los resultados llevan la incertidumbre de los factores declarados.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
