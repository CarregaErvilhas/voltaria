---
name: eolica-em-casa
description: "Ajuda a decidir se vale a pena pôr uma turbina eólica pequena numa casa, quinta ou empresa em Portugal: quanto produz mesmo, porque o telhado de uma casa na cidade quase nunca serve, quanto vento e que altura são precisos, eixo vertical ou horizontal, como medir o vento antes de comprar, uso fora da rede e no inverno com painéis, limites de altura e de rotor na câmara, notificação, ruído, vibração, segurança, e o que exigir ao vendedor. Usa quando o utilizador pergunta por uma miniturbina, ventoinha ou gerador eólico para o telhado, o jardim ou o monte, se é melhor do que painéis, se precisa de licença, se faz barulho, se carrega o carro, ou quando mostra um anúncio com uma produção que parece boa demais."
---

# Uma turbina eólica em casa

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Começa pela resposta honesta: numa casa em zona urbana ou suburbana, quase nunca compensa.** Falta vento limpo, não falta tecnologia. Manda comparar primeiro com painéis: `paineis-solares`.
- **Não faças contas com a potência do anúncio.** «1 kW» é a potência com vento forte, muitas vezes 11 a 12,5 m/s. O que conta é a energia por ano à velocidade média do local.
- **Não apresentes os ensaios britânicos como medição portuguesa.** Não encontrámos um ensaio de campo público feito cá.
- Não inventes a velocidade do vento de um sítio. Manda ver o atlas à mão e depois medir.
- Escalões na DGEG, seguro, condomínio e venda do que sobra são os mesmos dos painéis: `licenciamento-de-paineis`. Vender tudo à rede ou mais de 1 MW: `licenciamento-de-renovaveis`. Turbinas grandes: `parques-eolicos`.

## O que perguntar primeiro

1. **Onde é?** Cidade, vila, ou campo aberto, cumeada ou costa sem obstáculos? Que árvores e casas há a menos de 100 m?
2. **Há rede elétrica no local?** Sem rede, a conta é outra.
3. **Telhado ou torre no terreno?** Que altura pode ter, e quem mora ao lado?
4. **Que diâmetro tem o rotor** e que produção anual promete o vendedor, a que velocidade média?
5. **Já há painéis?** Em que meses falta energia?

## Quando faz sentido

| Situação | Resposta |
|---|---|
| Telhado ou varanda em zona urbana | Não. É onde os ensaios deram pior |
| Moradia com jardim, casas e árvores à volta | Quase sempre não. A torre necessária é alta demais para o sítio |
| Monte, costa ou cumeada exposta, com torre e vento medido | Pode fazer sentido, se a média anual for de 5 m/s ou mais à altura do rotor |
| Sítio sem rede, com painéis e bateria | É o melhor caso: a turbina trabalha de noite e no inverno |

- O Energy Saving Trust (Reino Unido, 2009) recomenda **pelo menos 5 m/s de média anual**. O guia do Departamento de Energia dos EUA admite 4,5 m/s com ligação à rede e 4 m/s sem ela.
- **Complemento do solar:** em boa parte dos EUA há mais vento no inverno, quando há menos sol, e por isso o par funciona melhor sem rede [Departamento de Energia dos EUA, guia]. Em Portugal, confirma com a medição mês a mês. Não o dês como certo num vale abrigado.
- **Sem rede**, conta ainda com bateria, muitas vezes para um a três dias de consumo, controlador de carga e talvez gerador [mesmo guia].

## Porque a altura e o vento mandam

- **A potência do vento cresce com o cubo da velocidade.** De 4 para 5 m/s o vento sobe 25 % e a potência quase duplica (5³ ÷ 4³ = 1,95). Metade do vento dá um oitavo da potência.
- **Cresce com o quadrado do diâmetro do rotor.** O tamanho do rotor diz mais do que os watts da etiqueta.
- **Há um teto físico:** nenhuma turbina tira mais de 59 % da energia do vento que atravessa o rotor (limite de Betz). As do ensaio britânico chegaram, no máximo, a 30 a 45 %.

**Conta de guardanapo**, com a fórmula do guia dos EUA passada para metros: kWh por ano ≈ 1,6 × D² × V³ (D, diâmetro em metros; V, média anual em m/s à altura do rotor). Para um rotor de 3 m:

| Média anual | Estimativa por ano |
|---|---|
| 3 m/s | cerca de 390 kWh |
| 4 m/s | cerca de 920 kWh |
| 5 m/s | cerca de 1800 kWh |

