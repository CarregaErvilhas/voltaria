---
name: aquecer-a-casa
description: "Ajuda a escolher como aquecer (e arrefecer) uma casa em Portugal: ar condicionado, bomba de calor ar-água, chão radiante, aquecedor a óleo, convetor, infravermelhos, caldeira a gás, lareira, salamandra ou pellets. Compara rendimentos medidos no terreno, custo por kWh de calor útil, emissões, isolamento, água quente e segurança (monóxido de carbono, extensões). Usa quando o utilizador pergunta o que gasta menos, se o ar condicionado gasta muito, se compensa trocar o gás, a lareira ou os aquecedores, se os infravermelhos poupam, se vale a pena um ar condicionado portátil, o que fazer numa casa arrendada, ou o que tratar primeiro numa casa fria."
---

# Aquecer (e arrefecer) a casa

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Não digas "a melhor solução é X" antes de saber a casa.** Se a pergunta vier sem dados, dá a resposta provável, diz o que assumiste e faz só as perguntas que a mudariam.
- **Compara o custo do calor útil**, com a conta de "Quanto custa cada kWh de calor".
- **Não encontrámos medição portuguesa** do rendimento sazonal (SCOP ou SPF) de ar condicionado ou bombas de calor em casas. Os valores desta skill são do Reino Unido, da Alemanha e dos EUA: diz sempre o país e o ano, usa um intervalo e nunca os apresentes como o que "se obtém em Portugal".
- **`[raciocínio nosso]`** marca o que deduzimos sem fonte que o afirme. Apresenta-o como sugestão.
- **Não inventes preços nem poupanças em euros.** Pede o preço por kWh da fatura.
- **A segurança vem antes da poupança.** Se alguém usa uma braseira, um fogareiro ou um aparelho de exterior dentro de casa, ou fala de dores de cabeça ou tonturas com o aquecimento ligado, começa por "Segurança".
- Outras skills: `bombas-de-calor` (escolha, etiqueta, ruído, gás refrigerante, instalador), `chao-radiante`, `incentivos` (apoios) e `paineis-solares`.

## O que perguntar primeiro

1. **É dono ou inquilino, e é um prédio?** O inquilino só pode fazer obras se o contrato o permitir ou o senhorio autorizar por escrito, salvo exceções como as reparações urgentes (Código Civil, art. 1074.º, n.os 2 e 3, e art. 1036.º). Num prédio, uma obra que mude a linha arquitetónica ou o arranjo estético, como pode acontecer com uma unidade exterior na fachada, precisa de autorização da assembleia por dois terços do valor do prédio (art. 1422.º, n.º 3).
2. **Que divisões, e quantas horas por dia?** Com poucas, um equipamento caro pode nunca se pagar; com muitas, o aparelho barato sai caro.
3. **A casa perde muito calor?** Frestas, janelas, cobertura, humidade. Se sim, começa por aí.
4. **Que emissores já existem?** Radiadores a água, piso, condutas ou nada. Sem circuito de água, uma bomba ar-água obriga a fazê-lo.
5. **Há gás natural, GPL de garrafa ou canalizado, ou nada?** E o que mais usa gás: água quente, fogão?
6. **Também quer arrefecer no verão?** Um ar condicionado reversível faz as duas coisas.
7. **Quem vive lá?** Idosos, bebés, doentes ou alguém que não consegue desligar um aparelho sozinho.
8. **Potência contratada e estado da instalação elétrica.** Vários aquecedores juntos passam depressa o limite.

## A ideia que resolve quase tudo

- **Resistência elétrica**: 1 kWh de eletricidade dá 1 kWh de calor. Vale para óleo, convetor, cerâmico, termoventilador, infravermelhos, acumulador e piso elétrico. Muda como, onde e a que velocidade o calor chega, não a quantidade.
- **Bomba de calor**: vai buscar a maior parte do calor ao ar ou ao solo e entrega cerca de 3 kWh por cada kWh elétrico. **Um ar condicionado que aquece é uma bomba de calor ar-ar.** A ar-água aquece água para radiadores, piso ou torneiras.
- **Combustão** (gás, lenha, pellets): dá menos de 1 kWh útil por kWh de combustível, porque parte sai pela chaminé. Um rendimento acima de 100 % numa caldeira de condensação vem de o medir em poder calorífico inferior (PCI).
- **Chão radiante, radiadores e ventiloconvetores são emissores, não fontes de calor.** Um piso com resistência rende 1; com bomba de calor, rende o que ela render, e ajuda-a por pedir água menos quente. Perante "chão radiante ou ar condicionado?", pergunta que fonte aquece o piso.

