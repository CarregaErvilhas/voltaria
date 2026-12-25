---
name: piso-radiante
description: "Piso radiante (chão radiante, pavimento radiante, aquecimento pelo chão) numa casa em Portugal: hidráulico ou elétrico, húmido com betonilha ou a seco, com bomba de calor ou caldeira. Temperaturas da água e do pavimento, que revestimento escolher (cerâmica, madeira, vinílico, alcatifa), isolamento por baixo, altura que rouba numa remodelação, primeiro aquecimento da betonilha, ligar sempre ou só à noite, arrefecer pelo chão sem condensação, regras elétricas do cabo e do tapete, diferencial, e alternativas como ventiloconvetores ou radiadores maiores. Usa quando o utilizador pergunta se compensa piso radiante, se serve para uma segunda casa, se pode ter madeira por cima, se demora a aquecer ou se também arrefece."
---

# Piso radiante

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **O chão é um emissor, não uma fonte de calor.** Antes de falar de consumo, pergunta o que o aquece: bomba de calor, caldeira ou resistência.
- **Hidráulico e elétrico são coisas diferentes.** Muda o consumo, a obra e as regras. Não respondas a "o piso radiante gasta muito?" sem saber qual é.
- **Não inventes cláusulas da EN 1264.** Só lemos o âmbito. Os valores desta skill vêm de quem a cita, com o nome da fonte.
- **As temperaturas máximas do revestimento e da betonilha são as do fabricante.** Se forem mais baixas do que as daqui, mandam essas.
- `[raciocínio nosso]` e `[conta nossa]` marcam o que nenhuma fonte diz diretamente. Diz isso ao utilizador.
- Outras skills: `bombas-de-calor` (máquina, potência, gás, ruído), `aquecer-a-casa` (comparação de soluções e custo por kWh de calor), `tarifas-de-eletricidade` (horas do vazio), `incentivos`.

## O que perguntar primeiro

1. **É obra nova, remodelação total ou uma divisão?** Decide quase tudo: levantar o chão só para isto raramente se justifica.
2. **Vive lá todos os dias?** Uso irregular pede outro sistema.
3. **Que fonte de calor há ou vai haver?**
4. **O que está por baixo?** Terreno, garagem, cave ou uma casa aquecida. Decide o isolamento.
5. **Que altura se pode perder?** Portas, escadas, varandas e pé-direito.
6. **Que revestimento quer?**
7. **Também quer arrefecer?**

## Hidráulico ou elétrico

| | Hidráulico | Elétrico |
|---|---|---|
| O que está no chão | Tubo com água morna, em anéis ligados a um coletor | Cabo, tapete ou película de resistência |
| kWh de calor por kWh comprado | O da fonte: com bomba de calor, cerca de 3 (`aquecer-a-casa`) | 1, sempre |
| Onde faz sentido | Casa inteira, uso diário, obra que já mexe no chão | Uma casa de banho, poucas horas |
| Altura | Isolamento, tubo e betonilha, ou painel seco | Pouca; o tapete vai quase junto ao revestimento |
| Avaria | Fuga: o anel não deve ter juntas dentro do chão [NHBC Foundation] | Cabo cortado: levanta-se o piso naquele ponto |

- **Um piso elétrico não poupa por ser radiante.** Gasta por kWh de calor o mesmo que um aquecedor a óleo. Para aquecer a casa toda, uma bomba de calor precisa de cerca de um terço da eletricidade (`aquecer-a-casa`).

## Húmido ou seco

- **Húmido**: o tubo fica dentro da betonilha. Espalha bem o calor e guarda-o durante horas. Demora a aquecer e a arrefecer.
- **Seco**: o tubo vai em painéis com ranhuras e placas metálicas, com o revestimento por cima. É mais leve, mais baixo e mais rápido, e guarda pouco calor. Sem boa ligação entre tubo, placa e piso, rende mal.
- **Em estrutura de madeira**, o seco evita carregar o soalho. Em laje, o húmido costuma ser a primeira escolha se houver altura [raciocínio nosso].

## Temperaturas

- **Água a 35 a 45 °C** é o habitual num piso hidráulico, contra mais de 55 °C em muitos radiadores [NHBC Foundation, Reino Unido, 2016]. O Manual SCE assume 35 °C para superfícies radiantes.
- **É isto que ajuda a bomba de calor**: quanto menos quente a água, melhor o rendimento. Os números medidos a 35 e a 55 °C estão em `aquecer-a-casa`.
- **Não prometas um salto.** Numa amostra de 282 bombas de calor de donos que partilham os dados (inverno de 2024-25, não representativa), as casas só com piso ficaram 0,09 acima da mediana do SCOP, que era 3,80 (tese, Universidade de Pádua, só o resumo foi lido). E radiadores bem dimensionados trabalharam na Alemanha a temperaturas parecidas (Fraunhofer ISE, 2025).
- **Pede no projeto a temperatura de ida no dia mais frio.** Se passar de 45 °C, falta isolamento, há tubo a menos ou o revestimento isola demais [raciocínio nosso].
- **Com caldeira ou lenha**, a água sai mais quente do que o piso aguenta: é preciso uma válvula de mistura e um limitador de segurança.

