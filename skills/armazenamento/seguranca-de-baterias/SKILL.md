---
name: seguranca-de-baterias
description: "Explica a segurança das baterias estacionárias em Portugal: fuga térmica, gases e risco de deflagração, extinção, normas de produto e de instalação, Regulamento (UE) 2023/1542, SCIE e RTIEBT, requisitos de ligação à rede, cibersegurança e seguros. Usa quando o utilizador pergunta se uma bateria é segura, onde a pode instalar, que norma ou certificação deve exigir, o que fazer num incêndio de bateria ou se a apólice cobre a bateria."
---

# Segurança de baterias estacionárias

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Nunca digas que um equipamento é seguro porque tem marcação CE ou um certificado.** A marcação CE cobre as diretivas aplicáveis ao produto; não substitui as regras de instalação, de incêndio nem de ligação à rede.
- Distingue sempre as camadas: **produto** (bateria e conversor), **instalação** (elétrica, ventilação, compartimentação), **incêndio** (SCIE) e **rede** (RfG e requisitos do operador). Cada uma responde a uma pergunta diferente e somam-se.
- Em caso de incêndio, gás ou cheiro estranho: manda chamar o 112 e afastar pessoas. Não mandes ninguém apagar uma bateria em fuga térmica.
- Não dês distâncias de segurança como se fossem lei portuguesa: a lei não fixa distâncias de separação por incêndio para BESS. O Despacho Conjunto APA/DGEG n.º 2/2025 exige 5 m entre a instalação e a vedação no âmbito da AIA, que não é uma distância de combate a incêndio. Diz de onde vêm as outras (normas dos EUA, seguradoras) com quem as diz [NFPA 855; seguradora].
- Não dês de memória datas de obrigações do Regulamento (UE) 2023/1542 nem limiares de potência: mudam por atos delegados e por alterações legais. Confirma na EUR-Lex ou na APA.
- Para o licenciamento (DGEG, TRC, AIA), usa a skill `licenciamento-de-baterias`. Para a bateria do carro, `baterias`; para V2G/V2H, `carregar-em-casa`.

## O que perguntar primeiro

1. **Onde é a bateria:** casa, empresa, posto de carregamento, contentor ao ar livre, ligação à RNT/RND. Muda a norma de incêndio e a de rede.
2. **Está dentro de um edifício ou ao ar livre?** Uma garagem, uma cave e um contentor têm cenários de gases diferentes.
3. **Química, potência e energia** (kW e kWh), e quem instala (instalador registado, entidade instaladora).
4. **O que quer saber:** comprar, instalar, certificar, fazer seguro, responder a um incidente.

## As camadas, por pergunta

| Pergunta | Instrumento |
|---|---|
| A célula ou a bateria é segura? | IEC 62619, IEC 63056 |
| O sistema BESS é seguro? | IEC 62933-5-1, -5-2, -5-3 |
| O conversor é seguro? | IEC 62477-1, IEC 62109-1/-2, IEC 62040-1 |
| Como se instala e ventila? | IEC 60364-5-57, IEC 60364-8-82, IEC 62485-5, RTIEBT |
| Como liga à rede? | EN 50549-1/-2, Regulamento (UE) 2016/631 (RfG), Portaria n.º 73/2020 |
| Que ensaios de fogo? | UL 9540A (método de ensaio), NFPA 855 (instalação, EUA) |
| O que exige a UE do produto? | Regulamento (UE) 2023/1542 |
| Que regra de incêndio em Portugal? | DL 220/2008 (RJ-SCIE) e Portaria 1532/2008 (RT-SCIE) |
| Resíduos e reciclagem? | Regulamento 2023/1542; DL 152-D/2017 (UNILEX) |

Uma norma de produto não substitui a de instalação, nem a de rede, nem a de incêndio.

## Normas de produto, em resumo