COP é o rendimento num instante; SCOP é o da estação, calculado a partir de ensaios (EN 14825); SPF é o medido numa casa ao longo do ano.

## Quadro de comparação

Rendimento = kWh de calor por kWh de energia comprada. Só os valores com país e ano foram medidos em casas.

| Solução | Rendimento | Faz sentido quando | Limites |
|---|---|---|---|
| Aquecedor elétrico (óleo, convetor, cerâmico, infravermelhos) | 1, por física | Uma divisão, poucas horas, sem obra, casa arrendada | O menor rendimento com eletricidade; circuito e extensões |
| Ar condicionado split (ar-ar) | COP sazonal médio 3,00 em 69 mini-splits, médias por zona de 2,41 a 3,40 (EUA, Noroeste, campo de 2012, síntese de 2014); 1,2 a 2,5 na maioria de 19 máquinas de vários tipos em frio severo (EUA, inverno de 2021-22) | Aquecer e arrefecer divisões usadas todos os dias; não há circuito de água | Uma unidade interior por zona; unidade exterior; ruído; não aquece a água das torneiras |
| Ar condicionado portátil de um tubo | 2,04 a aquecer: mínimo legal de ensaio, não medição | Não há como instalar split e o uso é curto | Puxa ar da rua para dentro; ruído na divisão |
| Bomba de calor ar-água | Mediana SPFH4 de 2,78, sistema completo, em 428 bombas ar-fonte (Reino Unido, 2024); SPF médio 3,4, de 2,6 a 4,9, em 49 bombas ar-água avaliadas em 2024 (Alemanha, publicado em 2025) | Casa toda, muitas horas, com radiadores ou piso, ou obra grande | Projeto, espaço, depósito; rende menos com água muito quente |
| Bomba de calor geotérmica | Média 4,3, de 3,6 a 5,4 (Alemanha, publicado em 2025, 16 máquinas) | Obra nova ou terreno livre e muito uso | Furo ou captação: ver `geotermia` |
| Caldeira a gás de condensação | 0,825 mista; 0,80 a 0,85 só aquecimento, em PCS (Reino Unido, publicado em 2009) | Já existe e funciona, com gás natural | Combustível fóssil, chaminé, manutenção |
| Lareira aberta | Mínimo legal em aparelhos novos: 0,30. A ZERO aponta cerca de 0,15, valor teórico [ZERO, 2023] | Ambiente, não aquecimento | Fumo, monóxido de carbono, puxa ar da casa |
| Recuperador ou salamandra a lenha | Mínimo legal em aparelhos novos: 0,65. A ZERO aponta 0,75 a 0,90, sem medição citada [ZERO, 2023] | Lenha seca e barata, uma zona da casa | Partículas, trabalho, limpeza da chaminé |
| Salamandra a pellets | Mínimo legal em aparelhos novos: 0,79 | Quer lenha com automatismo | Precisa de eletricidade; sacos; manutenção |

### O que estes estudos não dizem

