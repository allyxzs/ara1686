# ARA 1686 · Caderno de Física Nuclear

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="150" alt="logo">

> Caderno de radioatividade: decaimento exponencial, atividade restante e fração decaída após qualquer número de meias-vidas.

## O que faz

A(t) = A0 · 0,5^(t/T½). Blindagem exige dados medidos, não esta página.

- Atividade inicial (Bq): `1000000`
- Meia-vida (days): `30`
- Tempo decorrido (days): `90`

Entradas da demo `[1000000, 30, 90]` → **Atividade restante = 125000 Bq**.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

```sh
make serve   # http://127.0.0.1:16860
./bin/ara1686 demo
./bin/ara1686 calc exemplo/entrada.json
./bin/ara1686 grafico assets/grafico.svg
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1686","porta":16860}` · `GET /api/demo` · `POST /api/calc` com `{"x":…,"y":…,"z":…}`.

## Testes

```sh
make check   # testes + demo + diff do grafico + exemplo
```
Os testes cobrem a fórmula central, a página trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva) e os três READMEs.

## Privacidade

Local e privado: escuta só em `127.0.0.1:16860`, só biblioteca padrão, zero dependências, sem CDN, sem telemetria, sem conta. A demo é determinística e offline (data de referência fixa 2026-12-18, entradas fictícias).

## Limites honestos

Caderno educacional — não substitui profissionais de radioproteção nem órgãos oficiais. Modelo educacional simplificado — as entradas não são validadas contra instrumentos reais e os resultados carregam a incerteza dos fatores declarados.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
