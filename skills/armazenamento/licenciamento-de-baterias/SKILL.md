---
name: licenciamento-de-baterias
description: "Explica o licenciamento de baterias estacionárias em Portugal: o que exige comunicação prévia, registo prévio ou licença conforme a potência dos inversores, UPAC com armazenamento, armazenamento autónomo e colocalizado, títulos de reserva de capacidade, AIA e ligação à rede. Usa quando o utilizador pergunta se precisa de licença para uma bateria, como registar uma UPAC com bateria, que títulos pedir à DGEG, se precisa de AIA ou de um título de reserva de capacidade."
---

# Licenciamento de baterias estacionárias

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Primeiro, a potência dos inversores (kW/kVA), não os kWh.** É essa potência que decide o escalão legal, não a energia da bateria (DL 15/2022, art. 3.º, alínea fff), redação do DL 99/2024).
- Distingue sempre três situações, porque têm procedimentos diferentes: bateria integrada numa UPAC (autoconsumo), armazenamento autónomo (ligado à RESP, sem produção associada) e armazenamento colocalizado (com um centro eletroprodutor ou UPAC).
- Não digas de memória limiares, prazos nem títulos: o regime mudou em 2024 e em 2026 (DL 99/2024, DL 130/2026, Lei n.º 29/2026, Despacho n.º 12991-A/2026). Confirma no texto legal em vigor ou na DGEG.
- O licenciamento da DGEG **não substitui** a segurança contra incêndio, o parecer da câmara ou da ANEPC, a AIA nem a ligação à rede. Para essas, usa a skill `seguranca-de-baterias` e, conforme o caso, `bateria-em-casa`, `bateria-na-empresa`, `bateria-em-postos` ou `bateria-na-rede`.
- Uma bateria do carro e o V2G/V2H não são isto: são `baterias` e `carregar-em-casa`.

## O que perguntar primeiro

1. **Potência dos inversores**, em kW ou kVA. Não em kWh.
2. **Liga-se à rede elétrica? Injeta energia na rede?** Um sistema off-grid sem ligação tem outro enquadramento.
3. **É UPAC/autoconsumo ou armazenamento autónomo?** Há bateria associada a painéis? Está num condomínio ou numa empresa?
4. **Onde fica:** casa, empresa, posto de carregamento ou ligação à RNT/RND.
5. **Já existe título?** Registo de UPAC, licença de produção, título de reserva de capacidade (TRC)?

## O que a lei chama a cada coisa

- **Armazenamento de energia**: converter eletricidade em outra forma (química, potencial, cinética) para a usar mais tarde (DL 15/2022, art. 3.º, alínea d)).
- **Armazenamento autónomo**: ligação direta à RESP, sem estar associado a centro eletroprodutor ou UPAC (DL 15/2022, art. 3.º, alínea qq), i), na redação do DL 99/2024). Uma bateria atrás do contador não tem essa ligação direta, por isso lemos que fica fora; a lei não o diz por extenso.
- **Armazenamento colocalizado**: combinado com centro eletroprodutor renovável ou UPAC, no mesmo ponto de acesso à rede (mesma alínea qq)).
- **Hibridização**: inclui acrescentar unidades de armazenamento a um centro eletroprodutor ou UPAC já titulado, sem alterar a capacidade de injeção (art. 3.º, alínea nn)). Dispensa TRC próprio, e o título novo averba-se ao que já existe, a pedido (art. 18.º, n.º 3, al. b); Despacho n.º 12991-A/2026, art. 2.º, n.º 3). Se a injeção exceder a que já existe, o acréscimo precisa de capacidade atribuída (art. 2.º, n.º 4, do despacho).
- **UPAC**: uma ou mais unidades de produção renovável, "incluindo ou não instalações de armazenamento", ligadas a uma instalação de utilização (art. 3.º, alínea vvv)).
- **Sobre-equipamento**: é uma figura de produção renovável (aumento até 50 % da potência de ligação), não é o mesmo que dimensionar a bateria com mais kWh do que a potência do inversor.

O armazenamento é uma atividade do Sistema Elétrico Nacional (art. 6.º, n.º 1, alínea b)) em livre acesso (art. 7.º, n.º 1, alínea a)).

## Quem precisa de quê

DL 15/2022, art. 11.º, na redação em vigor. A potência que a lei conta é a ativa e aparente dos equipamentos de armazenamento; para baterias, a potência nominal de saída dos inversores (art. 3.º, alínea fff)).

