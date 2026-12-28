# Bases de dados de veículos elétricos

O que cada base permite, para as especificações em `knowledge/vehicles/`. Os valores entram aqui sob CC-BY-4.0, por isso só serve uma base que deixe copiar, alterar e redistribuir. Na União Europeia, copiar uma parte substancial de uma base de dados precisa de autorização mesmo quando cada valor é um facto público (Diretiva 96/9/CE, art. 7.º).

| Base | O que permite | Estado |
|---|---|---|
| [ev-database](https://ev-database.org/data-services-api) | Licença comercial, só para empresas. O uso gratuito é de pequena escala, com pedido prévio, sem recolha automática e sem alterar os dados. Não cobre Portugal. | Bloqueada |
| [evkx](https://evkx.net/about/) | O código do frontend é MIT. Os repositórios de conteúdo e da API não têm licença, e a API é só para parceiros, a pedido ([evkxapi](https://github.com/evkx/evkxapi)). | Bloqueada, por contactar |
| [RDW](https://opendata.rdw.nl/), registo automóvel dos Países Baixos | Domínio público ([CC0](https://data.overheid.nl/dataset?q=Gekentekende_voertuigen)). Dados de homologação de cada carro matriculado desde 2010: potência, WLTP, medidas, massas e reboque. Não tem bateria nem carregamento. | Em uso |
| [Open EV Data](https://github.com/OpenChargingCloud/open-ev-data), da Chargeprice e OpenChargingCloud | MIT. Bateria, AC, DC e algumas curvas medidas. Parada em julho de 2020: serve para usados. | Em uso |
| [OpenEV Data](https://github.com/open-ev-data/open-ev-data-dataset) | CDLA-Permissive-2.0. Parada desde dezembro de 2025, com 1189 entradas de 2023 a 2025. Comparada com as fichas portuguesas, acerta em 10 de 13 baterias, 4 de 7 potências AC e 10 de 17 DC. Só se usa a bateria, e só quando a potência, a autonomia, o ano, o comprimento e o consumo batem certo com a RDW. | Em uso, com limites |
| [Agência Europeia do Ambiente](https://www.eea.europa.eu/en/datahub/datahubitem-view/fa8b1229-3db6-495d-b18e-9c9b3267c02b) | CC BY 4.0, dito nos metadados do conjunto (titular: DG CLIMA). Carros novos matriculados em cada país, de 2010 a 2025, com a mesma chave de homologação da RDW: diz que versões chegaram a Portugal. O serviço de dados estava em baixo em 2026-12-28. | Licença confirmada, dados por ler |
| [Portugal EV Market Guide](https://github.com/oarguido/portugal-ev-market-guide) | O código é MIT, mas o aviso do projeto diz que não transfere direitos sobre os dados do catálogo. Serve para descobrir modelos e as páginas oficiais portuguesas. | Só consulta |
| [emobility](https://github.com/pmreis/emobility) | GPL-3.0, incompatível com a CC-BY-4.0. | Só consulta |

## Desbloquear uma base

1. Pedir autorização escrita que cubra copiar, alterar e redistribuir os valores sob CC-BY-4.0, incluindo para uso comercial.
2. Registar aqui o que foi autorizado, por quem e com que crédito.
3. Tirar a base de `BLOCKED`, em `scripts/check-vehicles.py`, no mesmo PR.

Uma autorização só para mostrar os dados, sem os relicenciar, não chega para este repositório. Nesse caso, quem os mostra (o ohmigo, por exemplo) pode ir buscá-los diretamente à base.
