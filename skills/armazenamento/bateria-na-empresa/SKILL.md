---
name: bateria-na-empresa
description: "Ajuda uma empresa a avaliar uma bateria (BESS) por trás do contador: peak shaving da potência em horas de ponta e da potência contratada, arbitragem com tarifas tetra-horárias, energia reativa, autoconsumo industrial, comunidades de energia, licenciamento da atividade e da instalação elétrica em MT, e modelos de negócio. Usa quando o utilizador pergunta se uma bateria baixa a fatura da empresa, como dimensionar um BESS para um pico de consumo, se compensa num armazém ou fábrica, ou que licenças precisa."
---

# Bateria na empresa

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Nunca digas de memória preços de tarifas, spreads ou valores de apoios.** Mudam todos os anos: confirma na ERSE, no OMIE e no aviso do programa.
- **Dimensiona pela curva de carga de 15 minutos, não pela fatura anual.** A mesma bateria compensa numa empresa e não compensa na vizinha.
- Distingue as quatro parcelas da fatura (potência contratada, potência em horas de ponta, energia ativa, reativa) e diz qual a bateria ataca.
- Não prometas retorno nem poupança: dá a conta, os pressupostos (perdas, degradação, ciclos, preço) e a incerteza.
- Sem marcas de baterias, inversores, integradores ou comercializadores.
- Para casa, é `bateria-em-casa`; para postos de carregamento, `bateria-em-postos`; para escala de rede, `bateria-na-rede`; licenciamento geral, `licenciamento-de-baterias`; segurança e normas, `seguranca-de-baterias`.

## O que perguntar primeiro

1. **Nível de tensão e tarifa:** BTN, BTE, MT, AT ou MAT. Decide o peso de cada parcela.
2. **Curva de carga de 15 minutos** (12 meses) e energia por período horário.
3. **Objetivo:** cortar picos, baixar energia em ponta, arbitrar, autoconsumo, backup, serviços de rede?
4. **Instalação existente:** potência contratada, transformador, reativa, se já há UPAC.
5. **Onde cabe a bateria** e se há espaço para um contentor ou armário técnico.

## O que é um BESS (para lá da bateria)

Um BESS é um sistema eletroenergético e digital:

- **Bateria** (células, módulos, racks): onde fica a energia, em corrente contínua.
- **BMS**: mede tensão, corrente e temperatura, estima o estado de carga e de saúde, equilibra células e impõe limites e proteções.
- **PCS**: conversor bidirecional CC/CA, que controla potência ativa e reativa.
- **Transformador**, se existir: sobe a tensão para MT e define a fronteira de medição.
- **EMS**: decide o que fazer agora (peak shaving, arbitragem, autoconsumo, reserva de backup, limite de exportação, resposta a frequência).
- **PPC**, quando existe: impõe limites e rampas no ponto de ligação.
- **SCADA** e **auxiliares**: supervisão, climatização, deteção de fumo e gases, ventilação, alívio de pressão, proteções e contagem.

O EMS decide, o BMS protege, o PCS executa. Se o EMS pedir mais potência do que o BMS ou o PCS permitem naquele momento (temperatura, estado de carga), o pedido não se realiza.

## A fatura de uma empresa

O Regulamento Tarifário da ERSE (aprovado pelo Regulamento n.º 1218/2025, na redação do Regulamento n.º 1530/2026, de 5 de novembro) tem quatro parcelas relevantes em BTE, MT, AT e MAT:

1. **Potência contratada** (por kW e dia): a potência disponibilizada no ponto de entrega. Em BTE/MT/AT/MAT é atualizada pela **máxima potência tomada nos 12 meses anteriores, incluindo o mês da fatura**. Há um mínimo regulamentar para a potência contratada (Regulamento de Relações Comerciais, art. 193.º): o corte de picos não reduz a contratada abaixo desse valor sem acordo escrito, por isso não estimes poupanças lineares.
2. **Potência em horas de ponta** (por kW e dia): `Pp = Ep ÷ Hp`, a energia ativa consumida em ponta a dividir pelas horas de ponta do período.
3. **Energia ativa** (por kWh), em quatro períodos: ponta, cheias, vazio normal e super vazio.
4. **Energia reativa** (por kvarh), indutiva e capacitiva.

"Potência tomada" é a maior potência ativa média em 15 minutos ininterruptos (Regulamento Tarifário). Em BTE e MT, a parcela de potência em horas de ponta costuma valer muito mais por kW do que a potência contratada: uma bateria que só baixe a "contratada" ataca a parcela menor [inferido dos preços publicados pela ERSE].

Notas:

- A opção **tetra-horária** é a do segmento não residencial (BTE, MT, AT, MAT).
- Em BTE/MT já não há tarifa regulada de venda: a energia é contratada no mercado liberalizado.
- Os períodos horários mudam em 2027: ver a secção seguinte.