- **IEC 62619**: segurança de células e baterias de lítio em aplicações industriais, incluindo estacionárias. Tem ensaios de abuso térmico, curto-circuito externo e interno, sobrecarga, descarga forçada e propagação no sistema, além de requisitos de BMS. É a norma "guarda-chuva".
- **IEC 63056**: requisitos específicos de segurança de células e baterias de lítio para sistemas de armazenamento de energia.
- **IEC 62933-5-1**: quadro geral de identificação de perigos e avaliação de risco de sistemas integrados na rede. **IEC 62933-5-2**: segurança ao nível do sistema eletroquímico ligado à rede, ao longo do ciclo de vida. **IEC 62933-5-3**: modificações não planeadas (aumento de capacidade, peças não originais, baterias reutilizadas).
- **IEC 62477-1**: segurança de sistemas de eletrónica de potência. **IEC 62109-1/-2**: segurança de conversores fotovoltaicos, com entradas de bateria e inversores multimodo. **IEC 62040-1**: UPS.
- **UL 9540** certifica o sistema completo (EUA/Canadá); **UL 9540A** é só um método de ensaio de propagação de fuga térmica, sem aprovar nem reprovar. **NFPA 855** é a norma de instalação norte-americana, não é lei em Portugal.
- **VDE-AR-E 2510-50** é uma regra de aplicação alemã para BESS de lítio doméstico e pequeno comércio, frequentemente pedida por instaladores, seguradoras e concursos.

Diz sempre que a compra de um equipamento deve ser decidida pela documentação do fabricante (declaração de conformidade, relatórios de ensaio, manual, garantia) e pela adequação do instalador, não pelo rótulo.

## Regulamento (UE) 2023/1542

- Para o regulamento, uma bateria doméstica é uma **bateria industrial**: a categoria "sistema de bateria estacionário de armazenamento de energia" (SBESS) é uma bateria industrial, "independentemente do local onde é utilizada e de quem a utiliza" (art. 3.º, n.º 1, alínea 15)).
- O art. 12.º e o Anexo V exigem que a documentação técnica demonstre segurança em operação normal, ensaiada para: ciclos térmicos, curto-circuito externo, sobrecarga, sobredescarga, sobretemperatura, propagação térmica, danos mecânicos, curto-circuito interno, abuso térmico, ensaio de fogo e emissão de gases. Cada parâmetro aplica-se onde o perigo correspondente existe nas condições de uso previstas pelo fabricante. A obrigação é de resultado e de documentação, não de certificação por organismo notificado.
- Datas principais, na versão consolidada de 11-11-2026 (confirma se há outra mais recente):
  - **18-08-2024:** documento com desempenho e durabilidade, para industriais acima de 2 kWh (art. 10.º, n.º 1), e estado de saúde no BMS (art. 14.º, n.º 1).
  - **18-08-2025:** símbolo de recolha seletiva (art. 13.º, n.º 4).
  - **18-08-2026**, ou 18 meses após o ato de execução, se for depois: rótulo com informações gerais (art. 13.º, n.º 1).
  - **18-02-2027:** código QR e passaporte (arts. 13.º, n.º 6, e 77.º, n.º 1).
  - **18-08-2027:** diligência devida, adiada pelo Regulamento (UE) 2025/1561 (art. 48.º). Na mesma data, ou 18 meses após o ato delegado, se for depois, valores mínimos de desempenho (art. 10.º, n.º 2).
  - **18-08-2028**, ou 24 meses após o ato delegado, se for depois: informação sobre conteúdo reciclado; percentagens mínimas a partir de **18-08-2031** (art. 8.º, n.os 1 e 2).
- O passaporte aplica-se a baterias industriais acima de 2 kWh (e às LMT e EV), com QR a partir da mesma data. O estado de saúde tem de estar acessível, por leitura, ao comprador legítimo ou a terceiros que atuem em seu nome, como operadores independentes e gestores de resíduos, também para avaliar o valor residual (art. 14.º, n.º 2).
- **Segunda vida:** quem prepara para reutilização, reorienta ou remanufatura e coloca no mercado é considerado fabricante (art. 38.º, n.º 11), refaz a avaliação de conformidade e a documentação de segurança (art. 12.º, n.º 2) e assume a responsabilidade de produtor. A bateria leva **passaporte novo, ligado ao original** (art. 77.º, n.º 7), e **rótulo novo** que diz que mudou de estado (art. 13.º, n.º 9). Quem compra uma deve pedir a declaração de conformidade, o rótulo e, a partir de 18-02-2027, o passaporte.
- **Em Portugal** o produtor regista-se no SILIAMB, financia a gestão dos resíduos (sistema individual ou entidade gestora licenciada) e entrega declarações anuais até 31 de março. A APA tem as FAQ e a lista de entidades gestoras.

## Segurança contra incêndio em Portugal

