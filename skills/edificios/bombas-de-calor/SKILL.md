---
name: bombas-de-calor
description: "Escolher, comprar, instalar e usar uma bomba de calor em Portugal: ar condicionado (ar-ar), ar-água para radiadores, piso e torneiras, e termoacumulador com bomba de calor. Como ler a etiqueta e a ficha (SCOP, SEER, 35 e 55 °C, zona climática, Pdesign, dB), que potência pedir, se dá com radiadores antigos, água quente e legionela, gases R32, R410A e propano R290 e as datas em que saem do mercado, quem pode instalar e mexer no gás, ruído da unidade exterior e queixas dos vizinhos, autorização do condomínio e da câmara, certificado energético, manutenção e o que exigir num orçamento. Usa quando o utilizador pergunta por SCOP, kW, BTU, gás refrigerante, técnico certificado, unidade exterior, fachada ou barulho."
---

# Bombas de calor

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Um ar condicionado que aquece é uma bomba de calor.**
- **Não dês uma potência em kW ou BTU a partir da área.** Dá o método.
- **O SCOP da etiqueta não é o rendimento que a pessoa vai ter.** Os valores medidos em casas, a comparação com gás, lenha e resistências e a conta do custo por kWh de calor são da skill `aquecer-a-casa`.
- **Antes de dizer que um gás "é proibido", vê a data e o tipo de máquina.** Usar e reparar o que já está instalado é outra regra.
- **Nunca digas a um particular como abrir ou carregar o circuito de gás.** Encaminha para um técnico certificado.
- Outras skills: `piso-radiante` (o emissor), `geotermia` (furos e captação no solo), `tarifas-de-eletricidade` (horas do vazio), `instalacao-eletrica` (só o circuito para carregar o carro), `paineis-solares`, `incentivos` (apoios e IVA).
- `[conta nossa]` e `[raciocínio nosso]` marcam o que nenhuma fonte diz diretamente.

## Que tipo é qual

| Tipo | O que entrega | Serve para | Atenção |
|---|---|---|---|
| Ar-ar (split, multi-split, condutas) | Ar quente ou frio na divisão | Aquecer e arrefecer, sem circuito de água | Não aquece a água das torneiras |
| Ar-água, split | O gás vai até à unidade interior, que aquece a água | Radiadores, piso, ventiloconvetores e, com depósito, torneiras | A ligação de gás é feita na obra |
| Ar-água, monobloco | O circuito de gás vem fechado de fábrica; para dentro vai só água | O mesmo | A água do troço exterior tem de estar protegida do gelo |
| Só para águas quentes | Depósito com bomba de calor em cima ou à parte | Substituir termoacumulador ou esquentador | Usa e arrefece o ar do local onde está |
| Geotérmica | Água, com calor do solo | Obra nova ou terreno livre | Ver `geotermia` |

## Ler a etiqueta e a ficha

As classes não se comparam entre os três grupos:

- **Ar condicionado até 12 kW**: Regulamento Delegado (UE) n.º 626/2011 (etiqueta) e Regulamento (UE) n.º 206/2012 (mínimos). Mostra SEER a arrefecer e SCOP a aquecer.
- **Ar-água para aquecimento**: Regulamento Delegado (UE) n.º 811/2013 (etiqueta) e Regulamento (UE) n.º 813/2013 (mínimos). A eficiência (ηs) vem em percentagem de energia primária, por isso passa de 100 %. **SCOP aproximado = ηs × 2,5 ÷ 100**: 150 % são cerca de 3,8.
- **Só águas quentes**: Regulamento Delegado (UE) n.º 812/2013 e Regulamento (UE) n.º 814/2013. A classe depende do perfil de carga (S, M, L, XL): só compares máquinas com o mesmo perfil.

### O que ver primeiro

