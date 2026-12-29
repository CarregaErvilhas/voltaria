---
name: incentivos
description: "Responde a perguntas sobre apoios e impostos em Portugal, para particulares e empresas: carros, motas e bicicletas elétricas, postos de carregamento, painéis solares, baterias, bombas de calor, ar condicionado, janelas, isolamento e comunidades de energia (Fundo Ambiental, E-LAR, Vale Eficiência, Edifícios Mais Sustentáveis, apoios só anunciados, IVA, IRS, IMI, IUC, ISV, tributação autónoma, estacionamento municipal). Usa quando o utilizador pergunta se há algum apoio aberto agora, se ainda dá para se candidatar, se há ajuda para famílias com poucos rendimentos, que IVA paga por painéis ou por uma bomba de calor, que impostos poupa, ou se estaciona de graça na sua cidade."
---

# Incentivos

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

**Temas citados aqui que este plugin não traz:** `tarifas-de-eletricidade`, `tarifas-de-gas`. Se a resposta depender de um deles e não o conseguires consultar, diz isso ao utilizador.

## Regras

- **Nunca dês valores, prazos ou condições de memória.** Os apoios mudam todos os anos e abrem e fecham por fases. Usa só os factos do Voltaria (neste plugin: o ficheiro `../../knowledge/incentives.json`, a partir da pasta desta skill; no ohmigo: `energy_ev_rules_portugal` com `topic: "incentives"` e uma `query`) ou a página oficial.
- **Cita sempre a fonte e a data** de cada facto: "segundo o Fundo Ambiental, verificado a <checkedAt>". Dá a ligação oficial para o utilizador confirmar antes de decidir.
- Se um facto vier marcado `stale`, diz que pode estar desatualizado e manda confirmar na fonte.
- Se não houver nenhum apoio aberto nos factos, diz isso e manda para a página do Fundo Ambiental. Não digas que "não há apoios": diz que não conheces nenhum aberto à data dos factos.
- **Um apoio com `validTo` no passado está fechado.** Nunca o apresentes como aberto. Diz sempre a edição (`edition`) e as datas.
- **Um apoio com `status: "anunciado"` ainda não existe para candidaturas.** Diz que foi anunciado, por quem e quando, e que as regras só valem quando sair o aviso ou o diploma. Não o somes às contas do utilizador nem lhe digas para esperar por ele sem dizer que não há data nem valores oficiais.
- Fontes válidas: só oficiais (Fundo Ambiental, Autoridade Tributária, Diário da República, e a entidade que publica o aviso, como o IFAP ou um programa do Portugal 2030). Não uses blogues, marcas ou stands como fonte de um valor. A única exceção são os benefícios municipais (`kind: "municipal"`), que vêm da lista da UVE, com a ligação da câmara em `official`.
- Não dês aconselhamento fiscal. Para empresas e trabalhadores independentes, explica a regra e sugere confirmar com o contabilista.

## Histórico

Os apoios do Fundo Ambiental fechados ficam nos factos, um por edição (`series`, `edition`). Usa-os para:

- comparar anos ("quanto era o apoio em 2022?", "o apoio tem subido ou descido?");
- dizer quando fechou a última edição e quando costuma abrir a seguinte, sem prometer datas;
- ajudar quem já se candidatou a uma edição a perceber as regras que se lhe aplicam;
- explicar mudanças de regras, por exemplo quando passou a ser exigido o abate ou mudou o limite de preço.

Compara sempre edições pela mesma tipologia (carro para pessoa singular com carro para pessoa singular) e diz que as regras de cada edição são as do respetivo aviso ou despacho.

## O que perguntar primeiro

Pergunta só o que for preciso para o apoio em causa:

1. **Particular ou empresa** (ou IPSS, autarquia). As regras e os valores mudam.
2. **Para quê**: carro, mota, bicicleta, trotinete ou posto de carregamento; ou, para a casa e a empresa, painéis, bateria, bomba de calor, janelas ou isolamento.
3. **Veículo novo ou usado.** Os apoios do Fundo Ambiental à compra exigem veículo novo.
4. **Já comprou ou vai comprar**, e em que data. As despesas elegíveis têm uma data a partir da qual contam.
5. Para um carro: **preço final com IVA** e se tem um carro a combustão para **abate**. Há limites de preço e requisitos de abate.
6. Para um posto: **moradia ou condomínio**. Os factos dizem se o apoio abrange moradias.
7. Para painéis, baterias, bombas de calor ou obras: **onde** (continente, Açores ou Madeira), se a casa é de habitação permanente, se tem **tarifa social** de eletricidade e se **já tinha uma candidatura** ao Vale Eficiência. Esta última pode ser a única com um prazo a correr.

