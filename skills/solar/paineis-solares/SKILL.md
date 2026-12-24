---
name: paineis-solares
description: "Ajuda a decidir se painéis solares fotovoltaicos servem para uma casa em Portugal, quantos pôr e o que comprar: quanto produz 1 kWp em Lisboa, Porto, Faro, Bragança, Funchal e Ponta Delgada, virado a sul, este, oeste, plano ou na fachada; dimensionar pelo consumo das horas de sol; percentagens de autoconsumo de estudos; ficha do painel e do inversor; microinversor, otimizador ou inversor de string com sombra; garantias; painéis ou solar térmico para água quente; limpeza; fim de vida; cibersegurança; orçamentos, venda à porta e desistir do contrato. Usa quando o utilizador pergunta quantos painéis precisa, quanto produzem, se compensam, que inversor escolher, se a proposta que recebeu é boa, se foi enganado ou como cancelar."
---

# Painéis solares: escolher, dimensionar e comprar

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Dimensiona pelo que a casa gasta enquanto há sol, não pela fatura do ano.** Quase todos os erros de compra nascem aqui.
- **Nunca prometas poupança nem anos de retorno.** Dá o método e os pressupostos. Um retorno sem percentagem de autoconsumo escrita não se pode avaliar.
- Distingue sempre **kWp** (painéis, em ensaio), **kW** (saída do inversor, a que a lei conta) e **kWh** (energia).
- Outras skills: obra, cabos, estrutura, amianto e incêndio em `instalar-paineis`; registo, condomínio, seguro, venda do excedente e impostos em `licenciamento-de-paineis`; bateria e apagões em `bateria-em-casa`; carro em `carregar-em-casa`; aquecimento em `aquecer-a-casa`; partilhar com vizinhos em `autoconsumo-coletivo`; apoios em `incentivos`.

## O que perguntar primeiro

1. **Quanto gasta e a que horas?** O melhor são os dados de 15 minutos do Balcão Digital da E-REDES. Sem eles, ler o contador às 8h e às 18h durante duas semanas, com fim de semana [DECO PROteste].
2. **Está alguém em casa de dia?** Que consumos podem passar para o meio do dia (termoacumulador, máquinas)?
3. **Que telhado há:** orientação, inclinação, área livre, idade, material? Varanda, terraço ou fachada?
4. **Que sombra, a que horas e em que meses?** Pede fotografias.
5. **De quem é o telhado:** próprio, parte comum, arrendado?
6. **Carro elétrico, bomba de calor ou bateria,** já ou em breve? O carro está em casa às horas de sol?
7. **Quer poupar ou ter luz num apagão?** São equipamentos diferentes.
8. **Já assinou alguma coisa?** Se sim, em que dia e onde: pode ainda estar a tempo de desistir.

## Quanto produz 1 kWp

Estimativa em kWh por ano e por kWp, do Global Solar Atlas, para um pequeno sistema de telhado (valores arredondados, dezembro de 2026). Dá-a como ordem de grandeza. **Já conta com** calor num painel mal ventilado, sujidade (4,5 %), cabos, inversor e 3 % de tempo parado: não descontes isto outra vez. **Não conta com** a sombra de prédios, árvores ou chaminés, só com a do relevo: diz isto com o número.

| Local | Sul, 35° | Sul, 15° | Plano | Este, 35° | Oeste, 35° | Fachada sul | Fachada este ou oeste |
|---|---|---|---|---|---|---|---|
| Lisboa | 1560 | 1500 | 1360 | 1230 | 1240 | 955 | 760 |
| Porto | 1475 | 1405 | 1255 | 1125 | 1155 | 930 | 670 a 705 |
| Faro | 1695 | 1635 | 1475 | 1340 | 1335 | 1040 | 830 |
| Bragança | 1505 | 1435 | 1285 | 1190 | 1140 | 950 | 695 a 750 |
| Funchal | 1340 | 1335 | 1240 | 1175 | 1060 | 760 | 610 a 725 |
| Ponta Delgada | 1175 | 1160 | 1075 | 965 | 965 | 685 | 540 a 550 |

