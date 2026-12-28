# Jaguar

Gerado de `knowledge/vehicles/` por `scripts/sync_ev_data.py render`: não se edita à mão. `?` quer dizer que o valor não foi encontrado em nenhuma fonte, não que o carro não o tenha. Anos com o fim em aberto: ainda se vende nesse mercado.

## I-Pace

Ligeiro de passageiros.

| Versão | Mercado | Anos | Bateria (kWh) | DC (kW) | WLTP (km) | Wh/km | Tração | km/h | Comp. / larg. / alt. (mm) | Entre eixos (mm) | Lugares / portas | Em ordem de marcha / máx. (kg) | Reboque com / sem travão (kg) | Fontes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tração integral, 449 km | NL | 2020-2021 | 84 útil | 105 | 449 | 231 | integral | 180 | 4694 / 1895 / 1566 | 2990 | 5 / 5 | 2244 / 2670 | 750 / 750 | F1, F2 |
| 466 km | NL | 2018-2019 | 84 útil | 105 | 466 | 222 | ? | 193 | 4694 / 1895 / 1567 | 2990 | 5 / 5 | ? / 2670 | 750 / 750 | F1, F2 |
| tração integral | NL | 2018-2019 | ? | ? | ? | ? | integral | 193 | 4694 / 1895 / 1567 | 2990 | 5 / 5 | ? / 2670 | ? | F1 |
| tração integral, 415 km | NL | 2018-2021 | 84 útil | 105 | 415 | 248 | integral | 200 | 4694 / 1895 / 1567 | 2990 | 5 / 5 | 2244 / 2670 | 750 / 750 | F1, F2 |

- **tração integral, 449 km** (NL, 2020-2021): Fichas: T2, CCS; Curva de carga em DC: 0 % 100 kW, 30 % 105 kW, 80 % 55 kW, 90 % 37 kW, 100 % 12 kW.
- **466 km** (NL, 2018-2019): Fichas: T2, CCS; Curva de carga em DC: 0 % 100 kW, 30 % 105 kW, 80 % 55 kW, 90 % 37 kW, 100 % 12 kW.
- **tração integral, 415 km** (NL, 2018-2021): Fichas: T2, CCS; Curva de carga em DC: 0 % 100 kW, 30 % 105 kW, 80 % 55 kW, 90 % 37 kW, 100 % 12 kW.

## Fontes

- F1: [RDW, registo automóvel dos Países Baixos, dados de homologação](https://opendata.rdw.nl/Voertuigen/Open-Data-RDW-Gekentekende_voertuigen/m9d7-ebf2). Mercado: Países Baixos. Lida em 2026-12-28.
- F2: [Open EV Data, da Chargeprice e OpenChargingCloud, dados de 2020](https://github.com/OpenChargingCloud/open-ev-data). Mercado: Europa. Lida em 2026-12-28.
