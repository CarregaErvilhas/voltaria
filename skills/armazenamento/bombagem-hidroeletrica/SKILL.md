---
name: bombagem-hidroeletrica
description: "Explica a bombagem hidroelétrica, a barragem que serve de bateria: como funciona, quanto se perde no ciclo, quantas horas guarda comparada com baterias, circuito aberto e fechado, o que a lei portuguesa lhe chama, que licença, concessão de água e avaliação ambiental precisa, que serviços dá à rede, o arranque depois de um apagão e o que se passou em Portugal a 28-04-2025, exemplos portugueses, Madeira e Açores e metas do PNEC. Usa quando o utilizador pergunta o que é uma central reversível, se as barragens guardam energia solar, se bombar água gasta mais do que produz, se é melhor do que baterias, ou se pode fazer o mesmo em casa com um depósito, um poço ou um tanque."
---

# Bombagem hidroelétrica

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **É armazenamento, não é produção.** Gasta mais eletricidade a subir a água do que devolve ao descê-la. O ganho está na hora em que o faz.
- **Não a confundas com a hídrica comum.** Uma barragem sem bombas também guarda água, mas só a que a chuva traz.
- Separa sempre **potência** (GW, quanto dá de cada vez) de **energia** (GWh, quanto está guardado). As horas são a energia a dividir pela potência: 1 GWh dá uma hora a 1 GW ou dez a 0,1 GW. Quem compara só GW de bombagem e de baterias engana-se.
- Não cites de memória potências instaladas nem metas: manda ver a REN e o plano.
- Baterias na rede, leilões e mercados: `bateria-na-rede`. Turbinas pequenas e títulos de água: `mini-hidrica`. Ligação à rede, prazos e avaliação de impacte ambiental (AIA): `licenciamento-de-renovaveis`. Guardar energia em casa: `bateria-em-casa`.

## O que perguntar primeiro

1. **Quer perceber o sistema elétrico, avaliar um projeto ou guardar energia em casa?** Se for em casa, vai já à conta mais abaixo.
2. **Num projeto: há dois reservatórios ou um rio?** E que diferença de altura e que volume útil?
3. **Já existe barragem e concessão?** Juntar bombas a uma central existente é outro processo.

## Como funciona

Dois reservatórios a alturas diferentes, ligados por um túnel ou conduta. Quando a eletricidade é barata ou sobra, a central bombeia água para cima. Quando faz falta, deixa-a descer por uma turbina. Muitas centrais usam a mesma máquina nos dois sentidos: são os **grupos reversíveis**.

- **Energia guardada (kWh) = volume (m³) × queda (m) ÷ 367**, antes de perdas. Um metro cúbico a 100 m vale 0,27 kWh.
- **Rendimento do ciclo:** cerca de 80 %. De cada 10 kWh gastos a bombar voltam uns 8. A revisão de literatura do PNNL (2020) vai de 70 % a 87 %, com 80 % como estimativa central: não é uma medição da frota dos Estados Unidos; nessa frota, a média mensal de 2019 foi 79 % [EIA]. Em Portugal, no relatório semanal da REN com acumulado até 11-11-2026, a produção por bombagem foi 4220 GWh e o consumo das bombas 5299 GWh: 4220 ÷ 5299 = 79,6 % [REN, relatório semanal]. É um rácio de balanço do período, conta nossa, não o rendimento medido de uma central: níveis das albufeiras, afluências naturais, consumos auxiliares e revisões de dados provisórios afetam-no, e a REN não explica como separa a água bombada da que veio do rio.
- **Preço que compensa:** com 80 %, a energia tem de valer na descarga pelo menos 1,25 vezes o que custou na carga (1 ÷ 0,8), sem contar taxas nem desgaste.

### Circuito aberto e fechado

- **Aberto:** um ou os dois reservatórios estão num rio ou noutra massa de água natural. É o habitual nas barragens portuguesas. Recebe também água da chuva, por isso parte do que produz não foi bombada.
- **Fechado:** os dois reservatórios estão fora dos rios e a água anda às voltas. Mexe menos com o rio, mas é preciso enchê-los e repor a evaporação, e captar essa água também pede título.

## Bombagem ou baterias