- **Para a casa concreta, usa o PVGIS** da Comissão Europeia: morada, inclinação, orientação e perdas (14 % por defeito). A tabela **não é do PVGIS**: os valores podem diferir.
- **Este ou oeste não é um telhado mau.** A 35° dá menos 12 % a 24 % do que a sul; em Lisboa, menos 21 %, e só menos 14 % se a inclinação for de 20°. Os dois em conjunto espalham a produção pelo dia, o que ajuda o autoconsumo.
- **Norte a 35°** dá cerca de metade de sul no continente, e em dezembro menos de um quinto.
- **O inverno é o limite.** Em Lisboa, 1 kWp a sul a 35° dá perto de 85 kWh em dezembro e 165 em julho. Plano, dá 48 em dezembro.
- **Fachada sul:** cerca de 40 % menos no ano, mas no continente, em dezembro, iguala ou passa o telhado a 35°. Serve também para um painel vertical numa varanda sem sombra.
- **Montado rente ao telhado, sem ar por trás, o painel aquece mais** (até 15 °C, com sol forte) e rende menos [JRC, manual do PVGIS]. No PVGIS, isso escolhe-se no tipo de montagem.

## Quantos painéis

### Porque mais painéis rendem cada vez menos

O primeiro painel cobre o que está sempre ligado: quase tudo se aproveita. Os seguintes só servem se houver consumo ao mesmo tempo. O resto vai para a rede, onde vale bem menos do que o kWh que se compra, ou nada, sem contrato de venda. Cada painel a mais custa quase o mesmo e poupa menos: **o retorno piora.**

**Simulação portuguesa** (Universidade de Évora, 2019): painéis a sul, sem bateria, com o consumo médio das casas portuguesas de baixa tensão.

| Painéis em Évora | Produção face ao consumo do ano | Produção usada em casa | Consumo da casa coberto |
|---|---|---|---|
| 0,5 kWp | 42 % | 76 % | 32,3 % |
| 0,75 kWp | 64 % | 58 % | 37,0 % |
| 1,5 kWp | 127 % | 32 % | 41,3 % |
| 3,45 kWp | 293 % | 14,5 % | 42,5 % |

A segunda coluna é conta nossa (cobertura a dividir pela parte usada em casa). De 1,5 para 3,45 kWp, mais do dobro dos painéis cobre só mais 1,2 pontos do consumo. No Porto, 1,5 kWp cobre 39 % e 3,45 kWp cobre 41 %.

**O que se pode generalizar é a forma da curva, não as percentagens.** O estudo usa uma média de muitas casas e de muitos dias, mais lisa do que uma casa real, que por isso pode ficar abaixo. E os kWp só valem para uma casa pequena, de cerca de 2000 kWh por ano pela nossa conta: noutra, compara pela segunda coluna.

### Autoconsumo noutros estudos

- **Lisboa, uma só casa, três pessoas, 3381 kWh por ano e água quente a gás** (simulação publicada em 2018): 1 kWp aproveitou 68 %. Com a água quente num termoacumulador elétrico, comandado para aquecer com o excedente, 2,5 kWp aproveitaram 86 % e cobriram 57 % do consumo total. **Um depósito de água quente fez o papel de uma bateria.**
- **Revisão internacional de 2015:** sem bateria nem gestão, entre 15 % e 56 % da produção é usada em casa. Uma bateria de 0,5 a 1 kWh por cada kWp soma 13 a 24 pontos; mudar consumos de hora soma 2 a 15. Os autores avisam que havia poucos estudos; não é um valor para Portugal.
- **Exemplo da DECO PROteste (2026), moradia no Porto, casal em teletrabalho, tudo elétrico:** 4845 kWh por ano, dos quais 2100 nas horas de sol. Resultado: quatro painéis, 1760 W no total, cerca de 2700 kWh produzidos. Os 70 % usados em casa são hipótese da DECO, não medição.
- Uma proposta com 90 % de autoconsumo, sem bateria nem gente em casa de dia, tem de o provar com os dados da casa.

### Método

