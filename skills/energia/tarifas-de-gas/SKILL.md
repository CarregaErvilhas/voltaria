---
name: tarifas-de-gas
description: "Explica as tarifas de gás natural em Portugal continental para casas e empresas: o ano gás, a tarifa regulada e o seu fim, as tarifas de acesso às redes (TAR) em baixa, média e alta pressão, os escalões de consumo, as atualizações trimestrais e a tarifa social. Usa quando o utilizador pergunta quanto muda o gás, quanto é a tarifa regulada de gás, o que são os escalões ou se tem tarifa social de gás. Para a eletricidade, usa tarifas-de-eletricidade."
---

# Tarifas de gás natural

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Os preços vêm dos factos** (no ohmigo: `ev_rules_portugal` com `topic: "incentives"` e uma `query`, entradas `kind: "mercado"` com `series` `"tarifa-regulada-gas"`, `"tar-gas"` ou `"tarifa-social-gas"`). Usa a entrada cujas datas (`validFrom` e `validTo`) apanham o consumo. Se não a tiveres, di-lo. Não dês preços de memória.
- **O ano do gás não é o ano civil**: vai de 1 de outubro a 30 de setembro. Dentro dele, a ERSE pode atualizar a energia de três em três meses.
- **Os preços publicados não têm IVA nem outros impostos e taxas.**
- **Não somes a TAR ao preço da tarifa regulada ou de um comercializador**: já está lá dentro.
- Estes preços são do continente. A diretiva de gás da ERSE não fixa preços para os Açores nem para a Madeira.
- Não se fala aqui de gás em botija ou a granel (butano e propano): não são tarifas reguladas pela ERSE nesta diretiva.

## Tarifa regulada

- Só existe para consumos até 10 000 m³ por ano, e é aplicada pelo comercializador de último recurso (CUR). Acima disso está extinta.
- **Tem fim marcado: 31 de dezembro de 2027** (Portaria n.º 121-B/2025/1, citada pela ERSE). Depois, o cliente tem de estar no mercado livre. Se a lei mudar o prazo, vale a lei.
- Para comparar ofertas do mercado livre, manda o utilizador ao simulador da ERSE: https://simuladorprecos.erse.pt/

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
3. Na tarifa regulada, lembra que acaba no fim de 2027.

## Fontes

### Legislação

- Decreto-Lei n.º 62/2020, de 28 de agosto (Sistema Nacional de Gás): https://data.dre.pt/eli/dec-lei/62/2020/08/28/p/dre/pt/html

### Outras fontes

Verificadas a 2026-12-23:

- ERSE, Diretiva n.º 3/2026, de 26 de junho (tarifas e preços de gás, ano gás 2026-2027): https://www.erse.pt/media/5qsdue1v/diretiva-3_2026-tep-gn.pdf
- ERSE, Diretiva n.º 6/2026 (atualização da tarifa de energia a partir de 1 de janeiro de 2027; a aguardar publicação no Diário da República): https://www.erse.pt/media/a11j225c/diretiva-erse-6-2026-vs-portal.pdf
- ERSE, Tarifas e preços de gás para o ano gás 2026-2027 (documento justificativo): https://www.erse.pt/media/rbzn40k1/tep-g%C3%A1s-2026-2027.pdf