1. **A que temperatura de água.** A etiqueta da ar-água traz 55 °C e 35 °C. Usa a coluna do teu emissor: 35 °C para piso, 55 °C para radiadores. **A escala também muda**: A+++ exige ηs de 150 % a 55 °C e de 175 % a 35 °C (811/2013, anexo II, quadros 1 e 2). Um "A+++" num folheto pode ser só o de 35 °C.
2. **Para que clima.** Há três: médio (Estrasburgo), mais quente (Atenas) e mais frio (Helsínquia), com temperaturas de projeto de -10, 2 e -22 °C no 206/2012. No ar condicionado só a estação média é obrigatória; se faltar outra, a etiqueta traz um X. Compara a mesma estação entre máquinas. A "mais quente" parece-se mais com o litoral português, a média é mais prudente no interior frio [raciocínio nosso].
3. **Pdesign (carga de projeto).** A potência em kW com que o SCOP foi calculado, à temperatura de projeto. **Não é a potência máxima nem os BTU do anúncio.** Na estação média é a -10 °C: para comparar com as perdas da casa, pede a potência da máquina à temperatura de projeto do concelho.
4. **Temperatura bivalente.** Abaixo dela a máquina já não chega sozinha e pode entrar a resistência de apoio, que rende 1.
5. **Potência sonora** (ver "Ruído"), **gás e carga** em kg.

**Mínimos legais** para máquinas novas: ar condicionado de menos de 6 kW com gás de PAG acima de 150, SEER 4,60 e SCOP 3,80 na estação média; de 6 a 12 kW, SEER 4,30 e o mesmo SCOP (206/2012, anexo I, quadro 6). Os aparelhos de conduta simples ou dupla, como os portáteis, não entram nesta conta: o mínimo deles é em EER e COP nominais, que não se comparam com SEER e SCOP. Na ar-água, ηs de 110 %, ou 125 % nas de baixa temperatura (813/2013, anexo II, ponto 1). Uma **"bomba de calor de baixa temperatura"** é a que não consegue dar água a 52 °C com -7 °C na rua (813/2013, anexo I, 52): não serve para radiadores antigos.

A Comissão propôs em novembro de 2026 substituir o 813/2013 (COM(2026) 639). É só proposta.

## Que potência

- **Parte das perdas da casa, não dos metros quadrados.** Duas casas de 100 m² podem precisar de potências muito diferentes, conforme isolamento, janelas, ar que entra e concelho. O método de referência é o da EN 12831-1. A lei manda dimensionar os sistemas de climatização, em edifícios novos ou renovados, a partir das necessidades de aquecimento e arrefecimento e do uso dos espaços (Portaria n.º 138-I/2021, anexo II, ponto 2.3, alínea a)).
- **Para testar um orçamento** [conta nossa]: calor útil num dia frio (kWh de gás × rendimento da caldeira, sem a água quente) ÷ 24 = potência média em kW. Se deu 96 kWh, foram 4 kW. Uma proposta de 16 kW precisa de explicação.
- **Maior não é mais seguro.** Uma máquina grande demais não consegue baixar até à necessidade: liga e desliga, com mais desgaste. Na Alemanha (Fraunhofer ISE, 2025, 77 bombas) muitas estavam grandes para o consumo e algumas arrancavam vezes demais. **No rendimento, não exageres o efeito**: em 282 bombas cujos donos partilham os dados (inverno de 2024-25, tese da Universidade de Pádua, amostra não representativa), a mediana estava 56 a 65 % acima da carga estimada, e o prejuízo no SCOP foi pequeno e concentrado em casas com perdas abaixo de 4 kW ou pouco uso.
- **Pede também a potência mínima.** É ela que decide os dias amenos, a maioria do inverno português [raciocínio nosso].
- **Ar condicionado**: dimensiona por divisão. Uma unidade na sala não aquece quartos de porta fechada. Num multi-split, vê o mínimo da unidade exterior com uma só divisão ligada.

## Radiadores que já existem

