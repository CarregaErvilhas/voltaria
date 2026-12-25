---
name: instalar-paineis
description: "Explica a execução de uma instalação de painéis solares fotovoltaicos em Portugal: quem a pode instalar, que papéis o técnico entrega, kit de varanda ligado à tomada, lado DC (cabos, conectores, corte, tensão a frio), diferencial do inversor, descarregadores e terra da estrutura, ensaios e documentação, incêndio e bombeiros, vento e lastro, telhado de fibrocimento com amianto e trabalho em altura. Usa quando o utilizador pergunta se pode instalar os painéis sozinho, o que pedir ou verificar ao instalador, que diferencial ou cabo levam, se há regra portuguesa para painéis nas RTIEBT ou no regulamento de incêndio, ou se os painéis pegam fogo."
---

# Instalar painéis solares

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Diz sempre de onde vem a regra.** Há três níveis: lei e regulamentos portugueses (obrigam); normas EN e IEC (não são lei portuguesa por si, mas são a referência técnica, e o DL 15/2022 manda certificar os equipamentos por elas); guias de outros países (só boa prática).
- **Não dês a um particular instruções de trabalho em tensão.** Um painel com luz tem tensão, mesmo com o disjuntor desligado. A um particular não expliques como abrir, cravar ou trocar conectores, medir séries, mexer na caixa DC ou trabalhar em cima de uma cobertura, mesmo que a lei o dispense de instalador. Explica o que pedir, o que ver a partir do chão e que documentos guardar.
- **Não confirmes que uma instalação concreta está conforme.** É do técnico responsável, da entidade instaladora (EI) ou da entidade inspetora (EIIEL).
- Registo, comunicação prévia, injeção, venda de excedente e regras próprias dos Açores e da Madeira: usa `licenciamento-de-paineis`. Escolha de painel e inversor, dimensionamento, sombras: `paineis-solares`. Baterias: `bateria-em-casa` e `seguranca-de-baterias`. Circuito do carro: `instalacao-eletrica`.

## O que perguntar primeiro

1. **Quem pergunta:** eletricista, dono da obra ou particular. Muda o que podes explicar.
2. **Potência de saída do inversor**, em W ou kW (não a soma dos painéis), e se é um kit de ligar à tomada ou uma instalação fixa. É essa potência que conta no solar (DL 15/2022, art. 3.º, alínea fff)).
3. **Onde assenta:** telhado inclinado, terraço, varanda, chão, e se é parte comum de um prédio.
4. **De que é a cobertura e de que ano.** Fibrocimento antigo pode ter amianto e muda tudo.

## Quem pode instalar

São duas perguntas diferentes (DL 15/2022, na redação do DL 130/2026, em vigor desde 28-08-2026). O quadro é do continente; a Madeira tem limiares próprios e não tem a exceção dos 1,5 kW, e nos Açores os escalões estão por confirmar (ver `licenciamento-de-paineis`).

- **Controlo prévio** (art. 11.º): tenho de comunicar ou registar?
- **Quem executa** (art. 84.º): preciso de um técnico habilitado?

| Potência do inversor | Controlo prévio (art. 11.º) | Quem instala (art. 84.º) |
|---|---|---|
| Até 800 W, sem injetar na rede | Isento (n.º 5, alínea a)) | O artigo não obriga a EI nem a técnico |
| Até 800 W, mas a injetar | Comunicação prévia (n.º 4, alínea a)) | O artigo não obriga a EI nem a técnico |
| Acima de 800 W e abaixo de 1,5 kW, equipamento certificado que não careça de instalação | Comunicação prévia | Dispensa EI e técnico para instalar (n.º 2) |
| Acima de 800 W, nos outros casos | Comunicação prévia até 30 kW; registo acima disso, até 1 MW | EI ou técnico responsável, obrigatório (n.º 1) |

