---
name: sub-cpe
description: "Explica o sub-CPE (sub-Código de Ponto de Entrega) em Portugal, o ponto de entrega interno que separa o consumo do carro elétrico do resto da casa, do prédio ou da empresa. Usa quando o utilizador quer um contrato de eletricidade só para o posto, separar as contas do carro num condomínio ou numa empresa, ou pergunta o que é um sub-CPE, se é obrigatório, quanto custa, como se pede ao operador de rede e o que a instalação precisa (caixa do contador, cobertura 4G, corte telecomandável acima de 41,4 kVA)."
---

# sub-CPE

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- Não dês parecer jurídico. Explica o que a lei e a regulamentação dizem, cita o artigo e, se houver conflito com o condomínio ou com o titular da instalação, sugere apoio jurídico.
- Não dês preços de memória. O preço do contador é regulado pela ERSE, é aprovado todos os anos e depende do nível de tensão: manda confirmar no operador de rede (ORD). O resto do custo (adaptação da instalação, certificação, técnico) é orçamento de cada caso.
- Diz sempre em que modelo está o posto: sub-CPE, modelo acordado ou posto integrado na MOBI.E. Na mesma instalação, o sub-CPE não convive com postos integrados na MOBI.E: criar um ponto de medição interno obriga a desintegrar da plataforma da EGME todos os postos dessa instalação (Regulamento n.º 7/2026, art. 101.º, n.º 2).
- Não prometas prazos além dos da lei. O contador interno tem dois meses (GMLDD, art. 11.º-A, n.º 7); a certificação e o contrato com o comercializador correm por fora e dependem do requerente.
- O sub-CPE é opcional. Nunca o apresentes como obrigatório, nem como passo indispensável para carregar em casa ou num condomínio.

## O que é

Um **ponto de entrega interno**: um ponto de medição e de fornecimento dentro de uma instalação que já está ligada à rede, com contador próprio, código próprio e contrato de eletricidade próprio (DL 93/2025, art. 24.º, n.º 3; Regulamento n.º 7/2026, art. 4.º, n.º 2, alínea n)).

- **Não é uma segunda ligação.** O sub-CPE fica dentro da instalação existente, a jusante do contador dela. A ligação física à rede continua a ser uma só, a do CPE principal.
- O nome oficial é **ponto de entrega interno**; o código que o ORD lhe atribui é o **sub-CPE**. É assim que a ERSE e os operadores de rede lhe chamam, e é o termo que o utilizador vai encontrar.
- Serve para **segregar consumos**, neste caso os dos pontos de carregamento, quando a instalação não é exclusiva para a mobilidade elétrica: uma casa, um prédio, uma empresa, um centro comercial.
- O que se ganha é autonomia contratual: escolher o comercializador, a potência contratada, o ciclo e a opção tarifária do posto, sem os misturar com os da casa ou do condomínio.

Foi criado no novo regime da mobilidade elétrica para dar livre escolha de comercializador ao OPC ou ao DPC que alimenta postos a partir de uma instalação alheia. O quadro regulamentar está em vigor desde 6 de julho de 2026 (Regulamento n.º 8/2026 e capítulo II do título III do Regulamento n.º 7/2026, seis meses depois da publicação, em 6 de janeiro de 2026).

## O que não é

- **Não é um segundo ramal.** Quem quer uma ligação independente da rede pede um CPE novo ao ORD, com obra e potência pedida à rede. Isso é outra coisa, mais cara e mais lenta.
- **Não é o CPE virtual.** O CPE virtual é o código que o ORD usa para agregar os consumos de mobilidade elétrica no modelo da EGME (Regulamento n.º 7/2026, art. 4.º, n.º 2, alínea g)). Não tem contador nem contrato próprio, e não serve para separar contas.
- **Não é um contador da MOBI.E nem de um CEME.** O contador do sub-CPE é o mesmo tipo de equipamento que o do ponto de ligação à rede, e os dados dele entram na faturação do setor elétrico.
- **Não dá mais potência.** O sub-CPE não pode ter um escalão de potência acima do da instalação onde se insere (Regulamento n.º 7/2026, art. 99.º). Se a ligação principal não tem potência livre, o caminho é o reforço, não o sub-CPE.
- **Não é possível em instalações provisórias ou eventuais**, como a alimentação de uma obra (RRC, art. 131.º, n.º 4).