### O pavimento tem um teto

- **29 °C à superfície** é o máximo que a NHBC Foundation atribui à EN 1264-2, por conforto e para proteger o revestimento. Alguns materiais pedem menos. O guia é de 2016 e cita uma edição anterior à de 2021, que não lemos: o projetista confirma o valor em vigor.
- **Por isso o chão tem um limite de potência por metro quadrado.** Numa casa mal isolada, com vidros grandes ou muitos móveis fixos, pode não chegar sozinho no dia mais frio. A resposta é isolar ou juntar outro emissor, não subir a água.
- **Evita tubo debaixo de armários fixos, banheiras e bases de duche**: aquece pouco a divisão. A área que conta é a livre, não a da planta [raciocínio nosso].
- **Junto a janelas e paredes exteriores** o tubo pode ir mais apertado, e o perímetro leva isolamento.

## O revestimento

O que decide é a resistência térmica do conjunto: revestimento, cola e base. Some-as todas e dá o valor ao projetista antes de fechar o cálculo.

- **Cerâmica e pedra**: as que melhor passam o calor. Guardam-no e demoram um pouco mais. Precisam de cola flexível e de juntas, porque a betonilha dilata.
- **Vinílico e laminado**: funcionam, se o fabricante os aprovar para piso aquecido e com a temperatura máxima que ele der.
- **Madeira**: a multicamada é mais estável do que a maciça, que tende a abrir e a rachar. Confirma humidade e temperatura máximas na ficha.
- **Alcatifa e tapetes grossos**: isolam. Bases de feltro ou poliuretano não servem. Um tapete grande tapa parte do aquecimento, e com piso elétrico pode sobreaquecer o ponto: vê o manual.
- **Mudar de cerâmica para madeira anos depois** baixa a potência. Convém deixar isso previsto.

As indicações desta lista são da NHBC Foundation (Reino Unido, 2016), exceto a da soma das resistências, a dos tapetes sobre piso elétrico e a da mudança posterior [raciocínio nosso].

## Isolamento e altura

- **Isolar por baixo não é opcional.** Sem isso, parte do calor vai para o terreno, a garagem ou o vizinho. Sobre terreno ou espaço não aquecido, é a primeira linha do orçamento a ver.
- **Perímetro**: uma fita à volta da betonilha deixa-a dilatar e corta a fuga pelas paredes. Acima de cerca de 40 m² de betonilha, juntas de dilatação [NHBC Foundation].
- **Altura húmida**: sobre piso aquecido, a betonilha de areia e cimento pede pelo menos 65 mm; a de sulfato de cálcio (anidrite) pode descer a 50 mm, e algumas especiais a menos de 40 mm, com 20 mm acima dos tubos [Designing Buildings, Reino Unido]. Manda a ficha do produto. **Falta somar o isolamento e o revestimento.**
- **Peso** [conta nossa]: 65 mm de betonilha, a cerca de 2000 kg/m³, são 130 kg por metro quadrado. Numa casa antiga, isto é pergunta para um engenheiro, sobretudo sobre soalho de madeira.
- **Num apartamento**, o piso novo também muda o ruído para o vizinho de baixo. O regulamento acústico limita os sons de percussão entre fogos a 60 dB nos quartos e salas (Decreto-Lei n.º 129/2002, art. 5.º, n.º 1, alínea e)), nas obras de construção, reconstrução, ampliação ou alteração (art. 1.º, n.º 2); na reabilitação pode valer outra norma (art. 5.º, n.º 8). Pede uma solução com camada acústica.
- **Anidrite não serve em zonas sempre molhadas** [Designing Buildings].

## Betonilha e primeiro aquecimento

