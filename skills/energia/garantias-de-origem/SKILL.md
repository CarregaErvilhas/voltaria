---
name: garantias-de-origem
description: "Explica as garantias de origem (GO) da eletricidade em Portugal: o que provam e o que não provam, quem as emite (EEGO/REN), a validade, a rotulagem na fatura, os leilões GO-PT da DGEG com as GO da produção apoiada (como funcionam, quanto custam, para onde vai a receita) e o efeito nas tarifas. Liga isto ao carro elétrico: o que vale um carregamento ou uma tarifa \"100 % renovável\", as GO do autoconsumo, as frotas que reportam emissões, e os títulos de eletricidade renovável (TdE) que o DL 219-A/2026 criou para os OPC dos postos públicos. Usa quando o utilizador pergunta o que é uma garantia de origem, se a eletricidade verde é mesmo verde, se compensa pagar mais por ela, como funcionam os leilões, se o painel solar dá direito a garantias ou se quem carrega recebe títulos."
---

# Garantias de origem

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Os preços e os resultados dos leilões vêm dos factos** (no ohmigo: `ev_rules_portugal` com `topic: "incentives"` e uma `query`, entradas `kind: "mercado"`), com a data e a fonte. Não dês preços de GO de memória: variaram mais de quarenta vezes entre 2022 e 2025.
- **A lei das GO muda a 13 de dezembro de 2026.** A partir desse dia aplica-se o DL 219-A/2026, que transpõe a RED III (Diretiva (UE) 2023/2413) e revoga o DL 84/2022 (arts. 65.º, c), e 68.º). As regras das GO estão agora nos arts. 50.º a 55.º do DL 219-A/2026, e as da EEGO continuam no DL 15/2022 (arts. 174.º a 179.º e 294.º). Até 12 de dezembro de 2026 aplica-se ainda o DL 84/2022 (arts. 28.º a 33.º): se a pergunta for sobre esse período, ou se a data de hoje for anterior a 13 de dezembro de 2026, usa essa lei e diz que vai mudar. As GO já emitidas ao abrigo do DL 84/2022 passam a seguir o DL 219-A/2026 a partir de 13 de dezembro de 2026 (art. 66.º, n.º 3).
- **A ENSE tem uma página de 2019 sobre garantias de origem que está desatualizada**: cita o DL 141/2010 e o DL 23/2010 como base. Não a uses como fonte das regras.
- **Uma GO renovável prova a origem renovável de 1 MWh produzido, não um fluxo físico até ao cliente.** (As GO de cogeração de elevada eficiência provam essa origem, não que a energia seja renovável.) Não digas que o carro "carregou com energia solar" por causa de uma GO. Diz que o comercializador ou o OPC cancelou GO renováveis em quantidade igual ao consumo, no período que a GO cobre.
- **Quem carrega o carro não recebe TdE.** Os TdE do DL 219-A/2026 são emitidos a favor do OPC de postos acessíveis ao público, não do condutor, nem de quem carrega em casa ou num posto privado. Os títulos para utilizadores do art. 5.º do DL 93/2025 estavam por regulamentar na verificação de 2026-11-06: não afirmes o estado de hoje sem confirmar na lista da DGEG. Não confundas TdE com GO.
- Não dês aconselhamento de investimento. Explicar o mercado e os números publicados é diferente de dizer a alguém para comprar ou vender GO.

## O que é uma garantia de origem

