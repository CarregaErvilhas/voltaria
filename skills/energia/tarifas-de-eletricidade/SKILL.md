---
name: tarifas-de-eletricidade
description: "Explica as tarifas de eletricidade em Portugal, no continente, nos Açores e na Madeira, para casas e empresas: tarifa regulada (transitória) em BTN e mercado livre, tarifas de acesso às redes (TAR) de BTN a MAT, opções simples, bi-horária e tri-horária, os novos períodos horários de 2027, a tarifa sazonal e a tarifa social. Usa quando o utilizador pergunta quanto muda a eletricidade no próximo ano, quanto é a tarifa regulada, o que são as TAR, a que horas é o vazio ou a ponta, ou quem tem tarifa social. Para postos de carregamento, usa tarifas-de-acesso; para o gás, tarifas-de-gas."
---

# Tarifas de eletricidade em casa e nas empresas

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Os preços vêm dos factos** (no ohmigo: `energy_ev_rules_portugal` com `topic: "incentives"` e uma `query`, entradas `kind: "mercado"` com `series` `"tarifa-regulada"`, `"tar"` ou `"tarifa-social"`). Usa a entrada do ano do consumo (`validFrom` e `validTo`). Se não a tiveres, di-lo. Não dês preços de memória.
- **Diz sempre o que o preço inclui.** Os preços publicados pela ERSE não têm IVA nem outros impostos e taxas: não são o total da fatura.
- **Não somes a TAR ao preço da tarifa regulada ou de um comercializador**: já está lá dentro.
- **Uma descida da TAR não é uma descida da fatura.** A fatura tem também a energia e a comercialização. Em 2027, as TAR descem e a tarifa regulada sobe.
- **Pergunta onde é a casa ou a empresa.** A tarifa regulada e os períodos horários dos Açores e da Madeira são próprios: ver "Açores e Madeira".

## Tarifa regulada e mercado livre

- A **tarifa regulada** chama-se, na lei, tarifa transitória de venda a clientes finais. A ERSE fixa-a todos os anos e é o comercializador de último recurso (CUR) que a aplica.
- **No continente, só existe em BTN** (casas e pequenos negócios, até 41,4 kVA). Em BTE, MT, AT e MAT, a energia compra-se no mercado livre.
- Um cliente do mercado livre em BTN pode pedir o **regime equiparado**, com os preços da tarifa regulada (Lei n.º 105/2017).
- No mercado livre, o preço é o do contrato. Para comparar ofertas, manda o utilizador ao simulador de preços da ERSE: https://simuladorprecos.erse.pt/

## Tarifas sazonais

- São para **consumos sazonais**: atividades económicas com pelo menos cinco meses seguidos sem consumo num ano. Casas de habitação não contam, mesmo de férias (Regulamento Tarifário, definição de consumos sazonais).
- Existem em BTN, com opção simples, bi-horária e tri-horária (acima de 20,7 kVA só tri-horária). Têm preços próprios de potência e de energia.
- Para quem consome o ano todo, não se aplicam.

## Tarifas de acesso às redes (TAR)

- Pagam o uso das redes de transporte e de distribuição e os custos de política energética (CIEG). Pagam-nas todos os consumidores, dentro do preço do comercializador. A ERSE fixa-as todos os anos, por nível de tensão.
- **BTN**: potência contratada por escalão (por dia) e energia (por kWh), em opção simples, bi-horária ou tri-horária. Acima de 20,7 kVA, a TAR só tem opção tri-horária.
- **BTE, MT, AT e MAT** (empresas e indústria): potência contratada (a máxima potência tomada em 15 minutos nos últimos 12 meses), potência em horas de ponta, energia em quatro períodos e energia reativa. A explicação da conta está em `tarifas-de-acesso`, e a gestão dos picos com bateria em `bateria-na-empresa`.
- Há tarifas próprias para clientes eletrointensivos, autoconsumo pela rede pública e armazenamento.

## Períodos horários: mudam em 2027

A ERSE aprovou períodos novos para o continente (Diretiva n.º 3/2026). **A mudança não é a 1 de janeiro.** Até chegar a cada cliente, valem os anteriores.

| Quem | Quando passa a ter os períodos novos |
|---|---|
| MAT, AT, MT e BTE | A partir de 1-4-2027 |
| BTN bi-horária e tri-horária | De 1-7-2027 a 31-12-2027, contador a contador |
| BTN simples | De 1-11-2027 a 31-3-2030, ou antes a pedido ou ao mudar para bi ou tri-horária |

O comercializador tem de avisar cada cliente pelo menos 30 dias antes.

Cada contrato segue **um só ciclo**, o diário ou o semanal. Pergunta qual é o do utilizador e usa só essa tabela; se ele não souber, apresenta os dois em separado, sem misturar horas de um com as do outro.

**Ciclo diário** (BTE e BTN), igual todos os dias:

| Período | Horas |
|---|---|
| Ponta | 17:30 às 21:30 |
| Cheias | 08:30 às 17:30 e 21:30 às 22:30 |
| Vazio normal | 22:30 às 02:30 e 06:30 às 08:30 |
| Super vazio | 02:30 às 06:30 |

**Ciclo semanal** (todos os níveis de tensão):

