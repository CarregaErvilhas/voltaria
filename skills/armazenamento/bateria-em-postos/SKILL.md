---
name: bateria-em-postos
description: "Explica o uso de baterias estacionárias em postos de carregamento de veículos elétricos em Portugal: reduzir a potência pedida à rede, carregador DC com bateria integrada ou BESS separado, o que o AFIR e o DL 93/2025 permitem, ligação em BT ou MT, licenciamento da instalação, segurança e modelos de negócio. Usa quando o utilizador pergunta se pode instalar carregadores rápidos sem reforço de rede, se vale a pena pôr uma bateria num posto, ou como licenciar um hub de carregamento com armazenamento."
---

# Bateria em postos de carregamento

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- Num sistema ligado à rede, a bateria **não elimina** a ligação, o contador, o contrato nem a instalação licenciada; pode permitir uma ligação menor. Um sistema isolado com geração local, bateria e inversor adequado pode carregar sem ligação à rede, mas uma bateria sozinha não é fonte de energia.
- Não digas de memória potências de carregadores, custos de ligação nem valores de apoios: confirma na E-REDES, na DGEG e no aviso do programa.
- Distingue três coisas diferentes: **carregamento inteligente** (exigido pelo AFIR), **bateria no posto** (opcional) e **serviços de rede** (outro título e outro processo).
- Não recomendas marcas de carregadores, baterias ou OPC.
- Para preços ao condutor, cartões e MOBI.E, usa `carregamento-publico`; para sub-CPE e TAR dos pontos internos, `sub-cpe` e `tarifas-de-acesso`; para tecnologia de carregamento, `tecnologia-de-carregamento`; para segurança e normas, `seguranca-de-baterias`; licenciamento geral, `licenciamento-de-baterias`.

## O que perguntar primeiro

1. **Potência dos carregadores** e quantos lugares.
2. **Capacidade de ligação disponível** no local: já existe, ou precisa de reforço?
3. **Perfil de utilização:** quantas sessões por dia, que duração, que rotação?
4. **Se quer só evitar um reforço caro** ou também cortar picos, arbitrar ou prestar serviços à rede.
5. **Se a bateria é do OPC** ou de um terceiro, e quem opera o EMS.

## O problema que a bateria resolve

Um hub de carregamento DC tem picos muito acima da média. Se a rede não tem capacidade, as opções são:

1. esperar por um reforço de rede ou novo posto de transformação;
2. limitar a potência dos carregadores;
3. instalar bateria (no carregador ou no local) e manter uma ligação menor.

O **AFIR não exige** uma relação entre a potência declarada dos carregadores e a capacidade de ligação ou contratada: o regulamento limita-se à potência agregada das estações dentro de cada pool (Comissão Europeia, perguntas e respostas sobre o AFIR, 3.6). Também não há um nível mínimo de bateria exigido (Q&A 3.7). A bateria é uma escolha de projeto.

## O que dizem o AFIR e o DL 93/2025