- **RJ-SCIE** (DL 220/2008, alterado) e **RT-SCIE** (Portaria 1532/2008, alterada pela Portaria 135/2020).
- O **RT-SCIE, art. 70.º**, exige que as baterias de acumuladores acima de **1 000 VAh** (cerca de 1 kWh: quase todas as domésticas) fiquem em local separado do resto do edifício por elementos com a resistência ao fogo dos locais de risco C, com acesso reservado a pessoal de exploração ou manutenção e sinalização. O art. 71.º exige evacuação do ar direta para o exterior; se a ventilação for mecânica, os ventiladores têm de ser apoiados por fonte de emergência e a sua paragem tem de cortar a carga.
- **Dentro de casa também se aplica.** O interior de cada habitação está fora do regime geral de incêndio, mas não das condições de segurança das **instalações técnicas** (DL 220/2008, art. 3.º, n.º 4), que são o título do RT-SCIE onde estão os arts. 70.º e 71.º. É o que resulta da letra dos dois textos [leitura nossa]: não encontrámos posição da ANEPC sobre baterias domésticas. Diz a regra e manda confirmar com quem fiscaliza, antes de instalar.
- **Ao ar livre**, o art. 70.º, n.º 2, só prevê transformadores e geradores. Não menciona baterias: não é uma proibição, é uma lacuna. Trata o caso com quem fiscaliza: a câmara na 1.ª categoria de risco, a ANEPC nas outras (DL 220/2008, art. 5.º, n.º 1).
- O **RTIEBT** (Portaria 949-A/2006), secção 551.8, pede para a bateria fixa um local afeto a serviços elétricos ou um recinto fechado de acesso condicionado (551.8.2.1); até 1 000 VAh aceita outro local, desde que ventilado (551.8.2.6). A ventilação pode ser dispensada com acumuladores que não libertem gases explosivos e carregador adequado (551.8.2.3), mas o art. 71.º do RT-SCIE não tem essa dispensa. A fórmula de caudal é a clássica de gases de carga de chumbo-ácido; para lítio, a fuga térmica exige análise própria (deteção de gás, ventilação de emergência, alívio de deflagração), segundo a IEC 62485-5 e a IEC 62933-5-2.
- Não há orientação técnica nacional específica para BESS de lítio publicada que se possa citar como regra: a lista de notas técnicas da ANEPC (NT 01 a 29, consultada a 25-12-2026) não tem nenhuma sobre baterias nem sobre fotovoltaico [ANEPC, notas técnicas].
- O manual da ANEPC de emergências com matérias perigosas inclui o Guia 147 para baterias de ião de lítio: isolar, evacuar, usar proteção respiratória de pressão positiva, atenção ao fluoreto de hidrogénio e água pulverizada em incêndio grande.

## Fuga térmica, gases e deflagração

- A **fuga térmica** é uma reação exotérmica autossustentada (abuso térmico, elétrico ou mecânico) que aquece a célula, liberta gases e pode propagar às vizinhas.
- O gás ventilado é uma mistura **inflamável e tóxica**: H₂, CO, CO₂, CH₄, hidrocarbonetos, solventes e, em certas condições, HF. Não digas que é "só hidrogénio".
- Num compartimento fechado (garagem, cave, contentor) pode acumular-se e deflagrar com uma fonte de ignição. A ventilação de emergência e os painéis de alívio de pressão são medidas de projeto.
- **Extinção:** para o utilizador, a prioridade é sair da área e ligar 112. Arrefecer com água (sem a lançar sobre equipamento energizado), proteger as exposições e monitorizar temperatura e gases são ações dos bombeiros treinados. Extintores gasosos ou de pó abafam a chama, não travam a fuga térmica, e podem esgotar-se numa única descarga.
- O lado DC da bateria continua energizado mesmo com o inversor desligado: o seccionamento separa os circuitos, mas não descarrega a bateria, e os terminais podem manter tensão perigosa.

## Ligação à rede

- O **Regulamento (UE) 2016/631** (RfG) categoriza os módulos geradores em Tipos A a D. Em Portugal continental, o Manual de Ligações da E-REDES fixa os limiares (Tipo A desde 0,8 kW, B a partir de 1 MW, C a partir de 10 MW, D a partir de 45 MW ou ligação a 110 kV ou mais). Os requisitos são cumulativos.
- A **Portaria n.º 73/2020** define requisitos de ligação à RESP; a **Portaria n.º 464-A/2026/1** fixa as condições técnicas de ligação de armazenamento, e a E-REDES publicou em novembro de 2026 o Anexo II com condições técnicas de proteções e osciloperturbografia para BESS.
- Para o armazenamento autónomo, a E-REDES segue o mesmo procedimento de ligação das instalações de produção: TRC, título de controlo prévio e pedido de ligação. A hibridização dispensa TRC novo: ver `licenciamento-de-baterias`.
- A normativa de rede europeia está a ser revista (RfG 2.0, com regras para módulos de armazenamento): até estar adotada, vale o Regulamento de 2016.

