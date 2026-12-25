---
name: bateria-na-rede
description: "Explica o armazenamento à escala da rede em Portugal: metas do PNEC e da Estratégia Nacional de Armazenamento, capacidade real e projetos, leilões de títulos de reserva de capacidade, serviços de sistema da REN (FCR, aFRR, mFRR, RR, tensão, black start), mercados MIBEL, curtailment, mecanismo de capacidade, requisitos grid-forming e a lição do apagão ibérico. Usa quando o utilizador pergunta como se ganha dinheiro com uma bateria utility-scale, o que são serviços de sistema, como obter capacidade de injeção, ou como se liga um BESS à RNT/RND."
---

# Bateria na rede

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Não cites de memória metas, capacidades instaladas, preços de leilão nem valores de mercados.** Mudam todos os meses: manda confirmar na REN Datahub, na ERSE, na DGEG e no OMIE.
- Distingue **bombagem hidroelétrica** de **baterias**, e **potência de ligação** de **potência em exploração** de **pipeline em desenvolvimento**. As fontes divergem por definição.
- Distingue **título de reserva de capacidade** (direito de ligação), **licença de produção e exploração** (DGEG) e **remuneração** (mercado, serviços, mecanismo de capacidade). Um não implica os outros.
- Não prometas receita: o modelo de negócio depende de spreads, serviços e regulação futura, e a própria ENAE alerta para canibalização (mais baterias a competir pelas mesmas horas).
- Sem marcas de promotores ou fabricantes.
- Para a atividade e os títulos em geral, `licenciamento-de-baterias`; para segurança, `seguranca-de-baterias`; para empresa behind-the-meter, `bateria-na-empresa`; para postos, `bateria-em-postos`.

## O que perguntar primeiro

1. **É promotor, investidor, proprietário de um centro eletroprodutor ou só curioso?**
2. **Que serviço quer prestar:** arbitragem, serviços de sistema, capacidade, backup de rede, black start?
3. **Já tem TRC ou terreno?** Ou quer entrar num leilão?
4. **Que tamanho e duração** considera (MW e horas)?
5. **Onde liga:** RNT (REN) ou RND (E-REDES), e em que tensão?

## Quem faz o quê

- **REN**: operador da RNT e gestor global do sistema (GGS). Define os serviços de sistema no Manual de Procedimentos da Gestão Global do Sistema (MPGGS), aprovado pela Diretiva n.º 9/2025 da ERSE.
- **E-REDES**: a ORD no continente.
- **ERSE**: regula, aprova regulamentos, tarifas e períodos horários.
- **DGEG**: licencia as atividades do setor elétrico e os títulos de produção e armazenamento.
- **OMIP/OMIE**: mercados organizados (futuros e diário).

## Metas e planeamento

- O **PNEC 2030 revisto** foi aprovado pela Resolução da Assembleia da República n.º 127/2025 e fixa metas para baterias e bombagem em 2030. Confirma os valores no documento.
- A **ENAE** (Estratégia Nacional de Armazenamento de Energia), proposta do Governo que esteve em consulta de 28-08 a 30-09-2026 e continua «em análise», sem aprovação publicada (lido a 23-12-2026), aponta metas de armazenamento total de 6,9 GW em 2030 e 9,76 GW em 2040 [DGEG, consulta pública da ENAE]. Não altera leis, não cria apoios nem atribui capacidade de rede [advogados, análise]: é orientação.
- **Não são a mesma coisa:** a meta total de armazenamento da ENAE soma bombagem e baterias. Dizer "a meta de baterias é o total" é o erro mais comum.
- Os estudos da ENAE concluem que durações de cerca de 4 horas captam a maior parte dos benefícios, sem ganho evidente para durações superiores na integração de renováveis e arbitragem [INESC TEC, estudo].

## Capacidade real: o que existe

- **A bombagem domina** o armazenamento português. A potência de ligação registada pela REN, a capacidade "em exploração" da ENAE e os números das associações diferem porque medem coisas diferentes.
- **As baterias são uma fração pequena**, apesar de terem crescido em 2026: a REN publica a potência de ligação mensalmente no Datahub.
- **Projetos:** há baterias autónomas comerciais, híbridos solares e grandes projetos em licenciamento ou construção. Estados e números concretos mudam: confirma na DGEG, na REN e na imprensa da especialidade.
- **Pipeline não é capacidade:** a ENAE e o Governo falam de projetos "em desenvolvimento" e "em finalização", que não estão em serviço.