| Situação | Procedimento | Título |
|---|---|---|
| Armazenamento acima de 1 MW (autónomo ou colocalizado) | Licença de produção e de exploração | Licença de produção; licença de exploração |
| Armazenamento até 1 MW | Registo prévio e certificado de exploração | Comprovativo de registo; certificado de exploração |
| Sujeito a AIA ou a avaliação de incidências ambientais (qualquer potência) | Licença | Licença de produção; licença de exploração |
| Produção + armazenamento colocalizado | O procedimento da produção incorpora o armazenamento (art. 79.º, n.º 1) | Os da produção |
| UPAC com armazenamento acima de 30 kW e até 1 MW | Registo prévio | Registo; certificado de exploração |
| UPAC com armazenamento acima de 800 W e até 30 kW | Comunicação prévia da produção; havendo instalação de armazenamento colocalizada, registo prévio | Comprovativo de comunicação prévia; registo |
| Instalação de armazenamento colocalizada com UPAC até 1 MW | Registo prévio (Despacho n.º 12991-A/2026, art. 1.º, n.º 1, al. b), iii), e n.º 5) | Registo; certificado de exploração |
| UPAC até 800 W, sem injeção de excedente | Isenta na produção. Com bateria não é claro: o Despacho n.º 12991-A/2026 não fixa mínimo para o registo prévio, mas junta a bateria ao procedimento da produção (art. 1.º, n.os 1 e 2), que aqui não existe. Pergunta à DGEG | — |

- O limiar de isenção das UPAC passou de 700 W para **800 W** com o DL 130/2026 (em vigor desde 28-08-2026).
- O art. 11.º, n.º 7, manda aplicar **o procedimento mais exigente** quando se quer exercer mais de uma atividade (produção e armazenamento, por exemplo). O n.º 8 admite averbar armazenamento a um título existente; o n.º 9 exige novo procedimento para alteração substancial.
- **Carregar da rede tem uma verificação própria, também até 1 MW:** o operador de rede e o gestor global verificam antes se a rede aguenta e fixam a potência máxima de carregamento, que fica no título (art. 79.º, n.os 3 e 4; Despacho n.º 12991-A/2026, arts. 1.º, n.º 3, e 6.º). Nem a lei nem o despacho fixam um mínimo de potência.
- **Dividir o projeto não baixa o escalão:** um pedido de registo a menos de 2 km de uma central ou bateria já registada segue o procedimento que corresponde à **soma das duas potências** (art. 56.º, n.º 1). Duas baterias de 750 kW a 1 km contam como 1,5 MW: a segunda pede licença, e o artigo não exige que o titular seja o mesmo.
- **Converter uma central de produção em armazenamento** pede procedimento novo, não um averbamento (Despacho n.º 12991-A/2026, preâmbulo).
- A isenção de 800 W é a da produção para autoconsumo e **só vale sem injeção de excedente**: com injeção, mesmo abaixo de 800 W, aplica-se comunicação prévia (confirma o caso na DGEG). **Não é uma isenção geral para armazenamento autónomo** de 800 W (leitura literal do art. 11.º, n.º 5).

## O processo do armazenamento autónomo acima de 1 MW

1. **Título de reserva de capacidade de injeção (TRC)**, por acesso geral, acordo com o operador ou procedimento concorrencial (art. 18.º). A DGEG tem publicada uma suspensão dos pedidos novos por acesso geral; se abrange o armazenamento autónomo está por confirmar, por isso pede-lhe resposta escrita antes de investir (ver `licenciamento-de-renovaveis`).
2. **Pedido de licença à DGEG**, pela plataforma eletrónica (art. 15.º), com TRC, potência máxima de injeção, potência máxima de carregamento pretendida, que não pode exceder a de injeção, e capacidade energética nominal em MWh (Despacho n.º 12991-A/2026, art. 3.º, n.º 1).
3. **Parecer do operador de rede e do gestor global do sistema** sobre a capacidade de carregamento; são eles que fixam a potência máxima de carregamento (art. 79.º, n.os 3 e 4). Têm 20 dias, e o silêncio vale como não oposição; a DGEG decide nos 30 dias seguintes ao parecer final (Despacho n.º 12991-A/2026, art. 8.º, n.os 8, 9 e 12).
4. **Licença de produção**, construção, inspeção e **licença de exploração**.
5. Registo como agente de mercado ou representação por agregador, contrato de uso da rede e participação em mercados e serviços de sistema.