- **AFIR** (Regulamento (UE) 2023/1804): exige duas coisas, com datas diferentes. **Ligação digital** em todos os pontos públicos, também nos antigos, desde 14-10-2024 (art. 5.º, n.º 7). **Carregamento inteligente** só nos pontos públicos instalados após 13-04-2024 ou renovados após 14-10-2024 (art. 5.º, n.º 8). Define carregamento inteligente como o ajuste em tempo real da intensidade entregue à bateria do carro com base em informação recebida por comunicação eletrónica. Obriga ainda os Estados-Membros a avaliar, de três em três anos, como os pontos podem contribuir para a flexibilidade do sistema (art. 15.º, n.º 3). Não obriga a bateria estacionária.
- As normas de comunicação veículo-posto são a ISO 15118-1 a -5 a partir de 08-01-2026 e a ISO 15118-20 a partir de 01-01-2027, para os pontos instalados ou renovados a partir dessas datas e nos casos que o Anexo II do Regulamento Delegado (UE) 2025/656 distingue (pontos públicos ou privados, modo de carregamento). Os pontos existentes não são todos obrigados a mudar.
- **DL 93/2025** (regime da mobilidade elétrica, alterado pelo DL 155/2026): o OPC tem o direito de usar armazenamento de energia ou renováveis no local dos pontos, "através de autoconsumo" (art. 15.º, n.º 1, alínea f)); pode recorrer a produção descentralizada em autoconsumo para prestar o serviço (art. 9.º, n.º 4); pode prestar serviços de sistema e de flexibilidade à RESP, nos termos a regulamentar pela ERSE (art. 15.º, n.º 1, alínea i)). A instalação de consumo não exclusiva de mobilidade pode ter pontos de entrega internos (art. 24.º). Nos pontos ainda abrangidos pelo período transitório da rede de mobilidade elétrica, confirma na ERSE o regime aplicável antes de planear autoconsumo ou armazenamento.
- **Regulamento da Mobilidade Elétrica** (Regulamento n.º 7/2026): o preâmbulo diz que o regime permite autoconsumo, armazenamento local e serviços à rede sem regras específicas da mobilidade elétrica. Os arts. 97.º a 99.º tratam das TAR dos pontos de entrega internos: a TAR é a do nível de tensão da instalação-mãe, exceto o preço da reativa; a potência em ponta e a energia ativa apuram-se por diferença entre o ponto de ligação e os pontos internos (ponto virtual).

Conclusão: a bateria no posto é permitida e tratada como autoconsumo ou armazenamento local. **Não existe um regime especial de "BESS de posto"**: aplicam-se as regras gerais de armazenamento (DL 15/2022) e de instalação elétrica (DL 96/2017). Se a bateria injetar na rede para lá do autoconsumo, é preciso título de capacidade de injeção, salvo as exceções do art. 18.º, n.º 3 (por exemplo uma UPAC que injete excedentes até 1 MVA). Confirma o título e as restantes aprovações no caso concreto.

## Carregador DC com bateria integrada ou BESS separado

| Critério | Bateria integrada no carregador | BESS separado (contentor + PCS + EMS) |
|---|---|---|
| Onde está | Dentro do armário do carregador ou num booster | Contentor próprio, ligado ao barramento do local |
| Escala | Algumas sessões; energia limitada | Muitas sessões; vários carregadores e consumos |
| Ligação | Muitas vezes BT, sem PT | Muitas vezes MT, com PT, proteções e contagem |
| Função | Buffer do carregador | Peak shaving do site, arbitragem, backup, serviços |
| Complexidade | Menos obra civil e licenciamento; produto fechado | Mais engenharia, licença, área e segurança contra incêndio |
| Risco de fornecedor | Alto: se o fabricante fechar, a garantia e as peças ficam em risco | Menor dependência de um produto, maior integração |
| Quando faz sentido | Local pequeno, rede fraca, pouca utilização, urgência | Hub grande, utilização alta, possibilidade de mercados |

## Contornar um reforço de ramal ou de posto de transformação

- A bateria reduz a potência máxima importada e pode evitar ou adiar um reforço. A E-REDES exige condições de ligação para potência acima de 41,4 kVA, válidas por dois anos; o orçamento segue depois dos encargos iniciais.
- Se o local estiver longe do posto de transformação de distribuição mais próximo, pode ser preciso construir um novo PT, com espaço cedido e parte dos custos suportada pelo cliente (E-REDES).
- A ordem correta: pedir condições de ligação com e sem bateria, comparar prazos e custos, e só depois dimensionar.
- A bateria não é uma fonte infinita: se carrega devagar, a energia diária disponível é limitada pela ligação.
- **Horário de ponta novo a partir de 01-04-2027** em BTE e MT: passa para o fim do dia, entre as 17h00 e as 23h30 conforme o ciclo, a zona e a estação. Faz a conta com esses períodos (quadro em `tarifas-de-eletricidade`; escolha do ciclo em `bateria-na-empresa`) e com as horas em que o posto carrega mais.