## Quem pede

- O pedido é do **OPC ou do DPC** do posto, não do condómino em nome próprio (GMLDD, art. 11.º-A, n.º 1). Um condómino que tem uma wallbox sua é o DPC dessa wallbox e pode ser ele a pedir. Uma empresa que instala uma wallbox sua em casa de um colaborador é a DPC desse posto e pode pedir o sub-CPE em nome dela, para ter a fatura da eletricidade em seu nome (ver `empresas-e-frotas`).
- Tem de ir com **autorização expressa do titular da instalação ligada à rede pública** (n.º 2). Numa moradia é o dono do contrato; num prédio é, em regra, o condomínio, pelo contrato dos serviços comuns; numa empresa é quem tem o contrato de eletricidade.
- O contador interno tem de ficar **imediatamente a jusante do contador da instalação** a que o posto se liga, e **não pode ficar em série** com outros contadores internos que já existam (n.º 3). Num prédio, isto decide-se no esquema elétrico, não na conversa: vê primeiro de que quadro sai o posto.
- O ORD tem de ter acesso ao interior da instalação para instalar e ler o contador (n.º 7).

## Os três modelos para separar o consumo do carro

Até ao fim do período transitório, tirar um posto da MOBI.E é decisão do OPC, salvo se alguém criar um sub-CPE na mesma instalação: aí saem todos (Regulamento n.º 7/2026, art. 101.º, n.º 2). Depois ficam só o modelo acordado e o sub-CPE, e a escolha entre os dois é dos titulares das instalações [ERSE, relatório da CP 135, 2.2.1.2 e 2.2.2]. As três formas de o fazer:

1. **Posto integrado na MOBI.E.** O carregamento passa pela plataforma e pelo cartão de um CEME. É o modelo do regime anterior, que se mantém até 31-12-2027 (DL 93/2025, art. 44.º, na redação do DL 155/2026). Só existe enquanto o período transitório durar.
2. **Modelo acordado.** O consumo fica no contrato da instalação principal e as partes acertam entre si como se imputa o custo, muitas vezes com o contador do próprio posto. Não há contrato de eletricidade novo, nem intervenção do ORD. É o que se faz hoje em muitos condomínios e empresas. Para a ERSE, repassar assim o custo ao OPC ou ao DPC não é ceder energia a terceiros, porque não há instalações de consumo distintas (RRC, art. 71.º, n.º 2) [ERSE, relatório da CP 135, 2.3.2].
3. **sub-CPE.** Há contador do ORD, contrato de fornecimento próprio e fatura própria.

Explica a diferença principal: no modelo acordado, o dinheiro da energia passa de uma pessoa para a outra por acordo privado; no sub-CPE, passa a haver dois clientes do setor elétrico, cada um com o seu comercializador. A ERSE enquadra o sub-CPE como uma opção, não como substituto obrigatório do modelo acordado.

## Como se pede

Guia o utilizador pela ordem certa. O processo é do ORD, mas quem o conduz é o requerente. A sequência abaixo é a da E-REDES [E-REDES, condições de submedição]; noutro ORD confirma a ordem.