Prazos que a lei fixa (estão redigidos para os procedimentos de produção renovável; para armazenamento autónomo confirma a aplicação dos arts. 14.º-A e 14.º-B antes de contar com o deferimento tácito):

- Registo prévio de armazenamento: procedimento não superior a **3 meses** (art. 55.º, n.º 11, al. b); Despacho n.º 12991-A/2026, art. 5.º, n.º 3).
- Reconhecimento da completude do pedido pela DGEG: **45 dias** (30 em ZAER).
- Licença de produção: até **1 ano**, ou **6 meses** em ZAER (art. 14.º, n.º 2). O **deferimento tácito** do art. 14.º-B é para «energias renováveis» e não se aplica a projetos sujeitos a AIA ou avaliação de incidências; o despacho do armazenamento não o prevê.

## Ligação à rede e capacidade

- A **Portaria n.º 464-A/2026/1** fixa as condições técnicas gerais de ligação à RESP; aplica-se a novas instalações e a alterações significativas das existentes (requisitos em `bateria-na-rede`).
- A que rede se liga conforme a potência está em `bateria-na-rede`. Os encargos de ligação são do titular.
- Há **acesso com restrições** (art. 52.º-A, aditado pelo DL 130/2026): a ERSE regula as condições, e a capacidade com restrições pode tornar-se permanente, inclusive para armazenamento, onde a rede não seja a solução mais eficiente. Exige dispositivo certificado de controlo de potência.
- Os leilões de TRC abertos em 2026, com o estado e as condições, estão em `bateria-na-rede`. Dão capacidade de injeção, não tarifa garantida.

## Tarifas de acesso e encargos

- O Regulamento Tarifário (aprovado pelo Regulamento n.º 1218/2025, na redação do Regulamento n.º 1530/2026, de 5 de novembro) isenta de tarifas de acesso às redes o armazenamento, autónomo ou associado a centro eletroprodutor, que não participe em autoconsumo, quando a energia de carregamento a partir da RESP se destine a reinjeção na RESP (art. 56.º). A isenção vigora até ao fim de 2029; a alteração de novembro de 2026 só mexeu nos arts. 87.º, 114.º e 181.º.
- Há isenção dos encargos CIEG que incidem na tarifa de Uso Global do Sistema.
- Os **encargos de regulação** do MPGGS aplicam-se ao carregamento e à injeção com exceções: o carregamento para reinjeção está isento; a injeção está sujeita, salvo isenções (instalações habilitadas para serviços de sistema, ligação abaixo de 10 MVA, período de comissionamento e três meses). Sobre a injeção só recaem os encargos líquidos com a banda de aFRR e com a banda diária de mFRR (MPGGS, art. 407.º, n.º 4, na redação da Diretiva ERSE n.º 5/2026); a Orientação ERSE n.º 1/2026, de 27-01-2026, trata destes encargos no armazenamento, e a repercussão na injeção só começa no mês seguinte ao arranque da contratação diária da banda de mFRR, previsto até 01-04-2027.
- No **autoconsumo** há isenção de TAR na energia produzida ou armazenada e autoconsumida na rede interna; quando a partilha usa a RESP pagam-se as TAR do autoconsumo, sem duplo pagamento. A instalação de armazenamento que participa em autoconsumo e está **ligada diretamente à RESP** não paga essas TAR, também até ao fim de 2029 (Regulamento Tarifário, art. 62.º, n.os 8 e 9).
- Não prometas um valor de fatura: as tarifas são fixadas todos os anos pela ERSE (a Diretiva n.º 1/2026 vale até 31-12-2026; os preços de 2027 são outros).

## AIA, urbanismo e ambiente