- **A exceção de 1,5 kW não é uma isenção de comunicação.** Dispensa o instalador, não o controlo prévio.
- **E a comunicação prévia traz de volta um técnico.** A entrada em funcionamento é registada na plataforma da DGEG com um termo de responsabilidade de técnico habilitado, que atesta que a instalação cumpre as normas (art. 59.º, n.º 4). O artigo não ressalva os kits, nem os de 801 a 1499 W nem os de até 800 W que injetam. Se a DGEG o exige na prática a estes kits está por confirmar: manda perguntar antes de comprar.
- **Obra na instalação elétrica fixa da casa** (circuito novo, mexer no quadro) é de EI ou técnico responsável, com ou sem projeto (DL 96/2017, art. 7.º, n.os 1 e 2). O artigo não abre exceção para obras pequenas, por isso vale também para painéis até 800 W. A lei não define "equipamentos que não careçam de instalação"; a nossa leitura é que um kit que obrigue a essa obra não cabe na exceção.
- Uma **EI** é uma empresa de construção habilitada; um **técnico responsável a título individual** pode assumir instalações em baixa tensão até 41,4 kVA, com seguro de responsabilidade civil (Lei n.º 14/2015, art. 4.º, n.os 1 a 3).
- O instalador responde por os equipamentos estarem certificados e por a instalação estar isenta, comunicada, registada ou licenciada (art. 84.º, n.os 3 e 4). A EI declara na plataforma o que instalou (n.º 6).
- **Num prédio, em parte comum que não é de uso exclusivo:** comunicação à administração do condomínio com 60 dias de antecedência; oposição em 20 dias e só pelos motivos da lei (linha arquitetónica, restrição desproporcionada dos outros, acesso a equipamentos, segurança); sem resposta, a comunicação serve de título (art. 85.º, n.os 2, 4 e 6). Desde 01-07-2026 há uma dúvida com o Código Civil sobre levar o assunto a votos: ver `licenciamento-de-paineis`.

## Kit ligado à tomada

- **Não encontrámos posição oficial da DGEG nem da E-REDES** (procurado em 12-2026) sobre ligar um microinversor a uma tomada doméstica: nem autorização, nem proibição, nem requisitos de circuito. Diz isto assim; não inventes uma regra.
- Aplicam-se o quadro acima, as regras das RTIEBT para geradores em paralelo com a rede (secção 551.7, abaixo) e a certificação do produto. O folheto da E-REDES ainda fala em 700 W: é de 2024, anterior ao limiar atual.
- **Referência estrangeira:** a Alemanha tem desde 12-2025 uma norma de produto para estes kits, a DIN VDE V 0126-95: inversor até 800 VA e, com ficha doméstica, no máximo 960 Wp de painéis. A ligação à tomada doméstica só é aceite com proteções definidas, por exemplo ficha modificada, corte interno ou separação galvânica no inversor. Kits com bateria ficam de fora [VDE/DKE]. **Não vale em Portugal**, mas serve para perguntar ao vendedor se o produto a cumpre.
- **O perigo da ficha:** ao sair da tomada, os pinos não podem ficar com tensão. É o que as proteções alemãs resolvem, e um guia britânico de 2006 proibia mesmo ligar um inversor por uma ficha cujos contactos, expostos, possam ter tensão [BRE, guia]. Se o vendedor não provar como o produto o evita, desaconselha.
- **Conselho nosso, não lei:** um eletricista vê o circuito e o diferencial antes. Um só kit, tomada fixa com terra e em bom estado, sem extensões nem tomadas múltiplas, e nunca a tomada do carro, que tem circuito dedicado (`instalacao-eletrica`). A corrente do kit soma-se à da rede dentro do circuito, e o disjuntor do quadro só vê a da rede: os cabos podem aquecer sem ele disparar.
- Os conectores de fábrica do kit não se cortam nem se trocam. Se não encaixam como diz o manual, é caso para um técnico.
- Numa varanda ou fachada, um painel que cai pode matar: a fixação tem de ser a do fabricante, própria para vento. Se obriga a trabalhar debruçado, em escada ou no telhado, não é para o próprio fazer.