## Leilões de capacidade de injeção

- Para armazenamento autónomo acima de 1 MW é preciso um **TRC** antes da licença de produção (DL 15/2022, art. 18.º), por acesso geral, acordo com o operador ou procedimento concorrencial. A hibridização está dispensada (n.º 3, al. b)): ver `licenciamento-de-baterias`. A DGEG tem publicada uma suspensão dos pedidos novos por acesso geral; se abrange o armazenamento autónomo está por confirmar, por isso pede-lhe resposta escrita antes de investir (ver `licenciamento-de-renovaveis`).
- Em 2026 abriram os primeiros procedimentos concorrenciais para TRC de armazenamento autónomo e de renovável com armazenamento colocalizado (Despachos n.º 12924-C/2026 e 12924-B/2026, de 22-10). O leilão é de relógio ascendente, em €/MVA, por localização na RNT, e **é o promotor que paga** pela capacidade. No autónomo, a receita vai 70 % para o Sistema Elétrico Nacional (abate às tarifas) e 30 % para os municípios (Programa do Procedimento).
- **Não há tarifa garantida, prémio nem contrato por diferenças:** as receitas vêm do mercado, de contratos bilaterais e de serviços de sistema.
- O leilão de 2026 **não é** o "leilão de serviços de sistema" anunciado em 2025, com remuneração de disponibilidade. A confusão vem de ambos terem sido anunciados com a mesma dimensão em MVA. A associação do setor nota que o promotor fica exposto ao mercado sem mecanismo de capacidade [APREN, posição].
- **Estado, lido na DGEG a 23-12-2026:** os dois leilões recebem candidaturas **até às 23h59 de 05-01-2027**, prazo prorrogado a 22-12-2026 (ata n.º 4 de cada júri). Só depois há qualificação e licitação: ainda não há vencedores nem preços. Depois dessa data, volta à página da DGEG antes de responder.
- **O que exigem** [DGEG, peças dos procedimentos]:

| | Armazenamento autónomo | Renovável com armazenamento colocalizado |
|---|---|---|
| Capacidade total | Até 750 MVA | Até 300 MVA |
| Potência da bateria | Pelo menos 100 % da capacidade atribuída | Pelo menos 20 % da capacidade atribuída |
| Duração | Pelo menos 4 horas à potência máxima de injeção | Pelo menos 4 horas à potência máxima de injeção |

- **No autónomo**, a rede pode cortar injeção ou carregamento até 500 horas equivalentes por ano, somando os dois sentidos (Programa do Procedimento). A licença de exploração tem de sair em 42 meses a contar do TRC, 48 com AIA ou análise de incidências; em ZAER, 36 e 42 (Caderno de Encargos, cláusula 18.ª).

## Serviços de sistema da REN

- **FCR** (contenção da frequência): ativação em segundos para desequilíbrios até 1 500 MW, entre 15 e 30 s para 1 500-3 000 MW.
- **aFRR** (restabelecimento automático): atuação até 30 s, concluída em 5 min; tem produtos de **banda** e de **energia**.
- **mFRR** (restabelecimento manual): ativação total em 12,5 min (MPGGS, tabela 12). O MPGGS tem ainda um produto transitório de **reserva rápida**, também manual, com ativação total de 1 a 10 min (tabela 17): não é a mFRR normalizada.
- **RR** (reserva de reposição): 30 min.
- **Serviços não ligados à frequência:** controlo de tensão (obrigatório e não remunerado dentro dos intervalos do Regulamento das Redes; contratado bilateralmente fora deles), injeções rápidas de reativa, inércia, corrente de curto-circuito.
- **Black start:** o DL 15/2022 exige pelo menos dois centros ligados à RNT com capacidade de arranque autónomo.
- O art. 80.º permite vários serviços em simultâneo quando tecnicamente viável, nos termos do MPGGS. Os operadores de rede podem deter armazenamento prioritariamente para serviços de sistema.
- O MPGGS prevê unidades de armazenamento habilitadas e agregação de instalações abaixo de 1 MW; para aFRR e mFRR há um mínimo de oferta de 1 MW, admitindo unidades agregadas.
- **Plataformas europeias:** a REN usa MARI (mFRR) desde 28-11-2024; a adesão a PICASSO (aFRR) não está confirmada; as operações no TERRE (RR) terminaram a 30-12-2025.