- **Não é preciso mudar para piso.** No projeto alemão, radiadores bem dimensionados trabalharam a temperaturas parecidas com as do piso.
- O Manual SCE assume 35 °C para superfícies radiantes, 45 °C para ventiloconvetores e 65 °C para radiadores convencionais. É convenção de cálculo, não um limite.
- **Teste antes de comprar** [raciocínio nosso]: num dia frio, caldeira a 50 a 55 °C e válvulas abertas, o dia inteiro. Se a casa aquece, os radiadores servem. Se falha uma divisão, troca esse radiador, não todos.
- **Curva climática** (água mais fria quando a rua está mais amena): pede que a configurem. Na amostra de Pádua, os sistemas geridos pela curva tiveram SCOP mediano de 3,97, contra 3,48 nos muito comandados pelo termóstato da sala.
- **Depósito de inércia ou separador hidráulico no orçamento? Pergunta para quê.** Na mesma amostra, a ligação direta rendeu cerca de 11 % mais do que com separador.

## Água quente e legionela

- **É o trabalho mais difícil da máquina**: a temperatura alta baixa o rendimento. O Fraunhofer ISE encontrou depósitos combinados em que a casa acabava aquecida com água quente demais.
- **A Lei n.º 52/2018 (doença dos legionários) não obriga uma casa particular.** A rede de água quente fica de fora quando pelo menos metade da área do edifício é de habitação ou de escritórios, ou quando ele não é de acesso e utilização pública (art. 2.º, n.º 3; as alíneas a) e b) ressalvam as zonas comerciais comuns e as lojas de 2000 m² ou mais). Um hotel, ou um ginásio em edifício próprio, tem de ter programa de manutenção e limpeza, com registo (art. 3.º, n.º 3). Num surto, as ordens da autoridade de saúde valem para todos (arts. 2.º, n.º 4, e 10.º).
- **O risco existe na mesma.** Referência técnica portuguesa: depósito perto dos 60 °C, pelo menos 50 °C em toda a rede, e evitar água parada entre 20 e 50 °C [IPQ e EPAL, 2014].
- **Programa antilegionela** (subida periódica da temperatura): não aconselhes a desligá-lo, sobretudo com idosos, doentes ou defesas baixas. Depois de uma ausência, sobe a temperatura e deixa correr a água antes do duche.
- **A 60 °C a água queima**: válvula misturadora perto das torneiras e do duche, não à saída do depósito regulada para menos de 50 °C, que deixaria a rede toda morna.
- **Termoacumulador com bomba de calor**: precisa de ar à volta. Num espaço pequeno e fechado arrefece-o e rende menos; tem condensados e faz ruído, por isso não o encostes a um quarto.

## Gases refrigerantes

PAG é o potencial de aquecimento global: quantas vezes o gás aquece mais do que o CO2. No Regulamento (UE) 2024/573, o R32 tem 675. O R410A, mistura em partes iguais de R32 e R125 (3500), dá cerca de 2088 [conta nossa]. O propano (R290) tem 0,02 e não é um gás fluorado.

### O que deixa de poder ser posto no mercado

Regulamento (UE) 2024/573, art. 11.º, n.º 1, e anexo IV, pontos 8 e 9 (a primeira linha é o ponto 9, alínea a)):

| Máquina | A partir de | O que fica proibido |
|---|---|---|
| Split de uma só unidade interior (single split), com menos de 3 kg de gás (ver a nota) | 01-01-2025 | PAG de 750 ou mais (o R410A) |
| Monobloco até 50 kW | 01-01-2027 | PAG de 150 ou mais (o R32) |
| Split ar-água até 12 kW | 01-01-2027 | PAG de 150 ou mais (o R32) |
| Split ar-ar até 12 kW | 01-01-2029 | PAG de 150 ou mais (o R32) |
| Split acima de 12 kW | 01-01-2029 e 01-01-2033 | PAG de 750 ou mais; depois, de 150 ou mais |
| Monobloco até 12 kW | 01-01-2032 | Todos os gases fluorados |
| Split até 12 kW | 01-01-2035 | Todos os gases fluorados |