- **Reino Unido** (Electrification of Heat, dezembro de 2024): mediana SPFH4 de 2,78 em 428 bombas ar-fonte; o SPFH4 é o sistema completo, com resistências de apoio e circuladores. À parte, na comparação SPFH2 (essencialmente só a máquina) com o SCOP de projeto, 91,9 % ficaram abaixo, com mediana 17,9 % mais baixa: é outra métrica e não necessariamente a mesma amostra. A amostra não representa todas as casas nem todos os modelos.
- **Alemanha** (Fraunhofer ISE, avaliação de 2024 publicada em 2025): SPF médio 3,4, de 2,6 a 4,9, nas 49 bombas ar-água avaliadas; o projeto tinha 77 bombas no total, 61 delas ar-água, em casas de uma a três famílias. Fabricantes participaram no projeto e o tempo foi ameno. A idade do prédio não se relacionou com o rendimento.
- **EUA, Noroeste** (Ecotope/NEEA, relatório de campo de 2012 e síntese de 2014): 95 casas instrumentadas, 69 mini-splits sem condutas com COP sazonal na tabela, média 3,00. Aqueciam antes com resistências, e cerca de 20 % do calor foi para mais conforto, não para poupança. Nas faturas de todo o programa a poupança foi cerca de metade da medida nessas casas, em parte porque muitas também usavam lenha.
- **EUA, frio severo** (Laboratório de Brookhaven, 2023): 19 máquinas de vários tipos, nem todas split; na maioria, entre 1,2 e 2,5. O valor é o do compressor, sem as resistências de apoio. Num estudo paralelo do NREL (2023), só com 12 sistemas centrais **de condutas**, a média foi 2,5, de 1,7 a 3,5: não o apresentes como valor de splits.

### O que se pode dizer para Portugal

- No Reino Unido o COP mediano foi 3,37 com 10 °C na rua e 2,30 com -5 °C. Onde o inverno é mais ameno, é razoável esperar que o clima ajude. **É uma dedução, não uma medição.**
- Puxam ao contrário a máquina mal dimensionada, a água a alta temperatura e o peso da água quente sanitária num inverno curto.
- Para contas, usa 2,5 como hipótese prudente e 3,5 como otimista, e mostra as duas. Se a decisão só se aguenta com 3,5, diz que é frágil. [raciocínio nosso, dentro do que os estudos mediram]

## Quanto custa cada kWh de calor

**Custo do kWh útil = preço do kWh comprado ÷ rendimento.** Para lenha e pellets: preço por kg ÷ (kWh por kg, na ficha do combustível × rendimento).

**Rendimento a partir do qual a bomba de calor ganha = (preço da eletricidade ÷ preço do combustível) × rendimento da caldeira.**

Exemplo sem moeda: a eletricidade custa 2,5 vezes o gás e a caldeira rende 0,85.

- Ponto de equilíbrio: 2,5 × 0,85 = 2,1. Uma bomba com 2,8 fica mais barata por kWh; uma com 1,9, não.
- Um aquecedor elétrico rende 1, por isso perde para o gás.
- Se o gás for mais caro por kWh, a razão desce e a bomba de calor ganha mais facilmente.

Contra um aquecedor elétrico, qualquer rendimento acima de 1 gasta menos: 10 kWh de calor pedem 10 kWh a um aquecedor a óleo e cerca de 3,3 kWh a um ar condicionado com COP 3.

Antes de dar a resposta:

- **Usa o preço por kWh com taxas e impostos.** O termo fixo do gás só conta se o contrato for mesmo cancelado, e isso obriga a resolver também a água quente e o fogão. Conta a subida de potência contratada, se houver.
- **Usa a mesma base.** O kWh da fatura do gás natural é calculado em poder calorífico superior (PCS) [APA, plano ECO.AP], e os rendimentos medidos no Reino Unido também estão em PCS. Se a ficha da caldeira der o rendimento em PCI, multiplica-o por cerca de 0,92 (conta nossa, com os poderes caloríficos desse plano).
- **Junta o investimento.** Poupança anual = calor útil por ano × diferença entre os dois custos. Com poucas horas de uso, pode nunca pagar a máquina.
- **Conta com mais conforto.** Quem passa frio tende a aquecer mais quando o calor fica barato: a fatura desce menos do que a conta diz.
- Tarifa bi-horária e painéis solares mudam o preço do kWh elétrico, não o rendimento.

## Primeiro, perder menos calor