É uma estimativa para uma torre em sítio limpo. A turbulência pode tirar 15 a 25 % [mesmo guia], e num telhado o resultado medido é muito pior. Para comparar: o exemplo de `paineis-solares`, no Porto, dá cerca de 2700 kWh com quatro painéis.

**Altura:** a regra prática é ter a ponta mais baixa das pás **pelo menos 9 m acima de qualquer obstáculo a menos de 90 m** [mesmo guia]. Com uma casa de 6 m ao lado, o rotor começa aos 15 m de altura.

## O que se mediu

| Ensaio | Resultado | Limites |
|---|---|---|
| **Warwick Wind Trials** (Reino Unido, 2007-2008): 26 turbinas em edifícios, cinco fabricantes | Média de 78 kWh por ano por turbina: 0,85 % da produção máxima teórica. Sem contar o tempo paradas, 230 kWh e 4,15 %. Enquanto ligadas, a melhor deu o equivalente a 869 kWh por ano e a pior menos do que a eletrónica dela consumia. | Modelos dessa época. O próprio relatório diz que não vale para turbinas em torre, longe de obstáculos. |
| **Energy Saving Trust** (Reino Unido, relatório de 2009): 57 turbinas domésticas acompanhadas, em edifícios e em poste | Em poste ou autónomas, sobretudo em locais rurais expostos, média de cerca de 19 % da produção máxima teórica; os melhores sítios, cerca de 30 % ou mais. Em edifícios de zona urbana ou suburbana, nenhuma passou de 200 kWh por ano, 3 % ou menos. | Vento britânico. Os 19 % são a média desse conjunto em poste, não só dos melhores sítios. |

- **A previsão falha para cima.** Em Warwick, usar o mapa nacional de vento e a curva do fabricante sem correção chegou a dar 15 a 17 vezes mais do que se mediu.
- **Os prédios altos produziram mais, e foram desligados.** Em três edifícios altos, as turbinas ficaram paradas a maior parte do ensaio por queixas de ruído dos moradores.

## Telhado, vibração e segurança

- **Todas as turbinas vibram e passam a vibração à estrutura.** Num telhado, isso pode dar ruído dentro de casa. Há também mais turbulência, que encurta a vida da máquina [Departamento de Energia dos EUA, guia].
- **Uma turbina certificada não fica certificada para um telhado.** Os ensaios assumem pouca turbulência; em edifícios, as condições saem do que a norma cobre [laboratório de energia renovável dos EUA, 2016].
- Quem insistir no telhado deve pedir cálculo de estabilidade a um engenheiro, com peso, vento e vibração.
- **Torre no terreno:** fundação calculada, travão ou paragem para temporal, e forma de a baixar para manutenção. Aconselha a que, se cair, caia dentro do terreno e longe de casas, caminhos e linhas elétricas. É prudência nossa: não encontrámos distância fixada na lei portuguesa.
- **Manutenção:** apertos, corrosão, espias e bordo das pás. Ao fim de cerca de dez anos podem ser precisas pás ou rolamentos novos [mesmo guia].

## Eixo vertical ou horizontal

- **O eixo vertical não resolve a falta de vento.** A energia depende da área do rotor e do cubo da velocidade, seja qual for o eixo.
- Os estudos de desempenho dão vantagem ao **eixo horizontal**; o vertical cabe em espaços mais apertados [Universidade Estadual do Dakota do Norte, EUA]. O horizontal é também o mais usado [Departamento de Energia dos EUA, guia].
- «Arranca com brisa» conta pouco: a 3 m/s passam por um rotor de 3 m cerca de 120 W de vento, e só uma parte vira eletricidade.

## Medir antes de comprar

1. **Atlas, à mão:** o Global Wind Atlas (https://globalwindatlas.info) dá uma primeira ideia. É um modelo: não vê a casa do vizinho nem as árvores. Escolhe a altura mais próxima da do rotor. Abaixo de 5 m/s, a conversa acaba quase sempre aqui.
2. **Obstáculos:** aplica a regra dos 9 m acima e 90 m à volta.
3. **Anemómetro no local, à altura do rotor**, durante **pelo menos um ano** [Departamento de Energia dos EUA, guia]. Com menos, compara com uma estação meteorológica próxima com vários anos de dados: seis meses de inverno enganam.
4. **Guarda a distribuição**, não só a média, e cruza-a com a curva de potência da turbina.

## O que pedir ao vendedor

- **Certificado segundo a IEC 61400-2**, a norma das turbinas pequenas (projeto, segurança e ensaios), com o nome do organismo que certificou. «Fabricada segundo» não é certificado.
- **Curva de potência medida** segundo a IEC 61400-12-1, que tem um procedimento para turbinas pequenas, e não a calculada pelo fabricante.
- **Produção anual a 5 m/s**, a velocidade em que o guia dos EUA compara turbinas certificadas, **e também a 4 m/s**. Divide pelo que dá a fórmula acima: muito mais do que isso, desconfia.
- **Ruído medido** segundo a IEC 61400-11. Vais precisar do valor para a câmara.
- Velocidade máxima que aguenta, como para sozinha, garantia, peças e quem repara; e a documentação do **inversor** para ligar à rede (`instalar-paineis`).
- **Contactos de clientes** com um ano de contador, em sítios parecidos.

## Câmara municipal

**O que é seguro dizer.** Na redação em vigor desde 01-10-2026, o RJUE trata a turbina ligada a uma casa como **obra de escassa relevância**, sem licença nem comunicação prévia, se cumprir tudo (arts. 6.º, n.º 1, al. c), e 6.º-A, n.º 1, al. g)):