## Que regras portuguesas existem

- **As RTIEBT não têm secção para fotovoltaico.** No texto consolidado da Portaria n.º 949-A/2006 não há secção 712. A "secção 712" de que se fala é a da norma internacional (IEC 60364-7-712) e do documento europeu HD 60364-7-712.
- O que se aplica é a **secção 551**, que inclui as células fotovoltaicas nos geradores (551.1.2, alínea c)):
  - proteção que desligue o gerador se a rede falhar ou se a tensão ou a frequência saírem dos limites, acordada com o distribuidor (551.7.2), e que não o deixe ligar nessas condições (551.7.3). O RTQ dispensa uma proteção de interligação à parte até 250 kW, se o inversor trouxer as proteções exigidas para a lista da DGEG (3.1);
  - meio de separação da rede sempre acessível ao pessoal do distribuidor (551.7.4).
- E as regras gerais: todos os circuitos têm de poder ser seccionados nos condutores ativos (462.1), e um quadro alimentado por mais de uma fonte leva **placa de aviso**, salvo se um encravamento cortar todas antes de se chegar às partes ativas (462.3).
- **Regulamentos da DGEG:** valem o Regulamento Técnico e de Qualidade (RTQ) e o de Inspeção e Certificação (RIC), do Despacho n.º 4/2020. O Despacho n.º 5825/2026 mandou aprovar os substitutos em 180 dias; não os encontrámos publicados. Verifica se já saíram.
- **Do RTQ:** a potência da UPAC não pode passar a potência certificada da instalação de consumo (3.1.1); quem declara não injetar tem de ter um dispositivo que o impeça (3.1); os certificados devem referir os requisitos de ligação à rede (Regulamento (UE) 2016/631) e, no fotovoltaico, a IEC 62109-1 (4).
- **Contador da produção total** quando há ligação à rede e mais de 4 kW (DL 15/2022, art. 95.º, n.º 1). Numa inspeção, a sua falta, ou a do limitador de injeção declarado, é deficiência grave (RIC, anexo I).
- **Certificação dos equipamentos:** por organismo acreditado, segundo normas europeias e, na falta delas, internacionais (art. 96.º, n.os 2 a 4). A marcação CE sozinha não é isso.
- As listas de inversores no sítio da DGEG foram feitas para regimes anteriores ao DL 15/2022 [DGEG, bolsa de equipamentos]. Não estar na lista não prova que o inversor não serve: pede os certificados.
- **Prédios:** ligar a UPAC à coluna ou à instalação coletiva exige que esta esteja legal, e qualquer alteração na entrada ou na coluna precisa de declaração de inspeção de uma EIIEL (Despacho DGEG n.º 15/2022, art. 4.º).

## Lado DC

**Esta secção é para falar com o técnico ou perceber o orçamento, não para um particular executar.** Sem regra portuguesa própria, a referência é a IEC 60364-7-712 (edição de 2025) e a IEC 62548-1, que não lemos na íntegra: o projetista deve dizer que edição usou.