### Horários de ponta a partir de 01-04-2027

No continente, em BTE, MT, AT e MAT, os novos períodos aplicam-se todos a **1 de abril de 2027**; até lá valem os antigos (Diretiva ERSE n.º 3/2026, art. 3.º, n.º 1). Deixa de haver ponta de manhã e ao início da tarde: no ciclo semanal, a ponta dos dias úteis passa para as 17h00-22h00 na hora de inverno e as 19h30-22h30 na de verão. O quadro completo está em `tarifas-de-eletricidade`.

- **Muda o dimensionamento:** a ponta passa a um bloco seguido de 3 a 5 horas ao fim do dia, quando os painéis já produzem pouco. Um estudo feito com os horários antigos tem de ser refeito, e o EMS reprogramado para essa data.
- **O ciclo semanal por épocas é outro ciclo**, só para quem o escolheu em MT, AT ou MAT. Não o confundas com o ciclo semanal do parágrafo anterior. No de épocas, a hora da ponta muda com a época e a área de rede. Nas áreas A e B, 17h00-22h00 na alta, 17h30-22h30 na média e 19h00-22h00 na baixa; na área C, 18h30-23h30, 17h00-22h00 e 18h00-21h00.
- **Escolha do ciclo em MT, AT e MAT:** se a empresa nada disser até ao prazo que o comercializador comunicar, fica no ciclo semanal; pode mudar nos 60 dias seguintes sem a permanência de 12 meses (art. 8.º, n.os 4 a 6).

## Peak shaving

Mecanismos distintos:

| Mecanismo | O que reduz | Como |
|---|---|---|
| Corte da potência média em ponta | Pp = Ep/Hp | A bateria descarrega nas horas de ponta; cai a energia importada em ponta |
| Corte do pico de 15 minutos | Potência tomada, que se reflete na contratada | A bateria cobre os quartos de hora acima de um limite |
| Deslocamento de energia | Energia ativa | Carrega em vazio e descarrega em ponta ou cheias |

Como dimensionar:

1. Obtém a curva de 15 minutos de 12 meses e a energia por período.
2. Identifica o pico recorrente (kW e duração) e a energia em ponta.
3. Fixa o objetivo: cortar X kW médios em ponta e/ou limitar o máximo a Y kW.
4. Calcula a energia necessária: `X kW × horas de ponta` (para Pp) ou `X kW × duração do pico` (para a potência tomada), mais margem de estado de carga e reserva de backup, a dividir pelo rendimento. Dimensiona pela descarga diária (ou pelo intervalo entre carregamentos), não pela energia de todos os dias de ponta do período de faturação: se a bateria recarrega entre dias, a energia de um dia não se soma. A potência do PCS também tem de cobrir o pico: se a carga está concentrada numa hora, uma redução média não se obtém com um PCS do valor médio.
5. Verifica a potência de carregamento: a bateria também carrega e não pode criar um novo pico.
6. Conta a degradação: no fim da vida útil há menos capacidade; pode ser preciso sobredimensionar ou aumentar módulos depois.
7. Valida com 12 meses de dados.

Exemplo ilustrativo: se uma empresa consome normalmente até 140 kW mas chega a 180 kW durante 45 minutos, para não passar de 140 kW a bateria tem de dar 40 kW durante 45 min, cerca de 30 kWh úteis, mais margem.

O que o peak shaving **não** faz:

- Não reduz o termo fixo nem a energia fora de ponta.
- Não garante uma potência contratada mais baixa: a contratada é atualizada pela máxima potência tomada; sem limitar fisicamente os carregadores, o pico volta.
- Não resolve um pico curto se a bateria não tiver potência e energia suficientes.
- Não se dimensiona com a bateria no limite de estado de carga: é preciso reserva para o pico seguinte.
- Não é backup: a energia reservada para falha de rede deixa de estar disponível para cortar picos.

## Arbitragem horária

Receita aproximada por ciclo:

```
(preço de descarga − preço de carga ÷ rendimento) × energia descarregada − custo de degradação
```

- A componente de energia da TAR explica pouco do spread; o grosso vem do preço de energia do comercializador (fixo ou indexado ao OMIE).
- O spread varia muito de ano para ano e de hora para hora; um plano de negócio tem de ser testado num ano fraco, não só no melhor.
- Conta as perdas: com rendimento round-trip de 85 %, o spread tem de pagar os 15 % perdidos.
- Conta a degradação: ciclar todos os dias por um spread pequeno pode destruir valor.
- Duração (2 h ou 4 h) não tem resposta universal: depende do perfil, dos mercados e do espaço. Mais horas captam dias extremos e servem melhor reserva; menos horas aproveitam melhor o valor concentrado no fim do dia [analista, estudo de mercado].

## Energia reativa

