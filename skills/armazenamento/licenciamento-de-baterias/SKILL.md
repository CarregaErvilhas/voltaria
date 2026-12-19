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
- **Armazenamento autónomo**: ligação direta à RESP, sem estar associado a centro eletroprodutor ou UPAC e sem integrar uma instalação de utilização (DL 15/2022, art. 3.º, alínea qq), na redação do DL 99/2024).
- **Armazenamento colocalizado**: combinado com centro eletroprodutor renovável ou UPAC, no mesmo ponto de acesso à rede (mesma alínea qq)).
- **Hibridização**: inclui acrescentar unidades de armazenamento a um centro eletroprodutor ou UPAC já titulado, sem aumentar a capacidade de injeção (art. 3.º, alínea nn)).
- **UPAC**: uma ou mais unidades de produção renovável, "incluindo ou não instalações de armazenamento", ligadas a uma instalação de utilização (art. 3.º, alínea vvv)).
- **Sobreequipamento**: é uma figura de produção renovável (aumento até 50 % da potência de ligação), não é o mesmo que dimensionar a bateria com mais kWh do que a potência do inversor.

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
| UPAC até 800 W, sem injeção de excedente | Isento | — |

- O limiar de isenção das UPAC passou de 700 W para **800 W** com o DL 130/2026 (em vigor desde 28-08-2026).
- O art. 11.º, n.º 7, manda aplicar **o procedimento mais exigente** quando se quer exercer mais de uma atividade (produção e armazenamento, por exemplo). O n.º 8 admite averbar armazenamento a um título existente; o n.º 9 exige novo procedimento para alteração substancial.
- A isenção de 800 W é a da produção para autoconsumo e **só vale sem injeção de excedente**: com injeção, mesmo abaixo de 800 W, aplica-se comunicação prévia (confirma o caso na DGEG). **Não é uma isenção geral para armazenamento autónomo** de 800 W (leitura literal do art. 11.º, n.º 5).

## O processo do armazenamento autónomo acima de 1 MW

1. **Título de reserva de capacidade de injeção (TRC)**, por acesso geral, acordo com o operador ou procedimento concorrencial (art. 18.º).
2. **Pedido de licença à DGEG**, pela plataforma eletrónica (art. 15.º), com TRC, potência máxima de injeção, potência máxima de carregamento pretendida e capacidade energética nominal em MWh (Despacho n.º 12991-A/2026).
3. **Parecer do operador de rede e do gestor global do sistema** sobre a capacidade de carregamento; são eles que fixam a potência máxima de carregamento (art. 79.º, n.os 3 e 4).
4. **Licença de produção**, construção, inspeção e **licença de exploração**.
5. Registo como agente de mercado ou representação por agregador, contrato de uso da rede e participação em mercados e serviços de sistema.

Prazos que a lei fixa (estão redigidos para os procedimentos de produção renovável; para armazenamento autónomo confirma a aplicação dos arts. 14.º-A e 14.º-B antes de contar com o deferimento tácito):

- Registo prévio de armazenamento: procedimento não superior a **3 meses**.
- Reconhecimento da completude do pedido pela DGEG: **45 dias** (30 em ZAER).
- Licença de produção: até **1 ano**, com **deferimento tácito**, que não se aplica a projetos sujeitos a AIA ou avaliação de incidências (arts. 14.º, 14.º-A e 14.º-B).

## Ligação à rede e capacidade