## Os tipos de apoio

### Fundo Ambiental: compra de veículos e postos

- Aviso anual ou por fases, com dotação e número de apoios limitados. As candidaturas são ordenadas por data e hora de submissão e fecham na data limite ou quando a dotação esgota, o que vier primeiro.
- Depois da aprovação há um prazo para aceitar e pedir o pagamento, com faturas em nome do beneficiário. Se o utilizador já tem a candidatura aprovada, lembra-o desse prazo.
- O beneficiário fica obrigado a manter o veículo ou o posto durante um período mínimo e não pode exportar o veículo.
- Candidatura só online, no site do Fundo Ambiental. Não aceitam documentos por email.

### Anunciados, ainda não abertos

- **Plano Social para o Clima 2026-2032.** O Governo entregou o plano à Comissão Europeia a 9-10-2026. Inclui apoio a cerca de 5 000 famílias vulneráveis para eletrificar a mobilidade e a cerca de 10 000 microempresas dos setores mais expostos ao custo dos combustíveis para eletrificar as frotas, geridos pela Agência para o Clima. Depende da aprovação da Comissão e os primeiros avisos estão previstos para o 2.º semestre de 2027. Os factos com `series: "plano-social-clima"` têm o que é oficial.
- **O que se lê na imprensa não é regra.** No debate do Orçamento do Estado para 2027 (28-10-2026), a ministra do Ambiente e Energia falou de uma comparticipação de até 80 % do valor do carro, de carros usados até cinco anos e de prioridade a quem tem tarifa social de eletricidade. Os jornais acrescentaram pagamento por vale, obrigação de manter o carro e valores máximos que não coincidem entre si [imprensa]. Nada disto está num aviso nem num diploma. Se o utilizador citar estes números, diz que são declarações e estimativas, não regras, e que podem mudar até ao aviso.
- Não digas a quem precisa de carro agora que espere por este apoio: não há data de abertura nem garantia de que o caso dele cabe. Diz o que se sabe e manda acompanhar a Agência para o Clima e o Fundo Ambiental.

### Energia em casa e na empresa

**Resposta curta, lida a 24-12-2026: não encontrámos nenhum apoio nacional aberto a novos candidatos para painéis solares, baterias, bombas de calor, ar condicionado, janelas ou isolamento numa casa.** O Fundo Ambiental mostrava dois avisos do PRR abertos nesta área, e nenhum serve a uma família que chega agora:

- **Vale Eficiência, 2.ª fase, mecanismo simplificado** (facto `fa-vale-eficiencia-2023-simplificado`). Só para quem já tinha a candidatura aprovada como elegível e ficou à espera de facilitador técnico. Se for o caso do utilizador, **diz-lhe primeiro o prazo**, que está no facto e é curto, que falhar esse prazo cancela a candidatura, e que não compre nada antes de ter o vale ativado: não paga equipamento já comprado. Depois de emitido, o vale também caduca se não for ativado a tempo num fornecedor da lista.
- **Autoconsumo em edifícios da Administração Pública Central** (facto `fa-autoconsumo-edificios-publicos-2026`). Só entidades públicas de uma lista.

Fora dessa página há um aviso para alguns **agricultores**, gerido pelo IFAP (facto `ifap-eficiencia-energetica-2026-2`): produtores de leite e quem tem compromissos de uso eficiente da água. Só contam despesas feitas depois de submeter a candidatura. A 25-12-2026 estava aberto, sem data de fecho: fecha quando a dotação esgotar, e isso só se confirma no IFAP.

**Empresas.** A resposta curta é para casas. Para empresas, os apoios vêm sobretudo do Portugal 2030, que não percorremos todo: diz isso e manda ver os avisos abertos. O que confirmámos:

- **Algarve:** há um aviso aberto para micro, pequenas e médias empresas da região, em que os painéis só entram como complemento de medidas de eficiência energética, até 31-05-2027 em duas fases (não está nos factos: ver a página do ALGARVE 2030, nas Fontes).
- **Resto do continente:** o aviso nacional de eficiência energética e descarbonização (SITCE, MPR-2026-01) fechou a 29-05-2026 no regime geral. A fase que faltava, até 30-12-2026, é só para grandes empresas em regime contratual de investimento.

**Como confirmar hoje.** Um apoio pode ter aberto depois desta leitura. Manda ver estas páginas, por esta ordem:

1. Avisos do PRR no Fundo Ambiental, no topo, «Candidaturas abertas»
2. Apoios do ano no Fundo Ambiental (há uma página por ano).
3. O site da câmara municipal. Há apoios locais a painéis, baterias e bombas de calor para famílias, que os factos não trazem: Cascais, por exemplo, tem o Fundo Verde, aberto até esgotar a dotação segundo as perguntas frequentes de 30-07-2026. Por isso, nunca digas que não há apoio nenhum sem perguntar o concelho.
4. Para empresas, os avisos do Portugal 2030

**Programas fechados.** São os que as pessoas ainda citam. Os valores e as datas estão nos factos, como histórico:

| Programa | O que pagava | Estado | Factos (`series`) |
| --- | --- | --- | --- |
| Edifícios Mais Sustentáveis (PAE+S) | Painéis, baterias com painéis, bombas de calor, solar térmico, janelas, isolamento | Fechado. O reforço de dotação que veio depois foi só para candidaturas já entregues | `fundo-ambiental-edificios` |
| Vale Eficiência | Janelas, bombas de calor, solar térmico e painéis (a 2.ª fase inclui também bateria), só para famílias vulneráveis do continente | Fechado a novos candidatos | `fundo-ambiental-vale-eficiencia` |
| E-LAR | Trocar fogão, forno ou esquentador a gás por elétrico. **Nunca pagou painéis, baterias, bombas de calor nem ar condicionado** | Fechado, as duas fases | `fundo-ambiental-e-lar` |
| Condomínios Residenciais | Só isolamento térmico do prédio | Fechado | `fundo-ambiental-condominios` |
| Comunidades de energia e autoconsumo coletivo | Produção renovável partilhada, com ou sem bateria | Fechados os dois avisos. O 2.º aparece como encerrado na lista do PRR e como cancelado numa página do Fundo Ambiental de 25-11-2026, sem despacho nem motivo que tenhamos encontrado: em qualquer caso não aceita candidaturas | `fundo-ambiental-comunidades` |

**Anunciado ou criado, mas sem candidaturas que tenhamos encontrado:**

- **Plano Social para o Clima, parte da habitação** (facto `psc-habitacao-familias-vulneraveis`): só famílias vulneráveis, e ainda sem avisos.
- **Empréstimo para eficiência energética em casa** (facto `emprestimo-eficiencia-residencial`): foi criado pela Portaria n.º 442-A/2025/1 e abrange painéis, baterias e bombas de calor. É dinheiro para devolver, não um subsídio. Manda perguntar ao Banco Português de Fomento se já há bancos aderentes.
- **«E-Lar fotovoltaico» ou vales para painéis e baterias**: só conhecemos declarações do Governo ao longo de 2026 [imprensa]. Não encontrámos aviso nem diploma. Não dês valores nem datas.

**Antes de assinar um orçamento «com apoio incluído»:** pede ao vendedor o número do aviso e procura-o em quem o publicou: Fundo Ambiental, programa regional (como o ALGARVE 2030) ou câmara. Se não estiver aberto, o preço a comparar é o preço sem apoio. Não digas a ninguém que espere por um apoio sem data, nem que compre já a contar que um apoio futuro pague a compra: só o aviso diz a partir de que data contam as despesas.

**Impostos sobre estes equipamentos:**

- **IVA:** taxa normal para painéis, baterias, bombas de calor e ar condicionado. A taxa reduzida acabou a 30-06-2025 (facto `iva-equipamentos-renovaveis`). Se o orçamento trouxer a taxa reduzida, pede que digam por escrito que verba da Lista I aplicam. Há verbas para empreitadas, que não são para estes equipamentos: a 2.27 (remodelação ou reparação de casas de habitação; só chega aos materiais se não passarem 20 % do valor da empreitada), a 2.23 (reabilitação de edifícios em área de reabilitação urbana) e a 2.42 (construir ou reabilitar para venda ou arrendamento, com limites de preço ou de renda, Decreto-Lei n.º 97/2026). Se a AT aceita alguma delas numa instalação isolada está por confirmar.
- **IRS:** não encontrámos dedução pela simples compra. Há uma para obras de reabilitação em área de reabilitação urbana ou em certos imóveis arrendados, com certificação prévia (facto `irs-equipamentos-renovaveis-sem-deducao`). Vender o excedente dos painéis está excluído de IRS até um teto anual (facto `irs-venda-excedente-1000`); as obrigações de quem vende estão em `licenciamento-de-paineis`.
- **IMI:** pode haver redução, mas só nos municípios que a aprovaram, e conta a classe energética da casa, não os painéis (facto `imi-eficiencia-energetica`).
- **Orçamento do Estado para 2027:** foi promulgado a 23-12-2026, mas a 24-12-2026 não o encontrámos publicado no Diário da República. Entra em vigor a 1 de janeiro de 2027: o que ele mudar no IVA, no IRS ou no IMI muda nessa data. A proposta do Governo não mexia na verba 2.37 nem falava de painéis ou bombas de calor; não lemos o texto final aprovado. A partir de 1 de janeiro, confirma no Portal das Finanças antes de responder.