1. **Confirmar que cabe.** Instalação permanente, não exclusiva para a mobilidade elétrica, com um posto de carregamento. O contador interno fica a jusante do principal, não em série. Vê também os requisitos técnicos da secção seguinte, sobretudo a cobertura 4G e, acima de 41,4 kVA, o corte telecomandável.
2. **Obter a autorização escrita** do titular da instalação ligada à rede. Sem ela o pedido não anda.
3. **Adaptar a instalação** antes do pedido: caixa do contador, e o resto que o escalão exige. É do OPC ou do DPC, não do ORD (GMLDD, art. 11.º-A, n.º 4) [E-REDES, condições de submedição].
4. **Pedir ao ORD**, no balcão digital ou num ponto de atendimento. Na E-REDES o pedido é um pedido de submedição (PSUB). A documentação habitual é esta [E-REDES, condições de submedição]:
- identificação do requerente e CPE da instalação principal;
- potência máxima pretendida e nível de tensão da ligação de submedição;
- esquema unifilar da instalação;
- declaração do titular da instalação principal a autorizar o ponto de entrega interno;
- fotografias do local onde se quer o contador. Acima de 41,4 kVA, junta-se uma memória descritiva com os equipamentos, incluindo as características do corte telecomandável.
5. **Pagar o preço regulado** do pedido e do contador. É calculado pelo nível de tensão da instalação secundária [E-REDES, submedição].
6. **O ORD atribui o sub-CPE**, um código novo para a instalação secundária [E-REDES, submedição].
7. **Certificar a instalação** junto da DGEG ou de uma entidade certificadora, já com o sub-CPE atribuído. É obrigatório e é o requerente que o trata.
8. **Contratar o fornecimento** com o comercializador que o titular do sub-CPE escolher. O contrato fica no mesmo nível de tensão da instalação principal. Na E-REDES, é este contrato que gera a ordem de trabalho para instalar o contador e ligar o ponto [E-REDES, condições de submedição].
9. **Entrar em exploração**: leituras quarto-horárias, dados para o titular de cada contrato e fatura do sub-CPE separada.

**Prazo.** O ORD tem no máximo dois meses para instalar o contador, a contar do pedido, desde que tenha acesso ao interior da instalação e o contador fique a jusante do principal, sem estar em série (GMLDD, art. 11.º-A, n.º 7). Na sequência da E-REDES o contador só é instalado depois do contrato com o comercializador: manda confirmar no ORD a partir de quando conta o prazo. Não somes prazos nem prometas uma data para o processo todo.

Diz ao utilizador que vários destes passos não são do ORD: a adaptação da instalação e a certificação são do requerente, e costumam ser a parte que atrasa o processo.

## Requisitos técnicos da ligação

A E-REDES fixa as condições por escalão da ligação de submedição [E-REDES, condições de submedição]. São regras do operador de rede, não texto legal, e outro ORD pode ter as suas. A instalação tem de estar pronta antes de o ORD vir pôr o contador.

**Em todos os escalões:**
- caixa ou armário do contador acessível ao ORD, identificado com o sub-CPE, e o sub-CPE marcado de forma visível e que não se apague no local do contador;
- **cobertura de rede móvel 4G** no sítio do contador. Numa cave ou garagem subterrânea pode não haver: confirma antes de pedir;
- a instalação segue as RTIEBT e o guia técnico da DGEG para a alimentação de veículos elétricos em BT (ver `instalacao-eletrica`), ou o regulamento de segurança de subestações e postos de transformação em MT e AT.

**Por escalão:**
- **BT até 41,4 kVA.** Possível com a instalação principal em AT, MT, BTE ou **BTN**. Basta a caixa do contador. Os cabos que chegam ao contador têm no máximo 16 mm² em cobre ou 25 mm² em alumínio.
- **BT acima de 41,4 kVA e até 630 kVA.** Só com a instalação principal em AT, MT ou BTE: **numa instalação em BTN, o sub-CPE fica limitado a 41,4 kVA**. Além da caixa do contador, é preciso caixa para os transformadores de corrente e um **órgão de corte telecomandável** a jusante do contador, de preferência no armário do posto, acessível ao ORD. As caixas têm de poder ser seladas.
- **MT.** Só a 10, 15 ou 30 kV, e só com a instalação principal em AT ou MT. Cela de contagem qualificada pela E-REDES, que tem de poder ser selada, armário de contagem junto dela e órgão de corte MT telecomandável a jusante da cela, de preferência no andar MT, acessível ao ORD.
- **AT.** Só com a instalação principal em AT, e sempre analisada caso a caso entre o ORD e o cliente (NTS.PT.GC.0009, tabela 1). Espaço para transformadores de corrente e de tensão, com bornes secundários que possam ser selados, armário de contagem e órgão de corte telecomandável a jusante dos transformadores, de preferência no andar AT, acessível ao ORD. Outras configurações também podem ser acordadas entre a E-REDES e o promotor.

**O comando do corte, acima de 41,4 kVA (BT, MT e AT):** a E-REDES põe um gateway de comunicação na caixa do contador, com duas entradas para ler o estado do órgão de corte e duas saídas para o abrir e fechar. O cliente garante o relé de potência junto ao órgão de corte, que isola o comando, a régua de bornes na caixa do contador para o estado (aberto/fechado) e as ordens de abrir e fechar, e a polaridade.