## Ligação em MT e licenciamento

- Processo em duas fases: **PCND** (pedido de condições) e **PLR** (pedido de ligação), no Manual de Ligações da E-REDES. Documentos: ficha eletrotécnica, planta do ponto de entrega, polígono do recinto, acessos, coordenadas, esquema unifilar e planta do PT. A E-REDES conduz o estudo, submete o processo à DGEG e o requisitante suporta vistoria e licença de exploração; antes de ligar há protocolo de exploração, ensaio das proteções de interligação e contrato com comercializador.
- A potência requisitada não pode ser inferior a 75 % da potência dos transformadores (excluindo reserva) e a contratada não pode exceder a requisitada. Instalar um transformador grande para o BESS pode obrigar a pedir mais potência do que a bateria precisa [inferido].
- **Atividade de armazenamento** (DL 15/2022): no armazenamento autónomo, até 1 MW registo prévio e certificado; acima de 1 MW licença; com AIA **ou avaliação de incidências ambientais**, licença. Se a bateria estiver colocalizada com uma UPAC, o procedimento da produção incorpora o armazenamento (art. 79.º, n.º 1), mas **a verificação da capacidade de carregamento continua obrigatória** (art. 79.º, n.os 3 e 4; Despacho n.º 12991-A/2026, art. 1.º, n.os 2 e 3): são o operador de rede e o gestor global que a fixam. Obrigações do titular e soma de potências a menos de 2 km: `licenciamento-de-baterias`.
- **Instalação elétrica** (DL 96/2017): em MT é serviço particular do Tipo B, com projeto e vistoria da DGEG; em BT é Tipo C, com inspeção por EIIEL, dispensada em potências muito baixas.
- **AIA:** um BESS de posto está em regra muito abaixo dos limiares de dispensa, 50 MW/200 MWh ou 20 MW/80 MWh em áreas sensíveis [inferido]; condições em `licenciamento-de-baterias`. Continua sujeito a SCIE e, até 1 MW, a notificação prévia à câmara (DL 15/2022, art. 48.º, n.º 6).
- O DL 130/2026 admite acesso com restrições onde o reforço não seja eficiente (art. 52.º-A), com dispositivo certificado de controlo de potência.

## Segurança

- Não há norma nacional dedicada a BESS. O setor usa IEC 62933-5-2, IEC 62619, UL 9540/9540A e NFPA 855 (esta última dos EUA, não lei portuguesa).
- A SCIE aplica-se ao posto e ao BESS (compartimentação, ventilação, meios de socorro). Um contentor ao ar livre é analisado caso a caso: a lei não o prevê (ver `seguranca-de-baterias`).
- Para cargas críticas, lembra que um BESS não é uma UPS por omissão.
- Em postos, a separação entre a bateria estacionária do edifício e a bateria do carro é uma fronteira a explicar ao utilizador.

## Seguros e modelos de negócio

- Seguradoras pedem certificação de produto, ensaios reconhecidos, separação entre unidades, deteção de gás, ventilação, alívio de deflagração, plano de emergência e água para os bombeiros. Confirma a apólice com o mediador.
- Modelos: BESS do OPC, bateria de terceiro com partilha de receitas, energia como serviço, agregação para serviços de rede.

## Confusões a corrigir

- **«O AFIR obriga a bateria no posto.»** Não; exige ligação digital em todos os pontos públicos e carregamento inteligente nos novos e renovados.
- **«Com bateria, já não preciso de ligação.»** Num sistema ligado à rede, precisa de ligação, contador e contrato, que pode ser menor; um sistema isolado com geração local e inversor adequado pode carregar sem ligação, mas uma bateria sozinha não é fonte de energia.
- **«A bateria dá carregamentos rápidos iguais à potência da rede.»** Durante algum tempo, dentro da energia e da potência disponíveis; depois carrega à velocidade da ligação.
- **«O BESS do posto é uma UPS.»** Só se a arquitetura o prever.
- **«A bateria pode sempre vender à rede.»** Para injetar para lá do autoconsumo é preciso título de capacidade, salvo as exceções do art. 18.º, n.º 3 (por exemplo uma UPAC com excedentes até 1 MVA).
- **«A licença da atividade cobre a instalação elétrica.»** São processos distintos.
- **«Qualquer pico se resolve com bateria.»** É preciso potência e energia suficientes, e reserva para o pico seguinte.