- Paga-se em BTE, MT, AT e MAT; em BTN até 41,4 kVA não se fatura reativa.
- Indutiva fora de vazio: paga-se o que exceder 30 % da energia ativa, em três escalões de tg φ, com fatores agravantes (Diretiva anual de tarifas da ERSE, art. 24.º; em 2027, a n.º 7/2026).
- Capacitiva em vazio: paga-se a reativa injetada na rede, em regra por condensadores ligados sem carga.
- Os escalões medem **tg φ**, não cos φ.
- A bateria pode absorver ou injetar reativa e regular o fator de potência **se** o PCS e o EMS o permitirem (PCS de quatro quadrantes). Não substitui automaticamente uma bateria de condensadores: é preciso medir a reativa da instalação e evitar injeção capacitiva em vazio.

## Autoconsumo industrial e comunidades

- Os escalões da UPAC, a câmara e o condomínio estão em `licenciamento-de-paineis`; o que a bateria acrescenta, em `licenciamento-de-baterias`. O carregamento da rede depende da capacidade fixada pelo operador de rede e pelo gestor global do SEN (art. 79.º, n.os 3 e 4).
- **Autoconsumo coletivo e CER:** ver `autoconsumo-coletivo`. Uma bateria pode entrar na partilha, e segue as regras da UPAC ou da instalação de consumo conforme descarrega ou carrega (Regulamento do Autoconsumo, Regulamento n.º 815/2023).
- **Hibridização:** acrescentar armazenamento a um centro eletroprodutor ou UPAC já titulado segue os arts. 74.º e seguintes; o título subsequente identifica a capacidade da nova unidade e altera o título de reserva preexistente. Se não aumentar a capacidade de injeção, a lei dispensa um novo TRC (DL 15/2022, art. 18.º, n.º 3, al. b)); se a exceder, o acréscimo precisa de capacidade atribuída.

## Licenciamento (resumo)

- **Atividade de armazenamento autónomo** (DGEG, DL 15/2022): até 1 MW, registo prévio e certificado de exploração; acima de 1 MW, licença de produção e de exploração; se sujeito a AIA, licença qualquer que seja a potência. Se a bateria estiver integrada numa UPAC, segue o procedimento da produção, que incorpora o armazenamento (art. 79.º, n.º 1). Prazos e títulos estão em `licenciamento-de-baterias`.
- **Instalação elétrica** (DL 96/2017): em MT é instalação de serviço particular do Tipo B, com projeto obrigatório e vistoria da DGEG para a licença de exploração (uma inspeção por EIIEL pode substituir a vistoria nos termos do DL 96/2017, art. 12.º); em BT é Tipo C. As duas licenças são processos diferentes: um projeto pode ter uma e falhar a outra.
- **Ligação à rede:** pedido de condições (PCND) e pedido de ligação (PLR) à E-REDES. A potência requisitada não pode ser inferior a 75 % da potência dos transformadores (excluindo reserva), e a contratada não pode exceder a requisitada (Manual de Ligações da E-REDES). Ter título de injeção não dá direito a carregar da rede.
- **AIA:** uma bateria autónoma de empresa fica em regra muito abaixo dos limiares (50 MW/200 MWh; 20 MW/80 MWh em áreas sensíveis) [inferido]. Com produção que precise de AIA, avalia-se o conjunto. Condições em `licenciamento-de-baterias`.
- **Municipal:** até 1 MW não há controlo prévio urbanístico, mas é obrigatório notificar a câmara antes do registo na DGEG; acima, comunicação prévia, salvo em zona de aceleração de renováveis (ZAER) (DL 15/2022, art. 48.º, n.os 1, 3 e 6). O que cabe nestas zonas: `licenciamento-de-renovaveis`.
- **Depois de ligada:** seguro obrigatório, inspeção de 8 em 8 anos e participação de acidentes, em `licenciamento-de-baterias`.

## Modelos de negócio e apoios

- Compra, leasing, energia como serviço, partilha de receitas com agregador, ou bateria integrada numa CER.
- Apoios públicos são concorrenciais e limitados no tempo (PRR, Portugal 2030, Fundo Ambiental). Não cites montantes de memória: vê o aviso em vigor.

## Confusões a corrigir