O corte telecomandável acima de 41,4 kVA é o lado técnico da regra da falta de pagamento: o ORD tem de conseguir cortar o ponto interno à distância (ver "Faturação, dados e autoconsumo").

## Quanto custa

- **O contador**: preço regulado, em euros por equipamento, aprovado anualmente pela ERSE para aquisição, instalação, exploração e manutenção. Os ORD propõem o valor até 15 de setembro; sem proposta, aplica-se o preço do autoconsumo para equipamentos de produção ou armazenamento (Regulamento n.º 7/2026, art. 100.º). O valor muda com o nível de tensão: não o inventes.
- **O resto**: adaptação da instalação, certificação, técnico certificado e, se for preciso, equipamento de corte. É orçamento de cada caso.
- **De quem é o contador**: do titular do sub-CPE, mas quem o detém e gere é o ORD [ERSE, relatório da CP 135, 2.3.2]. Na E-REDES é renovado ao fim de 10 anos e nesse período a manutenção é dela [E-REDES, submedição]; noutro ORD, confirma o prazo.
- **A energia**: ao preço do contrato do sub-CPE, mais as tarifas de acesso às redes. Como no resto do setor elétrico, não é só o kWh: conta também o termo de potência. O ponto interno paga todos os termos da TAR, menos a energia reativa (Regulamento n.º 7/2026, art. 99.º); o pormenor está em `tarifas-de-acesso`.

Sobre a duplicação de custos, sê exato: **a energia do posto deixa de ser faturada no contrato principal** e passa para o do sub-CPE. O ORD apura o consumo da instalação principal por diferença, no chamado ponto de medição virtual (Regulamento n.º 7/2026, art. 98.º). O que aparece de novo é uma parcela fixa na fatura do sub-CPE — e a potência contratada da instalação principal pode descer, se o consumo que fica lá passar a um escalão inferior.

## No condomínio

- O titular do contrato principal é, em regra, o condomínio, pelo contrato dos serviços comuns. É a administração que assina a autorização, e a assembleia deve estar de acordo: o sub-CPE cria um contador novo dentro de uma instalação comum. Não dês parecer sobre a maioria necessária, remete para a administração e, em conflito, para apoio jurídico.
- Isto **não substitui** a comunicação prévia à administração para instalar o posto no lugar de estacionamento (DL 93/2025, art. 23.º). São dois procedimentos distintos: um é o direito de instalar o posto; o outro é a segregação do consumo. Vê a skill `carregar-em-casa`.
- Um prédio pode ter vários sub-CPE, um por posto ou um por conjunto de postos, desde que cada um cumpra as condições técnicas. O que não pode é um contador interno ficar em série com outro.
- Se o condomínio não quiser mexer no contrato dos serviços comuns, o modelo acordado continua válido, e muitas vezes é a solução mais simples. A ERSE diz expressamente que a adesão ao sub-CPE é opcional.
- Se há postos integrados na MOBI.E no prédio, o sub-CPE obriga a desintegrar da plataforma da EGME **todos** os postos da instalação, não só o do requerente (Regulamento n.º 7/2026, art. 101.º, n.º 2). Num prédio com vários condóminos na MOBI.E, isto mexe com os outros: avisa o utilizador. No fim do período transitório (31-12-2027), todos os postos passam a desintegrados de qualquer forma (art. 101.º, n.º 4, e DL 93/2025, art. 44.º, na redação do DL 155/2026). Ver a skill `regime-2010`.

## Faturação, dados e autoconsumo