- **Infiltrações primeiro**: calafetar janelas e portas [DGS], tapar a chaminé da lareira que não se usa, fechar estores e cortinas à noite. Serve a um inquilino.
- **Exceção**: não tapes grelhas de ventilação nem vedes por completo uma divisão com aparelho a gás, lareira, salamandra ou braseira.
- **Depois a envolvente**: cobertura, paredes, janelas. O certificado energético traz medidas de melhoria para aquela casa (DL 101-D/2020, art. 20.º, n.º 3, alínea b)), e o dono tem de o entregar, ou dar a informação, a quem compra ou arrenda, antes do contrato (art. 29.º, n.º 1, alínea c)).
- **Isolar antes de comprar a máquina** permite uma máquina mais pequena e, na ar-água, água menos quente. No Reino Unido o COP mediano foi 3,50 com água a 35 °C e 2,38 a 55 °C.

## Que solução para que casa

Pontos de partida a confirmar com a conta acima [raciocínio nosso]. O resto está no quadro.

- **Inquilino, uma divisão, poucas horas**: aquecedor elétrico com termóstato e temporizador, frestas vedadas. Se são várias horas todos os dias, vale a pena propor ao senhorio um split.
- **Moradia com radiadores e caldeira velha**: compara bomba ar-água com caldeira nova. Radiadores bem dimensionados trabalham com temperaturas parecidas com as de um piso (Fraunhofer ISE, 2025). Um indício, que não substitui o cálculo do projetista: num dia frio, baixar a água da caldeira para 50 a 55 °C e ver se a casa aquece (`bombas-de-calor`).
- **Obra grande ou casa nova**: ar-água com emissores de baixa temperatura, e arrefecimento já no projeto.
- **Caldeira a gás boa e recente**: pode não compensar trocar já. Um split na sala tira-lhe horas de uso.

## Ligar sempre ou só quando preciso

- **Aquecedor elétrico, gás ou lenha**: só quando e onde há gente. Uma casa quente perde mais calor.
- **Bomba de calor**: não há resposta única. O uso contínuo pode melhorar o rendimento, mas uma casa quente mais horas perde mais calor. Numa casa na Nova Zelândia, passar de duas horas por dia a uso contínuo baixou o tempo abaixo de 16 °C de 38 % para menos de 4 % sem mais eletricidade; os autores avisam que não se pode generalizar (BRANZ, 2018).
- Sugestão [raciocínio nosso]: temperatura moderada enquanto há gente, uns graus menos de noite, desligado nas ausências longas. Comparar o contador em duas semanas parecidas tira a dúvida.
- **Que temperatura?** A DGS recomenda manter a casa entre 19 e 22 °C no frio, com um termómetro à vista.

## Água quente

- **É outra conta.** Um split não aquece a água. Trocar a caldeira obriga a escolher: bomba de calor com depósito, termoacumulador com bomba de calor, termoacumulador elétrico, esquentador ou solar térmico.
- Um termoacumulador com bomba de calor rendeu entre 1,5 e 2,6 em 13 caves não aquecidas nos EUA (Massachusetts e Rhode Island, relatório de 2016). Outra, abaixo de 10 °C boa parte do ano, usou demasiado a resistência e ficou de fora: **a temperatura do local conta.**
- Na caldeira mista a água quente rende menos do que o aquecimento: cerca de 73 %, estimativa do ensaio britânico de 2009.
- Numa bomba ar-água, a água das torneiras baixa o rendimento do ano. Não aconselhes a baixar a temperatura do depósito: a legionela está na skill `bombas-de-calor`.

## Arrefecer

1. **Não deixar entrar o calor**: estores exteriores fechados nas horas de sol, janelas abertas de noite e de manhã cedo.
2. **Ventoinha.** Não baixa a temperatura, mas arrefece quem está lá. Um modelo para a Austrália (Lancet Planetary Health, 2022), não uma medição, dá menos 76 % de energia de arrefecimento com ventoinha primeiro e ar condicionado só quando ela não chega. Em calor extremo, e com idosos, bebés ou doentes, usa o ar condicionado.
3. **Split**, se o calor é frequente.
4. **Portátil**, só se não houver alternativa.