## Cibersegurança

- **CRA** (Regulamento (UE) 2024/2847): produtos com elementos digitais, incluindo inversores e portais na nuvem. As obrigações principais aplicam-se a partir de 11-12-2027; a comunicação de vulnerabilidades exploradas e de incidentes graves desde 11-09-2026.
- **NIS2 em Portugal**: DL n.º 125/2025, que aprova o regime de cibersegurança; o setor da energia, incluindo agregadores e armazenamento, está nos setores abrangidos.
- O acesso remoto e a dependência de nuvens fora da UE são riscos discutidos na UE, documentados por associações, consultoras e imprensa. Não há conclusão vinculativa publicada sobre fabricantes concretos: não digas que uma marca é insegura.

## Seguros e fim de vida

- Seguradoras pedem, em regra, certificação de produto, ensaios reconhecidos, separação entre unidades, deteção de gás, ventilação, alívio de deflagração, plano de emergência, água para os bombeiros e informação sobre a química e o BMS. Uma apólice multirriscos pode excluir ou condicionar a cobertura de uma bateria: diz para ler as exclusões e falar com o mediador, sem prometer cobertura.
- No fim de vida, a bateria entra na responsabilidade alargada do produtor e na rede de recolha e reciclagem do Regulamento 2023/1542 e do DL 152-D/2017. Não dês percentagens de reciclagem de memória: são metas que mudam por datas.

## Confusões a corrigir

- **«Uma bateria de casa não é uma bateria industrial.»** Para o Regulamento 2023/1542 é.
- **«O passaporte da bateria foi adiado.»** Não. O adiado foi a diligência devida (art. 48.º), para 2027; o passaporte (art. 77.º) continua em 18-02-2027.
- **«Todas as baterias têm passaporte em 2027.»** Só LMT, industrial acima de 2 kWh e EV; as outras têm QR com outra informação.
- **«A UL 9540A certifica a BESS.»** É um método de ensaio, sem critério de aprovação; a certificação do sistema é a UL 9540.
- **«A NFPA 855 é lei em Portugal.»** Não. Em Portugal aplica-se a SCIE.
- **«A EN 50549 certifica o inversor.»** É uma norma de ligação à rede, não de segurança de produto; o conversor também precisa da IEC 62477-1 e, quando se aplica a conversores fotovoltaicos, da IEC 62109.
- **«A IEC 62619 certifica o sistema completo.»** É de célula/bateria industrial; o sistema está na IEC 62933-5-2.
- **«Basta a ventilação do RTIEBT para uma bateria de lítio.»** A fórmula é de chumbo-ácido; a fuga térmica exige análise própria.
- **«Em casa não há regras de incêndio para a bateria.»** Pela letra da lei há, acima de 1 000 VAh, que é 1 kWh: uma bateria de 10 kWh tem 10 000 VAh.
- **«O pó químico ou o CO₂ apagam uma bateria de lítio.»** Abafam a chama, não travam a fuga térmica.
- **«A bateria está apagada quando o inversor está desligado.»** O lado DC continua energizado.
- **«O seguro de casa cobre a bateria.»** Pode não cobrir; confirmar com o mediador.
- **«O inversor com CE é ciberseguro.»** A marcação CE não elimina o risco de acesso remoto.

## Fontes

### Legislação