- Um documento eletrónico que certifica a produção de energia: serve para o fornecedor informar o cliente final da origem do que vende, mas não prova a origem física da energia que lhe é entregue. Na eletricidade, uma GO renovável prova que 1 MWh foi produzido a partir de fontes renováveis (DL 219-A/2026, art. 51.º, n.º 1). Cada MWh só pode ter uma GO (n.º 2). Também há GO de cogeração de elevada eficiência (que provam essa origem, mas não que a energia seja renovável), de gases de baixo teor de carbono, de gases de origem renovável (incluindo o hidrogénio renovável) e de aquecimento e arrefecimento (n.º 4, a)).
- Serve para o comercializador provar ao cliente a quota de renovável no seu cabaz (art. 50.º, n.º 3); **não serve para cumprir as metas nacionais de renováveis** (Diretiva (UE) 2018/2001, art. 19.º, n.º 2).
- Pode ser vendida separada da energia que a originou (art. 50.º, n.º 4). Como cada MWh só tem uma GO e só conta uma vez, a energia cuja GO foi vendida e cancelada por outro deixa de poder ser apresentada como renovável por quem a produziu (art. 51.º, n.º 2). É isto que evita a dupla contagem.
- **Validade**: 12 meses depois da produção do MWh, e tem de ser cancelada até 6 meses depois do fim da validade (art. 51.º, n.º 6). Depois de usada para provar a origem, é cancelada (n.º 8). As GO que caducam sem uso entram no cabaz energético residual (n.º 7).
- **Cabaz energético residual**: o mix do país sem a parte coberta por GO canceladas (art. 2.º, q)). É o que fica para quem não prova nada com GO. Para ofertas comerciais "sem seguimento" o comercializador pode usar o cabaz residual (art. 50.º, n.º 3).
- Cada GO diz: tipo, fonte, datas de início e fim da produção, instalação (identificação, local, tipo, capacidade), se teve apoio ao investimento ou outro apoio, data de entrada em serviço, país e entidade emissora, e um número único (art. 51.º, n.º 4). As GO de instalações com menos de 50 kW podem ter informação simplificada (n.º 5).
- As GO emitidas noutros Estados-Membros são reconhecidas em Portugal, salvo suspeita fundada; as de países terceiros, só com acordo da UE e importação ou exportação direta de energia (art. 51.º, n.º 9). A REN está ligada à AIB (a associação europeia das entidades emissoras), o que permite importar e exportar GO.

### Quem faz o quê

| Quem | Papel | Base |
|---|---|---|
| EEGO (REN, no continente; EDA nos Açores, EEM na Madeira) | Regista produtores, emite, transfere e cancela as GO, audita as instalações, publica um relatório anual até 30 de abril | DL 15/2022, arts. 176.º e 294.º; DL 219-A/2026, art. 55.º, n.os 4 e 5 |
| ERSE | Regula a EEGO, aprova o manual de procedimentos e o orçamento, fixa os preços dos serviços da EEGO, define a rotulagem e a informação das GO ao cliente | DL 15/2022, arts. 174.º, n.º 4, 178.º e 179.º; DL 219-A/2026, art. 50.º, n.os 3 e 10 |
| DGEG | Recebe as GO da produção apoiada e vende-as em leilão; aprova por despacho as regras de emissão e entrega | DL 219-A/2026, arts. 50.º, n.os 8 e 9, e 51.º, n.º 11 |
| OMIP | Opera os leilões GO-PT e gere as garantias financeiras dos participantes | Despacho n.º 6560-B/2021 |
| SU Eletricidade (CUR) | Fatura e liquida as receitas dos leilões | Despacho n.º 6560-B/2021, n.º 13 |
| ENSE | Fiscaliza a EEGO; emite os TdE | DL 219-A/2026, arts. 55.º, n.º 3, e 17.º, n.º 2 |

- A lei manda a ERSE publicar a regulamentação da informação sobre GO ao cliente final no prazo de 4 meses após 13 de dezembro de 2026 (DL 219-A/2026, art. 50.º, n.º 10). Até lá, a rotulagem segue as regras atuais da ERSE.
- As funções da DGEG e da ENSE neste decreto-lei passam para a Agência de Geologia e Energia quando esta lhes suceder (DL 219-A/2026, art. 67.º; DL 58/2026). Se o utilizador perguntar quem emite ou fiscaliza, diz isto e não inventes datas.
- A REN é EEGO a título transitório: a lei prevê um concurso para a licença de EEGO, com um máximo de 10 anos (DL 15/2022, arts. 175.º e 294.º). Ainda não houve concurso; se o utilizador perguntar, diz isto e não inventes datas.
- O manual de procedimentos tem de cumprir a norma EN 16325 (DL 15/2022, art. 174.º, n.º 4, na redação do DL 130/2026).
- Para se registar e pedir GO: portal da EEGO, na REN.