**Portátil contra split.** O portátil de um tubo usa ar da sala para arrefecer o condensador e deita-o fora; a sala puxa ar de fora para o compensar [LBNL, EUA]. Os mínimos da UE mostram a distância (Regulamento (UE) n.º 206/2012, anexo I, quadro 6: menos de 6 kW e gás com PAG acima de 150; com PAG menor descem 10 %): split com SEER 4,60 e SCOP 3,80, portátil de um tubo com EER 2,60 e COP 2,04. Não os subtraias: SEER e SCOP são sazonais, EER e COP são de um só ponto de ensaio.

**A mesma letra não quer dizer o mesmo.** As escalas da etiqueta são diferentes: um portátil com A só precisa de EER 2,60, um split com A precisa de SEER 5,10 (Regulamento Delegado (UE) n.º 626/2011, anexo II).

## Lenha e pellets

- **Uma lareira aberta aquece quem está em frente** e manda ar interior pela chaminé. Um recuperador no mesmo local rende mais do dobro nos mínimos legais. Em valores típicos antigos [SINTEF/StableWood, 2011]: lareira aberta 10 % a 15 %; insertos e salamandras antigos, 35 % a 50 %.
- Desde 1 de janeiro de 2022 os aparelhos **novos** têm limites da UE (Regulamento (UE) 2015/1185, art. 3.º, n.º 2, e anexo II):

| Aparelho novo | Rendimento sazonal mínimo | Partículas, máximo (13 % O2) | Monóxido de carbono, máximo |
|---|---|---|---|
| Frente aberta, combustível sólido | 30 % | 50 mg/m³ | 2000 mg/m³ |
| Frente fechada, combustível sólido exceto pellets (recuperador, salamandra) | 65 % | 40 mg/m³ | 1500 mg/m³ |
| Frente fechada, pellets | 79 % | 20 mg/m³ | 300 mg/m³ |

Para fogões, o mínimo sazonal é também 65 %.

- O rendimento sazonal regulamentar parte do rendimento do ensaio, tira 10 pontos e acerta outras parcelas (anexo III): não é o rendimento medido em casa nem se compara com o "rendimento" do folheto. A regra não obriga a tirar os aparelhos que já existem.

## Emissões

- **Eletricidade produzida** [APA, edição 2025, dados de 2023, a mais recente na página da APA]: 0,092 kgCO2eq por kWh **produzido** no continente, 0,452 nos Açores e 0,511 na Madeira; média de cinco anos (2019-2023) no continente, 0,156. É emissão direta de combustão nas centrais: não é um fator por kWh consumido ajustado a importações e perdas de rede, nem conta emissões a montante do combustível.
- **Gás**: perto de 0,23 kg por kWh útil com gás natural e 0,26 com GPL, numa caldeira que rende 0,825 em PCS. São contas nossas com os fatores do plano ECO.AP [APA].
- **No continente**, até um aquecedor elétrico emite menos do que o gás, e uma bomba de calor muito menos (cerca de 0,03 por kWh útil com rendimento 2,8).
- **Nos Açores e na Madeira é diferente**: uma resistência emite entre 1,7 e 2,2 vezes o que emite o gás. Uma bomba de calor só fica abaixo se render mais do que cerca de 2; com 2,8 emite 0,16 nos Açores e 0,18 na Madeira.
- São médias anuais de produção. Não contam as perdas da rede nem dizem o que emite uma noite fria de janeiro.
- **O fator do certificado energético não descreve a rede atual.** O Manual SCE, aprovado em 2021 e alterado até 2024, dá 0,144 kgCO2 por kWh de energia primária; multiplicado pelo fator de conversão 2,5, equivale a 0,36 kgCO2 por kWh final: é uma equivalência calculada, não um fator publicado diretamente [SCE]. Não o uses para comparar emissões hoje.

## Segurança

### Monóxido de carbono

- É invisível, não cheira e mata durante o sono. Vem de tudo o que queima gás, lenha ou carvão, e de geradores [DGS].
- **Sinais**: dor de cabeça persistente, tonturas, náuseas, cansaço fora do normal, confusão, sonolência, falta de ar [DGS].
- **O que fazer**: sair já para o exterior com toda a gente, ligar 112 e só voltar quando os profissionais disserem que é seguro [DGS]. Diz isto primeiro.
- **Prevenir**: ventilar a divisão, limpar a chaminé, rever o aparelho, não usar fogareiro a carvão dentro de casa, desligar antes de dormir [DGS].