- **Nota sobre o R410A:** no anexo IV, ponto 9, alínea a), o texto inglês diz «single split systems» com menos de 3 kg e PAG de 750 ou mais, proibidos desde 01-01-2025; o português diz só «sistemas em dois componentes» e omite o «single», pelo que, lido só, apanharia também multi-splits com menos de 3 kg. As duas versões valem o mesmo. Seguimos a inglesa, porque o ponto 9 trata os outros splits à parte [leitura nossa]. Para um multi-split novo com R410A, confirma com a Agência para o Clima (ApC), a autoridade competente para os gases fluorados.
- **Há exceção quando as regras de segurança do local não deixam usar a alternativa.** Nos monoblocos o limite passa então a 750.
- **"Colocar no mercado" é a primeira venda na União.** O que já lá estava pode continuar a ser vendido; passado um ano da data, só com prova disso. Um aparelho posto no mercado ilegalmente depois da data não pode ser vendido nem usado (art. 11.º, n.º 1).
- **O que tens em casa pode continuar a trabalhar** e a ser reparado, desde que a reparação não aumente a potência, a carga nem o PAG do gás (art. 11.º, n.º 1).
- **Repor gás**: desde 01-01-2026 é proibido usar gás novo com PAG de 2500 ou mais em ar condicionado e bombas de calor; o recuperado ou reciclado pode usar-se até 2032 (art. 13.º, n.º 4). **O R410A e o R32 não chegam a esse valor.**

### Quem pode instalar

- **Tudo o que mexa em gás fluorado (R32, R410A)**, seja qual for a carga: instalar, reparar, procurar fugas, recuperar e desmontar. Só pessoas certificadas, de empresas certificadas (Decreto-Lei n.º 145/2017, art. 13.º, n.º 1). A empresa precisa do certificado quando presta o serviço a terceiros [APA]. Os certificados valem sete anos (arts. 15.º e 16.º): pede os dois e vê a data.
- **O propano também conta.** O Regulamento de Execução (UE) 2024/2215 inclui os hidrocarbonetos (arts. 2.º e 3.º): certificado A1, ou A2 abaixo de 3 kg de carga (6 kg se for hermético). Os certificados antigos continuam válidos, com atualização até 12-03-2029 (Regulamento 2024/573, art. 10.º, n.º 9). Pergunta ao instalador se já a fez.
- **Split comprado numa loja**: por não ser hermético, só pode ser vendido ao utilizador final com prova de que o instala uma empresa certificada (Regulamento 2024/573, art. 11.º, n.º 7). "Compro online e monto eu" não é legal.
- **Monobloco**: não se liga gás na obra. A água e a eletricidade continuam a ser para profissionais.
- O DL 145/2017 ainda cita os regulamentos antigos da UE. A ApC dava-o como em revisão em dezembro de 2025, e não encontrámos diploma que o substitua.
- **Certificado de outro Estado-Membro:** serve em Portugal, mas é preciso avisar a ApC pelo menos quatro semanas antes de começar a trabalhar cá. O técnico e a empresa têm requerimentos separados: se os dois certificados vierem de fora, são precisos os dois [ApC, ponto 6.1].

### Propano (R290)

- Fica fora das proibições acima. Em troca, é da classe de maior inflamabilidade (A3): basta 1,7 % no ar para poder arder [BESA, Reino Unido]. Pesa mais do que o ar e acumula-se em baixo.
- **Não dês uma distância em metros.** Não encontrámos uma distância legal única em Portugal: a zona de proteção vem desenhada no manual do modelo e muda com ele e com o sítio (chão, parede, canto, telhado).
- **O que essa zona exclui, num manual em português**: janelas, portas, aberturas de ventilação e entradas de cave; tomadas, interruptores, lâmpadas, chamas e outras fontes de ignição; o edifício vizinho e a via pública [manual de fabricante, 2025]. Outros fabricantes excluem também ralos e esgotos. **Se o manual não for claro ou o sítio não chegar, a máquina não vai para ali.**
- **Pede o desenho da zona no orçamento**, e não ponhas depois uma tomada ou uma grelha lá dentro. As normas são a IEC 60335-2-40 (aparelho) e a EN 378-3 (local).

## Ruído

