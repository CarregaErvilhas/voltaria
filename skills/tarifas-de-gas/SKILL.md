---
name: tarifas-de-gas
description: "Explica as tarifas de gás natural em Portugal continental para casas e empresas: o ano gás, a tarifa regulada e o seu fim, as tarifas de acesso às redes (TAR) em baixa, média e alta pressão, os escalões de consumo, as atualizações trimestrais e a tarifa social. Usa quando o utilizador pergunta quanto muda o gás, quanto é a tarifa regulada de gás, o que são os escalões ou se tem tarifa social de gás. Para a eletricidade, usa tarifas-de-eletricidade."
---

# Tarifas de gás natural

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Os preços vêm dos factos** (neste plugin: o ficheiro `../../knowledge/incentives.json`, a partir da pasta desta skill; no ohmigo: `energy_ev_rules_portugal` com `topic: "incentives"` e uma `query`, entradas `kind: "mercado"` com `series` `"tarifa-regulada-gas"`, `"tar-gas"` ou `"tarifa-social-gas"`). Usa a entrada cujas datas (`validFrom` e `validTo`) apanham o consumo. Se não a tiveres, di-lo. Não dês preços de memória.
- **O ano do gás não é o ano civil**: vai de 1 de outubro a 30 de setembro. Dentro dele, a ERSE pode atualizar a energia de três em três meses.
- **Os preços publicados não têm IVA nem outros impostos e taxas.**
- **Não somes a TAR ao preço da tarifa regulada ou de um comercializador**: já está lá dentro.
- Estes preços são do continente. A diretiva de gás da ERSE não fixa preços para os Açores nem para a Madeira.
- Não se fala aqui de gás em botija ou a granel (butano e propano): não são tarifas reguladas pela ERSE nesta diretiva.

## Tarifa regulada

- Só existe para consumos até 10 000 m³ por ano, e é aplicada pelo comercializador de último recurso (CUR). Acima disso está extinta.
- **Tem fim marcado: 31 de dezembro de 2027** (Portaria n.º 121-B/2025/1). Depois, a regra é o mercado livre. Se a lei mudar o prazo, vale a lei.
- **Exceção: os clientes economicamente vulneráveis**, os que têm tarifa social. Mantêm o direito a ser fornecidos pelo CUR depois dessa data, sem deixarem de poder escolher o mercado livre (DL 62/2020, art. 61.º, n.º 3; DL 74/2012, arts. 2.º, n.º 3, e 5.º, n.º 1). Nunca lhes digas que são obrigados a mudar.
- O CUR fornece também quem ficou sem comercializador, porque este foi impedido de exercer a atividade, e os locais onde não há oferta em mercado livre (DL 62/2020, art. 61.º, n.º 4).
- Para comparar ofertas do mercado livre, manda o utilizador ao simulador da ERSE

## Como se paga

- **Até 10 000 m³ por ano**: um termo fixo por dia e a energia por kWh, por escalão de consumo anual. A fatura converte os m³ do contador em kWh.

| Escalão | Consumo anual |
|---|---|
| 1 | até 220 m³ |
| 2 | 221 a 500 m³ |
| 3 | 501 a 1000 m³ |
| 4 | 1001 a 10 000 m³ |

- **Indústria (média pressão e baixa pressão acima de 10 000 m³)**: termo fixo, energia em fora de vazio e vazio, e capacidade utilizada, em opções de longas utilizações, curtas utilizações, mensal e flexíveis. No gás, o vazio das redes de distribuição é o mês de agosto.

## Tarifa social

- É um desconto para clientes economicamente vulneráveis com consumo até 500 m³ por ano (Decreto-Lei n.º 101/2011). A percentagem e os preços estão nos factos.

## Como responder

1. Pergunta o consumo anual em m³ (está na fatura), se está na tarifa regulada ou no mercado livre, e de que mês é o consumo.
2. Dá o preço ou a variação dos factos, com as datas e o aviso do IVA.
3. Na tarifa regulada, lembra que acaba no fim de 2027, e pergunta se tem tarifa social: nesse caso pode ficar no CUR.

## Fontes

### Legislação

- Decreto-Lei n.º 62/2020, de 28 de agosto (Sistema Nacional de Gás; art. 61.º, comercializadores de último recurso; texto original, lido a 2026-12-28)
- Decreto-Lei n.º 74/2012, de 26 de março (fim das tarifas reguladas de gás e salvaguarda dos clientes vulneráveis; texto original, lido a 2026-12-28)
- Portaria n.º 121-B/2025/1, de 20 de março (prazo de 31-12-2027; lida a 2026-12-28)

### Outras fontes

- ERSE, comercialização de gás (o CUR garante o fornecimento aos clientes economicamente vulneráveis; lida a 2026-12-28)

Verificadas a 2026-12-23:

- ERSE, Diretiva n.º 3/2026, de 26 de junho (tarifas e preços de gás, ano gás 2026-2027)
- ERSE, Diretiva n.º 6/2026 (atualização da tarifa de energia a partir de 1 de janeiro de 2027; a aguardar publicação no Diário da República)
- ERSE, Tarifas e preços de gás para o ano gás 2026-2027 (documento justificativo)
