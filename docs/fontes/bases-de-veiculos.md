# Bases de dados de veículos elétricos

O que cada base permite, para as especificações em `knowledge/vehicles/`. Os valores entram aqui sob CC-BY-4.0, por isso só serve uma base que deixe copiar, alterar e redistribuir. Na União Europeia, copiar uma parte substancial de uma base de dados precisa de autorização mesmo quando cada valor é um facto público (Diretiva 96/9/CE, art. 7.º).

| Base | O que permite | Estado |
|---|---|---|
| [ev-database](https://ev-database.org/data-services-api) | Licença comercial, só para empresas. O uso gratuito é de pequena escala, com pedido prévio, sem recolha automática e sem alterar os dados. Não cobre Portugal. | Bloqueada |
| [evkx](https://evkx.net/about/) | O código do frontend é MIT. Os repositórios de conteúdo e da API não têm licença, e a API é só para parceiros, a pedido ([evkxapi](https://github.com/evkx/evkxapi)). | Bloqueada, por contactar |
| [Agência Europeia do Ambiente](https://www.eea.europa.eu/en/legal-notice) | O site publica sob CC BY 4.0, com crédito. Falta confirmar a licença e os campos do conjunto de dados das emissões de CO2 dos carros novos. | Por confirmar |

## Desbloquear uma base

1. Pedir autorização escrita que cubra copiar, alterar e redistribuir os valores sob CC-BY-4.0, incluindo para uso comercial.
2. Registar aqui o que foi autorizado, por quem e com que crédito.
3. Tirar a base de `BLOCKED`, em `scripts/check-vehicles.py`, no mesmo PR.

Uma autorização só para mostrar os dados, sem os relicenciar, não chega para este repositório. Nesse caso, quem os mostra (o ohmigo, por exemplo) pode ir buscá-los diretamente à base.