- **Potência sonora (LWA) não é o que se ouve.** Ao ar livre, com a máquina no chão, a pressão sonora anda pela potência menos 18 dB a 3 m, 22 a 5 m e 28 a 10 m; soma cerca de 3 dB por cada parede próxima [conta nossa]. "45 dB" sem distância não diz nada.
- **Máximos legais no exterior**, em máquinas novas: 65 dB até 6 kW e 70 dB de 6 a 12 kW (206/2012, anexo I, quadro 5; 813/2013, anexo II, ponto 3).
- **Entre vizinhos aplica-se o "ruído de vizinhança".** O Regulamento dos Requisitos Acústicos dos Edifícios manda tratar assim o ar condicionado e o aquecimento privativos de uma fração (Decreto-Lei n.º 129/2002, art. 5.º, n.º 7), pelo art. 24.º do Regulamento Geral do Ruído (Decreto-Lei n.º 9/2007): **das 23 às 7 horas a polícia pode mandar cessar logo; das 7 às 23 pode fixar um prazo.** Não há aqui um número de decibéis. A regra fala de frações habitacionais: a máquina de uma loja não entra aqui. **Nos Açores** vale um regulamento próprio: a polícia pode mandar cessar o ruído de vizinhança, ou fixar prazo, das 21 às 7 horas (DLR n.º 23/2010/A, arts. 3.º e 37.º).
- **Os limites de 5, 4 e 3 dB(A) acima do ruído residual** (dia, entardecer, noite) são do art. 13.º, para **atividades ruidosas permanentes**, como uma loja ou um hotel, que têm ainda os limites por zona do art. 11.º. Não se aplicam ao equipamento de uma casa.
- **Equipamento coletivo do prédio**: dentro dos quartos e salas, até 27 dB(A) em contínuo e 32 dB(A) intermitente, medidos como nível de avaliação (DL 129/2002, art. 5.º, n.º 1, alínea h)). A lista de exemplos da lei não nomeia o aquecimento central, mas é aberta. O regulamento aplica-se a obras de construção, reconstrução, ampliação ou alteração (art. 1.º, n.º 2).
- **O vizinho também tem o Código Civil**: pode opor-se a ruídos, calor e trepidações com prejuízo substancial para o uso do seu imóvel ou que não resultem do uso normal do teu (art. 1346.º).
- **Onde pôr a unidade exterior** [raciocínio nosso]: longe de janelas de quartos, tuas e do vizinho; nunca num canto, saguão ou pátio fechado; em apoios antivibráticos no chão, em vez de pendurada na parede de um quarto; com saída para os condensados e espaço para manutenção.
- **Já há queixa?** Vê de noite se é vibração (apoios, tubos presos à parede) ou ar, e muda modo ou local antes de a fechar numa caixa, que tira ar e rendimento.

## Condomínio e câmara

- **Unidade exterior na fachada: pede autorização antes.** Uma obra que mude a linha arquitetónica ou o arranjo estético precisa da assembleia, por dois terços do valor do prédio (Código Civil, art. 1422.º, n.º 3). O Tribunal da Relação do Porto confirmou em 13-11-2025 a retirada de um ar condicionado posto numa fachada sem autorização. Tratou-o como inovação, que pede mais: a maioria dos condóminos, e que ela represente dois terços do valor do prédio (art. 1425.º, n.º 1; processo 1341/24.7T8GDM.P1). Aponta para esta maioria.
- **"É a minha varanda" não resolveu esse caso, nem a resposta da câmara de que a obra não tinha relevância urbanística.** A assembleia aceitava a máquina no chão da varanda, sem se ver da rua: leva essa proposta à reunião.
- **Câmara**: a lei isenta as obras de alteração no interior sem impacto nas fachadas e coberturas (Decreto-Lei n.º 555/99, art. 6.º, n.º 1, alínea b)). A lista de obras de escassa relevância fala de painéis, baterias e coletores solares, **não de unidades exteriores**, mas o regulamento municipal pode acrescentá-las (art. 6.º-A, n.º 1, alíneas g) e i)). Pergunta à câmara. Mesmo numa obra isenta, o regime manda informá-la do início até cinco dias antes (arts. 6.º, n.º 12, e 80.º-A, n.º 1). Em imóveis classificados ou em zona de proteção essa isenção não se aplica (art. 6.º-A, n.º 2).

## Instalação elétrica