## Fontes

### Legislação

- Decreto-Lei n.º 93/2025, de 6 de agosto (novo regime da mobilidade elétrica): https://diariodarepublica.pt/dr/detalhe/decreto-lei/93-2025-928937303
- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Decreto-Lei n.º 96/2017, de 10 de agosto (instalações elétricas de serviço particular): https://diariodarepublica.pt/dr/detalhe/decreto-lei/96-2017-107987277
- Decreto-Lei n.º 130/2026, de 29 de junho (alterações ao SEN): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Regulamento (UE) 2023/1804 (AFIR): https://eur-lex.europa.eu/eli/reg/2023/1804/oj
- Regulamento Delegado (UE) 2025/656 (normas de comunicação veículo-posto): https://eur-lex.europa.eu/eli/reg_del/2025/656/oj
- ERSE, Regulamento n.º 7/2026 (Regulamento da Mobilidade Elétrica): https://www.erse.pt/media/xelfooyw/rme-reg-7_2026.pdf
- ERSE, Diretiva n.º 3/2026, de 19 de agosto (novos períodos horários): https://diariodarepublica.pt/dr/detalhe/diretiva/3-2026-1159784501
- Despacho n.º 12991-A/2026 da DGEG (controlo prévio do armazenamento): https://files.diariodarepublica.pt/2s/2026/10/206000002/0000200009.pdf
- ERSE, Regulamento n.º 815/2023 (autoconsumo): https://diariodarepublica.pt/dr/detalhe/regulamento/815-2023-216251911
- Decreto-Lei n.º 151-B/2013, de 31 de outubro (AIA): https://diariodarepublica.pt/dr/detalhe/decreto-lei/151-b-2013-513863

### Normas e standards

- IEC 62933-5-2:2025 (segurança de sistemas de armazenamento eletroquímicos ligados à rede): https://webstore.iec.ch/en/publication/68297
- IEC 62619:2022 (segurança de células e baterias de lítio industriais): https://webstore.iec.ch/en/publication/64073
- ISO 15118-20 (comunicação veículo-posto, segunda geração): https://www.iso.org/standard/77845.html
- EN 50549-1:2019+A1:2023 (ligação de geradores à rede BT): https://www.evs.ee/en/evs-en-50549-1-2019-a1-2023-consolidated

### Outras fontes

- Comissão Europeia, perguntas e respostas sobre o AFIR: https://transport.ec.europa.eu/transport-themes/clean-transport/alternative-fuels-sustainable-mobility-europe/alternative-fuels-infrastructure/questions-and-answers-regulation-deployment-alternative-fuels-infrastructure-eu-20231804_en
- E-REDES, Manual de Ligações à Rede (11.ª edição, dez. 2025): https://provedordocliente.e-redes.pt/Files/PDF/Manual_Ligacoes_a_Rede_Revisto_11_%20Edicao_2025_26Dez.pdf
- E-REDES, pedidos de ligação à rede (FAQ): https://www.e-redes.pt/pt-pt/ajuda/perguntas-frequentes/pedidos-de-ligacao-a-rede
- DGEG, instalações elétricas de serviço particular: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/instalacoes-eletricas-de-servico-particular/procedimentos-e-controlo-das-instalacoes/inspecoes-e-vistorias/
- APA, nota sobre AIA de sistemas BESS (28-05-2025): https://apambiente.pt/sites/default/files/_Avaliacao_Gestao_Ambiental/AAE/nota-bess_28.05.2025.pdf