### Aquecedores elétricos e incêndio

- **Diretamente na tomada da parede, nunca em extensão nem em tomada múltipla**, pelo risco de incêndio [CPSC, agência de segurança de produtos dos EUA]. Se a ficha ou a tomada aquecem, para e chama um eletricista.
- A cerca de 1 metro de cortinas, camas, sofás e papel; nunca ligado sem ninguém ou a dormir [CPSC]. Não secar roupa nele nem sobrecarregar os circuitos [Proteção civil dos Açores].
- Em Portugal, a ANEPC aconselha não sobrecarregar tomadas nem extensões elétricas e evitar o aquecimento durante o sono [ANEPC, aviso 4/DCS/2023]. Não encontrámos proibição legal de extensões com aquecedores: o «nunca em extensão» é recomendação, não lei.

## Confusões a corrigir

- **"O ar condicionado gasta muito."** Gasta menos do que qualquer aquecedor elétrico para o mesmo calor, cerca de um terço com COP 3.
- **"O aquecedor a óleo gasta menos do que o convetor."** Os dois dão 1 por 1. Muda a rapidez.
- **"O infravermelho poupa metade."** Dá o mesmo kWh de calor por kWh. Aquece bem quem está perto e à vista do painel. A revisão feita para o governo britânico (2025) concluiu que faltam dados fiáveis em casas reais, e conta que uma associação de habitação social retirou centenas de sistemas antes do tempo.
- **"Este aquecedor elétrico tem só 45 % de eficiência, é mau."** O rendimento sazonal da UE divide a eletricidade por um coeficiente de energia primária de 1,9 (Regulamento (UE) 2024/1103, aplicável desde 1 de julho de 2025). O mínimo de um aquecedor portátil é 44,7 %. Em casa continua a dar 1 kWh de calor por kWh.
- **"A bomba de calor não funciona com frio, ou só com piso radiante."** Funciona com frio, com menos rendimento, e com radiadores de tamanho suficiente.
- **"O SCOP da etiqueta é o que vou ter."** É um cálculo com ensaios e um clima de referência. Desconta.

## Fontes

Verificadas a 2026-12-24.

### Legislação

- Regulamento (UE) 2015/1185, aquecedores de ambiente local a combustível sólido: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32015R1185
- Regulamento (UE) 2024/1103, aquecedores de ambiente local (elétricos, gás e líquidos): https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32024R1103
- Regulamento (UE) n.º 206/2012, conceção ecológica de aparelhos de ar condicionado: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32012R0206
- Regulamento Delegado (UE) n.º 626/2011, etiqueta dos aparelhos de ar condicionado: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32011R0626
- Código Civil (Decreto-Lei n.º 47344), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1966-34509075
- Decreto-Lei n.º 101-D/2020, de 7 de dezembro, consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2020-150571263

### Normas e standards

- EN 14825:2022, ensaio em carga parcial e cálculo do SCOP e do SEER; não abrange os aparelhos de um ou dois tubos (só o âmbito foi lido): https://genorma.com/en/standards/en-14825-2022

### Outras fontes