1. **Ensaio de pressão antes de tapar**, com registo, e o circuito em pressão durante a betonagem. A EN 1264-4 pede o dobro da pressão de serviço e pelo menos 6 bar, segundo a NHBC Foundation.
2. **Fotografias e planta dos tubos com medidas**, antes da betonilha. É o que evita furar um tubo daqui a dez anos.
3. **Esperar.** Protocolos alemães feitos com base na DIN EN 1264-4 começam o primeiro aquecimento ao **21.º dia na betonilha de cimento** e ao **7.º na de sulfato de cálcio**: 3 dias com água a 25 °C e depois 4 dias à temperatura máxima da instalação, sem passar de 55 °C. O fabricante da betonilha pode mandar outra coisa, e manda ele.
4. **Esse aquecimento testa a instalação, não garante que a betonilha secou.** Os mesmos protocolos preveem depois outro, controlado, para secar, e a NHBC Foundation desaconselha usar o piso para isso. Mede-se sempre a humidade antes de colar o revestimento. Ligar cedo e forte pode rachar a betonilha.
5. **Equilibrar os anéis e configurar a regulação**, divisão a divisão. Em sistemas novos ou renovados, a regulação por divisão é exigida (Portaria n.º 138-I/2021, anexo II, ponto 2.2, alínea a)).

## Inércia: ligar sempre ou só quando preciso

- **Um piso húmido demora horas**, a aquecer e a arrefecer. Trabalha bem com uma temperatura estável e um abaixamento pequeno à noite.
- **Não serve bem para uma segunda casa nem para quem só está à noite.** Quem chega na sexta aquece a laje para o sábado e deixa calor lá na segunda. Para isso, um split ou outro emissor rápido.
- **O seco com revestimento leve** responde melhor e aguenta horários variáveis.
- **Sol e piso húmido**: numa sala com muito vidro, o chão continua a dar calor quando o sol já aqueceu a divisão. Regulação com sonda exterior e sala por zona ajudam [raciocínio nosso].
- **Tarifa bi-horária e painéis**: a massa do chão permite aquecer umas horas antes, com cuidado. Aquecer mais do que o preciso perde-se. As horas do vazio mudam em 2027: ver `tarifas-de-eletricidade`.

## Arrefecer pelo chão

- **Só com um sistema hidráulico e uma máquina que faça frio.** Tira calor, **não tira humidade**.
- **O limite é o ponto de orvalho.** Se a superfície ficar mais fria do que ele, a água condensa no chão: escorrega e estraga a madeira. Com 26 °C na sala, o ponto de orvalho é cerca de 15 °C a 50 % de humidade, 18 °C a 60 % e 20 °C a 70 % [conta nossa].
- **Margem**: não há um número único. Uma revisão de 2026 (Energy and Buildings) descreve sistemas com 2 °C entre a superfície e o ponto de orvalho e uma norma chinesa que pede 1 a 2 °C. Exige sonda de humidade em cada zona e corte automático. O Manual SCE assume água a 18 °C à ida.
- **Conforto**: com pessoas sentadas ou de pé, o chão não deve descer de 19 °C (Olesen, conferência da ASHRAE, 1997).
- **Potência baixa**: cerca de 50 W por metro quadrado, no máximo; mais só onde o sol bate diretamente no chão (Olesen, 1997). Refresca uma casa bem sombreada, não resolve uma sala virada a poente com calor extremo.
- **No litoral húmido** conta com desumidificação, ou com um split na sala e nos quartos [raciocínio nosso]. Casas de banho e cozinhas ficam de fora.

## Piso elétrico: o que a lei pede

As regras estão nas RTIEBT (Portaria n.º 949-A/2006), secção **801.6.2**. As RTIEBT não têm uma parte 753; essa é da norma internacional IEC 60364-7-753:2014, mais recente.

- **Cabo com bainha ou malha metálica ligada à terra**: diferencial até 500 mA (801.6.2.1.1), com a bainha ligada ao condutor de proteção nas duas pontas (801.6.2.1.4).
- **Cabo sem revestimento metálico**: diferencial até **30 mA** (801.6.2.1.2).
- **Tapetes, películas e outros elementos embebidos**: tensão reduzida de segurança ou diferencial até 30 mA (801.6.2.2).
- **Na prática, pede 30 mA em todos** e o que o manual exigir, sobretudo em zonas molhadas [raciocínio nosso].
- **Na casa de banho**: só coberto por uma grelha metálica ou com blindagem metálica própria, ligadas à terra e à ligação equipotencial (701.55.05). Um tapete sem metal não serve aí, mesmo com 30 mA, a não ser em tensão reduzida de segurança (701.55.01).
- **Circuito próprio**, separado dos outros usos (801.5.3). Potência, secção e quadro são do técnico que faz a obra elétrica: `instalacao-eletrica` só trata do carregamento do carro.
- **Termóstato com sonda no chão**, para respeitar a temperatura máxima do revestimento. Deixa a sonda dentro de um tubo, para a poder trocar.
- **Mede a resistência e o isolamento do cabo** antes, durante e depois de o tapar, e guarda os valores com fotografias. É o que prova quem o estragou.

## Quando compensa