- **Tensão em vazio a frio.** A tensão de um painel sobe quando a temperatura desce, por isso a série dimensiona-se para a manhã mais fria do local e não para os 25 °C da ficha. Conta: `Voc × [1 + β × (Tmin − 25)] × n.º de painéis em série`, com o β da Voc na ficha do módulo, negativo e em fração por °C (−0,30 %/°C é −0,003). Exemplo: a −5 °C dá mais 9 %. O resultado não pode passar a tensão máxima do inversor, dos módulos, dos conectores, do cabo e do corte. A temperatura mínima e a margem são decisão do projetista. Desconfia de fatores fixos: não cobrem todos os módulos [BRE, guia].
- **Cabo solar.** Cabo da EN 50618 (tipo comercial H1Z2Z2-K): unifilar, isolado e com bainha, para 1,5 kV DC e uso com equipamento de classe II. Longe de arestas e de água parada, e preso à estrutura.
- **Conectores: macho e fêmea do mesmo fabricante e do mesmo tipo.** "Compatível" não chega: em ensaios de envelhecimento, alguns pares de marcas diferentes tiveram resistência de contacto muito maior, o que aquece e pode acabar em arco [TÜV Rheinland/Fraunhofer ISE, guia 2015]. O guia francês de instalação pede o mesmo [photovoltaique.info]. O técnico crava com a ferramenta do fabricante, nunca com alicate, e encaixa até ao fim. Norma de produto: IEC 62852.
- **Nunca abrir um conector em carga.** Um arco DC não se apaga sozinho como em AC, porque a corrente não passa por zero.
- **Corte DC** no inversor ou junto dele, em aparelho que o fabricante declare para DC fotovoltaico, à tensão e à corrente reais da instalação. Um corte desenhado para AC não serve. No exterior, entradas de cabo por baixo e um cabo por bucim: a água que entra por cima é uma causa repetida de fogo [BRE, 2018].
- **Etiquetas** nas caixas e no corte: tem tensão enquanto houver luz, mesmo com o corte aberto.
- **Polaridade:** medida em cada série antes de ligar. Séries em paralelo só com a mesma polaridade e tensão semelhante. Com várias em paralelo, o projeto diz se são precisos fusíveis.
- **Microinversores** trabalham abaixo de 120 V DC, mas isso não os torna seguros ao toque: só conta como tensão reduzida de segurança se tiverem separação galvânica entre DC e AC, e a regra dos conectores é a mesma [photovoltaique.info].
- **Deteção de arco no inversor:** corta a corrente DC quando deteta a falha, para evitar o fogo [Fraunhofer ISE]. Não encontrámos obrigação em Portugal.

## Lado AC: diferencial, descarregadores e terra

- **Diferencial: o que manda em Portugal.** As RTIEBT não falam do tipo B para painéis. Mandam que as correntes contínuas de um equipamento a jusante, em caso de defeito, não perturbem o diferencial nem comprometam a segurança (531.2.1.4), e que as componentes contínuas do conversor não perturbem as proteções (551.4.3.2). Quem diz que diferencial cumpre isto é o **fabricante do inversor**, por escrito, no manual ou na declaração. O técnico escolhe a partir daí.
- **Sem essa declaração, não digas que um tipo A chega.** A corrente contínua pode cegar o diferencial, que deixa de disparar quando devia [IET]. Como referência estrangeira, a norma britânica BS 7671 pede tipo B, salvo se houver separação simples entre AC e DC ou o fabricante do inversor o dispensar [IET]. Não é regra portuguesa.
- Não confundas com o carro: as regras do diferencial da wallbox estão em `instalacao-eletrica` e não servem para o inversor.
- O diferencial e os disjuntores-diferenciais do circuito do inversor têm de aceitar energia nos **dois sentidos**; se têm bornes marcados "linha" e "carga" ou setas, não servem sem confirmação do fabricante [IET].
- **Circuito próprio** para o inversor, protegido no quadro: boa prática [BRE, guia].
- **Descarregadores de sobretensões, lado AC:** a secção 443 não os exige sempre. Com alimentação subterrânea não são exigidos na origem (443.2.1); com linha aérea depende das condições de trovoada e pode ser obrigatório (443.2.3 e 443.2.4). Se houver, ligações curtas, de preferência até 0,5 m no total (534.2.10), e condutor à terra de 4 mm² ou mais, 10 mm² em edifício com para-raios (534.2.11).
- **Lado DC:** as RTIEBT não falam dele. Decide-se por avaliação de risco no projeto; o inversor pode trazer proteção, mas confirma-se, não se supõe [MCS].
- **Terra da estrutura:** nenhuma regra portuguesa específica encontrada. A boa prática é ligar estrutura e caixilhos à ligação equipotencial, também com microinversores, salvo tensão reduzida de segurança [photovoltaique.info]. Em edifício com para-raios, consultar quem o instalou antes de ligar ou afastar a estrutura.