1. **Consumo nas horas de sol**, em kWh por ano, de preferência mês a mês.
2. **Produção de 1 kWp** nesse telhado (tabela ou PVGIS).
3. **Ponto de partida, conta nossa:** consumo nas horas de sol a dividir pela produção de 1 kWp. No Porto: 2100 ÷ 1475 ≈ 1,4 kWp (a DECO foi a cerca de 1,8 kW, contando com 30 % de sobra). Casa vazia de dia, só com consumo de base: bem abaixo.
4. **Confirma com a curva de 15 minutos** num dia de verão e num de inverno.
5. **Junta o que vem aí:** carro carregado de dia, ar condicionado, bomba de calor.
6. **Na dúvida, começa pequeno e mede.** A DECO aconselha pelo menos seis meses de medição antes de aumentar. Pergunta já se o inversor deixa crescer.

A lei vai no mesmo sentido: é dever do autoconsumidor aproximar a produção do consumo e minimizar o excedente (DL 15/2022, art. 88.º, n.º 2, al. e)). Na Madeira há um limite em percentagem: ver `licenciamento-de-paineis`.

**Quando mais painéis fazem sentido:** consumo de dia garantido, bateria já decidida (`bateria-em-casa`), partilha com outra casa (`autoconsumo-coletivo`), ou venda com preço escrito e conta feita a esse preço.

## Ler a ficha do painel

- **Potência (Wp):** medida a 1000 W/m² e 25 °C. No telhado, em pleno verão, o painel está muito mais quente e raramente lá chega.
- **Coeficiente de temperatura da potência**, em %/°C, negativo: quanto mais perto de zero, melhor. Com −0,30 %/°C, um painel a 65 °C perde 12 %.
- **Eficiência:** diz quanta potência cabe por área (22 % são cerca de 220 W por m²). Só decide quando o telhado é pequeno.
- **Díodos de bypass:** o normal são três. Módulos com quatro ou mais perdem menos com sombra parcial [IEA PVPS, 2024].
- **Bifacial:** só ganha se a face de trás receber luz. Rente à telha, não pagues por isso.
- **Certificação:** IEC 61215 (qualificação do projeto) e IEC 61730 (segurança), com certificado de organismo acreditado e para aquele modelo. Passar no ensaio não garante anos de vida.
- **Carga de vento e neve**, em Pa, com a fixação prevista no manual: importa no litoral e em prédios altos.

## Ler a ficha do inversor

- **Potência nominal AC:** é a que a lei conta. É normal ser menor do que a soma dos painéis: um guia britânico de 2006 dá 80 % a 100 % como prática corrente. Pede a estimativa do que se perde em pico.
- **Entradas MPPT:** cada orientação ou inclinação pede a sua. Este e oeste na mesma entrada, em série, é mau projeto.
- **Híbrido** só se houver bateria à vista; e pergunta com que baterias é compatível.
- **Limitação de injeção**, se for para não injetar: que aparelho mede e onde fica.
- **Saída de backup:** se não estiver escrita, não existe.
- **Certificados:** IEC 62109-1 e ligação à rede (`instalar-paineis`).
- **Conta com uma substituição** ao longo da vida dos painéis. Num inquérito suíço, cerca de um terço dos inversores teve a primeira avaria até aos 15 anos, mais cedo nos instalados no exterior e nos que tinham otimizadores. São aparelhos antigos e a amostra não é representativa [imprensa, 2023].

## Sombra: string, otimizador ou microinversor

Com sombra parcial, a perda é maior do que a área tapada.

| Painéis da série com sombra a meio do dia | Inversor de string | Otimizadores só nos painéis afetados | Otimizadores em todos |
|---|---|---|---|
| Fraca (menos de 10 % dos painéis) | bom | bom | pior |
| Média (10 % a 40 %) | razoável | bom | bom |
| Forte (mais de 40 %) | mau | razoável | bom |

Fonte: IEA PVPS, 2024, com painéis comuns. Em sombra fraca a média, a diferença anual costuma ficar abaixo de 4 %, e as perdas dos próprios otimizadores são cerca de 2 pontos maiores do que as fichas dizem. Ensaios americanos concluíram que esta eletrónica recupera, num ano, 25 % a 35 % **da perda por sombra**, não da produção [NREL, 2016, resumo].