- **Circuito próprio.** Numa habitação, a climatização fixa vai em circuitos separados dos outros usos, no máximo cinco aparelhos por circuito (Portaria n.º 949-A/2006, RTIEBT, 801.5.3).
- **Potência contratada**: soma a máquina, a resistência de apoio, o forno e o carro. Secções, disjuntor e diferencial: o manual da máquina e o técnico que faz o circuito. A skill `instalacao-eletrica` só trata do carregamento do carro.

## Certificado energético e regras dos edifícios

- **Instalar ou trocar um sistema** é de técnico qualificado, e o novo cumpre requisitos mínimos (Decreto-Lei n.º 101-D/2020, arts. 7.º, n.º 1, e 10.º, n.º 2), como tubos isolados e regulação por divisão, ou por zona quando só se troca o gerador (Portaria n.º 138-I/2021, anexo II, ponto 2.2).
- **Pede a documentação de desempenho**: o técnico tem de a disponibilizar ao proprietário (art. 11.º, n.º 4), e serve para o certificado seguinte.
- **Casa nova**: classe A ou melhor e energia renovável equivalente a pelo menos metade da energia primária da água quente (Despacho n.º 6476-E/2021, tabela 1; Manual SCE, 16.6.1). A bomba de calor conta como renovável se o rendimento sazonal passar de 2,5 [Manual SCE, 16.1.5.7]. O cálculo do perito diz se dispensa coletores solares.
- **Inspeção periódica**: só acima de 70 kW, de 4 em 4 anos, ou de 2 em 2 a partir de 250 kW (DL 101-D/2020, art. 15.º; Despacho n.º 6476-C/2021). Uma casa não chega lá.
- **Diretiva (UE) 2024/1275**: devia estar transposta até 29-05-2026 (art. 35.º). Só encontrámos transposição parcial, pelo Decreto-Lei n.º 11/2025: desde 01-01-2025 não há incentivos financeiros à instalação de caldeiras autónomas a combustíveis fósseis, salvo as já selecionadas antes em certos fundos europeus (DL 101-D/2020, art. 34.º, n.º 8). **Isso não proíbe usar, reparar nem comprar uma caldeira a gás.** O fim das caldeiras fósseis até 2040 é um objetivo dos planos nacionais (anexo II da diretiva).

## Usar com painéis e com tarifa bi-horária

- **Painéis**: a água quente é o mais fácil de mudar de hora. Aquece o depósito a meio do dia. Não contes com o sol para as noites de inverno.
- **As horas do vazio mudam em 2027 no continente**, contador a contador: é preciso acertar o programador da máquina. Horas e datas: skill `tarifas-de-eletricidade`.

## Manutenção

- **Em casa** [raciocínio nosso; o manual manda]: filtros limpos, unidade exterior desimpedida, esgoto de condensados a correr; na ar-água, pressão e filtro do circuito.
- **O gás não se consome.** Se falta, há fuga: repara-se antes de carregar.
- **Deteção de fugas obrigatória** (Regulamento 2024/573, art. 5.º, n.os 1 e 6), com um limiar para cada grupo de gases:
  - **Gases do anexo I**, como o R32 e o R410A: a partir de 5 toneladas de CO2 equivalente, cerca de 7,4 kg de R32 ou 2,4 kg de R410A [conta nossa]. De 12 em 12 meses abaixo de 50 toneladas, de 6 em 6 a partir de 50 e de 3 em 3 a partir de 500.
  - **Gases do anexo II, secção 1** (os HFO, como o R1234yf): a partir de 1 kg, seja qual for o equivalente de CO2. De 12 em 12 meses abaixo de 10 kg, de 6 em 6 a partir de 10 kg e de 3 em 3 a partir de 100 kg.
  - Com sistema de deteção de fugas, o intervalo passa para o dobro. Ficam de fora os aparelhos hermeticamente fechados e rotulados como tal, por qualquer de duas vias alternativas (art. 5.º, n.º 1): menos de 10 toneladas de CO2 equivalente de gases do anexo I, ou menos de 2 kg de gases do anexo II, secção 1; e, em edifícios residenciais, também menos de 3 kg de gases fluorados. A via residencial acrescenta uma isenção, não substitui a das 10 toneladas: um aparelho de casa selado e rotulado com 3 kg ou mais continua isento se ficar abaixo das 10 toneladas. Um split ligado em obra não costuma contar como hermeticamente fechado (ver a definição no art. 3.º), pelo que a isenção é sobretudo dos monoblocos rotulados como tal [Comissão Europeia, gases fluorados em equipamentos].