- [APA] Fator de emissão da eletricidade, edição 2025: https://apambiente.pt/sites/default/files/_Clima/Inventarios/20250808/fe_gee_eletricidade_2025_final_apc.pdf
- [APA] Plano ECO.AP 2030, fatores dos combustíveis e PCS do gás natural: https://apambiente.pt/sites/default/files/_A_APA/Informacao_institucional/Programa%20ECO.AO%202030/ped_eco.ap2030_25-27_apa.pdf
- [SCE] Manual SCE, aprovado em 2021 e alterado até 2024: https://www.sce.pt/wp-content/uploads/2024/02/Manual-SCE-05022023.pdf
- [DGS] Frio, recomendações gerais: https://www.dgs.pt/saude-ambiental/areas-de-intervencao/frio/recomendacoes-gerais.aspx
- [DGS] Tempo frio e seco, recomendações: https://www.dgs.pt/em-destaque/continuacao-de-tempo-frio-e-seco-e-descida-das-temperaturas-do-ar.aspx
- [DGS] Tempestade Kristin, com o monóxido de carbono: https://www.dgs.pt/em-destaque/tempestade-kristin-cuidados-essenciais-e-comportamentos-seguros.aspx
- [Proteção civil dos Açores] Medidas gerais de autoproteção: https://www.prociv.azores.gov.pt/fotos/paginas/141677253027.pdf
- [CPSC, EUA] Reducing Fire Hazards for Portable Electric Heaters: https://www.cpsc.gov/s3fs-public/heaters.pdf
- [ANEPC, aviso 4/DCS/2023] Aviso à população de 22-02-2023 (não sobrecarregar tomadas nem extensões; evitar aquecimento durante o sono): https://prociv.gov.pt/media/ujgbfvng/aviso4dcs2023-20230222.pdf
- [ZERO] Viabilidade da descarbonização dos edifícios residenciais (2023): https://zero.ong/wp-content/uploads/2023/08/Estudo-Viabilidade-da-descarbonizacao-dos-edificios-residenciais.pdf
- Energy Systems Catapult, Electrification of Heat, análise do desempenho (Reino Unido, 2024): https://esc-production-2021.s3.eu-west-2.amazonaws.com/wp-content/uploads/2024/12/18093557/EoH-Heat-Pump-Performance-Data-Analysis-Report.pdf
- Fraunhofer ISE, bombas de calor em edifícios existentes (Alemanha, 2025): https://www.ise.fraunhofer.de/en/press-media/press-releases/2025/fraunhofer-ise-research-project-completed-heat-pumps-provide-climate-friendly-heating-in-existing-buildings.html
- NEEA/Ecotope, Ductless Heat Pump, relatório de campo (EUA, 2012): https://ecotope-publications-database.ecotope.com/2012_003_DHPImpact&Process.pdf
- NEEA/Ecotope, Ductless Heat Pump, síntese final (EUA, 2014): https://ecotopewebstorage.s3.amazonaws.com/2014_003_1_DHPFinalSummary.pdf
- Laboratório de Brookhaven, bombas de calor em climas muito frios, vários tipos (EUA, 2023): https://www.osti.gov/servlets/purl/2000471
- NREL, bombas de calor em climas muito frios, 12 sistemas com condutas (EUA, 2023): https://heatpumpdata.energy.gov/system/files/files/cchp-2024-09/Winkler%20Ramaraj%20-%202023%20-%20Field%20Validation%20of%20Air-Source%20Heat%20Pumps%20for%20Cold%20Climates.pdf
- [SINTEF/StableWood, 2011] Rendimentos típicos de lareiras, insertos e salamandras: https://www.sintef.no/globalassets/project/stablewood/stablewood_newsletter_2_2011_web.pdf
- Building America, termoacumuladores com bomba de calor no Nordeste (EUA, 2016): https://www.osti.gov/servlets/purl/1239736
- [LBNL] Aparelhos portáteis medidos em casas (EUA): https://www.osti.gov/servlets/purl/1166989
- GASTEC, caldeiras de condensação medidas em casas (Reino Unido, 2009): https://assets.publishing.service.gov.uk/media/5a75149be5274a3cb28697f7/In-situ_monitoring_of_condensing_boilers_final_report.pdf
- Leeds Sustainability Institute, aquecimento por infravermelhos (Reino Unido, 2025): https://assets.publishing.service.gov.uk/media/69ca4fd8b66990e31f67e8f1/ir-heating-report.pdf
- BRANZ SR414, uso contínuo e intermitente (Nova Zelândia, 2018): https://d39d3mj7qio96p.cloudfront.net/media/documents/SR414_Heat_pump_performance.pdf
- Malik e outros, ventoinhas e ar condicionado, Lancet Planetary Health (Austrália, 2022): https://researchmgt.monash.edu/ws/portalfiles/portal/407748460/381823091_oa.pdf