- **Primeiro, fugir da sombra:** menos painéis em sítio limpo batem mais painéis à sombra.
- **Microinversores** (um por painel ou por par): bons para poucos painéis, orientações diferentes, crescer aos poucos e ver cada painel. Ficam no telhado, onde trocar um custa mais.
- **Inversor de string:** um só aparelho, acessível. A escolha simples para um telhado sem sombra.

## Garantias

- **Garantia legal:** o vendedor responde por qualquer falta de conformidade durante **três anos** (DL 84/2021, art. 12.º, n.º 1). Nos dois primeiros, presume-se que o defeito já existia (art. 13.º, n.º 1). Se a instalação está incluída, o prazo só começa quando ela acaba (art. 11.º, n.º 2), e uma má instalação conta como defeito do bem (art. 9.º).
  - Defeito nos primeiros 30 dias: pode pedir logo a troca ou o fim do contrato (art. 16.º).
  - Reparar ou trocar é grátis, em regra até 30 dias, e inclui **desmontar e voltar a montar** (art. 18.º, n.os 2, 3 e 5). Também se pode pedir diretamente ao produtor (art. 40.º, n.º 1).
  - É só para consumidores, não para empresas.
- **Garantia de produto do fabricante:** defeitos do painel ou do inversor, por mais anos. É voluntária, mas vincula nos termos escritos **e na publicidade** (art. 43.º, n.os 1 e 2). Tem de vir por escrito, em português (n.os 5 e 6), e passa para quem compra a casa (n.º 7).
- **Garantia de desempenho:** promete uma percentagem da potência ao fim de 25 ou 30 anos. Não cobre avarias, e provar a perda exige medição. Referência: a mediana medida nos painéis de silício é de 0,5 % a 0,6 % por ano [NREL, compilação de quase 200 estudos, resumo].

Pergunta sempre quem paga mão de obra, andaime e transporte, quem representa a marca na União Europeia e o que anula a garantia.

## Painéis ou solar térmico para a água quente

- **Solar térmico** só faz água quente, tem circuito hidráulico para manter e, cheio o depósito, o calor a mais perde-se. Pondera-se com consumo alto e regular de água quente.
- **Fotovoltaico com termoacumulador, de preferência com bomba de calor,** serve a casa toda, e a água quente absorve o excedente (estudo de Lisboa, acima).
- Não encontrámos estudo português que compare os dois só na água quente. Não digas que um ganha sempre.
- Para aquecer a casa, conta com a produção de inverno, que é a menor: `aquecer-a-casa`.

## Manutenção e limpeza

- **Vê a produção todos os meses** na aplicação e compara com o mesmo mês do ano anterior. Uma quebra brusca é avaria ou sombra nova.
- **Limpeza:** a chuva faz a maior parte. Portugal está entre os países europeus com maior perda média por sujidade, concentrada no verão seco. Um estudo europeu de 2025 estima 0,9 % por ano na média da Europa se a chuva limpar tudo, e 5,3 % se limpar mal. Painéis quase planos lavam-se pior com a chuva.
- **Como:** água limpa e pano macio; sem alta pressão, detergentes nem abrasivos [DECO PROteste]. Do chão ou por profissional: ninguém deve subir ao telhado por causa do pó.

## Fim de vida

- Um painel é um resíduo elétrico, não entulho: categoria 4 do DL 152-D/2017 (anexo I). O particular entrega-o **sem pagar** na rede de recolha (art. 13.º, n.os 3 e 6).
- **Quem vende painéis novos para substituir os velhos tem de os retomar de graça**, um por um, e transportá-los se entregar em casa (art. 13.º, n.º 4, als. a) e d)). A lei fala da retoma e do transporte, não da desmontagem no telhado: põe-na no contrato.
- Painel partido continua a dar tensão com luz: não lhe mexas (`instalar-paineis`).
- Painéis usados: a garantia pode descer por acordo até 18 meses (DL 84/2021, art. 12.º, n.º 3).