- **No fim de vida de um split**, o gás fluorado tem de ser recuperado no local por um técnico certificado (DL 145/2017, art. 19.º, n.º 1). Cortar os tubos e deitar fora não cumpre a lei. Um monobloco pode seguir inteiro para a recolha de resíduos elétricos, onde o gás é recuperado (art. 19.º, n.os 2 e 4).

## O que exigir num orçamento

1. Perdas calculadas por divisão, com a temperatura exterior usada.
2. Modelo exato, com ficha de produto: SCOP na estação e à temperatura de água certas, Pdesign, potência mínima, dB.
3. Temperatura de ida no dia mais frio e que radiadores mudam.
4. Gás, carga em kg e, se for propano, desenho da zona de segurança.
5. Local da unidade exterior, distância às janelas, apoios e condensados.
6. Depósito e programa da água quente.
7. Circuito elétrico, proteções e se a potência contratada chega.
8. Certificados da empresa e do técnico, com validade.
9. Arranque, curva climática configurada, contadores de eletricidade e de calor (se houver), documentação de desempenho.

## Confusões a corrigir

- **"O R32 já é proibido."** Não, num split ar-ar a proibição de colocar no mercado é de 01-01-2029.
- **"Tenho R410A, tenho de trocar."** Não. Pode trabalhar e ser reparado.
- **"O vizinho não pode passar dos 45 dB."** Entre habitações a lei não fixa esse número. Os 45 dB(A) vêm de uma exceção para atividades ruidosas permanentes (Regulamento Geral do Ruído, art. 13.º, n.º 5).

## Fontes

Verificadas a 2026-12-24.

### Legislação

- Regulamento (UE) 2024/573, gases fluorados: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32024R0573
- Regulamento (UE) 2024/573, versão inglesa (anexo IV, ponto 9, alínea a), «single split systems»): https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32024R0573
- Regulamento de Execução (UE) 2024/2215, certificação de técnicos e empresas: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32024R2215
- Decreto-Lei n.º 145/2017, de 30 de novembro, consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2017-114288889
- Regulamento Delegado (UE) n.º 626/2011, etiqueta do ar condicionado: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32011R0626
- Regulamento (UE) n.º 206/2012, conceção ecológica do ar condicionado: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32012R0206
- Regulamento Delegado (UE) n.º 811/2013, etiqueta dos aquecedores de ambiente: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32013R0811
- Regulamento (UE) n.º 813/2013, conceção ecológica dos aquecedores de ambiente: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32013R0813
- Regulamento Delegado (UE) n.º 812/2013, etiqueta dos aquecedores de água: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32013R0812
- Regulamento (UE) n.º 814/2013, conceção ecológica dos aquecedores de água: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32013R0814
- COM(2026) 639, proposta para substituir o Regulamento 813/2013 (em inglês): https://data.consilium.europa.eu/doc/document/ST-16614-2026-INIT/en/pdf
- Diretiva (UE) 2024/1275, desempenho energético dos edifícios: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:32024L1275
- Decreto-Lei n.º 101-D/2020, de 7 de dezembro, consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2020-150571263
- Portaria n.º 138-I/2021, de 1 de julho: https://data.dre.pt/eli/port/138-i/2021/07/01/p/dre/pt/html
- Despacho n.º 6476-C/2021, inspeções: https://files.dre.pt/2s/2021/07/126000001/0002100026.pdf
- Despacho n.º 6476-E/2021, requisitos de casas novas: https://files.dre.pt/2s/2021/07/126000001/0003000032.pdf
- Lei n.º 52/2018, de 20 de agosto, consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2018-116125843
- Regulamento Geral do Ruído (Decreto-Lei n.º 9/2007), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2007-34526375
- Decreto Legislativo Regional n.º 23/2010/A, consolidado (ruído nos Açores): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-legislativo-regional/2010-872147836
- Regulamento dos Requisitos Acústicos dos Edifícios (Decreto-Lei n.º 129/2002), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2002-34483675
- Código Civil (Decreto-Lei n.º 47344), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1966-34509075
- Decreto-Lei n.º 555/99 (RJUE), consolidado: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1999-34567875
- Portaria n.º 949-A/2006 (RTIEBT), consolidada: https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2006-70055500