| | Bombagem | Baterias de lítio |
|---|---|---|
| Duração à potência máxima | 8 a 10 horas nos projetos novos dos Estados Unidos, até 20 nos antigos [PNNL, 2020] | 4 horas é a hipótese habitual [PNNL, 2019] e o mínimo do leilão português: `bateria-na-rede` |
| Resposta até à potência máxima | 5 a 70 segundos se já estiver a rodar, 1 a 2 minutos parada; passar de turbinar a bombar pode levar 8 minutos [PNNL, 2019] | Cerca de 1 segundo [PNNL, 2019] |
| Rendimento do ciclo | 70 % a 87 % na literatura, 80 % central [PNNL, 2020]; 79 % de média mensal da frota dos EUA em 2019 [EIA] | 86 % e 82 %, das mesmas fontes |
| Onde cabe | Só onde há desnível, água e licença | Quase em qualquer lado |
| Inércia | Dá, com máquinas síncronas a rodar | Só com inversores preparados para isso |

Os números são dos Estados Unidos: servem para comparar, não para prever uma central portuguesa. São complementares. Pergunta sempre «quantas horas?» antes de dizer qual é melhor.

## O que a lei lhe chama

- **É armazenamento.** A definição legal inclui converter eletricidade em energia **potencial** para a usar mais tarde (DL 15/2022, art. 3.º, al. d)). A Portaria n.º 464-A/2026/1, em vigor desde 23-10-2026, fala mesmo em «instalações de armazenamento por bombagem hidroelétrica», para as dispensar das regras de formação de rede e inércia sintética (anexo II, art. 1.º, n.º 3). O resto da portaria aplica-se às instalações novas.
- **Não encontrámos no DL 15/2022 um regime próprio para a bombagem.** Só aparece pelo nome nas tarefas do gestor global, que acompanha a bombagem nos «ciclos reversíveis» (anexo II, base III, n.º 2, al. i)). Os procedimentos de licenciamento e registo são os de todo o armazenamento, e o despacho da DGEG que os fixa inclui expressamente a bombagem integrada em central hídrica; o que ela tem de próprio pesa-se no parecer dos operadores de rede (Despacho n.º 12991-A/2026, art. 1.º, n.º 4).
- **Autónomo, colocalizado ou parte da hídrica?** O armazenamento é autónomo se liga diretamente à rede pública e não está associado a uma central ou UPAC (art. 3.º, al. qq)). Lemos que uma central reversível que também turbina a água do rio é um centro eletroprodutor com bombagem, como o Regulamento Tarifário a trata. O despacho chama híbrido ao centro que pede produção e armazenamento em conjunto, com um só procedimento (art. 2.º, n.º 2), e hibridização a juntar armazenamento a uma central já licenciada sem aumentar a capacidade de injeção (n.º 3). A classificação de um projeto novo pede-se à DGEG.
- **Licença:** acima de 1 MW, licença de produção e de exploração, tanto na produção como no armazenamento (art. 11.º, n.º 2, als. b) e c)). Com AIA, é sempre licença (al. d)). Antes vem o título de reserva de capacidade: ver `licenciamento-de-renovaveis`.
- **A licença dura o que durar o título da água** (art. 30.º, n.º 2). Os prazos para a pedir e emitir são fixados caso a caso, até seis anos, nos aproveitamentos hidroelétricos (art. 14.º, n.º 4).
- **Tarifas de acesso às redes:** o produtor hidroelétrico não as paga na eletricidade que compra para bombar, até ao fim de 2029 (Regulamento Tarifário, art. 56.º, n.os 1 e 3). O armazenamento autónomo tem isenção parecida, com condições: `licenciamento-de-baterias`.
- **Tarifa social:** a isenção de a financiar dada ao armazenamento é só para quem usa **baterias** (art. 199.º-A, n.º 1, al. c)). Uma hídrica só escapa se a ligação não passar de 10 MVA (al. b)).

## Água e ambiente