- A **Portaria n.º 464-A/2026/1** fixa as condições técnicas gerais de ligação de instalações de armazenamento à RESP; aplica-se a novas instalações e a ampliação, modernização ou substituição de equipamentos.
- O **Despacho n.º 12991-A/2026** detalha os procedimentos de controlo prévio do armazenamento (pedido, pareceres, capacidade de carregamento).
- O Regulamento de Relações Comerciais (Regulamento n.º 827/2023) trata o armazenamento autónomo como titular de ligação: acima de 50 MVA à RNT, entre 10 e 50 MVA à RND, abaixo de 10 MVA à distribuição. Os encargos de ligação são do titular.
- Há **acesso com restrições** (art. 52.º-A, aditado pelo DL 130/2026): a ERSE regula as condições, e a capacidade com restrições pode tornar-se permanente, inclusive para armazenamento, onde a rede não seja a solução mais eficiente. Exige dispositivo certificado de controlo de potência.
- Em 2026 abriram procedimentos concorrenciais para TRC de armazenamento autónomo e de renovável com armazenamento colocalizado. Não dão tarifa garantida, prémio nem contrato por diferenças: dão direito de uso da capacidade de injeção. Confirma na DGEG o estado e os prazos.

## Tarifas de acesso e encargos

- O Regulamento Tarifário de 2026 (Regulamento n.º 1218/2025) isenta de tarifas de acesso às redes o armazenamento, autónomo ou associado a centro eletroprodutor, que não participe em autoconsumo, quando a energia de carregamento a partir da RESP se destine a reinjeção na RESP (art. 56.º). A isenção vigora até ao fim de 2029. A mesma regra equipara a bombagem.
- Há isenção dos encargos CIEG que incidem na tarifa de Uso Global do Sistema.
- Os **encargos de regulação** do MPGGS aplicam-se ao carregamento e à injeção com exceções: o carregamento para reinjeção está isento; a injeção está sujeita, salvo isenções (instalações habilitadas para serviços de sistema, ligação abaixo de 10 MVA, período de comissionamento e três meses).
- No **autoconsumo** há isenção de TAR na energia produzida ou armazenada e autoconsumida na rede interna; quando a partilha usa a RESP pagam-se as TAR do autoconsumo, sem duplo pagamento.
- Não prometas um valor de fatura: as tarifas são fixadas todos os anos pela ERSE (Diretiva n.º 1/2026 tem os preços de 2026).

## AIA, urbanismo e ambiente

- A APA entende (nota de 28-05-2025) que os projetos BESS se enquadram sobretudo no Anexo II do RJAIA (DL 151-B/2013), com análise caso a caso quando não atingem limiares.
- O **Despacho Conjunto n.º 2/APA/DGEG** (jul. 2025) dispensou de AIA e de análise caso a caso o armazenamento autónomo que não ultrapasse os limiares do Anexo II: **50 MW/200 MWh** no caso geral, **20 MW/80 MWh** em áreas sensíveis, com afastamento de 5 m da vedação. Para o colocalizado, a inclusão em centro já com decisão ambiental favorável não é sujeita a AIA se ficar na área licenciada e cumprir a decisão e o afastamento.
- O **DL 130/2026** isentou de AIA o armazenamento instalado em edifícios ou estruturas artificiais e os projetos em ZAER que cumpram a avaliação ambiental do programa setorial (art. 42.º), sem prejuízo das exceções do n.º 3 (por exemplo imóveis protegidos e projetos com impactos transfronteiriços significativos).
- Acima dos limiares, ou fora das isenções, o projeto é sujeito a AIA ou a análise caso a caso. Só se a decisão da análise o sujeitar a AIA (ou a avaliação de incidências) é que a alínea d) do art. 11.º exige licença, qualquer que seja a potência.
- **Urbanismo:** o art. 48.º do DL 15/2022 sujeita a comunicação prévia no RJUE, com exceção de projetos até 1 MW e em ZAER. O art. 4.º, n.º 4, presume superior interesse público do armazenamento e da ligação à rede; o art. 20.º, n.º 13, dá utilidade pública para servidões e expropriações. Mesmo quando há isenção de controlo prévio urbanístico, o art. 48.º prevê deveres de notificação ao município, com prova na plataforma da DGEG: confirma antes de iniciar. Em reserva agrícola nacional há regras próprias (art. 50.º).

## Autoconsumo e UPAC com bateria