## Cibersegurança do inversor

- Muitos inversores ligam-se à nuvem do fabricante, que os atualiza e pode comandar à distância. O risco maior é para a rede, se muitos forem atacados ao mesmo tempo.
- **Lei:** equipamentos rádio ligados à internet, como os que têm Wi-Fi, têm requisitos de cibersegurança desde 01-08-2025 (Regulamento Delegado (UE) 2022/30). O Regulamento de Ciber-Resiliência aplica-se a produtos postos no mercado a partir de **11-12-2027**: correções de segurança durante pelo menos cinco anos, em regra, e data de fim do suporte visível na compra (Regulamento (UE) 2024/2847, arts. 13.º e 71.º).
- **Restrições a fornecedores:** em 2026 a Comissão limitou o dinheiro europeu para projetos com inversores de fornecedores que considera de alto risco, e há propostas para ir mais longe [imprensa]. **Não encontrámos regra que proíba um particular de os comprar ou manter.** Se há apoio público, lê o aviso.
- **Na prática:** mudar a palavra-passe de origem, rede Wi-Fi de convidados, atualizações ligadas, nenhuma porta aberta no router, conta em nome do dono e não do instalador. Pergunta se funciona e mostra dados **sem** a nuvem, e o que acontece se o fabricante fechar.

## O que tem de vir no orçamento

1. Visita ao local, com sombras e quadro elétrico vistos.
2. Marca, modelo e quantidade de painéis e inversores, com fichas; kWp e kW separados.
3. Desenho do telhado: onde fica cada painel e a que entrada liga.
4. Produção por mês, com a ferramenta, a inclinação, a orientação e as perdas usadas.
5. **Percentagem de autoconsumo e de onde vem.** Deve vir dos consumos da casa.
6. Preço do kWh evitado e do vendido que entram na conta. Se o retorno só fecha com subidas anuais grandes da eletricidade, diz-o ao utilizador.
7. Estrutura, cabos, proteções, andaime, quadro, e o que fica **de fora**.
8. Quem trata do registo, do aviso à câmara, do termo de responsabilidade e do seguro (`licenciamento-de-paineis`).
9. As três garantias, com prazos, e quem responde em cada uma.
10. Documentos finais (`instalar-paineis`), acesso de administrador à aplicação, prazo da obra e pagamentos por fases.
11. Se for a prestações ou em serviço: custo total, duração, de quem são os painéis, o que acontece se vender a casa ou mudar de comercializador.

Pede várias propostas e compara-as por preço total por kWp **e** por kWh usados em casa por ano.

## Venda à porta e desistir do contrato

DL 24/2014, versão consolidada. Vale para consumidores.