- **Tarifas de acesso às redes**: aplicam-se ao sub-CPE os mesmos preços que a qualquer ponto de entrega, exceto o preço da energia reativa, que não é apurada no ponto interno (Regulamento n.º 7/2026, art. 99.º; GMLDD, art. 97.º-A, n.º 8). O nível de tensão e o tipo de fornecimento são os da instalação onde o sub-CPE se insere.
- **Potência em BTN**: o escalão do sub-CPE não pode ser superior ao da instalação onde se insere, e a potência contratada da instalação principal não pode ser inferior ao maior escalão dos seus pontos internos (art. 98.º).
- **Dados**: os saldos são quarto-horários. O ORD entrega ao titular do contrato principal os dados do ponto de ligação e os do ponto de medição virtual e, se ele pedir, os de cada ponto interno; ao titular de cada sub-CPE entrega os do seu contador (GMLDD, art. 97.º-A, n.os 5 e 6).
- **Qualidade de serviço**: o ponto interno não conta como ponto de entrega para as compensações de continuidade de serviço, e o limite de compensação calcula-se pelo consumo anual do ponto de ligação à rede, sem descontar o consumo interno (RQS, art. 2.º, alínea kk) e art. 102.º, n.º 5).
- **Autoconsumo**: os pontos internos podem participar em autoconsumo como qualquer ponto de entrega (Regulamento do Autoconsumo, art. 7.º). O que for injetado no ponto interno conta como injeção na rede (GMLDD, art. 97.º-A, n.º 4). A partilha entre pontos de entrega da mesma instalação faz-se pela rede interna e não paga tarifas de acesso às redes [ERSE, relatório da CP 135, 2.2.5]. Durante o período transitório, os postos integrados na MOBI.E continuam excluídos do autoconsumo (GMLDD, art. 128.º-A).
- **Cortes**: o sub-CPE depende do CPE principal. Uma interrupção no principal corta também o posto, e o sub-CPE não tem potência própria acima da que a ligação principal consegue dar.
- **Falta de pagamento no sub-CPE**: aplicam-se as regras de interrupção do Regulamento de Relações Comerciais, como em qualquer ponto de entrega. O ORD tem de conseguir cortar o ponto interno, de preferência à distância. As instalações que já existiam quando o regulamento entrou em vigor têm até **12 meses** para se adaptar a isso; a responsabilidade é do titular do sub-CPE. Não dês uma data-limite: o artigo só produz efeitos desde 6-7-2026 e a contagem não é clara; manda confirmar no ORD. Nesse prazo, se o ORD não conseguir cortar o ponto interno por facto imputável ao cliente, pode cortar a **instalação principal**, com o pré-aviso regulamentar. Sem adaptação no prazo, a instalação deixa de poder ter ponto de entrega interno (Regulamento n.º 7/2026, art. 103.º). Num condomínio, diz isto claramente: uma dívida do sub-CPE pode, nesse período, afetar os serviços comuns.

## Confusões a corrigir

- "Vou pedir um sub-CPE para ter mais potência no posto." Não. A potência continua limitada pela ligação principal. Para mais potência é preciso reforço.
- "O sub-CPE é o contador da MOBI.E." Não. É um ponto de entrega do setor elétrico, com CPE próprio.
- "A partir de 2027 é obrigatório ter sub-CPE." Não. A ERSE enquadra-o como opção; o que acaba em 31-12-2027 é o período transitório do modelo da EGME.
- "Basta o contador do posto para separar as contas." Para separar contas dentro de casa ou do condomínio basta o modelo acordado. Para haver contrato de eletricidade próprio é que é preciso o sub-CPE, com contador do ORD: a ERSE recusou usar para isso os contadores dos postos, mesmo com certificação MID [ERSE, relatório da CP 135, 2.2.2 e 2.3.2].
- "Na garagem não há rede, mas o contador é da E-REDES, eles resolvem." Não. A cobertura 4G no local do contador é condição de ligação da E-REDES e é o requerente que a tem de garantir.
- "Tenho BTN e quero um sub-CPE de 50 kVA para carregadores rápidos." Na E-REDES, acima de 41,4 kVA o sub-CPE só é possível com a instalação principal em BTE, MT ou AT.
- "O condómino pede o sub-CPE em nome próprio à E-REDES." Não. O pedido é do OPC ou do DPC, com autorização do titular da instalação, que num prédio é o condomínio.

## Fontes

### Legislação