- A UPAC pode incluir armazenamento e segue o regime de controlo prévio normal. O Regulamento do Autoconsumo (Regulamento n.º 815/2023) cria a **IA** (instalação de armazenamento autónomo participante em autoconsumo): licenciada nos termos do DL 15/2022, ligada à RESP diretamente ou por rede interna.
- A DGEG trata o registo no portal com «Nova MCP» (comunicação prévia até 30 kW) ou «Nova UPAC» (registo acima de 30 kW); há uma opção de armazenamento nos procedimentos.
- A potência dos inversores da bateria conta para a potência da UPAC e pode fazer subir o escalão (por exemplo, de comunicação prévia para registo prévio). Num inversor híbrido conta uma vez. Numa bateria AC com inversor próprio, a leitura literal da definição do art. 3.º, alínea fff), levaria a somar as potências, mas não está confirmado que a DGEG as some em vez de aplicar o procedimento mais exigente a cada uma: confirma na DGEG. O instalador e o técnico responsável declaram a UPAC e a conformidade.
- **Bateria sem renovável e sem injeção:** não há norma que diga expressamente que está isenta de controlo prévio. A leitura defensável é que é parte da instalação elétrica de utilização, mas não está confirmada: di-lo e sugere confirmar na DGEG.
- **Condomínio:** a Lei n.º 29/2026 alterou o Código Civil (art. 1425.º) e sujeita a UPAC renovável a maioria simples dos condóminos. A mesma lei criou o contrato de aproveitamento energético renovável (CAER), até 15 anos, para ceder telhados ou solos com partilha de receitas.

## Serviços de sistema e mercados

- O titular de armazenamento pode prestar vários serviços de sistema em simultâneo, quando tecnicamente viável, nos termos do MPGGS (art. 80.º). O RRC e o RARI admitem participação direta ou por agregador.
- O **mecanismo de capacidade** (art. 100.º) remunera potência disponível de produção, armazenamento e resposta da procura, por procedimento concorrencial. Em 2026 estava pré-notificado à Comissão Europeia e sem normativo de aplicação.

## Confusões a corrigir