### Normas e standards

- EN 14825:2022, cálculo do SCOP e do SEER (só o âmbito foi lido): https://genorma.com/en/standards/en-14825-2022
- EN 12831-1:2017, carga térmica de projeto (só o âmbito foi lido): https://genorma.com/en/standards/en-12831-1-2017
- EN 378-3:2016+A1:2020, segurança do local de instalação (só o âmbito foi lido): https://genorma.com/en/standards/en-378-3-2016-a1-2020
- IEC 60335-2-40:2022, segurança de bombas de calor e ar condicionado (só o âmbito foi lido): https://webstore.iec.ch/en/publication/62837

### Outras fontes

- [manual de fabricante, 2025] Exemplo, sem recomendação: monobloco a R290, manual de instalação em português, ponto 4.1.1 (zona de proteção): https://www.daikin.eu/content/dam/document-library/installation-manuals/heat/air-to-water-heat-pump-high-temperature/epsks-av3/EPSKS-AV3_Installation%20manual_4PPT820802-1_Portuguese.pdf
- Exemplo de outro fabricante que exclui também ralos e esgotos (em inglês): https://ehfryer.co.uk/file/31dc5c5caa3370872664685a65401c28/r290-brochure-protection-zone.pdf
- [BESA] Riscos do propano em bombas de calor (Reino Unido): https://www.thebesa.com/besa-latest-news/rise-of-propane-sparks-safety-fears
- [APA] Certificação de empresas: https://apambiente.pt/avaliacao-e-gestao-ambiental/certificacao-de-empresas-avacr
- [ApC] Reconhecimento de certificados de outros Estados-Membros, com o estado do DL 145/2017 (dezembro de 2025, no sítio da APA), lido a 2026-12-27: https://apambiente.pt/sites/default/files/_Clima/Gases%20Fluorados/Cerfifica%C3%A7%C3%A3o%20de%20Gases%20Fluorados/Reconhecimentos%20M%C3%BAtuos/Minutas%20e%20Reconhecimentos%20RM/procedimento-reconhecimento-mutuo-apc-04122025_no-site-10-dez-2025.pdf
- [Manual SCE] Versão em vigor, com as alterações de 2023: https://www.sce.pt/wp-content/uploads/2024/02/Manual-SCE-05022023.pdf
- [IPQ e EPAL] Prevenção e controlo de Legionella nos sistemas de água, 2.ª edição (2014): https://docentes.fct.unl.pt/ala/files/brochura_legionella_2014.pdf
- Tribunal da Relação do Porto, processo 1341/24.7T8GDM.P1 (13-11-2025), lido em cópia integral; a página da dgsi.pt não respondeu: https://jurisprudencia.pt/acordao/240416/
- Fraunhofer ISE, bombas de calor em edifícios existentes (Alemanha, 2025): https://www.ise.fraunhofer.de/en/press-media/press-releases/2025/fraunhofer-ise-research-project-completed-heat-pumps-provide-climate-friendly-heating-in-existing-buildings.html
- [Comissão Europeia, gases fluorados em equipamentos] Tabela de verificação de fugas e aviso de que só o Tribunal de Justiça interpreta vinculativamente: https://climate.ec.europa.eu/areas-action/fluorinated-greenhouse-gases/stakeholder-obligations/f-gases-equipment-and-products_en
- Universidade de Pádua, dimensionamento e rendimento de 282 bombas de calor (tese, só o resumo foi lido): https://thesis.unipd.it/handle/20.500.12608/107878