- Regulamento (UE) 2023/1542 (pilhas e baterias), consolidado a 11-11-2026: https://eur-lex.europa.eu/legal-content/PT/TXT/HTML/?uri=CELEX:02023R1542-20261111
- Regulamento (UE) 2016/631 (código de rede RfG): https://eur-lex.europa.eu/eli/reg/2016/631/oj
- Regulamento (UE) 2024/2847 (Cyber Resilience Act): https://eur-lex.europa.eu/eli/reg/2024/2847/oj
- Decreto-Lei n.º 220/2008, de 12 de novembro (RJ-SCIE): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2008-72828985
- Portaria n.º 1532/2008, de 29 de dezembro (RT-SCIE): https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2008-135056016
- Portaria n.º 135/2020, de 2 de junho (alteração ao RT-SCIE): https://diariodarepublica.pt/dr/detalhe/portaria/135-2020-134991810
- Portaria n.º 949-A/2006, de 11 de setembro (RTIEBT): https://diariodarepublica.pt/dr/legislacao-consolidada/portaria/2006-70055500
- Portaria n.º 73/2020, de 16 de março (requisitos de ligação dos módulos geradores à RESP): https://files.dre.pt/1s/2020/03/05300/0003900056.pdf
- Portaria n.º 464-A/2026/1, de 22 de outubro (ligação de armazenamento à RESP): https://diariodarepublica.pt/dr/detalhe/portaria/464-a-2026-1184484214
- Decreto-Lei n.º 152-D/2017, de 11 de dezembro (regime UNILEX): https://diariodarepublica.pt/dr/detalhe/decreto-lei/152-d-2017-114337042
- Decreto-Lei n.º 125/2025, de 4 de dezembro (cibersegurança, NIS2): https://diariodarepublica.pt/dr/detalhe/decreto-lei/125-2025-962603401

### Normas e standards

- IEC 62619:2022 (segurança de células e baterias de lítio em aplicações industriais): https://webstore.iec.ch/en/publication/64073
- IEC 63056:2020 (segurança de células e baterias de lítio para armazenamento de energia): https://webstore.iec.ch/en/publication/29224
- IEC 62933-5-1:2024 (considerações de segurança para sistemas EES ligados à rede): https://webstore.iec.ch/en/publication/72239
- IEC 62933-5-2:2025 (requisitos de segurança para sistemas EES eletroquímicos): https://webstore.iec.ch/en/publication/68297
- IEC 62933-5-3:2023 (modificações não planeadas de sistemas EES): https://webstore.iec.ch/en/publication/66697
- IEC 62477-1:2022 (segurança de sistemas de eletrónica de potência): https://webstore.iec.ch/en/publication/28936
- IEC 62109-1:2026 (segurança de conversores para sistemas fotovoltaicos): https://webstore.iec.ch/en/publication/86154
- IEC 60364-5-57:2022 (instalações BT: baterias secundárias estacionárias): https://webstore.iec.ch/en/publication/29235
- IEC 60364-8-82:2022 (instalações de prosumidor em BT): https://webstore.iec.ch/en/publication/66287
- IEC 62485-5:2020 (operação segura de baterias estacionárias de iões de lítio): https://webstore.iec.ch/en/publication/29086
- EN 50549-1:2019+A1:2023 (geradores ligados a redes de distribuição BT): https://www.evs.ee/en/evs-en-50549-1-2019-a1-2023-consolidated
- NFPA 855 (instalação de sistemas estacionários de armazenamento de energia, EUA): https://www.nfpa.org/product/nfpa-855-standard/p0855code

### Outras fontes

- E-REDES, armazenamento: https://www.e-redes.pt/pt-pt/armazenamento
- E-REDES, Anexo II — condições técnicas de proteções de interligação e osciloperturbografia para BESS (nov. 2026): https://www.e-redes.pt/sites/eredes/files/2026-11/Anexo%20II%20-%20Condicoes%20Tecnicas%20-%20Protecoes%20de%20Interligacao%20e%20Sistema%20de%20Oscilopertubografia_BESS.pdf
- E-REDES, Manual de Ligações à Rede (11.ª edição, dez. 2025): https://provedordocliente.e-redes.pt/Files/PDF/Manual_Ligacoes_a_Rede_Revisto_11_%20Edicao_2025_26Dez.pdf
- ANEPC, notas técnicas (lista NT 01 a 29, consultada a 25-12-2026): https://prociv.gov.pt/pt/seguranca-contra-incendio/documentacao-tecnica/notas-tecnicas
- ANEPC, Manual de intervenção em emergências com matérias perigosas (Guia 147): https://prociv.gov.pt/media/ppcmw1sw/manual-interven%C3%A7%C3%A3o-emerg%C3%AAncias-mat%C3%A9rias-perigosas.pdf
- APA, baterias e resíduos de baterias: https://apambiente.pt/residuos/baterias-e-residuos-de-baterias
- JRC, análise das normas de segurança de baterias face ao Regulamento 2023/1542: https://publications.jrc.ec.europa.eu/repository/bitstream/JRC135870/JRC135870_01.pdf
- EPA, fact sheet de segurança de BESS (jul. 2025): https://www.epa.gov/system/files/documents/2025-08/battery_energy_storage_systems_fact_sheet.pdf