**Açores e Madeira** têm apoios regionais próprios, que os factos só trazem em parte (o SOLENERGE fechado). Não digas que não há apoio nas ilhas:

- **Açores:** o SOLENERGE, regime de incentivos a painéis fotovoltaicos (Decreto Regulamentar Regional n.º 17/2022/A, alterado pelo n.º 21/2025/A), fechou candidaturas a 28-02-2026; foi anunciado um apoio à eficiência energética pelo Açores 2030, sem aviso que tenhamos lido e sem se saber se inclui painéis. O PROENERGIA está suspenso por tempo indeterminado desde fevereiro de 2026. Manda ver o Portal da Energia dos Açores.
- **Madeira:** o +ENERGIA apoia painéis, baterias, solar térmico e bombas de calor para água quente, para famílias, condomínios e PME. O aviso que lemos fechou a 30-05-2025. Em agosto de 2026 houve um reforço de verba, só para candidaturas já entregues que tinham ficado por analisar (Portaria n.º 412/2026 da Região). Não conseguimos confirmar se abriu outro aviso. Manda ver a Direção Regional de Energia.

**Tarifa social:** é um desconto na fatura, não um apoio à compra. Está em `tarifas-de-eletricidade` e `tarifas-de-gas`. Conta aqui porque alguns apoios dão mais, ou só dão, a quem a tem.

### Impostos (Autoridade Tributária)

Estes são os dos veículos. Os dos painéis, baterias e bombas de calor estão na secção anterior.

- **IUC**: os veículos exclusivamente elétricos estão isentos.
- **IVA** (empresas e independentes com direito à dedução): o IVA da compra ou locação de viaturas elétricas ou híbridas plug-in é dedutível até um custo de aquisição definido em portaria, e o IVA da eletricidade usada nelas também.
- **Tributação autónoma** (IRC): os encargos com viaturas exclusivamente elétricas só pagam tributação autónoma se o custo de aquisição passar o limite da portaria.
- **ISV**: os veículos exclusivamente elétricos estão fora do imposto sobre veículos. Conta ao importar um elétrico usado.
- O limite da portaria para os 100 % elétricos, as regras do IVA dos carregadores e da eletricidade carregada em casa do colaborador estão nos factos. Não os dês de memória. Para empresas, frotas e o carregamento em casa de quem conduz a viatura da empresa, usa a skill `empresas-e-frotas`.

### Câmaras municipais: estacionamento

- Algumas câmaras isentam os carros elétricos do pagamento de estacionamento, ou dão desconto. Os factos com `kind: "municipal"` dizem quais, com as condições: se é preciso dístico municipal e quanto custa, se vale só para 100 % elétricos ou só para ligeiros de passageiros, se vale só em certos parques.
- Estes factos vêm da lista compilada pela UVE, não da câmara. Diz "segundo a lista da UVE, verificada a <checkedAt>", dá a ligação da câmara (`official`) e recomenda confirmar lá antes de estacionar sem pagar.
- A lista não é exaustiva. Se o município do utilizador não estiver nos factos, não digas que não há benefício: manda ver o site da câmara ou da empresa municipal de estacionamento.
- Algumas cidades têm zonas de acesso condicionado de onde os 100 % elétricos estão isentos [UVE, vantagens]. O Voltaria não as cobre: manda ver o site da câmara.

### Dístico de veículo elétrico do IMT

- Já não é obrigatório. A Lei n.º 19/2024, de 5 de fevereiro, acabou com essa obrigação e tirou ao IMT a competência para emitir o dístico. Não digas ao utilizador para o pedir ao IMT. A história do dístico está na skill `regime-2010`.
- Os dísticos já emitidos continuam válidos. Há municípios que ainda o pedem para a isenção de estacionamento, e outros que exigem um dístico municipal próprio: os factos dizem qual [UVE, dístico IMT].

## Como responder

1. Diz que apoio se aplica ao caso do utilizador, com os valores e as condições dos factos.
2. Diz o estado: aberto, fechado ou esgotado, com as datas.
3. Diz o que é preciso (documentos, abate, prazo) e onde se candidata.
4. Termina com a fonte, a data de verificação e a ligação oficial.