- **«A bateria baixa a potência contratada e isso chega.»** Em BTE e MT, a parcela de potência em ponta pesa muito mais.
- **«A potência em horas de ponta é o pico em ponta.»** É a energia em ponta a dividir pelas horas de ponta.
- **«Uma bateria elimina a ligação à rede.»** Não. Pode permitir uma ligação menor; contador, contrato e instalação licenciada são necessários.
- **«Um BESS é uma UPS.»** Não por omissão: comutação, modo ilha e grid-forming têm de estar no equipamento e no projeto. Para cargas que não toleram interrupção, a UPS é a primeira linha.
- **«A bateria resolve a reativa.»** Só se o PCS e o EMS o permitirem, e não substitui as baterias de condensadores.
- **«Basta pagar a bateria com a arbitragem.»** Depende do spread, ciclos, perdas e degradação; muitas vezes junta-se peak shaving e backup.
- **«A licença da DGEG para a atividade cobre a instalação elétrica.»** São processos distintos.
- **«Ter título de injeção garante carregar da rede.»** Não: a capacidade de carregamento é fixada pelo operador de rede e pelo gestor global.
- **«Todo o BESS atrás do contador é armazenamento autónomo.»** Pode ser parte da instalação de consumo ou de uma UPAC; depende de haver injeção, produção associada e ponto de entrega próprio. Confirma caso a caso com a DGEG.
- **«O PRR é um apoio aberto.»** Os avisos abrem e fecham: verifica a data.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Decreto-Lei n.º 99/2024, de 3 de dezembro (armazenamento e hibridização): https://files.diariodarepublica.pt/1s/2024/12/23400/0000200217.pdf
- Decreto-Lei n.º 130/2026, de 29 de junho (alterações ao SEN): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Decreto-Lei n.º 96/2017, de 10 de agosto (instalações elétricas de serviço particular): https://diariodarepublica.pt/dr/detalhe/decreto-lei/96-2017-107987277
- ERSE, Regulamento n.º 1218/2025 (Regulamento Tarifário, texto original; o Regulamento n.º 1530/2026 mudou os arts. 87.º, 114.º e 181.º): https://www.erse.pt/media/4xwh3all/regulamento-2-2025-numera%C3%A7%C3%A3o-erse-_aprova-rt-se.pdf
- ERSE, Diretiva n.º 3/2026, de 19 de agosto (novos períodos horários): https://diariodarepublica.pt/dr/detalhe/diretiva/3-2026-1159784501
- ERSE, Diretiva n.º 1/2026 (tarifas de 2026, até 31-12-2026): https://files.diariodarepublica.pt/2s/2026/01/004000000/0018600288.pdf
- ERSE, Regulamento n.º 815/2023 (autoconsumo): https://diariodarepublica.pt/dr/detalhe/regulamento/815-2023-216251911
- Decreto-Lei n.º 151-B/2013, de 31 de outubro (AIA): https://diariodarepublica.pt/dr/detalhe/decreto-lei/151-b-2013-513863

### Normas e standards

- IEC 62933-5-2:2025 (segurança de sistemas de armazenamento eletroquímicos ligados à rede): https://webstore.iec.ch/en/publication/68297
- IEC 62619:2022 (segurança de células e baterias de lítio industriais): https://webstore.iec.ch/en/publication/64073
- IEC 62477-1:2022 (segurança de sistemas de eletrónica de potência): https://webstore.iec.ch/en/publication/28936
- EN 50549-2:2019+A1:2023 (ligação de geradores à rede de distribuição MT): https://www.evs.ee/en/evs-en-50549-2-2019-a1-2023-consolidated

### Outras fontes

- ERSE, Tarifas e preços 2027: https://www.erse.pt/media/nrzbuoja/tarifas-e-pre%C3%A7os-se-2027.pdf
- ERSE, Diretiva n.º 3/2026 (períodos horários): https://www.erse.pt/media/3hanbooq/diretiva-n%C2%BA-3_2026-19-de-agosto-aprova-os-per%C3%ADodos-hor%C3%A1rios.pdf
- ERSE, comunicado sobre os novos períodos horários (31-07-2026): https://www.erse.pt/media/4kply050/comunicado_novos-per%C3%ADodos-hor%C3%A1rios.pdf
- E-REDES, faturação de energia reativa: https://www.e-redes.pt/sites/eredes/files/2023-09/Factura%C3%A7%C3%A3o%20de%20energia%20reactiva.pdf
- E-REDES, Manual de Ligações à Rede (11.ª edição, dez. 2025): https://provedordocliente.e-redes.pt/Files/PDF/Manual_Ligacoes_a_Rede_Revisto_11_%20Edicao_2025_26Dez.pdf
- E-REDES, perguntas frequentes sobre pedidos de ligação: https://www.e-redes.pt/pt-pt/ajuda/perguntas-frequentes/pedidos-de-ligacao-a-rede
- DGEG, produção de energia elétrica: https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/producao-de-energia-eletrica/
- APA, nota sobre AIA de sistemas BESS (28-05-2025): https://apambiente.pt/sites/default/files/_Avaliacao_Gestao_Ambiental/AAE/nota-bess_28.05.2025.pdf
- APA e DGEG, Despacho Conjunto n.º 2, de 31-07-2025 (armazenamento e AIA): https://www.dgeg.gov.pt/media/qygibgrz/apa_dgeg_2_armazenamento-de-energia-el%C3%A9trica-1.pdf