- **Concessão:** captar água pública para energia, e fazer as obras para isso, exige concessão, até 75 anos (Lei 58/2005, arts. 61.º, als. d) e e), e 68.º, n.º 6). No fim, as obras revertem de graça para o Estado (art. 69.º, n.º 2, al. a)). Como se atribui: `mini-hidrica`.
- **Juntar bombas a uma central que já existe:** quem muda as condições da operação, por exemplo com obras, tem de pedir a revisão do título (DL 226-A/2007, art. 29.º, n.º 1, al. b)). Lemos que é o caso. Conta também o que disser o contrato de concessão (n.º 7), e o plano nacional admite que é preciso alterar alguns, como o da barragem do Cabril. A alteração pode ter AIA própria (DL 151-B/2013, art. 1.º, n.º 4).
- **Taxa de recursos hídricos:** na água bombada por grupos reversíveis, as componentes A e U descem 80 % (DL 97/2008, arts. 7.º, n.º 5, al. b), e 11.º, n.º 4, al. b)).
- **AIA:** a bombagem segue as linhas da hídrica e das barragens do DL 151-B/2013. Basta passar um limiar:
  - central de 20 MW ou mais; em área sensível, quase todas (anexo II, n.º 3, al. h)): `licenciamento-de-renovaveis`;
  - barragem ou reservatório acima dos limites de altura, volume, área ou coroamento (anexo II, n.º 10, al. g)): `mini-hidrica`;
  - barragem ou reservatório em que a água retida **nova ou a mais** passe de 10 milhões de m³: há sempre AIA (anexo I, n.º 15). Juntar bombas sem guardar mais água não entra nesta linha, mas pode entrar pela da alteração do projeto, acima.
- **A dispensa de AIA do armazenamento autónomo** até 50 MW/200 MWh (`licenciamento-de-baterias`) não diz «baterias», mas remete para outra linha do anexo, a das centrais em geral (Despacho Conjunto n.º 2 da APA e da DGEG, art. 3.º). Lemos que não dispensa reservatórios nem uma central hídrica. Confirma na APA.
- **Seca:** um circuito aberto depende da água que há. O gestor global vigia as cotas das grandes albufeiras e a bombagem e, se o abastecimento estiver em causa, pode propor reservas mínimas (DL 15/2022, anexo II, base III, n.º 2, al. i)).

## O que dá à rede

- **Desloca energia:** bombeia com sol ou vento a mais e turbina ao fim do dia.
- **Reserva e frequência:** uma central a bombar é também consumo que se pode desligar num instante. No plano de defesa português, as bombas são a primeira carga a cair quando a frequência desce [ENTSO-E, 20-03-2026].
- **Vários serviços ao mesmo tempo:** o titular de armazenamento pode prestá-los, se for tecnicamente possível (DL 15/2022, art. 80.º, n.º 1).
- **Inércia, tensão e arranque autónomo** são serviços de sistema não associados à frequência (art. 3.º, al. ppp)).
- **Arranque autónomo (black start):** arrancar sem ajuda da rede, para a reconstruir depois de um apagão. A lei exige pelo menos dois centros com essa capacidade ligados à rede de transporte (art. 101.º, n.º 5). Depois de um apagão total, os hídricos que o prestam podem, durante um dia, descer mais a albufeira e largar mais água do que os limites normais (n.º 8). **Quem arranca é a turbina, não a bombagem:** uma hídrica sem bombas também serve.

## O apagão de 28-04-2025

Factos do relatório final do painel europeu [ENTSO-E, 20-03-2026]. **As horas são de Portugal continental**; o relatório usa a hora de Espanha, uma a mais.

- **A bombagem estava a consumir** e foi cortada automaticamente às 11h33, como o plano prevê quando a frequência cai: cerca de 2100 MW em Portugal. O plano de defesa atuou como desenhado, mas não chegou para travar o colapso.
- **A reposição portuguesa** arrancou com as duas centrais que tinham arranque autónomo: uma hídrica no centro e uma a gás perto do Porto. O relatório não lhes dá o nome nem diz se a hídrica tem bombagem.
- **A hídrica** foi pedida às 11h35, trabalhava às 11h45 e disparou às 11h49. As tentativas seguintes falharam por problemas nos pequenos grupos auxiliares. Voltou às 14h40, disparou outra vez e ficou a partir das 15h13.
- **A central a gás** só arrancou às 15h38, disparou e recomeçou às 16h26.
- **A ligação a Espanha** deu tensão à rede portuguesa às 17h36. A rede de transporte ficou reposta às 23h22 e a distribuição às 3h00 do dia 29.
- **Depois:** a REN disse ao painel que passou de duas para quatro as instalações com arranque autónomo. As duas novas são hídricas.
- **Conclusão nossa:** o relatório não põe a bombagem, nem a falta dela, entre as causas. O corte das bombas aparece como resposta, já depois do ponto sem retorno. As causas estão em `bateria-na-rede`.