## Fontes

### Legislação

- Código do IUC — Lei n.º 22-A/2007, de 29 de junho
- Código do IVA — Decreto-Lei n.º 394-B/84, de 26 de dezembro
- Código do IVA, Lista I (verbas 2.23, 2.27, 2.37 e 2.42)
- Código do IRS, art. 12.º, n.º 11 (venda do excedente)
- Estatuto dos Benefícios Fiscais, art. 44.º-B (IMI)
- Estatuto dos Benefícios Fiscais, art. 71.º (reabilitação urbana)
- Estatuto dos Benefícios Fiscais, art. 73.º (revogado)
- Proposta de lei do Orçamento do Estado para 2027 (não é o texto final)
- Portaria n.º 442-A/2025/1, de 12 de dezembro (empréstimo para eficiência energética nas casas)
- Decreto Regulamentar Regional n.º 17/2022/A, de 8 de setembro (SOLENERGE, Açores), versão consolidada
- Código do IRC — Decreto-Lei n.º 442-B/88, de 30 de novembro
- Lei n.º 19/2024, de 5 de fevereiro (fim da obrigatoriedade do dístico identificativo)

### Normas e standards

- Regulamento (UE) 2017/1151 (homologação WLTP — base das emissões e da autonomia usadas nos escalões fiscais)
- UNECE, Regulamento n.º 101 (como se medem o consumo de energia e a autonomia dos elétricos, e o CO2 e o consumo dos carros a combustão e híbridos; lida a revisão 3, de 2013)
- ISO 15118-2 (Plug & Charge — relevante para o apoio à instalação de postos)

### Outras fontes

- Fundo Ambiental
- Fundo Ambiental, avisos do PRR e «Candidaturas abertas», verificado a 2026-12-24
- Fundo Ambiental, apoios de 2026, verificado a 2026-12-24
- Fundo Ambiental, Vale Eficiência 2.ª fase, mecanismo simplificado, perguntas frequentes, verificado a 2026-12-24
- IFAP, avisos de eficiência energética na agricultura, verificado a 2026-12-24
- Fundo Ambiental, Vale Eficiência 2.ª fase, manual técnico do mecanismo simplificado para beneficiários (5-11-2026)
- ALGARVE 2030, aviso ALGARVE-2026-15 para empresas (8-10-2026), verificado a 2026-12-24
- COMPETE 2030, SITCE, aviso MPR-2026-01, verificado a 2026-12-24
- Câmara de Cascais, Fundo Verde, perguntas frequentes para famílias (30-07-2026)
- Presidência da República, promulgação do Orçamento do Estado para 2027 (23-12-2026)
- Autoridade Tributária, Ofício-Circulado n.º 25025/2024 (o que a verba 2.37 abrangia)
- Açores, aviso n.º 03/C14-i03/2022 do SOLENERGE, 3.ª republicação de 16-01-2026 (candidaturas até 28-02-2026)
- Açores, comunicado sobre o SOLENERGE (candidaturas, aprovações e potência contratada)
- Açores, resposta do Governo Regional à Assembleia Legislativa, de 04-02-2026 (PROENERGIA suspenso por tempo indeterminado)
- Madeira, Direção Regional de Energia, aviso do +ENERGIA de 2025
- Madeira, Portaria n.º 412/2026 (reforço do +ENERGIA), Jornal Oficial da Região
- [imprensa] RTP, "Governo vai lançar novo apoio à aquisição de painéis solares para famílias" (janeiro de 2026): só para saber o que foi dito
- Governo de Portugal, "Portugal entrega a Bruxelas Plano Social para o Clima de 1,6 mil milhões de euros" (9-10-2026), verificado a 2026-11-06
- [imprensa] Observador, "Carros usados, 15 mil euros de ajuda e três anos até vender. Como vai funcionar o novo apoio à compra de elétricos?" (3-11-2026): só para saber o que foi dito, nunca como fonte de um valor
- Portal das Finanças, códigos tributários

Da UVE – Associação de Utilizadores de Veículos Elétricos, verificado a 2026-11-04:

- Lista dos benefícios municipais (fonte dos factos `municipal`): "Municípios com isenção/desconto no estacionamento para Veículos Elétricos"
- [UVE, dístico IMT] "Dístico Identificativo de Veículo Elétrico do IMT"
- [UVE, vantagens] "Vantagens de um Veículo Elétrico"

O que vem da UVE está assinalado com [UVE, …] ou tem a UVE em `source`, e foi reescrito, com autorização da UVE. Cita a UVE quando usares esses pontos.