## Os leilões GO-PT

### De onde vêm as GO

- Os produtores de eletricidade renovável **têm de pedir à EEGO** as GO da energia que produzem (DL 219-A/2026, art. 50.º, n.º 1). Ficam isentas as instalações dos regimes de pequena produção e de autoconsumo que o n.º 11 lista (entre eles o DL 15/2022), na eletricidade que injetam na rede, quando têm 1 MW ou menos.
- Um produtor com apoio direto ao preço, CAE ou acordo de cessação de CAE **tem de entregar as GO à DGEG**, ou o regime de apoio tem de ter outro mecanismo que tenha em consideração, no apoio, o valor de mercado das GO dessa produção. Sem uma das duas não recebe a remuneração (art. 50.º, n.º 8). A lei não diz que esse mecanismo desconta o valor: não o digas.
- Os produtores com regime remuneratório bonificado não podem vender as GO à parte (n.º 5). A exceção são os que adquiriram título de capacidade de injeção, e os casos em que o regime deles constitui um ganho para os sistemas energéticos nacionais, o que é verificado periodicamente (n.os 6 e 7).
- Ou seja: as GO entregues à DGEG, da eólica, da hídrica, da solar e da térmica renovável que os consumidores já pagam através das tarifas, são do Sistema Elétrico Nacional, e é a DGEG que as vende. Quando o regime de apoio usa esse outro mecanismo em vez da entrega, essas GO não passam pela DGEG.

### Como funcionam

- Leilão eletrónico na plataforma do OMIP, com periodicidade mensal, trimestral ou semestral (Despacho n.º 6560-B/2021, n.º 1). Em 2026 foram seis, e o calendário de 2027 prevê cinco. O calendário está nos factos.
- A DGEG publica a convocatória pelo menos 20 dias antes, com a data, as quantidades por tecnologia e período de produção (os "lotes"), o preço de reserva, os custos de participação e eventuais restrições (n.os 4 e 5).
- Só entram pessoas coletivas registadas na EEGO, admitidas como participantes no OMIP e qualificadas com garantia financeira até dois dias úteis antes do leilão (regras do OMIP). Um particular não compra GO no leilão.
- O resultado sai por lote, com um preço marginal. A EEGO transfere as GO para a conta de quem ganhou (Despacho, n.º 14), e o OMIP publica o histórico dos resultados.
- O OMIP e o CUR recebem uma retribuição por MWh adjudicado, com um teto em percentagem da receita (Despacho, n.os 11 e 12). O valor está nos factos.
- O Despacho n.º 6560-B/2021 foi aprovado ao abrigo da lei anterior. O DL 219-A/2026 não o revoga expressamente e mantém o leilão (art. 50.º, n.º 9), mas não confirmes que as regras ficam iguais: manda ver a convocatória mais recente da DGEG e as regras do OMIP.

### Para onde vai a receita, e o efeito nas tarifas

- O resultado líquido é **deduzido aos sobrecustos com a aquisição de energia renovável aos produtores**, nos termos dos Regulamentos Tarifários da ERSE (DL 219-A/2026, art. 50.º, n.º 9; Despacho, n.º 13). Esses sobrecustos entram nas tarifas de acesso às redes que todos pagam, por isso a receita dos leilões baixa, um pouco, a fatura de todos os consumidores.
- A receita depende do preço europeu das GO, não da quantidade, que anda estável por leilão. Foi máxima em 2023 e caiu muito em 2024 e 2025, quando o preço das GO caiu na Europa. Os totais por ano estão nos factos, e são uma conta do Voltaria sobre o histórico do OMIP (volume vendido × preço marginal de cada lote): diz isso ao citá-los.
- Não digas quanto baixa a fatura de uma casa: não há números oficiais publicados por cliente.

## Na fatura: a rotulagem