## Em Portugal

- **Continente:** há bombagem nas bacias do Cávado (Alto Rabagão, Vilarinho das Furnas, Venda Nova, Salamonde), do Douro (Torrão, Baixo Sabor, Foz Tua), do Mondego (Aguieira) e do Guadiana (Alqueva) [EDP, 2020], e em Gouvães, no Tâmega, desde 2022 (PNEC). A lista pode não estar completa: para a potência atual, manda ao Datahub da REN.
- **Metas:** o Plano Nacional Energia e Clima (PNEC 2030) aponta **3,6 GW de bombagem em 2025 e 3,9 GW em 2030**, e 0,5 e 2,0 GW de baterias (Resolução da AR 127/2025, tabela 27). A subida assenta na conversão de um grupo do Alto Lindoso, com 300 MW de bombagem. O próprio plano avisa que a generalidade dos outros projetos dificilmente fica pronta até 2030. Uma meta não é obra feita. A estratégia de armazenamento em consulta tem outros números: ver `bateria-na-rede`.
- **Madeira:** o sistema reversível da Calheta (Calheta III) tem 30 MW a turbinar e 16,5 MW a bombar [EEM, apresentação na ERSE, fevereiro de 2025]. A concessão da água de todo o aproveitamento foi atribuída à empresa elétrica regional pelo DLR 16/2026/M, em vigor desde 05-08-2026. Numa ilha sem ligação a outra rede, guardar energia permite aceitar mais vento e sol.
- **Açores:** a produção hídrica é exclusiva das concessionárias desses recursos (DLR 2/2026/A, art. 52.º, n.º 3). Se há alguma central reversível em construção está por confirmar: pergunta à EDA.

## Porque não serve para uma casa

A água guarda pouca energia por metro cúbico. Para tirar **10 kWh**, com 70 % de rendimento na descida, que é otimista para uma turbina tão pequena (`mini-hidrica`):

| Desnível | Água em cima | Dá para imaginar |
|---|---|---|
| 5 m (depósito no telhado) | Cerca de 1050 m³ | Mais de mil toneladas em cima da casa |
| 10 m | Cerca de 520 m³ | Dez piscinas de 50 m³ |
| 100 m (monte) | Cerca de 52 m³ | Uma piscina, e outro tanque em baixo |

- A conta: 10 kWh × 367 ÷ (desnível × 0,7).
- É preciso o mesmo volume em baixo, uma conduta, bomba, turbina e quem as mantenha. Uma bateria de 10 kWh cabe numa parede.
- Ainda falta a perda da subida: o ciclo de 80 % é de centrais grandes, não de uma bomba doméstica.
- **O que faz sentido em casa ou na quinta:** se já bombas água para regar, bomba com o sol e rega por gravidade depois. Guardas água, não eletricidade, e poupas a bateria.

## Confusões a corrigir