## Ensaios e papéis a exigir

- **Obrigatório em Portugal:** acabada a obra, a EI ou o técnico faz os ensaios e verificações e emite a declaração de conformidade da execução (EI) ou o termo de responsabilidade e a ficha de execução (técnico), e entrega logo o código de acesso ou o termo a quem explora a instalação, em regra o titular do contrato de eletricidade (DL 96/2017, arts. 2.º, alínea c), e 7.º, n.os 3 a 5).
- **Projeto elétrico:** obrigatório, entre outros casos, em imóveis alimentados em baixa tensão com mais de 10,35 kVA a alimentar pela rede (DL 96/2017, art. 5.º, n.º 1, alínea f)). É a potência alimentada pela rede, não a dos painéis.
- **Inspeção:** acima de 30 kW (registo), por EIIEL depois da obra e a seguir de **oito em oito anos** (DL 15/2022, art. 57.º, n.os 2 e 8). Na comunicação prévia a lei pede o termo de responsabilidade (art. 59.º, n.º 4), não uma inspeção; na Madeira há inspeção acima de 6,9 kVA (ver `licenciamento-de-paineis`).
- **Referência internacional:** a IEC 62446-1 define a documentação a entregar, os ensaios de entrada em serviço e a inspeção. Não é obrigatória por lei, mas podes pô-la no contrato. Pede:
  - esquema, planta com a posição das séries e dos cortes, fichas e números de série;
  - por série: polaridade, tensão em vazio, corrente, resistência de isolamento;
  - continuidade da terra, parametrização de rede do inversor, fotografias do que fica escondido;
  - certificados, garantias (também a da impermeabilização) e instruções de paragem.
- **Seguro** de responsabilidade civil para o que está sujeito a comunicação prévia, registo ou licença (DL 15/2022, art. 98.º, n.º 1). O titular participa acidentes em três dias (art. 99.º, n.º 1).
- **Manutenção:** do chão, o dono vê painéis partidos ou soltos e cabos pendurados. Conectores, caixas e termografia são do técnico. Os cortes DC que nunca se manobram degradam-se e podem aquecer: o guia alemão recomenda que sejam vistos e manobrados todos os anos, **sem corrente** [TÜV Rheinland/Fraunhofer ISE]. É para pôr no contrato de manutenção, não para o dono fazer.

## Incêndio

**O que os estudos medem.** Nenhum é português.

- **Alemanha, até janeiro de 2013:** cerca de 210 casos de fogo ou sobreaquecimento com origem no sistema, para 1,3 milhões de sistemas; em 12 o edifício ardeu por completo. Não é um registo completo [TÜV Rheinland/Fraunhofer ISE, 2015]. Outra publicação dá 0,006 % dos sistemas como causa de um fogo com dano grande [Fraunhofer ISE].
- **Reino Unido, até 2018:** 80 incidentes investigados, 58 com origem no sistema. O corte DC foi a peça mais vezes implicada, seguido dos conectores; a causa provável só se achou em cerca de metade, e aí foi na maior parte das vezes má instalação. Os próprios autores pedem cautela com estes números [BRE, 2018].
- **Reino Unido, Itália, Suécia e Eslovénia (2026):** fogos por GW e por ano: Reino Unido 2 a 4, Itália 5 a 13, Suécia 7 a 19 e Eslovénia 35 a 40. A Eslovénia e a Suécia registam de forma mais larga, contando também componentes, cabos e inversores; são incidentes ligados ao fotovoltaico, nem sempre com origem provada nele. Na Suécia, cabos e conectores DC foram a origem mais comum [*Fire Safety Journal*, 2026, resumo; imprensa].
- Em resumo: raro, e muitas vezes ligado a conectores e cortes DC mal feitos. Os painéis **integrados na cobertura** pesam mais nos danos ao edifício, porque falta a telha entre o calor e a madeira [TÜV Rheinland/Fraunhofer ISE].