- **Sim**: casa nova ou remodelação que já troca o chão, bem isolada, usada todos os dias, com bomba de calor.
- **Talvez**: rés do chão sem isolamento cujo piso vai ser refeito de qualquer maneira.
- **Não**: casa de fim de semana, arrendada, prédio sem altura, ou só para baixar a fatura de uma casa que já tem radiadores a funcionar.
- **Não atribuas ao chão a poupança que é da bomba de calor ou do isolamento.** [raciocínio nosso, em toda esta secção]

### Alternativas de baixa temperatura

- **Ventiloconvetores**: o Manual SCE conta com água a 45 °C. Aquecem depressa, arrefecem e desumidificam, com esgoto de condensados. Fazem algum ruído.
- **Radiadores maiores**: sem mexer no chão. Muitas vezes basta trocar um ou dois (`bombas-de-calor`).
- **Teto ou parede radiante**: rouba menos altura e responde mais depressa; no frio, tem o mesmo problema de condensação.
- **Split**: aquece e arrefece por divisão, sem água nem obra de chão.

## Confusões a corrigir

- **"Piso radiante ou bomba de calor?"** Não são alternativas: um distribui o calor, a outra produz.
- **"A bomba de calor só funciona com piso radiante."** Funciona com radiadores de tamanho suficiente.
- **"O elétrico gasta pouco porque a temperatura é baixa."** O kWh de calor custa um kWh de eletricidade, esteja o chão a 25 ou a 29 °C.
- **"Ligo quando chego a casa."** Num piso húmido, o calor chega horas depois.
- **"No verão põe-se água a 10 °C e arrefece a casa."** O chão fica molhado.
- **"Se está frio, sobe-se a água para 60 °C."** Estraga revestimento e betonilha, e a bomba de calor rende pior.

## Fontes

Verificadas a 2026-12-24.

### Legislação

- Portaria n.º 949-A/2006 (RTIEBT), consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2006-70055500
- Portaria n.º 138-I/2021, de 1 de julho, requisitos dos sistemas técnicos: https://data.dre.pt/eli/port/138-i/2021/07/01/p/dre/pt/html
- Regulamento dos Requisitos Acústicos dos Edifícios (Decreto-Lei n.º 129/2002), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2002-34483675

### Normas e standards

- EN 1264-2:2021, potência térmica do piso hidráulico (só o âmbito foi lido): https://genorma.com/en/standards/en-1264-2-2021
- EN 1264-3:2021, dimensionamento; no frio, só limita pelo ponto de orvalho (só o âmbito foi lido): https://genorma.com/en/standards/en-1264-3-2021
- EN 1264-4:2021, instalação (só o âmbito foi lido): https://genorma.com/en/standards/en-1264-4-2021
- IEC 60364-7-753:2014, cabos de aquecimento e sistemas embebidos (só o âmbito foi lido): https://webstore.iec.ch/en/publication/1909

### Outras fontes

- NHBC Foundation, Underfloor heating, a guide for house builders, NF71 (Reino Unido, 2016): https://www.nhbc.co.uk/binaries/content/assets/nhbc/foundation/underfloor-heating.pdf
- [Manual SCE] Temperaturas por tipo de emissor, tabelas 79 e 80: https://www.sce.pt/wp-content/uploads/2024/02/Manual-SCE-05022023.pdf
- Designing Buildings, espessuras de betonilha sobre piso aquecido (Reino Unido): https://www.designingbuildings.co.uk/wiki/Screed_over_underfloor_heating
- Protocolo de primeiro aquecimento, betonilha de cimento (fabricante, em alemão): https://lanxess.com/-/media/project/lanxess/corporate-internet/products-and-solutions/brands/anhydrit/aufheizprotokoll_ct_.pdf
- Protocolo de primeiro aquecimento, betonilha de sulfato de cálcio (fabricante, em alemão): https://www.heinze.de/m2/91/21511391/etc/07/44437007.pdf
- Olesen, Possibilities and limitations of radiant floor cooling (EUA, 1997, só o resumo foi lido): https://www.osti.gov/biblio/345210
- Prevenção de condensação em arrefecimento radiante, revisão, Energy and Buildings (2026): https://ira.lib.polyu.edu.hk/bitstream/10397/118876/1/1-s2.0-S0378778826005190-main.pdf
- Universidade de Pádua, 282 bombas de calor (tese, só o resumo foi lido): https://thesis.unipd.it/handle/20.500.12608/107878
- Fraunhofer ISE, bombas de calor em edifícios existentes (Alemanha, 2025): https://www.ise.fraunhofer.de/en/press-media/press-releases/2025/fraunhofer-ise-research-project-completed-heat-pumps-provide-climate-friendly-heating-in-existing-buildings.html