## Mercados de energia e curtailment

- **MIBEL/OMIE:** mercado diário e intradiário, com negociação em unidades de 15 minutos desde 2025. Há horas com preços zero ou negativos, que são as melhores para carregar.
- **Arbitragem:** carregar quando o preço é baixo ou negativo e descarregar quando é alto, contando rendimento round-trip e degradação.
- **Curtailment:** cortes de produção renovável por excesso ou restrições de rede. A ERSE publica uma avaliação de necessidades de flexibilidade para Portugal, com projeções de curtailment para 2030 e 2035; não há série oficial anual consolidada de curtailment realizado. A bateria só captura valor do curtailment se houver limite de injeção ou contrato que o remunere.
- **Interligação com Espanha:** capacidade limitada e frequentemente congestionada; os valores atuais estão na REN.

## Como uma bateria utility-scale ganha dinheiro

1. Arbitragem no mercado diário e intradiário (depende do spread, muito variável).
2. Serviços de sistema remunerados (aFRR banda e energia, mFRR, RR, tensão contratada, black start). A FCR é obrigatória e não remunerada nos termos do MPGGS, salvo disposição contratual em contrário.
3. Mecanismos de capacidade (em Portugal, ainda em preparação).
4. Contratos bilaterais ou PPA e otimização de um centro eletroprodutivo associado.
5. Evitar curtailment, quando remunerado.

**Reserva de segurança e mecanismo de capacidade:** a reserva de segurança existe desde a Portaria n.º 41/2017, mas não houve leilão em 2025. O novo mecanismo de capacidade, previsto no art. 100.º do DL 15/2022, foi pré-notificado à Comissão Europeia em 30-11-2026 e deverá abrir a produção, armazenamento (incluindo bombagem) e resposta da procura; o primeiro leilão é esperado até ao fim de 2027. Sem normativo publicado, não prometas valores nem datas exatas.

## Requisitos técnicos e grid-forming

- A **Portaria n.º 464-A/2026/1**, em vigor desde 23-10-2026, fixa as condições técnicas de ligação de armazenamento à RESP e exige capacidades de formação de rede. Aplica-se aos pedidos de ligação novos; instalações existentes só são abrangidas nos casos de alteração significativa previstos na portaria.
- **O tipo decide**, e conta a maior de duas potências de injeção: a da bateria ou a da central com que se combina (art. 2.º, n.º 3). Tipo A, de 0,8 kW a menos de 1 MW; B, até 10 MW; C, até 45 MW; D, 45 MW ou mais, ou ligação a 110 kV ou mais.
- **Grid-forming e inércia sintética:** obrigatórios no tipo D e em qualquer ligação à RNT (art. 4.º, n.º 3, al. a); anexo II, art. 5.º, tabela 1). Nos tipos A, B e C, o grid-forming aplica-se quando o TRC, o título ou as peças do leilão o preveem; no tipo A não se exige inércia sintética. No tipo C os textos não coincidem: o art. 4.º, n.º 3, al. b), dá os requisitos como obrigatórios sem essa condição. Confirma com o operador.
- **Na distribuição**, a bateria tem de saber operar também em grid-following, e é o operador que indica o modo (art. 4.º, n.º 4).
- **Todas menos o tipo A** têm de estar aptas a prestar FCR, aFRR e mFRR, controlo de tensão e reativa (art. 2.º, n.os 11 e 14). Acima de 1 MW há medidas em tempo real e comando pelo gestor global; na distribuição, a partir de 250 kVA de injeção, também pelo operador de rede (n.os 7 e 10).
- **A partir de 500 kW**, a bateria passa sozinha de carga a injeção em subfrequência e desliga-se por frequência (art. 2.º, n.os 17 e 18). O titular mantém a conformidade durante toda a vida da instalação e avisa se perder funções (art. 7.º).
- A bombagem e o armazenamento que já dão inércia síncrona ficam excluídos desta obrigação.
- A UE está a rever o RfG; Portugal decidiu não esperar [imprensa da especialidade].