- **Prazo para desistir, sem motivo:** **30 dias** se o contrato foi assinado em casa do consumidor ou numa excursão do vendedor; **14 dias** nos outros casos fora da loja, por telefone ou pela internet (arts. 3.º, al. i), e 10.º, n.º 1). Quem vai à loja por sua iniciativa e compra lá não tem este direito.
- **Quando começa:** na compra e venda, no dia em que se recebe o último bem; nos serviços, no dia do contrato (art. 10.º, n.º 1, als. a) e b)). Um contrato que vende os painéis e os instala é compra e venda para esta lei (art. 3.º, al. j)); pagar uma mensalidade por painéis que ficam da empresa pode ser serviço. Na dúvida, conta desde a assinatura.
- **Se não o informaram deste direito,** o prazo estica mais 12 meses; se informarem entretanto, contam-se de novo os 30 ou 14 dias desde essa informação (art. 10.º, n.os 2 e 3).
- **Como:** qualquer declaração clara serve, enviada dentro do prazo. A prova é do consumidor: carta registada ou email, não só telefone (art. 11.º, n.os 1 a 5). Penalizações por desistir são nulas (n.º 7).
- **Dinheiro de volta em 14 dias** (art. 12.º, n.º 1); passado esse prazo, em dobro (n.º 6). O vendedor pode reter o reembolso até receber os bens ou a prova do envio, salvo se se ofereceu para os recolher (n.º 4). O consumidor devolve em 14 dias e paga a devolução, se foi avisado disso (art. 13.º, n.os 1 e 2).
- **Se já instalaram:** «já está montado» não basta para recusar. A regra que tira o direito depois de tudo feito é dos serviços, e exige pedido expresso para começar antes do prazo e aviso de que o direito se perde (arts. 15.º, n.os 1 e 7, e 17.º, n.º 1, al. a)); sem esse pedido, o serviço feito não se paga (art. 15.º, n.º 5, al. a)). A lei não diz quem paga a desmontagem no telhado, e o vendedor pode alegar desvalorização ou material por medida (arts. 14.º e 17.º, n.º 1, al. c)): manda a declaração na mesma e leva o caso à arbitragem.
- **Forma:** o contrato fora da loja é nulo se não for escrito, em português, com as informações da lei (art. 9.º, n.º 1). Há direito a cópia (n.º 2).
- **Crédito ligado à compra (coligado):** cai com o contrato (DL 133/2009, art. 18.º, n.º 2; DL 24/2014, art. 16.º). Avisa também o financiador, por escrito.
- **Um exemplo, não uma regra:** em 2025, um tribunal arbitral de consumo anulou um contrato de painéis porque a empresa não provou ter comunicado as cláusulas nem entregue o contrato ao cliente, a quem só tinha sido prometida uma fatura mais baixa [CIAB, sentença de 17-03-2025]. Outro caso pode acabar de outra maneira: ajuda guardar mensagens, folhetos e nomes.

### Sinais de alerta

- «Só hoje», ou assinar no tablet sem ver o contrato.
- Dizer que vem da ERSE, da DGEG, da E-REDES ou «do Governo». A ERSE já avisou que visitas em seu nome para ver faturas ou pedir dados são fraude [imprensa, 2019].
- Querer o CPE, a identificação ou uma assinatura «só para simular»: para uma estimativa bastam os consumos.
- «Fica a zero», «a rede guarda a sua energia», «é obrigatório».
- Poupança calculada sobre a fatura toda, sem perguntar a que horas se gasta.
- Sinal alto antes da visita técnica, ou empresa sem alvará ou técnico identificado.

**Se correu mal:** reclamar por escrito, livro de reclamações e centro de arbitragem de consumo. Num conflito até à alçada dos tribunais de 1.ª instância, se o consumidor escolher a arbitragem, a empresa não a pode recusar (Lei n.º 24/96, art. 14.º, n.os 2 e 3). Suspeita de burla: queixa na polícia ou no Ministério Público.

## Num apagão

- **Só painéis: a casa fica às escuras, mesmo com sol.** O inversor desliga-se quando a rede falha, para proteger quem trabalha nela. Vale também para microinversores e kits de varanda.
- Para ter luz é preciso um inversor com saída de backup e, em regra, bateria, com os circuitos certos ligados. Usa `bateria-em-casa`.

## Confusões a corrigir

- **«Consumo 5000 kWh por ano, preciso de painéis para 5000 kWh.»** Não: conta o consumo com sol.
- **«O que injeto de dia desconto à noite.»** Não: o saldo é de 15 em 15 minutos (`licenciamento-de-paineis`).
- **«Microinversor produz sempre mais.»** Só com sombra a sério ou orientações diferentes.
- **«25 anos de garantia.»** Quase sempre é a de desempenho. Pergunta pela de produto e pela do inversor.
- **«Com painéis carrego o carro de graça.»** Só com excedente e o carro em casa: `carregar-em-casa`.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, versão consolidada (art. 88.º): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Decreto-Lei n.º 84/2021 (garantias dos bens de consumo; sem alterações registadas no Diário da República em dezembro de 2026): https://data.dre.pt/eli/dec-lei/84/2021/10/18/p/dre/pt/html
- Decreto-Lei n.º 24/2014, versão consolidada (contratos à distância e fora do estabelecimento): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2014-73222992
- Decreto-Lei n.º 133/2009, versão consolidada (crédito aos consumidores, art. 18.º): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2009-34518975
- Lei n.º 24/96, versão consolidada (defesa do consumidor, art. 14.º, arbitragem): https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1996-34491075
- Decreto-Lei n.º 152-D/2017, versão consolidada (resíduos elétricos, art. 13.º e anexo I): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2017-114350681
- Regulamento (UE) 2024/2847 (ciber-resiliência): https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32024R2847
- Regulamento Delegado (UE) 2022/30 (equipamentos rádio ligados à internet): https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32022R0030
- Regulamento Delegado (UE) 2023/2444 (adia o anterior para 01-08-2025): https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32023R2444