- Decreto-Lei n.º 93/2025, de 14 de agosto (regime jurídico da mobilidade elétrica), art. 24.º, n.º 3: https://data.dre.pt/eli/dec-lei/93/2025/08/14/p/dre/pt/html
- Decreto-Lei n.º 155/2026, de 31 de julho (prorroga o período transitório até 31-12-2027): https://data.dre.pt/eli/dec-lei/155/2026/07/31/p/dre/pt/html
- Regulamento n.º 8/2026, de 6 de janeiro (ERSE; na numeração interna da ERSE, Regulamento n.º 4/2025, aprovado em 22-12-2025): altera o Regulamento do Autoconsumo, o Guia de Medição, Leitura e Disponibilização de Dados, o Regulamento de Qualidade de Serviço e o Regulamento de Relações Comerciais. Cria o art. 11.º-A do Guia (pontos de entrega internos) e o art. 7.º do Regulamento do Autoconsumo: https://diariodarepublica.pt/dr/detalhe/regulamento/8-2026-994000577 https://www.erse.pt/media/wgrn0h3x/reg_8_2026.pdf
- Regulamento n.º 7/2026, de 6 de janeiro (Regulamento da Mobilidade Elétrica), arts. 4.º, 97.º a 101.º e 103.º, retificado pela Declaração de Retificação n.º 164/2026/2, de 27 de fevereiro: https://diariodarepublica.pt/dr/detalhe/regulamento/7-2026-994000576
- Decreto-Lei n.º 96/2017, de 10 de agosto (instalações elétricas de serviço particular alimentadas pela RESP — enquadra o contador interno e o ramal): https://data.dre.pt/eli/dec-lei/96/2017/08/10/p/dre/pt/html
- Portaria n.º 231/2013, de 22 de julho (requisitos técnicos dos contadores inteligentes; o contador interno tem de ter requisitos equivalentes aos do contador de ligação à rede, GMLDD, art. 11.º-A, n.º 5): https://data.dre.pt/eli/port/231/2013/07/22/p/dre/pt/html
- Portaria n.º 949-A/2006, de 11 de setembro (RTIEBT — regras técnicas das instalações elétricas de baixa tensão): https://data.dre.pt/eli/port/949-a/2006/09/11/p/dre/pt/html

### Normas e standards

- Guia de Medição, Leitura e Disponibilização de Dados do setor elétrico, versão consolidada (arts. 7.º, n.º 3, 11.º-A, 97.º-A e 128.º-A): https://www.erse.pt/media/o3anwdre/gmld-se-consolidado.pdf
- IEC 60364-7-722 (instalações elétricas de baixa tensão — alimentação de veículos elétricos): https://webstore.iec.ch/en/publication/29958
- IEC 61851-1 (sistema de carregamento condutivo): https://webstore.iec.ch/en/publication/33644
- IEC 62196-2:2025 (fichas e tomadas AC): https://webstore.iec.ch/en/publication/86317
- OCPP (Open Charge Point Protocol — leitura e gestão remota do posto; IEC 63584): https://openchargealliance.org/protocols/ocpp-protocols/

### Outras fontes

- [ERSE, relatório da CP 135] ERSE, Relatório da Consulta Pública n.º 135, dezembro de 2025 (explica as decisões, não é a norma; ainda dá o período transitório até 31-12-2026, antes do DL 155/2026), lido a 2026-12-27: https://www.erse.pt/media/kfinmy0t/relatorio_cp135.pdf
- E-REDES, "Condições de ligação de submedição para a mobilidade elétrica", NTS.PT.GC.0009 (DIT-C17-551 Ed1), aprovado a 29-06-2026 e publicado em julho de 2026 (pedido, sequência do processo e requisitos técnicos por escalão), verificado a 2026-12-10: https://www.e-redes.pt/sites/eredes/files/2026-07/NTS.PT_.GC_.0009%20%28DIT-C17-551%20Ed1%29.pdf
- E-REDES, "Submedição para a mobilidade elétrica" (sessão de 1 de junho de 2026: pedido, PSUB, atribuição de CPE, certificação e contrato), verificado a 2026-11-04: https://www.e-redes.pt/sites/eredes/files/2026-06/Liga%C3%A7%C3%B5es%20%C3%A0%20Rede%2001_Junho_2026%20-%20Sess%C3%A3o%20Mobilidade%20El%C3%A9trica.pdf

O que vem da E-REDES está assinalado com [E-REDES, …] e foi reescrito: é prática e documentação do operador de rede, não texto legal, e pode mudar. O resto vem da lei e da regulamentação da ERSE.