## O apagão ibérico de 28-04-2025

- Ocorreu às 11h33 em Portugal continental, com colapso de tensão e frequência e separação da Península da Zona Síncrona da Europa Continental. O relatório factual da ENTSO-E saiu em 03-10-2025 e o final em 20-03-2026.
- Conclusão da ENTSO-E: combinação de muitos fatores, com oscilações, lacunas no controlo de tensão e reativa, práticas divergentes entre países, reduções rápidas de produção e desligamentos em cascata. Não houve causa única.
- O relatório analisa conversores com controladores de amortecimento, incluindo "ESS with a power converter, such as a BESS", e conclui que os controladores POD amorteceram a oscilação interárea. É um estudo genérico, não prova do que faltou no dia 28.
- **Black start:** a reposição depende de arranque autónomo. A ERSE mostrou atrasos no arranque em relação ao previsto contratual, e os contratos de arranque autónomo mudaram em 2026.
- As associações pedem controlo dinâmico de tensão por renováveis, armazenamento e inversores grid-forming. É posição de associação, não conclusão da ENTSO-E.
- O pacote pós-apagão do Governo incluiu reforço de equipamentos de rede, black start, leilões e isenções ambientais. A ENAE e o mecanismo de capacidade vêm em parte daí.

## Ligação à rede e ambiente

- Acesso com restrições regulado pela ERSE (art. 52.º-A do DL 15/2022, aditado pelo DL 130/2026).
- Acima de 50 MVA liga-se à RNT; até 50 MVA, à distribuição. De 10 MVA para cima pode ser ao contrário, com acordo entre os operadores (Regulamento de Relações Comerciais, Regulamento n.º 827/2023).
- **AIA:** no armazenamento autónomo, há dispensa de AIA abaixo de 50 MW/200 MWh (20 MW/80 MWh em áreas sensíveis); acima há AIA, salvo as isenções do DL 130/2026: um grande projeto de baterias no Carregado ficou sujeito por ultrapassar os limiares. As condições, e o caso do colocalizado, estão em `licenciamento-de-baterias`.

## Comparação com Espanha

Espanha tem muito mais solar e mais bombagem, uma meta de armazenamento muito maior e um mecanismo de capacidade já aprovado pela Comissão Europeia e com mercado criado em 2026. Também estava longe da meta de baterias: mais planeamento não significa mais baterias instaladas. Portugal tem um sistema menor e uma meta absoluta menor. Não compares metas em GW sem comparar tamanho do consumo.

## Confusões a corrigir

- **«A meta de 6,9 GW até 2030 é de baterias.»** É o total da ENAE, com bombagem; o PNEC tem outros valores. Confirma as metas nos documentos.
- **«O leilão de 2020 adjudicou baterias.»** Adjudicou potência solar com uma percentagem mínima de armazenamento; a bateria efetivamente construída é desconhecida.
- **«Já há centenas de MW de baterias em Portugal.»** A potência em serviço é muito menor; as centenas de MW estão em desenvolvimento ou licenciamento. Vê o Datahub da REN.
- **«O leilão de 2026 paga serviços de sistema.»** É um leilão de títulos de ligação, em que o promotor paga; a remuneração vem depois.
- **«O resultado do leilão de baterias já saiu.»** A 23-12-2026 ainda se recebiam candidaturas.
- **«A ENAE é lei.»** É estratégia em consulta; não cria regras nem apoios.
- **«Armazenamento é uma fonte renovável.»** Não é; armazena energia.
- **«O leilão solar de 2020 já construiu tudo.»** A execução atrasou-se e a componente de bateria construída é desconhecida.
- **«Serviços de sistema são a mesma coisa que TRC.»** Um é capacidade de injeção, o outro é remuneração de serviços.
- **«Inércia só se obtém com máquinas síncronas.»** Inversores grid-forming podem dar inércia sintética, e a Portaria 464-A/2026/1 o exige em certos casos.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Decreto-Lei n.º 99/2024, de 3 de dezembro (armazenamento e hibridização): https://files.diariodarepublica.pt/1s/2024/12/23400/0000200217.pdf
- Decreto-Lei n.º 130/2026, de 29 de junho (alterações ao SEN): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Portaria n.º 464-A/2026/1, de 22 de outubro (ligação de armazenamento à RESP): https://diariodarepublica.pt/dr/detalhe/portaria/464-a-2026-1184484214
- Despacho n.º 12924-C/2026, de 22 de outubro (leilão de armazenamento autónomo): https://diariodarepublica.pt/dr/detalhe/despacho/12924-c-2026-1184835251
- Regulamento n.º 827/2023 da ERSE (relações comerciais): https://diariodarepublica.pt/dr/detalhe/regulamento/827-2023-216305857
- Resolução da Assembleia da República n.º 127/2025, de 10 de abril (PNEC 2030): https://diariodarepublica.pt/dr/detalhe/resolucao-assembleia-republica/127-2025-914597185
- Regulamento (UE) 2016/631 (RfG): https://eur-lex.europa.eu/eli/reg/2016/631/oj