- A APA entende (nota de 28-05-2025) que os projetos BESS se enquadram sobretudo no Anexo II do RJAIA (DL 151-B/2013), com análise caso a caso quando não atingem limiares.
- O **Despacho Conjunto n.º 2/APA/DGEG** (jul. 2025) dispensou de AIA e de análise caso a caso o armazenamento autónomo que não ultrapasse os limiares do Anexo II: **50 MW/200 MWh** no caso geral, **20 MW/80 MWh** em áreas sensíveis, com afastamento de 5 m da vedação. Para o colocalizado, a inclusão em centro já com decisão ambiental favorável não é sujeita a AIA se ficar na área licenciada e cumprir a decisão e o afastamento.
- O **DL 130/2026** isentou de AIA o armazenamento instalado em edifícios ou estruturas artificiais e os projetos em ZAER que cumpram a avaliação ambiental do programa setorial (art. 42.º), sem prejuízo das exceções do n.º 3 (por exemplo imóveis protegidos e projetos com impactos transfronteiriços significativos).
- A partir dos limiares há AIA. Abaixo deles, mas fora das condições de dispensa, pode haver análise caso a caso. Nesse caso, só se a decisão da análise o sujeitar a AIA (ou a avaliação de incidências) é que a alínea d) do art. 11.º exige licença, qualquer que seja a potência.
- **Urbanismo:** acima de 1 MW e fora de ZAER, a instalação está sujeita a comunicação prévia do RJUE na câmara. Até 1 MW, ou em ZAER, não há controlo prévio urbanístico, **mas quem tem registo ou comunicação prévia na DGEG notifica primeiro a câmara** e junta o comprovativo na plataforma (art. 48.º, n.os 1, 3 e 6, redação do DL 130/2026). Os planos municipais e o património continuam a valer (n.º 5). Se a bateria vier com painéis, a câmara e o património estão em `licenciamento-de-paineis`. Em reserva agrícola nacional há regras próprias (art. 50.º).
- **Interesse público:** o art. 4.º, n.º 4, presume superior interesse público do armazenamento e da ligação à rede. A utilidade pública para servidões e expropriações só existe para quem obteve o TRC por **procedimento concorrencial** (art. 22.º, n.º 13).

## Autoconsumo e UPAC com bateria

- A UPAC pode incluir armazenamento e segue o regime de controlo prévio normal. O Regulamento do Autoconsumo (Regulamento n.º 815/2023) cria a **IA** (instalação de armazenamento autónomo participante em autoconsumo): licenciada nos termos do DL 15/2022, ligada à RESP diretamente ou por rede interna.
- A DGEG trata o registo no portal com «Nova MCP» (comunicação prévia até 30 kW) ou «Nova UPAC» (registo acima de 30 kW). A página com as instruções não fala de baterias [DGEG, pedido de inscrição, lida a 2026-12-28], e não vimos o portal por dentro. Se a plataforma não estiver disponível, o pedido segue por via eletrónica, pelos meios indicados no sítio da DGEG, **com a opção «armazenamento»** (Despacho n.º 12991-A/2026, art. 8.º, n.º 2).
- A potência dos inversores da bateria conta para a potência da UPAC e pode fazer subir o escalão (por exemplo, de comunicação prévia para registo prévio). Num inversor híbrido conta uma vez. Numa bateria AC com inversor próprio, a leitura literal da definição do art. 3.º, alínea fff), levaria a somar as potências, mas não está confirmado que a DGEG as some em vez de aplicar o procedimento mais exigente a cada uma: confirma na DGEG.
- **Bateria sem renovável e sem injeção:** não há norma que diga expressamente que está isenta de controlo prévio. A leitura defensável é que é parte da instalação elétrica de utilização, mas não está confirmada: di-lo e sugere confirmar na DGEG.
- **Condomínio, dois casos:** UPAC do prédio, maioria simples (art. 85.º, n.º 1; Código Civil, art. 1425.º); UPAC de um só condómino, aviso de 60 dias e direito de oposição (art. 85.º, n.os 2 a 8). Ver `licenciamento-de-paineis`, «Condomínio e casa arrendada», também para o contrato de cedência do telhado (CAER). **Partilha entre vizinhos:** `autoconsumo-coletivo`. Os 6 MW do art. 86.º, n.º 7, não são um máximo para a bateria do prédio nem dispensam registo ou licença: até aí, a entidade gestora ou um terceiro pode deter a bateria afeta ao coletivo sem ser considerado autoconsumidor.

## Obrigações do titular

DL 15/2022:

- **Quem tem registo:** instalação por entidade instaladora ou técnico responsável, inspeção antes do certificado de exploração e depois de **8 em 8 anos**, sob pena de revogação (art. 57.º, n.os 1, 2, 8 e 10). O certificado pede-se até **9 meses** depois do registo, senão este caduca, salvo prorrogação ou atraso da rede (art. 58.º, n.os 2 e 3).
- **Seguro de responsabilidade civil** em tudo o que não está isento, comunicação prévia incluída, com prova na plataforma todos os anos até 31 de janeiro (art. 98.º, n.os 1 e 2). Capital mínimo: ver `licenciamento-de-paineis`.
- **Acidentes:** participar à DGEG e à inspeção do trabalho em 3 dias (art. 99.º, n.º 1).
- **Armazenamento autónomo acima de 1 MW:** medidas em tempo real e comando pelo gestor global (art. 91.º, n.º 2).
- **Ligação acima de 1 MVA:** antes da licença de exploração, protocolo com o município para ceder uma UPAC de 1 % da potência de ligação ou postos de carregamento equivalentes, ou pagar compensação; a hibridização está fora (art. 49.º, n.os 1, 3, 5 e 8).

## Madeira e Açores

- **Madeira:** aplica-se o DLR n.º 9/2026/M, na Direção Regional de Energia (DREN). A bateria é ali definida como associada a uma UPAC e destinada só à energia dela (art. 3.º, al. w)): não há figura para uma bateria ligada apenas à rede. Juntá-la a uma UPAC existente pede comunicação prévia até 30 kW e registo até 1 MW, com averbamento ao título (art. 5.º, n.os 2, 3 e 10). A isenção é até **700 W**, não 800 W; o resto do regime está em `licenciamento-de-paineis`.
- **Açores:** aplica-se o DLR n.º 2/2026/A, em vigor desde julho de 2026, que adapta o DL 15/2022. Reconhece a bateria autónoma e a colocalizada (art. 3.º, al. dd)) e quem licencia é a direção regional da energia. Para o autoconsumo com bateria, remete as situações sujeitas a controlo prévio para regulamentação complementar (art. 62.º), que não encontrámos: não dês os escalões do continente como certos. Em regime independente, com renováveis, pede licença de produção e de exploração (art. 50.º, n.º 1).

## Serviços de sistema e mercados

- O titular de armazenamento pode prestar vários serviços de sistema em simultâneo, quando tecnicamente viável, nos termos do MPGGS (art. 80.º). O RRC e o RARI admitem participação direta ou por agregador.
- O **mecanismo de capacidade** (art. 100.º) ainda não tem normas de aplicação: ver `bateria-na-rede`.

## Confusões a corrigir

