---
name: catalogo-ev
description: "Catálogo de carros e comerciais ligeiros 100 % elétricos, novos e usados: autonomia WLTP, bateria, potência de carga AC e DC, motor, medidas, massas, lugares e reboque, por versão e ano. Usa quando o utilizador pergunta pelas características de um modelo, quer comparar modelos ou versões, procura um carro por autonomia, tamanho, lugares, reboque ou carregamento, ou quer saber que versão usada tem à frente."
---

# Catálogo de veículos elétricos

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- Não digas de memória uma característica de um carro. Procura-a aqui e diz de que versão e de que anos é.
- **Diz sempre de que mercado vem o valor e quando foi lido.** Está na secção "Fontes" do ficheiro da marca. Numa versão `NL`, o valor com uma fonte entre parênteses, como `64 útil (F2)`, vem dessa fonte e tem o mercado e a data dela; os outros vêm do registo holandês.
- **`?` quer dizer que não sabemos.** Não o completes nem digas que o carro não tem. Diz que falta e procura na ficha da marca em Portugal.
- Uma versão do mercado `NL` não prova que o carro se vende ou vendeu em Portugal, nem com esse equipamento. Diz isso quando a pergunta é sobre comprar.
- Se houver uma versão `PT` igual, usa essa.
- Não recomendes um modelo. Mostra os que cumprem os critérios da pessoa, com os valores lado a lado, e deixa-a escolher.
- Aqui não há preços, vendas nem opiniões. Para apoios à compra, usa a skill `incentivos`; para empresas, `empresas-e-frotas`.

## O que perguntar primeiro

Pergunta só o que não souberes, uma coisa de cada vez:

1. **Modelo, versão e ano.** O mesmo nome cobre baterias e motores diferentes. Num usado, o ano da matrícula ajuda, mas não chega: pede a potência e a massa, que estão no documento do carro.
2. **Para que é**, se está a escolher: quantos lugares, que viagens faz sem parar, onde carrega, se reboca, se há limite de comprimento na garagem.
3. **Novo, usado ou importado.** Muda o que tens de avisar sobre o mercado.

## Como procurar

1. Abre `index.md`: um modelo por linha, com o mínimo e o máximo de todas as versões. Serve para filtrar.
2. Abre `marcas/<marca>.md` só das marcas que interessam. Tem uma tabela por modelo, com uma linha por versão.
3. Se só tens esta página, sem os outros ficheiros, diz que não tens o catálogo à mão. Não respondas de memória.

Os nomes seguem os que se usam em Portugal: o Hyundai Kona é o Kauai Electric. As versões do registo holandês não têm o nome comercial português, só a potência, a tração e a autonomia: identifica a versão por esses valores.

## Escolher por critério

Traduz o que a pessoa quer em colunas, e diz que critério usaste:

| O que a pessoa diz | O que comparar |
|---|---|
| "Para a cidade" | comprimento, lugares, potência em AC se carrega na rua |
| "Para viagens" | autonomia WLTP, potência em DC, minutos de 10 a 80 % |
| "Para a família" | lugares, comprimento, bagageira |
| "Para rebocar" | reboque com travão; o valor que manda é o do documento do carro |
| "Para trabalhar" | tipo comercial, comprimento, massa máxima menos massa em ordem de marcha |
| "Para TVDE" | lugares e portas, autonomia, carga em DC; os requisitos do carro para TVDE são da lei, não deste catálogo |

- **Orçamento:** o catálogo não tem preços. Filtra pelo resto e diz para ver o preço na marca ou no concessionário.
- **Autonomia:** compara WLTP com WLTP. Para a autonomia de todos os dias, usa a skill `autonomia`.
- **Bateria:** para química, garantia e degradação, usa a skill `baterias`. Se o catálogo não tem a química da versão, diz que não sabes.
- **Um modelo com `?` numa coluna não falha o critério.** Põe-no à parte, como "por confirmar".

## Como ler os valores

- **WLTP:** a autonomia mais baixa e o consumo mais alto entre as opções da versão (jantes, equipamento). A marca costuma anunciar o valor mais alto. Um carro anterior a 2018 pode não ter WLTP: não lhe dês o valor do NEDC como se fosse.
- **Bateria:** "útil" é o que o carro usa e "total" inclui a reserva. Sem indicação, a fonte não disse qual é.
- **AC:** a potência de série nas versões `PT`. Nas `NL` vem de uma base aberta, que pode ter guardado a do carregador de bordo opcional: diz para confirmar no carro.
- **Potência com tração integral:** falta na maioria das versões `NL`, porque o registo mistura a de um motor com a do conjunto.
- **Reboque:** nas versões `NL` só aparece quando a maioria dos carros o tem registado. Um `?` pode ser um carro que não reboca ou um que só reboca com o gancho de origem.
- **Massa em ordem de marcha:** inclui 75 kg de condutor. A diferença para a massa máxima é o que o carro pode levar, passageiros incluídos.
- **Anos:** quando se matricularam carros novos dessa versão nesse mercado. Pode não coincidir com Portugal. Sem ano final, ainda havia carros novos quando a fonte foi lida: não prova que hoje se possa encomendar.
- **"Valor não confirmado na marca":** vem de uma base aberta feita por voluntários. Só está aqui se for coerente com o consumo e a autonomia homologados. Diz que falta confirmar.

## Confusões a corrigir

- **"O catálogo não tem, por isso não existe."** Faltam modelos raros, os que saíram há pouco e as versões com poucas matrículas.
- **"Se está no catálogo, vende-se cá."** Só a versão com mercado `PT` tem fonte portuguesa.
- **"A potência em DC é a que vou ter no posto."** É o máximo do carro, com a bateria quente e pouco carregada. O posto também tem um limite: skill `tecnologia-de-carregamento`.
- **"O usado importado é igual ao português."** Pode mudar o carregador de bordo, a bomba de calor e a ficha. Confirma pelo número de quadro, na marca.
- **"A autonomia do usado é a da ficha."** A ficha é do carro novo. O estado da bateria mede-se: skill `baterias`.

## Fontes

As fontes de cada valor, com o mercado e a data, estão no fim de cada ficheiro em `marcas/`. As licenças das bases de dados estão em `licencas.md`.

### Legislação

- Regulamento (UE) 2018/858 (homologação de veículos a motor): https://eur-lex.europa.eu/eli/reg/2018/858/oj
- Regulamento (UE) 2017/1151 (homologação WLTP: consumo, CO₂ e autonomia elétrica): https://eur-lex.europa.eu/eli/reg/2017/1151/oj

### Outras fontes

- RDW, registo automóvel dos Países Baixos, dados abertos (CC0): https://opendata.rdw.nl/
- Open EV Data, da Chargeprice e OpenChargingCloud (MIT): https://github.com/OpenChargingCloud/open-ev-data
- OpenEV Data (CDLA-Permissive-2.0): https://github.com/open-ev-data/open-ev-data-dataset