### Normas e standards

- IEC 62933-5-2:2025 (segurança de sistemas de armazenamento eletroquímicos ligados à rede): https://webstore.iec.ch/en/publication/68297
- IEC 62933-5-1:2024 (considerações de segurança para sistemas EES ligados à rede): https://webstore.iec.ch/en/publication/72239
- EN 50549-2:2019+A1:2023 (ligação de geradores à rede de distribuição MT): https://www.evs.ee/en/evs-en-50549-2-2019-a1-2023-consolidated

### Outras fontes

- REN Datahub, balanço mensal: https://datahub.ren.pt/pt/eletricidade/balanco-mensal/
- ERSE, Manual de Procedimentos da Gestão Global do Sistema (Diretiva n.º 9/2025): https://www.erse.pt/media/q10chfti/mpggs_articulado-250911.pdf
- ERSE, avaliação de necessidades de flexibilidade para Portugal (jul. 2026): https://www.erse.pt/media/q5adgd4g/report-flexibility-needs-assessment-for-portugal.pdf
- ENTSO-E, relatório final do incidente ibérico de 28-04-2025: https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/Final%20Report%20on%20the%20Grid%20Incident%20in%20Spain%20and%20Portugal%20on%2028%20April%202025.pdf
- ENTSO-E, página do apagão ibérico: https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/
- ENAE, consulta pública: https://participa.pt/pt/consulta/estrategia-nacional-de-armazenamento-de-energia-enae
- [DGEG, consulta pública da ENAE] Notícia de 07-09-2026 (metas de 6,9 GW em 2030 e 9,76 GW em 2040; ainda com o prazo de 16-09-2026, que a página da consulta mostra prolongado até 30-09-2026): https://www.dgeg.gov.pt/pt/destaques/consulta-publica-estrategia-nacional-de-armazenamento-de-energia-enae
- E-REDES, Anexo II - condições técnicas para BESS (nov. 2026): https://www.e-redes.pt/sites/eredes/files/2026-11/Anexo%20II%20-%20Condicoes%20Tecnicas%20-%20Protecoes%20de%20Interligacao%20e%20Sistema%20de%20Oscilopertubografia_BESS.pdf
- DGEG, armazenamento autónomo, Programa do Procedimento: https://www.dgeg.gov.pt/media/j0xd1uxq/20261022_pp_aa.pdf
- DGEG, armazenamento autónomo, Caderno de Encargos: https://www.dgeg.gov.pt/media/mqgd4pqp/20261022_ce_aa.pdf
- DGEG, armazenamento autónomo, ata n.º 4 do júri (prazo até 05-01-2027): https://www.dgeg.gov.pt/media/jwrmuolf/ata_n4_armazenamento_autonomo_final_signed_signed_signed_signed_dg.pdf
- DGEG, procedimento concorrencial para renovável com armazenamento colocalizado: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-centros-eletroprodutores-renovaveis-com-armazenamento-colocalizado/
- DGEG, procedimento concorrencial para armazenamento autónomo: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-instalacoes-de-armazenamento-autonomo-de-eletricidade/
- OMIE, informe anual 2025: https://www.omie.es/sites/default/files/2026-03/informe-anual-2025-pt_0.pdf