- O comercializador tem de dizer, na fatura ou na documentação que a acompanha, a contribuição de cada fonte para a energia fornecida e as emissões de CO2 associadas (DL 15/2022, art. 136.º, n.º 3, e Anexo VII, n.º 3).
- As regras estão na Diretiva n.º 16/2018 da ERSE: o mix trimestral, o dos últimos quatro trimestres e o do ano anterior, e as emissões específicas do ano anterior e de cada fatura. A ERSE publica o "mix base do sistema", que é o que mostra um comercializador que não prova nada com GO, e tem um simulador de rotulagem.
- **Uma oferta "100 % renovável" só o é na rotulagem se o comercializador tiver cancelado GO (ou usado contratos bilaterais físicos) para todo esse consumo.** Para verificar, o utilizador vê o rótulo da oferta e o mix do comercializador no site da ERSE e na fatura.

## E o carro elétrico?

### "Carregar com 100 % renovável"

- Num posto público, o OPC compra a eletricidade a um comercializador (DL 93/2025, art. 9.º). Se o OPC anunciar energia 100 % renovável, isso só pode assentar em GO canceladas por ele ou pelo comercializador dele, ou em autoconsumo no local (art. 15.º, f)). Se o utilizador perguntar, diz-lhe para pedir ao OPC de onde vêm as GO e de que período são.
- Em casa, a energia do carro é a do contrato da casa (ou do sub-CPE): o rótulo é o do comercializador desse contrato.
- **Quanto vale, em dinheiro**: o preço de uma GO, em `€/MWh`, dividido por 10 dá o custo em cêntimos por kWh. Com os preços dos factos, cobrir com GO os kWh que um carro carrega num ano custa muito pouco. Faz a conta com os kWh do utilizador e o preço do último leilão, e diz que é o preço grossista em Portugal: uma tarifa "verde" pode custar mais do que isso, porque o comercializador junta a sua margem.

### O que uma GO não prova

- **Que a central é nova.** Uma GO de uma barragem com décadas vale o mesmo que uma de um parque solar novo. Comprar GO não financia, por si, nova produção renovável. Se o utilizador quiser adicionalidade, a resposta é um contrato com uma central nova (PPA) ou o autoconsumo.
- **Que a hora bate certo.** Uma GO cobre um período de produção. A lei nova permite que, na eletricidade, esse período seja o de liquidação de desvios do mercado (DL 219-A/2026, art. 51.º, n.º 4, c), ii), que remete para o Regulamento (UE) 2019/943, art. 2.º, ponto 15), mas não obriga, e a rotulagem não exige que a hora da GO coincida com a do consumo. Uma GO de um mês inteiro continua válida. Carregar às 3 da manhã com uma GO solar é legal, mas não quer dizer que o sol estava a produzir.
- Diz isto sem desvalorizar: as GO são o único instrumento legal para provar a origem na fatura, e evitam que a mesma energia renovável seja vendida duas vezes como verde.

### Autoconsumo: painéis em casa

- O autoconsumidor pode pedir GO da eletricidade excedente que injeta na rede (DL 15/2022, art. 88.º, n.º 1, h)). Uma casa não é obrigada a pedir GO da eletricidade que injeta: essa obrigação não se aplica à eletricidade injetada por instalações do DL 15/2022 com 1 MW ou menos (DL 219-A/2026, art. 50.º, n.º 11).
- **A energia autoconsumida é uma zona cinzenta.** O art. 50.º, n.º 1, manda os produtores pedir GO de toda a energia que produzem, e a isenção do n.º 11 só fala da injetada. A lei não diz se uma casa tem de pedir GO da energia que consome, incluindo a que vai para o carro. Não afirmes nenhuma das duas: diz que a lei não é clara e manda confirmar na EEGO ou na DGEG. A GO só serve para provar a origem a terceiros (art. 50.º, n.º 3), por isso não é precisa para usar essa energia em casa. Isto não decide se é preciso pedi-la.
- Instalações com potência de injeção abaixo de 50 kW e comunidades de energia renovável podem pedir à EEGO um regime simplificado (DL 219-A/2026, art. 50.º, n.º 2). A lei não diz o que muda no custo: não prometas que fica mais barato.
- Antes de dizer a alguém que vale a pena, compara os preços dos serviços da EEGO (fixados pela ERSE) e o custo de registo com o que rendem as GO dos MWh excedentes ao preço dos factos. Para uma casa, com poucos MWh por ano, raramente compensa.