| Dia e período | Hora legal de inverno | Hora legal de verão |
|---|---|---|
| Úteis, ponta | 17:00 às 22:00 | 19:30 às 22:30 |
| Úteis, cheias | 07:30 às 17:00 e 22:00 às 00:30 | 07:30 às 19:30 e 22:30 às 00:30 |
| Úteis, vazio normal | 00:30 às 02:30 e 06:30 às 07:30 | igual |
| Sábados, cheias | 17:00 às 00:00 | igual |
| Sábados, vazio normal | 00:00 às 02:30 e 06:30 às 17:00 | igual |
| Domingos, vazio normal | 00:00 às 02:30 e 06:30 às 00:00 | igual |
| Todos os dias, super vazio | 02:30 às 06:30 | igual |

- Nas opções bi-horária e tri-horária, o **vazio** junta o vazio normal e o super vazio. O **fora de vazio** da bi-horária junta a ponta e as cheias.
- MT, AT e MAT têm também um ciclo semanal por épocas, com horas que dependem da área de rede: está na diretiva.
- Quem programa carregamentos, termoacumuladores ou baterias para o vazio deve rever os horários quando o contador mudar.

## Açores e Madeira

- A ERSE fixa as **tarifas de venda a clientes finais** de cada região, aplicadas pela empresa responsável pela rede elétrica da região. Existem em BTN, BTE e MT, também para empresas.
- As TAR da diretiva são as mesmas que no continente, e a tarifa social também se aplica.
- Os **períodos horários são diferentes** dos do continente, e diferentes entre as duas regiões. A mudança da Diretiva n.º 3/2026 não se aplica.

**Ciclo diário nos Açores** (todos os níveis de tensão):

| Período | Hora legal de inverno | Hora legal de verão |
|---|---|---|
| Ponta | 09:30 às 11:00 e 17:30 às 20:00 | 09:00 às 11:30 e 19:30 às 21:00 |
| Cheias | 08:00 às 09:30, 11:00 às 17:30 e 20:00 às 22:00 | 08:00 às 09:00, 11:30 às 19:30 e 21:00 às 22:00 |
| Vazio normal | 05:30 às 08:00 e 22:00 às 01:30 | igual |
| Super vazio | 01:30 às 05:30 | igual |

**Ciclo diário na Madeira** (todos os níveis de tensão):

| Período | Hora legal de inverno | Hora legal de verão |
|---|---|---|
| Ponta | 10:30 às 12:00 e 18:30 às 21:00 | 10:30 às 13:00 e 20:30 às 22:00 |
| Cheias | 09:00 às 10:30, 12:00 às 18:30 e 21:00 às 23:00 | 09:00 às 10:30, 13:00 às 20:30 e 22:00 às 23:00 |
| Vazio normal | 06:00 às 09:00 e 23:00 às 02:00 | igual |
| Super vazio | 02:00 às 06:00 | igual |

Em BTN há também um ciclo semanal, e em MT e BTE (na Madeira também em AT) um ciclo diário opcional: estão nos arts. 46.º e 47.º da diretiva.

## Tarifa social

- É um desconto para clientes vulneráveis em BTN, na tarifa regulada ou no mercado livre. A percentagem e os valores estão nos factos.
- Têm direito, entre outros, quem recebe o complemento solidário para idosos, o rendimento social de inserção, prestações de desemprego, abono de família, a pensão social de invalidez ou de velhice, e as pessoas com rendimento anual abaixo do limite legal [ERSE, tarifas 2027].

## Como responder

1. Pergunta o nível de tensão (casa, pequeno negócio, indústria), a potência contratada, a opção horária e se está na tarifa regulada ou no mercado livre.
2. Dá o preço ou a variação dos factos, com o ano e sem esquecer o IVA.
3. Se a pergunta for sobre horas, diz se o contador do utilizador já pode ter mudado e manda confirmar na fatura ou com o ORD.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional; art. 289.º, tarifas transitórias): https://data.dre.pt/eli/dec-lei/15/2022/01/14/p/dre/pt/html
- Regulamento n.º 1218/2025, de 7 de novembro (ERSE; Regulamento Tarifário do setor elétrico, texto original): https://diariodarepublica.pt/dr/detalhe/regulamento/1218-2025-944873898
- Regulamento n.º 1530/2026, de 5 de novembro (ERSE; 1.ª alteração ao Regulamento Tarifário: arts. 87.º, 114.º e 181.º): https://diariodarepublica.pt/dr/detalhe/regulamento/1530-2026-1191166674

### Outras fontes

Verificadas a 2026-12-23:

- [ERSE, tarifas 2027] ERSE, Diretiva n.º 7/2026 (tarifas e preços da energia elétrica para 2027; arts. 15.º, 26.º, 35.º, 38.º, 41.º, 42.º, 46.º e 47.º; a aguardar publicação no Diário da República): https://www.erse.pt/media/m12pdhw4/diretiva-erse-7-2026-tep-se-2027.pdf
- ERSE, Tarifas e preços para a energia elétrica e outros serviços em 2027 (documento justificativo): https://www.erse.pt/media/nrzbuoja/tarifas-e-pre%C3%A7os-se-2027.pdf
- ERSE, Diretiva n.º 3/2026, de 19 de agosto (períodos horários): https://www.erse.pt/media/3hanbooq/diretiva-n%C2%BA-3_2026-19-de-agosto-aprova-os-per%C3%ADodos-hor%C3%A1rios.pdf
- ERSE, Declaração de Retificação n.º 889/2026/2 (à Diretiva n.º 3/2026): https://www.erse.pt/media/wxjme3wb/dr-889_2026_2-periodos-hor%C3%A1rios.pdf