### Normas e standards

Lidos o âmbito e o título, não o texto pago:

- IEC 61215-1:2021 (qualificação do projeto de módulos): https://webstore.iec.ch/en/publication/61345
- IEC 61730-1:2023 (segurança dos módulos, construção): https://webstore.iec.ch/en/publication/59803

### Outras fontes

- Dados de produção por kWp obtidos do «Global Solar Atlas 2.0», aplicação web gratuita desenvolvida e operada pela Solargis s.r.o. em nome do Grupo Banco Mundial, com dados da Solargis e financiamento do ESMAP; CC BY 4.0, valores arredondados por nós: https://globalsolaratlas.info
- Global Solar Atlas, método e perdas («small residential»): https://globalsolaratlas.info/support/methodology
- [JRC, manual do PVGIS] Comissão Europeia, manual do PVGIS 5: https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en
- Foles, Fialho e Collares-Pereira, Universidade de Évora, 2019 (perfil doméstico, Évora, Porto e Açores; tabelas 9 e 10): https://arxiv.org/pdf/1909.00657.pdf
- Casaleiro e outros, 2018 (casa em Lisboa, água quente com excedente): https://hrcak.srce.hr/file/295883
- Luthander e outros, 2015 (revisão do autoconsumo), resumo: https://econpapers.repec.org/RePEc:eee:appene:v:142:y:2015:i:c:p:80-94
- Luthander e outros, eceee 2015 (cita o intervalo de 15 % a 56 %): https://proceedings.eceee.org/docs/2015/5-117-15_Luthander.pdf
- [DECO PROteste] Dimensionar um sistema fotovoltaico (2026): https://www.deco.proteste.pt/casa-energia/paineis-solares/noticias/poupe-eletricidade-sistema-fotovoltaico
- [DECO PROteste] Como escolher painéis (limpeza): https://www.deco.proteste.pt/casa-energia/paineis-solares/como-escolher
- [IEA PVPS, 2024] Relatório T13-27, sombra parcial: https://iea-pvps.org/wp-content/uploads/2024/11/IEA-PVPS-T13-27-2024.pdf
- [NREL, 2016] Banco de ensaio de sombra, resumo: https://www.osti.gov/biblio/1324394
- [NREL] Compilação de taxas de degradação, resumo: https://www.osti.gov/biblio/1259256
- Inquérito suíço a inversores, Universidade de Ciências Aplicadas de Berna [imprensa]: https://www.pv-magazine.com/2023/02/08/survey-shows-34-3-failure-rate-for-residential-inverters-over-15-years/
- BRE, guia britânico de instalação, 2.ª edição, 2006 (potência do inversor): https://files.bregroup.com/solar/Guide_to_the_installation_of_PV_systems_2nd_Edition.pdf
- Fernández Solas e outros, 2025 (sujidade na Europa): https://iris.uniroma1.it/bitstream/11573/1729273/1/Fern%c3%a1ndez%20Solas_Photovoltaic_2025.pdf
- [imprensa] Comissão Europeia e inversores de alto risco, dezembro de 2026: https://www.pv-magazine.com/2026/12/10/eu-targets-solar-inverters-in-push-to-cut-high-risk-dependencies
- [CIAB, sentença de 17-03-2025] Tribunal arbitral de consumo, decisão anonimizada: https://ciab.pt/wp-content/uploads/2026/03/P.-3230.2024.pdf
- [imprensa, 2019] Alerta da ERSE sobre visitas em seu nome: https://eco.sapo.pt/2019/02/01/procuraram-no-a-porta-de-casa-em-nome-da-erse-e-fraude/