### Frotas e relatórios de emissões

- Uma empresa que reporta emissões do consumo de eletricidade pelo método baseado no mercado usa as GO canceladas em seu nome para baixar o fator de emissão desse consumo. Num relatório de sustentabilidade, isto inclui a eletricidade dos carros da frota que é faturada à empresa.
- Para o resto das empresas e frotas (fiscalidade, carregamento em casa do colaborador), usa `empresas-e-frotas`.

### Títulos de eletricidade renovável (TdE)

- O DL 219-A/2026 cria os **TdE** (art. 17.º), a partir de 13 de dezembro de 2026, só para os OPC de postos públicos.
- Não confundas com o DL 93/2025, art. 5.º, que continua em vigor: prevê que utilizadores e operadores que usem energia renovável possam beneficiar de títulos de CO2 transacionáveis, nos termos de uma portaria. Na verificação de 2026-11-06 da lista da DGEG essa portaria não tinha saído, e o DL 219-A/2026 não diz que a substitui. Sem a portaria, o condutor não tem título nenhum; antes de dizer que ainda não saiu, confirma na lista da DGEG, ou diz a data da verificação.
- **O que é**: o TdE é um título de eletricidade renovável fornecida a veículos elétricos em pontos de carregamento acessíveis ao público, na aceção do DL 93/2025, art. 7.º, n.º 1. A lei diz que cada TdE representa 1 tep (tonelada equivalente de petróleo) (DL 219-A/2026, art. 17.º, n.º 1), mas manda emitir 2 TdE por cada tep fornecido (n.º 6), que prevalece "sem prejuízo" do n.º 1. Ou seja, a regra de emissão da lei é **2 TdE por cada tep de eletricidade renovável**, uma bonificação. É o que a lei prevê a partir de 13 de dezembro de 2026, não a prova de que algum OPC já os recebe (ver "O que não sabes"). Cada TdE vale 12 meses desde a emissão (n.º 7).
- **Quem recebe**: o OPC, não o condutor (art. 17.º, n.º 3). Quem carrega em casa, no condomínio ou num posto privado (DPC) também não recebe TdE: os postos não acessíveis ao público estão fora.
- **Como se prova que é renovável**: o OPC apresenta à ENSE a prova do cancelamento das GO da eletricidade fornecida nos seus postos públicos (art. 17.º, n.º 4). A exceção é um posto ligado diretamente a uma produção renovável, sem ligação à rede pública, cuja eletricidade não teve GO emitidas: conta toda como renovável (n.º 5). Ou seja, num posto ligado à rede o OPC precisa primeiro de GO canceladas, e a mesma eletricidade não pode ter GO e ser contada pela exceção.
- **Como se pede**: o OPC tem de estar registado no Balcão Único da Energia e manter lá os dados da eletricidade renovável fornecida (art. 17.º, n.º 8). Tem também de reportar à ENSE a eletricidade fornecida nos postos públicos e a sua origem, por trimestre, até ao fim do mês seguinte ao trimestre (art. 22.º, n.º 1, g), e n.º 2). A emissão tem uma taxa por título, fixada no art. 18.º, n.º 1, e atualizada todos os anos com o índice de preços no consumidor; a ENSE publica o valor atualizado no Balcão Único da Energia até ao fim de janeiro (n.os 2 e 3). Não a dês de memória: manda ver lá.
- **Para que serve**: os fornecedores de combustíveis rodoviários têm metas de incorporação de renováveis (art. 10.º) e podem cumpri-las em parte comprando TdE aos OPC, num sistema de créditos (art. 19.º, n.os 1, 2 e 4). É daí que pode vir receita para o OPC. A lei não fixa o preço: é negociado entre as partes.
- **O que não sabes**: se a ENSE já está a emitir TdE e a que preço se transacionam. Não digas a um OPC que já os pode vender, nem a um condutor que o carregamento lhe dá algum crédito. Para o estado atual, manda ver a ENSE e o Balcão Único da Energia.
- Na contagem da meta dos transportes, a eletricidade renovável fornecida a veículos rodoviários conta quatro vezes o seu teor energético (art. 13.º, n.º 2, b)). Isto é a conta do país perante a UE, não um valor que alguém receba.