- está associada a uma edificação principal;
- não passa **mais de 4 m acima da altura dessa edificação**;
- o raio do equipamento gerador não passa de **1,5 m**, ou seja, 3 m de diâmetro.

**Mesmo assim, há notificação prévia à câmara** (art. 6.º-A, n.os 5 e 6), com:

1. a localização;
2. a cércea (a altura) e o raio;
3. o **nível de ruído** produzido;
4. um termo de responsabilidade em que quem notifica declara conhecer e cumprir as normas.

O RJUE não pede esta notificação para painéis de telhado: o aviso deles vem do DL 15/2022 (`licenciamento-de-paineis`). Pede ainda, também nas obras isentas, que se **informe a câmara do início dos trabalhos até cinco dias antes**, com a identidade de quem os faz, e que se afixe um aviso no local (arts. 6.º, n.º 12, e 80.º-A, n.os 1 e 5).

- **Não vale** em imóveis classificados ou em vias disso, nas suas zonas de proteção, nem em conjuntos ou sítios classificados (art. 6.º-A, n.º 2). Planos municipais e servidões aplicam-se sempre (art. 6.º, n.º 8).
- **O limite de altura choca com o vento.** Casa de 6 m mais 4 m dá 10 m no topo, e a regra prática pede que as pás comecem aos 15 m. A turbina mais fácil na câmara é a que menos produz.
- **E uma torre mais alta, ou um rotor maior?** Pela letra do DL 15/2022, também não há licença nem comunicação prévia do RJUE até 1 MW, e essa norma não fixa altura (art. 48.º, n.º 3, al. b)). Quem faz comunicação prévia ou registo na DGEG notifica antes a câmara e junta o comprovativo no portal da DGEG (n.º 6). Mas os planos municipais continuam a valer (n.º 5) e podem limitar a altura, e a lei não diz como esta isenção se conjuga com os 4 m e 1,5 m do RJUE. Não digas que a torre é livre: **pede resposta escrita à câmara antes de a encomendar.**
- **Aviação:** as regras para turbinas pequenas estão por confirmar. Perto de um aeródromo ou heliporto, manda perguntar à câmara e à ANAC.

## DGEG, em duas linhas

Contam os mesmos escalões dos painéis, porque o art. 11.º do DL 15/2022 não distingue a fonte. No continente, até 800 W **sem injetar na rede** não há procedimento na DGEG; o resto até 30 kW faz comunicação prévia. Se a turbina ficar sujeita a avaliação ambiental, o que numa área sensível pode acontecer após análise caso a caso, é precisa licença, seja qual for a potência (art. 11.º, n.º 2, al. d)). **A isenção da DGEG não dispensa a notificação à câmara.** **Se já há painéis**, a turbina entra na mesma UPAC (art. 3.º, als. nn) e vvv)): conta com as potências somadas, que podem fazer subir o escalão, e pergunta à DGEG como averbar [leitura nossa]. Madeira, Açores, condomínio e seguro: `licenciamento-de-paineis`.

## Ruído