**A regra portuguesa.** O regulamento técnico de incêndio (RT-SCIE, Portaria n.º 1532/2008, com a alteração de 2020) **não menciona fotovoltaico**. A lista de notas técnicas da ANEPC (NT 01 a 29, consultada a 25-12-2026) não tem nenhuma sobre fotovoltaico nem sobre baterias [ANEPC, notas técnicas]. Aplicam-se as regras gerais das coberturas (art. 10.º):

- acesso à cobertura, exceto em edifícios com um só piso acima da entrada e em moradias unifamiliares (n.º 1);
- acima de 28 m de altura, terraço acessível, em que as instalações técnicas não ocupam mais de 50 % da área útil (n.os 2 e 3);
- reação ao fogo do revestimento: nas coberturas inclinadas, C-s2, d0 no mínimo (n.º 12).

**Bombeiros e proprietário.** Desligar o quadro ou o inversor não tira a tensão aos cabos entre os painéis e o corte. Ao ligar 112, dizer logo que há painéis, e bateria se houver. Ajuda ter no quadro um aviso e uma planta com o traçado DC e os cortes. Não tocar em painéis nem cabos danificados, mesmo depois do fogo. As distâncias de extinção com água que circulam em guias estrangeiros são para bombeiros treinados: não as dês ao dono da casa.

## Telhado, vento e lastro

- **A estrutura do edifício é a primeira verificação.** Painéis e lastro são carga permanente, e o vento puxa para cima. Os projetos de estruturas de edifícios seguem os Eurocódigos, incluindo vento (NP EN 1991-1-4) e sismo (NP EN 1998-1) (Despacho Normativo n.º 21/2019, art. 2.º e anexo I; o LNEC pode atualizar a lista por aviso).
- **Chamar um engenheiro de estruturas** quando há lastro, telhado deformado ou alterado, estrutura fora do comum ou qualquer dúvida [MCS]; também em zona exposta ou prédio alto.
- **Lastro não se escolhe "a olho".** Pede o cálculo ao levantamento, ao deslizamento e à carga na laje, para aquele local e altura. Referência estrangeira: o esquema britânico usa um atrito de 0,3 se não houver ensaio e exige camada compatível com a impermeabilização [MCS, MIS 3002].
- **Bordos:** o vento é pior junto às beiras e cantos. O mesmo esquema pede 400 mm livres em telhados de habitação, salvo fixação reforçada. Não encontrámos distância fixa na lei portuguesa.
- **Água:** ganchos que não apoiem na telha, atravessamentos selados, garantia da impermeabilização confirmada por escrito antes de furar.

## Amianto

- **Fibrocimento antigo: não furar, cortar, lavar à pressão nem pisar antes de saber se tem amianto.** Na dúvida, aplica-se a lei do amianto (DL 266/2007, art. 10.º-A, n.º 7).
- Mudou em 2026: o DL 109/2026, em vigor desde 01-06-2026, baixou o limite de exposição dos trabalhadores para **0,01 fibras/cm³** (era 0,1; art. 4.º) e pôs a identificação do material a cargo do empregador ou, em obra abrangida pelo DL 273/2003, do **dono da obra**, antes de começar (art. 10.º-A).
- Trabalhos com possível exposição são notificados à ACT com 30 dias de antecedência (art. 3.º). Remover exige plano de trabalhos e autorização da ACT, também pedida 30 dias antes (arts. 11.º e 24.º). Há dispensa só para uma lista curta de trabalhos com exposição esporádica e fraca, e se a avaliação de riscos mostrar claramente que o limite não é passado (art. 23.º); não contes com ela para aparafusar painéis. A lei abrange também trabalhadores independentes (art. 1.º, n.º 3).
- **Pôr painéis por cima:** não encontrámos proibição expressa na lei portuguesa. O instituto de segurança laboral da Galiza conclui que em geral não se pode fazer e que o certo é retirar primeiro, porque montar e manter os painéis obriga a andar sobre as placas, que podem partir e libertar fibras, e depois é mais difícil removê-las [ISSGA, 2023]. Aconselha o mesmo: substituir a cobertura antes.