- **«O que conta é o kWh da bateria.»** Não. Os limiares usam a potência dos inversores, em kW/kVA; os kWh contam para a duração e para os limiares de AIA em MWh.
- **«Até 1 MW não precisa de nada.»** Precisa de registo prévio e certificado de exploração. Acima de 1 MW é licença.
- **«Uma bateria em casa não precisa de nada.»** Se faz parte de UPAC ou injeta, há comunicação prévia, registo ou licença conforme a potência. Só o caso atrás do contador, sem injeção e sem autoconsumo, está por clarificar.
- **«O armazenamento está isento dos procedimentos de produção.»** É atividade do SEN com controlo prévio próprio; a isenção de 800 W é só da produção para autoconsumo.
- **«A licença da DGEG, ou a dispensa de AIA, resolve a câmara e os incêndios.»** Não. O urbanismo e a segurança contra incêndio correm em paralelo.
- **«Uma UPAC pode ser só uma bateria.»** Não. A UPAC é produção renovável com armazenamento opcional; armazenamento puro não é UPAC.
- **«Armazenamento é renovável.»** Não é uma fonte renovável, e isso importa para metas, garantias de origem e apoios.
- **«Os operadores de rede nunca podem ter baterias.»** Podem deter e explorar armazenamento para serviços de sistema e segurança da rede (art. 80.º, n.º 2).

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional), consolidado com as alterações: https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Decreto-Lei n.º 99/2024, de 3 de dezembro (armazenamento autónomo e colocalizado, hibridização): https://files.diariodarepublica.pt/1s/2024/12/23400/0000200217.pdf
- Decreto-Lei n.º 130/2026, de 29 de junho (ZAER, prazos, isenções ambientais): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Lei n.º 29/2026, de 23 de junho (CAER; condomínios): https://diariodarepublica.pt/dr/detalhe/lei/29-2026-1135578391
- Despacho n.º 12991-A/2026, publicado a 23 de outubro e em vigor desde 24 (procedimentos de controlo prévio de armazenamento; revoga o Despacho n.º 1859/2025): https://files.diariodarepublica.pt/2s/2026/10/206000002/0000200009.pdf
- Portaria n.º 464-A/2026/1, de 22 de outubro (ligação de armazenamento à RESP): https://diariodarepublica.pt/dr/detalhe/portaria/464-a-2026-1184484214
- Decreto-Lei n.º 151-B/2013, de 31 de outubro (regime de AIA): https://diariodarepublica.pt/dr/detalhe/decreto-lei/151-b-2013-513863
- Decreto Legislativo Regional n.º 9/2026/M, de 11 de maio (autoconsumo na Madeira): https://www.madeira.gov.pt//Portals/62/Documentos/DLR%20n%C2%BA%209-2026-M%20-%20regime%20jur%C3%ADdico%20autoconsumo%20energia%20renov%C3%A1vel%20RAM.pdf
- Decreto Legislativo Regional n.º 2/2026/A, de 21 de janeiro (Sistema Elétrico dos Açores): https://diariodarepublica.pt/dr/detalhe/decreto-legislativo-regional/2-2026-1017369036
- ERSE, Diretiva n.º 5/2026 (altera o MPGGS, encargos de regulação): https://www.erse.pt/media/wzubmom1/diretiva-n%C2%BA-5_2026.pdf
- ERSE, Orientação n.º 1/2026, de 27-01-2026 (encargos de regulação em instalações de armazenamento; isenção abaixo de 10 MVA; a repercussão na injeção começa no mês a seguir ao arranque da banda diária de mFRR): https://www.erse.pt/media/dvschszg/orientacao-n%C2%BA-1_2026_encargos_instarmaz.pdf
- ERSE, Regulamento n.º 1218/2025 (Regulamento Tarifário 2026-2029, texto original): https://www.erse.pt/media/4xwh3all/regulamento-2-2025-numera%C3%A7%C3%A3o-erse-_aprova-rt-se.pdf
- ERSE, Regulamento n.º 1530/2026, de 5 de novembro (1.ª alteração ao Regulamento Tarifário: arts. 87.º, 114.º e 181.º): https://diariodarepublica.pt/dr/detalhe/regulamento/1530-2026-1191166674
- ERSE, Regulamento n.º 815/2023 (autoconsumo): https://diariodarepublica.pt/dr/detalhe/regulamento/815-2023-216251911
- ERSE, Regulamento n.º 818/2023 (acesso às redes): https://diariodarepublica.pt/dr/detalhe/regulamento/818-2023-216251914
- ERSE, Regulamento n.º 827/2023 (relações comerciais): https://diariodarepublica.pt/dr/detalhe/regulamento/827-2023-216305857

### Normas e standards

- IEC 62933-5-1:2024 (considerações de segurança para sistemas de armazenamento ligados à rede): https://webstore.iec.ch/en/publication/72239
- IEC 62933-5-2:2025 (segurança dos sistemas de armazenamento eletroquímicos): https://webstore.iec.ch/en/publication/68297
- EN 50549-1:2019+A1:2023 (ligação de geradores à rede de distribuição BT): https://www.evs.ee/en/evs-en-50549-1-2019-a1-2023-consolidated

### Outras fontes

- [DGEG, pedido de inscrição] Autoconsumo, registo no portal: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/producao-de-energia-eletrica/producao-descentralizada-autoconsumo-e-upp-mp-mn/autoconsumo-e-cer/1-pedido-de-inscricao-e-registo/
- DGEG, procedimento concorrencial para armazenamento autónomo: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-instalacoes-de-armazenamento-autonomo-de-eletricidade/
- DGEG, procedimento concorrencial para renovável com armazenamento colocalizado: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-centros-eletroprodutores-renovaveis-com-armazenamento-colocalizado/
- APA, nota sobre a aplicabilidade do regime de AIA a sistemas BESS (28-05-2025): https://apambiente.pt/sites/default/files/_Avaliacao_Gestao_Ambiental/AAE/nota-bess_28.05.2025.pdf
- APA e DGEG, Despacho Conjunto n.º 2, de 31-07-2025 (armazenamento e AIA): https://www.dgeg.gov.pt/media/qygibgrz/apa_dgeg_2_armazenamento-de-energia-el%C3%A9trica-1.pdf
- ERSE, FAQ do regime de autoconsumo (13-05-2025): https://www.erse.pt/media/441ar2pe/faq-do-regime-de-autoconsumo_v20250513.pdf
- E-REDES, Guia explicativo do autoconsumo (07/2025): https://www.e-redes.pt/sites/eredes/files/2025-07/Guia_Explicativo_do_Autoconsumo.pdf