- **Quanto faz:** uma turbina típica de 2 kW dá cerca de 55 dB a 15 m do rotor [Departamento de Energia dos EUA, guia]. Sobe com o vento e continua de noite.
- **Limites (DL 9/2007, continente e Madeira):** a casa do vizinho é «recetor sensível». Sem zonas classificadas pela câmara, o ruído total no exterior não pode passar de 63 dB(A) no indicador do dia inteiro (Lden) e de **53 dB(A) à noite** (Ln); em zona sensível, 55 e 45 (art. 11.º).
- **Se for atividade ruidosa permanente**, também não pode subir o ruído do local em mais de 5 dB(A) de dia, 4 ao entardecer e 3 à noite, salvo onde o total não passe de 45 dB(A) no exterior ou de 27 dB(A) dentro de casa (art. 13.º, n.os 1 e 5).
- **Se for ruído de vizinhança**, a polícia pode mandar parar de imediato entre as 23 h e as 7 h, e dar um prazo no resto do dia (art. 24.º).
- Em qual das duas cabe uma turbina doméstica está por confirmar. A definição de ruído de vizinhança, ligado ao uso da casa (art. 3.º, al. r)), parece a mais próxima: é leitura nossa. De qualquer modo, o vizinho que não dorme tem por onde se queixar: fala com ele antes.
- **Açores:** regulamento próprio (DLR n.º 23/2010/A), com os mesmos limites por zona (art. 22.º) e os mesmos 5, 4 e 3 dB(A) (art. 25.º). Muda o entardecer, das 21 às 23 h, e no ruído de vizinhança a lei só dá à polícia poder expresso das 21 às 7 h (art. 37.º).

## Promessas a desconfiar

- «1 kW dá 8760 kWh por ano.» Só com vento forte todas as horas. Nas turbinas em poste do ensaio britânico, sobretudo rurais e expostas, a média foi cerca de 19 % disso; em edifícios urbanos, 3 % ou menos.
- «Silenciosa», sem ensaio de ruído. «Certificada», sem número de certificado.
- Produção a 11 ou 12 m/s, sem dizer a que média anual corresponde.
- Um rotor de 1 m a prometer eletricidade para a casa: com 5 m/s de média, a fórmula dá cerca de 200 kWh por ano.

## Confusões a corrigir

- **«Aqui em casa faz muito vento.»** Rajadas entre prédios são turbulência. O que conta é a média anual, medida à altura do rotor.
- **«Os 4 m são a altura da torre.»** São o que pode passar **acima** da casa.
- **«Até 800 W não preciso de nada.»** Só na DGEG e sem injetar. A câmara e o ruído continuam.
- **«Carrega o carro.»** Um elétrico a 17 kWh por 100 km faz cerca de 5400 km com 920 kWh, o que a fórmula dá para um rotor de 3 m a 4 m/s. Num telhado de cidade, os 78 kWh medidos em Warwick dão cerca de 460 km num ano inteiro.
- **«Se falhar a luz, a turbina segura a casa.»** Só com equipamento que funcione isolado da rede e bateria: `bateria-em-casa`.

## Fontes

### Legislação

- Regime Jurídico da Urbanização e da Edificação, DL n.º 555/99, consolidado (arts. 6.º, 6.º-A e 80.º-A; redação do DL 108/2026): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1999-34567875
- Decreto-Lei n.º 15/2022, consolidado (arts. 11.º e 48.º): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Regulamento Geral do Ruído, DL n.º 9/2007, consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2007-34526375
- Decreto Legislativo Regional n.º 23/2010/A, consolidado (ruído nos Açores): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-legislativo-regional/2010-872147836

### Normas e standards

- IEC 61400-2 (turbinas eólicas pequenas): https://webstore.iec.ch/en/publication/5433
- IEC 61400-12-1 (medição da curva de potência): https://webstore.iec.ch/en/publication/68499
- IEC 61400-11 (medição do ruído de turbinas): https://webstore.iec.ch/en/publication/63367

### Outras fontes

- Energy Saving Trust, «Location, location, location» (Reino Unido, 2009). A ligação é uma cópia alojada por terceiros, não o sítio da organização: https://www.klein-windkraftanlagen.com/wp-content/uploads/2024/11/Energie-Saving-Trust-Location-location-location.pdf
- Encraft, Warwick Wind Trials, relatório final (Reino Unido, 2009). A ligação é uma cópia alojada por terceiros, não o sítio do autor: https://s1.solacity.com/docs/Warwick%20Wind%20Trials%20Report.pdf
- [Departamento de Energia dos EUA, guia] Small Wind Guidebook: https://www.energy.gov/cmei/systems/windexchange/small-wind-guidebook
- [laboratório de energia renovável dos EUA, 2016] Turbinas em ambiente construído, riscos e lições: https://www.osti.gov/biblio/1260340
- [Universidade Estadual do Dakota do Norte] Eixo horizontal e vertical: https://www.ag.ndsu.edu/energy/energy-economics/faqs-1/what-are-the-advantages-and-disadvantages-of-horizontal-axis-vs-vertical-axis-wind-turbines
- Global Wind Atlas, para consultar à mão: https://globalwindatlas.info