## Trabalho em altura

- Para empregadores é lei: proteção coletiva antes da individual (DL 50/2005, art. 36.º, n.º 2), escada como posto de trabalho só quando não se justifica meio mais seguro (n.º 7), nada com tempo que ponha em risco (n.º 8), dispositivos contra quedas quando a avaliação de riscos o exija (art. 37.º, n.º 2).
- Claraboias, chapa translúcida e fibrocimento partem com o peso de uma pessoa: tratar qualquer cobertura como frágil até prova em contrário [HSE].
- Instalar painéis pede andaime ou equivalente, porque não é trabalho de curta duração [HSENI]. **Ao particular que quer subir sozinho, diz que não o faça**, mesmo num kit que a lei deixa montar sem instalador.

## Confusões a corrigir

- **"A secção 712 das RTIEBT obriga a..."** Não existe nas RTIEBT publicadas. É norma internacional.
- **"Até 1,5 kW é livre."** Só dispensa o instalador, e só para equipamento certificado que não careça de instalação. Acima de 800 W há comunicação prévia.
- **"Desliguei o disjuntor, já não há tensão."** No lado DC há, enquanto houver luz.
- **"Com a rede em baixo, os painéis alimentam a casa."** Um inversor ligado à rede desliga-se (551.7.2). Só continua com uma função de reserva própria, separada da rede: ver `bateria-em-casa`.
- **"Até 800 W posso fazer tudo eu."** O art. 84.º não obriga a técnico para o kit, mas a obra no quadro ou num circuito obriga, e o telhado continua a ser perigoso.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, versão consolidada com o DL 130/2026 (arts. 3.º, 11.º, 57.º, 59.º, 84.º, 85.º, 95.º a 99.º): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Lei n.º 14/2015, versão consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2015-74088679
- Decreto-Lei n.º 96/2017, versão consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2017-107989053
- RTIEBT, Portaria n.º 949-A/2006, versão consolidada, sem valor legal (secções 443, 462, 531, 534 e 551): https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2006-70055500
- Despacho n.º 5825/2026 (novos regulamentos do autoconsumo): https://diariodarepublica.pt/dr/detalhe/despacho/5825-2026-1110001659
- Despacho DGEG n.º 4/2020 (RIC e RTQ): https://www.dgeg.gov.pt/media/augmvfve/2020_despacho_4_ric_rtq-e-anexo.pdf
- Despacho DGEG n.º 15/2022 (UPAC em instalações coletivas): https://www.dgeg.gov.pt/media/tf0nb0b2/20220602-despacho15_colunamontante-upac.pdf
- RT-SCIE, Portaria n.º 1532/2008, versão consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2008-135056016
- Decreto-Lei n.º 266/2007 (amianto), versão consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2007-977485286
- Decreto-Lei n.º 109/2026, de 29 de maio: https://data.dre.pt/eli/dec-lei/109/2026/05/29/p/dre/pt/html
- Decreto-Lei n.º 50/2005 (equipamentos de trabalho, altura): https://data.dre.pt/eli/dec-lei/50/2005/02/25/p/dre/pt/html
- Despacho Normativo n.º 21/2019 (Eurocódigos), cópia da página do Diário da República: https://www.dec.fct.unl.pt/sites/www.dec.fct.unl.pt/files/documentos/despacho_normativo_21_2019.pdf

### Normas e standards

Lidos o âmbito e o título, não o texto pago:

- IEC 60364-7-712:2025 (instalações fotovoltaicas em baixa tensão): https://webstore.iec.ch/en/publication/65748
- IEC 62548-1 (projeto de geradores fotovoltaicos): https://webstore.iec.ch/en/publication/110893
- IEC 62446-1 (documentação, ensaios e inspeção): https://webstore.iec.ch/en/publication/24057
- IEC 62852 (conectores DC): https://webstore.iec.ch/en/publication/7463
- EN 50618 (cabos para fotovoltaico): https://standards.iteh.ai/catalog/standards/clc/00edeb15-bf19-4a72-8ed0-e7a26b25925c/en-50618-2014

### Outras fontes

- [DGEG, bolsa de equipamentos] Inversores para UPAC: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/producao-de-energia-eletrica/producao-descentralizada-autoconsumo-e-upp-mp-mn/autoconsumo-e-cer/4-bolsa-de-equipamentos/
- [E-REDES] Folheto do autoconsumo individual (2024): https://e-redes.pt/sites/eredes/files/2024-07/E-redes_autoconsumoindividual.pdf
- [VDE/DKE] Norma alemã dos kits de tomada (14-11-2025): https://www.vde.com/de/presse/pressemitteilungen/weltweit-erste-produktnorm-fuer-steckersolargeraete
- [TÜV Rheinland/Fraunhofer ISE] Guia de risco de incêndio, 2.ª edição alemã de 2015, tradução inglesa de 2018: https://www.energy.gov/sites/default/files/2018/10/f56/PV%20Fire%20Safety%20Fire%20Guideline_Translation_V04%2020180614_FINAL.pdf
- Fraunhofer ISE, *Recent Facts about Photovoltaics in Germany* (capítulo 27, versão de 08-2026): https://www.ise.fraunhofer.de/content/dam/ise/en/documents/publications/studies/recent-facts-about-photovoltaics-in-germany.pdf
- [BRE, 2018] *Fire and Solar PV Systems: Investigations and Evidence*: https://assets.publishing.service.gov.uk/media/5c90a30840f0b633ff9a3537/Fires_and_solar_PV_systems-Investigations_Evidence_Issue_2.9.pdf
- [BRE, guia] *Photovoltaics in Buildings: Guide to the installation of PV systems*, 2.ª edição (2006): https://files.bregroup.com/solar/Guide_to_the_installation_of_PV_systems_2nd_Edition.pdf
- [*Fire Safety Journal*, 2026] Rus e outros, só o resumo: https://lup.lub.lu.se/record/9c340953-de32-4da2-ad3b-5b776ba76ee5 e síntese [imprensa]: https://www.pv-magazine.com/2026/07/31/study-shows-consequences-of-pv-related-fires-are-generally-limited-in-severity/
- [IET] Diferenciais bidirecionais e tipo B em fotovoltaico (2024): https://electrical.theiet.org/wiring-matters/years/2024/99-march-2024/bidirectional-protective-devices/
- [MCS] MIS 3002, requisitos de instalação no Reino Unido (2025): https://mcscertified.com/wp-content/uploads/2025/01/MIS-3002-2025-V1.0.pdf
- [photovoltaique.info] Regras francesas e guia complementar da Hespul: https://www.photovoltaique.info/fr/realiser-une-installation/regles-conception-mise-en-oeuvre/normes-electriques-applicables-aux-systemes-pv/guide-ute-c-15-712-1/ e https://photovoltaique.info/media/filer_public/40/d2/40d2864e-eac2-478b-8254-44c4451ea517/guide_vfinal.pdf
- [ISSGA, 2023] Placas solares sobre fibrocimento com amianto (Galiza): https://issga.xunta.gal/sites/default/files/grupo_contido/documento/placas_solares.pdf
- [HSE] Superfícies frágeis: https://www.hse.gov.uk/Construction/safetytopics/fragile.htm
- [HSENI] Instalar painéis em segurança: https://hseni.gov.uk/alert/installing-solar-panels-safely
- [ANEPC, notas técnicas] Lista NT 01 a 29, consultada a 25-12-2026: https://prociv.gov.pt/pt/seguranca-contra-incendio/documentacao-tecnica/notas-tecnicas