## Como responder

1. Diz o que a GO prova (a origem de 1 MWh, num período) e o que não prova (o fluxo físico, a hora, a adicionalidade).
2. Se a pergunta for sobre preços ou leilões, usa os factos `kind: "mercado"`, com a data do leilão e a fonte (OMIP, DGEG).
3. Se for sobre uma oferta ou um posto "verde", manda ver a rotulagem na fatura e no site da ERSE.
4. Se for sobre créditos ou títulos por carregar, diz que a lei só dá TdE aos OPC de postos públicos, nunca ao condutor. Sobre os títulos para utilizadores do art. 5.º do DL 93/2025, diz que na verificação de 2026-11-06 a portaria não tinha saído. Não afirmes o estado de hoje sem confirmar na lista da DGEG (nas fontes); se não a puderes ver, diz a data da verificação e que pode ter mudado.
5. Termina com a fonte e, para os números, com a data do leilão.

## Fontes

### Legislação

- Decreto-Lei n.º 219-A/2026, de 3 de dezembro (transpõe a RED III; metas de renováveis; arts. 17.º a 19.º, TdE; arts. 50.º a 55.º, garantias de origem; em vigor a 13-12-2026): https://data.dre.pt/eli/dec-lei/219-A/2026/12/03/p/dre/pt/html
- Decreto-Lei n.º 84/2022, de 9 de dezembro (revogado a 13-12-2026 pelo DL 219-A/2026; arts. 28.º a 33.º, garantias de origem, até 12-12-2026): https://data.dre.pt/eli/dec-lei/84/2022/12/09/p/dre/pt/html
- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional; arts. 88.º, 136.º, 174.º a 179.º, 294.º e Anexo VII), texto consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Despacho n.º 6560-B/2021, de 5 de julho (DGEG; regras dos leilões de GO do SEN): https://diariodarepublica.pt/dr/detalhe/despacho/6560-b-2021-166488536
- Decreto-Lei n.º 93/2025, de 14 de agosto (mobilidade elétrica; arts. 5.º, 7.º, 9.º e 15.º): https://data.dre.pt/eli/dec-lei/93/2025/08/14/p/dre/pt/html
- Diretiva (UE) 2023/2413 (RED III): https://eur-lex.europa.eu/eli/dir/2023/2413/oj
- Diretiva (UE) 2018/2001 (RED II, alterada pela RED III; art. 19.º, garantias de origem): https://eur-lex.europa.eu/eli/dir/2018/2001/oj

### Normas e standards

- EN 16325:2025 (garantias de origem relativas à energia): https://genorma.com/en/standards/en-16325-2025

### Outras fontes

Verificadas a 2026-11-06:

- OMIP, Leilões de Garantias de Origem (regras, convocatórias, histórico dos resultados, calendários): https://www.omip.pt/pt/leiloes-go
- ERSE, Garantias de origem: https://www.erse.pt/eletricidade/garantias-de-origem-e-rotulagem/garantias-de-origem/
- ERSE, Rotulagem: https://www.erse.pt/eletricidade/garantias-de-origem-e-rotulagem/rotulagem/
- REN, Emissão de Garantias de Origem em Portugal: https://www.ren.pt/pt-pt/atividade/garantias-de-origem
- DGEG, Mobilidade elétrica, legislação aplicável e despachos (para ver se já saiu a portaria do art. 5.º do DL 93/2025): https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/mobilidade-eletrica/legislacao-aplicavel-e-despachos-dgeg/
- ENSE, "Garantias de Origem" (25-06-2019), desatualizada, só para contexto histórico: https://www.ense-epe.pt/news/garantias-de-origem/