- **«O que conta é o kWh da bateria.»** Não. Os limiares usam a potência dos inversores, em kW/kVA; os kWh contam para a duração e para os limiares de AIA em MWh.
- **«Até 1 MW não precisa de nada.»** Precisa de registo prévio e certificado de exploração. Acima de 1 MW é licença.
- **«Uma bateria em casa não precisa de nada.»** Se faz parte de UPAC ou injeta, há comunicação prévia, registo ou licença conforme a potência. Só o caso atrás do contador, sem injeção e sem autoconsumo, está por clarificar.
- **«O armazenamento está isento dos procedimentos de produção.»** É atividade do SEN com controlo prévio próprio; a isenção de 800 W é só da produção para autoconsumo.
- **«O leilão de armazenamento é o leilão de serviços de sistema.»** São diferentes: um atribui TRC (capacidade de injeção), o outro remunera serviços de sistema. O número de MVA coincidente é a origem da confusão.
- **«Ganhar o leilão dá tarifa garantida.»** Não. Dá direito à capacidade; as receitas vêm do mercado, de contratos e de serviços.
- **«A licença da DGEG substitui o parecer da ANEPC ou da câmara.»** Não. A segurança contra incêndio e o urbanismo correm em paralelo.
- **«A isenção de AIA dispensa a segurança contra incêndio.»** Não. São regimes distintos.
- **«Uma UPAC pode ser só uma bateria.»** Não. A UPAC é produção renovável com armazenamento opcional; armazenamento puro não é UPAC.
- **«Armazenamento é renovável.»** Não é uma fonte renovável; pode armazenar energia renovável. Isso importa para metas, garantias de origem e apoios.
- **«O deferimento tácito existe sempre.»** Não se aplica a projetos sujeitos a AIA ou incidências ambientais.
- **«Os operadores de rede nunca podem ter baterias.»** Podem deter e explorar armazenamento para serviços de sistema e segurança da rede (art. 80.º, n.º 2).
- **«Sobreequipamento é oversizing da bateria.»** Não. É uma figura de produção renovável.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional), consolidado com as alterações: https://diariodarepublica.pt/dr/detalhe/decreto-lei/15-2022-177634016
- Decreto-Lei n.º 99/2024, de 3 de dezembro (armazenamento autónomo e colocalizado, hibridização): https://files.diariodarepublica.pt/1s/2024/12/23400/0000200217.pdf
- Decreto-Lei n.º 130/2026, de 29 de junho (ZAER, prazos, isenções ambientais): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Lei n.º 29/2026, de 23 de junho (CAER; condomínios): https://diariodarepublica.pt/dr/detalhe/lei/29-2026-1135578391
- Despacho n.º 12991-A/2026, de 22 de outubro (procedimentos de controlo prévio de armazenamento): https://files.diariodarepublica.pt/2s/2026/10/206000002/0000200009.pdf
- Portaria n.º 464-A/2026/1, de 22 de outubro (ligação de armazenamento à RESP): https://diariodarepublica.pt/dr/detalhe/portaria/464-a-2026-1184484214
- Decreto-Lei n.º 151-B/2013, de 31 de outubro (regime de AIA): https://diariodarepublica.pt/dr/detalhe/decreto-lei/151-b-2013-164144
- ERSE, Regulamento nº 1218/2025 (Regulamento Tarifário 2026-2029): https://www.erse.pt/media/4xwh3all/regulamento-2-2025-numera%C3%A7%C3%A3o-erse-_aprova-rt-se.pdf
- ERSE, Regulamento n.º 815/2023 (autoconsumo): https://diariodarepublica.pt/dr/detalhe/regulamento/815-2023-216251911
- ERSE, Regulamento n.º 818/2023 (acesso às redes): https://diariodarepublica.pt/dr/detalhe/regulamento/818-2023-216251914
- ERSE, Regulamento n.º 827/2023 (relações comerciais): https://diariodarepublica.pt/dr/detalhe/regulamento/827-2023-216305857

### Normas e standards

- IEC 62933-5-1 (integração de sistemas de armazenamento de energia na rede): https://webstore.iec.ch/en/publication/28565
- IEC 62933-5-2 (segurança dos sistemas de armazenamento eletroquímicos): https://webstore.iec.ch/en/publication/27083
- EN 50549-1 (requisitos de ligação de geradores à rede de distribuição): https://webstore.iec.ch/

### Outras fontes

- DGEC/DGEG, procedimento concorrencial para armazenamento autónomo: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-instalacoes-de-armazenamento-autonomo-de-eletricidade/
- DGEG, procedimento concorrencial para renovável com armazenamento colocalizado: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/procedimentos-concorrenciais/atribuicao-de-titulos-de-reserva-de-capacidade-de-injecao-na-rede-eletrica-de-servico-publico-destinados-a-centros-eletroprodutores-renovaveis-com-armazenamento-colocalizado/
- APA, nota sobre a aplicabilidade do regime de AIA a sistemas BESS (28-05-2025): https://apambiente.pt/sites/default/files/_Avaliacao_Gestao_Ambiental/AAE/nota-bess_28.05.2025.pdf
- ERSE, orientação n.º 1/2026 (encargos de regulação e armazenamento): https://www.erse.pt/media/dvschszg/orienta%C3%A7%C3%A3o-n%C2%BA-1_2026_encargos_instarmaz.pdf
- ERSE, FAQ do regime de autoconsumo (13-05-2025): https://www.erse.pt/media/441ar2pe/faq-do-regime-de-autoconsumo_v20250513.pdf
- E-REDES, Guia explicativo do autoconsumo (07/2025): https://www.e-redes.pt/sites/eredes/files/2025-07/Guia_Explicativo_do_Autoconsumo.pdf