- **«Bombar água dá energia de graça.»** Perde-se cerca de um quinto em cada ciclo.
- **«A bombagem é energia renovável.»** É armazenamento: vale o que valer a eletricidade que a carregou.
- **«Portugal já tem gigawatts de baterias.»** Quase sempre é a bombagem somada.
- **«Com barragens não são precisas baterias.»** A bombagem dá horas; as baterias dão rapidez e cabem onde não há serra.
- **«Foi uma barragem com bombagem que religou o país.»** Foi uma hídrica e uma central a gás, com a ajuda da ligação a Espanha.
- **«Ponho um tanque no sótão e guardo o solar.»** Ver a conta.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, versão consolidada (Sistema Elétrico Nacional): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Lei n.º 58/2005, versão consolidada (Lei da Água): https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2005-34506275
- Decreto-Lei n.º 226-A/2007, versão consolidada (títulos de utilização dos recursos hídricos): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2007-34479475
- Decreto-Lei n.º 97/2008, versão consolidada (taxa de recursos hídricos): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2008-106966722
- Portaria n.º 464-A/2026/1, de 22 de outubro (ligação de armazenamento à rede pública): https://diariodarepublica.pt/dr/detalhe/portaria/464-a-2026-1184484214
- Despacho n.º 12991-A/2026, de 23 de outubro (controlo prévio do armazenamento): https://files.diariodarepublica.pt/2s/2026/10/206000002/0000200009.pdf
- Decreto-Lei n.º 151-B/2013, versão consolidada (regime de AIA; os anexos leem-se no diploma seguinte): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2013-70122774
- Decreto-Lei n.º 11/2023, de 10 de fevereiro (republica os anexos da AIA): https://files.diariodarepublica.pt/1s/2023/02/03000/0000300192.pdf
- Regulamento n.º 1218/2025 da ERSE (Regulamento Tarifário 2026-2029, texto original; o art. 56.º não mudou com o Regulamento n.º 1530/2026): https://www.erse.pt/media/4xwh3all/regulamento-2-2025-numera%C3%A7%C3%A3o-erse-_aprova-rt-se.pdf
- Resolução da Assembleia da República n.º 127/2025, de 10 de abril (PNEC 2030): https://diariodarepublica.pt/dr/detalhe/resolucao-assembleia-republica/127-2025-914597185
- Decreto Legislativo Regional n.º 16/2026/M, de 4 de agosto (concessão da Calheta): https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/16-2026-1154275226
- Decreto Legislativo Regional n.º 2/2026/A, de 21 de janeiro (sistema elétrico dos Açores): https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/2-2026-1017369036

### Normas e standards

- IEC 60041:1991 (ensaios de receção no local de turbinas, bombas de acumulação e turbinas-bombas de qualquer tamanho; serve para provar o rendimento prometido no contrato): https://webstore.iec.ch/en/publication/154
- IEC 62006:2010 (ensaios de receção de pequenas centrais hidroelétricas, até cerca de 15 MW por grupo): https://webstore.iec.ch/en/publication/6286

### Outras fontes

- [ENTSO-E, 20-03-2026] Relatório final do incidente de 28-04-2025: https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/Final%20Report%20on%20the%20Grid%20Incident%20in%20Spain%20and%20Portugal%20on%2028%20April%202025.pdf
- [PNNL, 2019] Custos e desempenho das tecnologias de armazenamento, bombagem e baterias: https://www.energy.gov/sites/prod/files/2019/07/f65/Storage%20Cost%20and%20Performance%20Characterization%20Report_Final.pdf
- [PNNL, 2020] Bombagem, metodologia de custos e desempenho: https://www.pnnl.gov/sites/default/files/media/file/PSH_Methodology_0.pdf
- [EIA] Rendimento medido de baterias e bombagem nos Estados Unidos em 2019: https://www.eia.gov/todayinenergy/detail.php?id=46756
- REN Datahub, balanço mensal (produção por bombagem, consumo das bombas, potência): https://datahub.ren.pt/pt/eletricidade/balanco-mensal/
- [REN, relatório semanal] Semana 45 de 2026, acumulado até 11-11-2026 (4220 GWh de produção por bombagem, 5299 GWh de consumo das bombas): https://datahub.ren.pt/media/bluedgmo/weekly-report-2026_45.pdf
- [EDP, 2020] Centrais reversíveis em Portugal, apresentação: https://gesel.ie.ufrj.br/wp-content/uploads/2022/06/52_Filipe-Duarte-EDP.pdf
- APA e DGEG, Despacho Conjunto n.º 2, de 31-07-2025 (armazenamento e AIA): https://www.dgeg.gov.pt/media/qygibgrz/apa_dgeg_2_armazenamento-de-energia-el%C3%A9trica-1.pdf
- [EEM, apresentação na ERSE, fevereiro de 2025] Sistema elétrico da Madeira: https://www.erse.pt/media/iraf5mce/painel-i-4%C2%BA-orador_-francisco-taboada_eem.pdf
