---
name: bateria-em-casa
description: "Ajuda quem quer pôr uma bateria em casa: química (LFP, NMC, sódio), capacidade útil, potência e backup, inversor híbrido ou bateria AC, dimensionamento pelo consumo noturno, tarifas bi e tri-horárias, registo na DGEG, IVA e apoios, se vale mais guardar ou vender o excedente e se a bateria se paga. Usa quando o utilizador pergunta quantos kWh precisa, se a bateria dá luz num apagão, se compensa acrescentar bateria aos painéis, se um orçamento ou simulador é de fiar ou que apoios existem para baterias domésticas."
---

# Bateria em casa

Escrito para ti, o assistente. Responde na língua do utilizador. Os termos seguem o `glossario.md` do Voltaria.

## Regras

- **Nunca prometas poupança, autonomia nem duração em anos.** Depende do consumo, da tarifa, das perdas, da temperatura e da degradação. Dá o método de conta e os pressupostos.
- **Não digas de memória IVA, apoios, limiares nem datas de programas.** Mudam todos os anos: confirma no Fundo Ambiental, no Portal das Finanças e na DGEG.
- Distingue sempre **capacidade nominal** (kWh da ficha) de **capacidade útil** (o que se pode usar, depois da profundidade de descarga, perdas e reserva de backup).
- Um número de catálogo (ciclos, eficiência, tempo de comutação) é **declaração do fabricante**. O que vale numa decisão é a garantia escrita do modelo e o manual.
- Os kWh não decidem o licenciamento: conta a potência dos inversores. Para registo, UPAC e DGEG usa `licenciamento-de-baterias`; para incêndio, normas e seguros, `seguranca-de-baterias`.
- A bateria do carro é `baterias`; V2H/V2G é `carregar-em-casa`.
- Sem marcas nem instaladores recomendados.

## O que perguntar primeiro

1. **Já tem painéis (UPAC)?** Muda a arquitetura, o registo e o que a bateria pode carregar.
2. **Consumo noturno e perfil horário** (ideal: dados quarto-horários da E-REDES de 12 meses).
3. **Objetivo:** poupar na fatura, ter backup em apagões, os dois? A conta e o equipamento são diferentes.
4. **Cargas que quer apoiar no backup** e a potência simultânea delas.
5. **Tarifa contratada** (simples, bi-horária, tri-horária) e potência contratada.
6. **Onde a bateria vai ficar** (temperatura, humidade, ventilação, acesso).

## Tecnologia: o que olhar na ficha

- **Química:** LFP é hoje a referência no residencial (mais estável termicamente, mais ciclos típicos); NMC é mais compacta mas menos tolerante ao calor e a ciclos; sódio-ião existe, mas em 2026 a oferta residencial é escassa e não tem vantagem de preço instalada clara sobre LFP [instalador, levantamento de mercado]. Não escolhas marcas; escolhe pela ficha, garantia e assistência.
- **Capacidade nominal vs. útil:** a útil é o que o sistema deixa usar nas condições declaradas (`útil ≈ nominal × profundidade máxima de descarga`). Muitos fabricantes anunciam só uma das duas.
- **Profundidade de descarga (DoD):** o máximo do BMS não é uma autorização para andar sempre no limite; a garantia pode exigir uma janela menor.
- **100 % de DoD não é célula vazia:** o BMS guarda reservas e o 0 % da app é o fundo da janela operacional.
- **Potência contínua e de pico:** a potência de pico dura segundos. O arranque de motores (frigorífico, bomba, ar condicionado) pede várias vezes a nominal. Uma bateria grande com inversor pequeno não aguenta a bomba.
- **Trifásico:** confirma a potência de backup por fase; um quadro trifásico pode ter uma saída de backup limitada a uma fase.
- **Eficiência round-trip:** a energia devolvida a dividir pela absorvida. As perdas do inversor contam. A eficiência medida em uso é menor do que a do catálogo, sobretudo a baixa carga.
- **Garantia:** lê anos **e** ciclos **ou** MWh **e** capacidade mínima no fim, e a regra de "o que ocorrer primeiro". Uma garantia de 15 anos pode esgotar o limite de energia em menos tempo, com um ciclo por dia.
- **Degradação:** tem uma parte de ciclo e outra de calendário. O calor acelera muito a de calendário: uma bateria instalada num local quente envelhece antes do que os ciclos fazem supor. A temperatura de instalação é uma condição de garantia.
- **Baixa tensão (48 V) vs. alta tensão (centenas de volts):** a alta tensão reduz correntes e perdas e é comum em sistemas maiores; a baixa tensão tem ecossistema mais aberto e mais segurança ao toque. A fronteira é de mercado: pela norma elétrica, tudo isto continua a ser baixa tensão.

## Arquiteturas

- **Acoplamento DC (inversor híbrido):** painéis e bateria no mesmo inversor. Menos conversões e saída de backup integrada muitas vezes. O inversor é partilhado por PV, bateria e casa.
- **Acoplamento AC:** a bateria tem o seu inversor, ao lado do fotovoltaico existente. É o caminho natural para retrofit e microinversores, mas há duas conversões e mais perdas.
- **Retrofit numa UPAC existente:** três caminhos, conforme o inversor: se já é híbrido, junta-se bateria compatível; se é só de rede, troca-se por híbrido ou acrescenta-se bateria AC; com microinversores, opta-se por bateria AC ou refaz-se a cablagem. Antes de comprar: compatibilidade bateria-inversor (lista do fabricante e protocolo), potência de carga e descarga do BMS, saída EPS, estado do quadro, cabos, terra, diferenciais e se a UPAC está registada. Compatibilidade "anunciada" não é testada.
- **A saída de backup não é o quadro geral:** deve alimentar um quadro de cargas críticas ou circuitos com comutação, não o barramento geral sem segregação.

## Apagões, backup e off-grid

- Um inversor ligado à rede usa-a como referência de tensão e frequência. Sem rede, tem de se separar: é a **proteção anti-ilhamento**, obrigatória para proteger quem trabalha na linha. A EN 50549-1 exclui do seu âmbito a operação em ilha; o ensaio de anti-ilhamento é a IEC 62116.
- **Consequência:** só painéis, sem bateria e sem inversor que forme rede, não dão luz num apagão, mesmo com sol.
- **Com bateria e backup:** alimenta os circuitos ligados à saída EPS enquanto houver carga. De dia pode usar PV e carregar **só se o sistema PV estiver configurado para funcionar em ilha**: um inversor PV AC acoplado do lado da rede desliga-se no apagão e não carrega a bateria. A potência contínua e de pico do EPS e a energia da bateria limitam o que se pode apoiar.
- **Tempo de comutação:** de milissegundos (inversor com função UPS) a segundos (caixa de backup externa). Para um router ou um computador, 10 a 20 ms pode passar despercebido, mas a compatibilidade depende do equipamento (a reserva da fonte de alimentação varia) e deve ser verificada; para certos equipamentos médicos, não chega. Não compares números de arquiteturas diferentes sem ler o que medem.
- **Island mode vs. off-grid:** em modo ilha a casa continua ligada à rede e isola-se quando ela falha; off-grid não há ligação. Uma instalação isolada não segue o procedimento de UPAC, mas cumpre as regras elétricas e de segurança. Confirma o enquadramento concreto com a DGEG.
- Contexto do apagão ibérico de 28-04-2025: o relatório final da ENTSO-E descreve problemas de controlo de tensão e reativa, oscilações e disparos em cascata. Em Portugal continental, a rede de transporte ficou reposta às 23h22 desse dia e a distribuição às 3h00 do dia seguinte (hora de Portugal; o relatório usa a de Espanha, uma a mais).

## Dimensionamento

Método:

1. Mede o consumo quarto-horário de 12 meses (Balcão Digital da E-REDES).
2. Separa o consumo noturno: é o que a bateria pode deslocar.
3. Calcula o excedente solar diário que a bateria pode carregar (pouco no inverno, muito no verão).
4. Verifica o pico simultâneo das cargas que queres apoiar e o arranque dos motores.
5. Define o que fica no backup: só os circuitos ligados à saída EPS.
6. Compara com a tarifa: só arbitra se o diferencial entre períodos pagar perdas e desgaste.
7. Conta o carro: é uma carga que pode dominar a noite.

Contas úteis:

```
energia AC noite = capacidade nominal × DoD × eficiência de descarga × (1 − reserva de backup)
potência contínua ≥ soma das cargas simultâneas do backup
potência de pico ≥ outras cargas em funcionamento + maior arranque
ciclos/ano = energia descarregada por dia / (nominal × DoD) × 365
```

Exemplo aritmético, sem preços: 10 kWh, DoD 90 %, eficiência 90 %, reserva 20 % → 6,48 kWh AC numa noite. Para consumos de referência, a ERSE publica consumidores-tipo (casal sem filhos e casal com dois filhos) e a fração em vazio que usa nas contas tarifárias: é uma hipótese de referência, não a tua casa.

Tarifas horárias: guardar 1 kWh no vazio e usá-lo na ponta só compensa se `eficiência × preço final da ponta − preço final do vazio − custo do ciclo` for positivo. Compara preços finais da fatura, não só as tarifas de acesso às redes.

**Os horários mudam em 2027.** No continente, cada contador bi ou tri-horário muda na sua data, entre 01-07 e 31-12-2027, e o comercializador avisa com 30 dias (Diretiva ERSE n.º 3/2026). Nessa altura é preciso reprogramar as horas de carga da bateria. As horas novas estão em `tarifas-de-eletricidade`.

Vender excedente vs. guardar: o excedente vale, em regra, muito menos do que o kWh que compras. Guardar evita comprar à tarifa de consumo, mas tem perdas e desgaste. A resposta depende do preço da tua tarifa, do preço de venda e dos ciclos que a bateria fará. Vender não desgasta.

Carregar da rede para usar na ponta: só é possível se o inversor o permitir e se o carregamento estiver dentro da capacidade autorizada pelo operador de rede (DL 15/2022, art. 79.º, n.os 3 e 4).

### Escolher o tamanho: o ganho de cada kWh a mais

Com excedente solar, a poupança raramente cresce ao ritmo da capacidade. Os primeiros kWh enchem e esvaziam quase todos os dias; os últimos só trabalham em parte do ano, porque no inverno falta excedente e no verão a noite gasta pouco. O preço, esse, sobe com cada kWh. A exceção é a capacidade a mais que também enche e esvazia todos os dias, por exemplo carregada da rede no vazio e gasta na ponta: aí a poupança pode acompanhar o tamanho.

1. Calcula a poupança anual para vários tamanhos (por exemplo sem bateria, pequena, média e grande), com a mesma casa, a mesma tarifa e a curva de 15 minutos.
2. Entre cada tamanho e o anterior, divide a poupança **a mais** pelo custo **a mais**. É esse valor que decide, não a média da bateria inteira.
3. Para no último tamanho em que o acréscimo ainda se paga na vida útil prudente (secção seguinte).
4. Mais capacidade do que isso só se justifica pelo backup ou por um consumo que já está decidido (carro, bomba de calor). Diz então que se paga por resiliência, não por poupança.

Sinal de bateria grande demais: poucos ciclos completos por ano (`energia descarregada num ano ÷ capacidade útil`). Muitos sistemas são modulares: confirma no manual se dá para acrescentar módulos mais tarde, até quando e com que efeito na garantia.

## Compensa? Sim, talvez ou não

Não dês um só número de anos: dá três cenários e uma palavra. Um resultado negativo é uma resposta válida, e diz-se.

`resultado = soma das poupanças de cada ano, já com o desgaste − preço instalado com IVA − reparações previstas`

| Cenário | Vida útil | Poupança por ano |
|---|---|---|
| **Prudente** | O prazo da garantia escrita, ou menos se o limite de ciclos ou MWh se esgotar antes | Abaixo da calculada |
| **Esperado** | A que o utilizador aceitar como razoável, declarada, e nunca menor do que a do prudente | A calculada |
| **Favorável** | A mesma do esperado | Acima da calculada |

- **Sim:** paga-se até no cenário prudente.
- **Talvez:** paga-se no esperado, mas não no prudente. Diz o que o faria mudar: preço da instalação, tarifa, consumo.
- **Não:** não se paga nem no esperado. Diz isso primeiro, e só depois fala de backup, se for um dos objetivos.

As margens são uma escolha, não uma previsão: declara-as. Um motor de simulação aberto usa 25 % abaixo e acima, 12 anos no prudente e 15 nos outros, com 2 % de desgaste e 2 % de juro por ano [Energy Simulator, método]. Não há margens oficiais em Portugal que tenhamos encontrado.

- **Conta só o que a bateria acrescenta.** Compara «painéis com bateria» com «painéis sem bateria», não com a casa sem nada: a poupança dos painéis não é da bateria.
- **Cada kWh de excedente guardado poupa** `eficiência × preço final de compra − preço de venda do excedente`. Quem não vende nada põe zero no preço de venda.
- **Faltam dados?** Sem consumo, tarifa e preço do orçamento não há sim nem não: pede-os.

## Desconfiar de um simulador ou orçamento

Pede os pressupostos por escrito. Cada um destes pontos pode inverter a resposta:

1. **Horários:** usa os de 2027 (`tarifas-de-eletricidade`)? Uma ponta de manhã na tarifa tri-horária do continente é do horário antigo, e a bateria vai viver sobretudo no novo. Confirma que aceita meias horas (17:30, 22:30) e que usa o ciclo do contrato, diário ou semanal.
2. **Preço do excedente:** é o de um contrato, ou um valor redondo? E desconta-o do que se poupa ao guardar?
3. **IVA:** o preço da bateria inclui a taxa normal? E os preços da eletricidade têm IVA dos dois lados da conta?
4. **Perdas:** conta a eficiência round-trip, com inversor, ou trata 1 kWh guardado como 1 kWh usado?
5. **Capacidade:** usa a útil ou a nominal?
6. **Desgaste e vida útil:** a poupança desce de ano para ano? A vida útil passa a da garantia?
7. **Subida do preço da eletricidade:** quanto assume por ano? Refaz a conta com 0 %: se só assim deixa de se pagar, o negócio é uma aposta na subida.
8. **Consumo:** usa a curva de 15 minutos da casa, ou um perfil médio? E, se for estrangeiro, de que país é o perfil e o sol?
9. **Comparação:** a poupança anunciada é da bateria, ou dos painéis e da bateria juntos?
10. **Indexado:** se soma um valor fixo ao preço do mercado, ignora que as tarifas de acesso mudam com o período horário.
11. **Apoios:** conta com algum que não está aberto (`incentivos`)?
12. **Quem faz a conta:** ganha com a venda, ou passa o contacto a instaladores? Não a invalida, mas é razão para pedir os pressupostos.

Um simulador que nunca responde «não compensa» não serve para decidir.

## Registo e licenciamento (resumo)

- Uma bateria associada a UPAC segue o procedimento da produção, que incorpora o armazenamento (DL 15/2022, art. 79.º, n.º 1). Uma bateria sem produção ligada diretamente à rede é armazenamento autónomo, com registo prévio e certificado de exploração até 1 MW e licença acima disso (art. 11.º). Atrás do contador de uma casa, integrada na instalação de utilização, o enquadramento não está expressamente resolvido: confirma o caso concreto na DGEG antes de indicar um procedimento.
- Os escalões de UPAC no continente (isenção até 800 W sem injeção, comunicação prévia até 30 kW, registo prévio até 1 MW, licença acima), a câmara, o condomínio e os impostos da venda estão em `licenciamento-de-paineis`; o que a bateria acrescenta, em `licenciamento-de-baterias`. Na Madeira a isenção é até 700 W e há inspeção acima de 6,9 kVA.
- Fora da isenção, a lei exige ao titular **seguro de responsabilidade civil**, mesmo na comunicação prévia (art. 98.º, n.º 1).
- A potência dos inversores pode fazer subir o escalão. Uma alteração de bateria na UPAC trata-se pelos mecanismos de alteração do título (art. 82.º).
- O registo faz-se no Portal do Autoconsumo e das CER: "Nova MCP" até 30 kW ou "Nova UPAC" acima. Acima de 30 kW há inspeção e certificado de exploração. Com armazenamento colocalizado, o Despacho n.º 12991-A/2026 pede registo prévio até 1 MW, num só procedimento com a produção, o mais exigente dos dois (arts. 1.º, n.os 1, al. b), iii), e 5, e 2.º, n.º 2): a comunicação prévia dos painéis pode não chegar.
- Acima de 800 W, a instalação tem de ser feita por entidade instaladora de instalações elétricas de serviço particular ou por técnico responsável, nos termos da Lei n.º 14/2015 e do DL n.º 96/2017 (art. 84.º, n.º 1). A exceção é o equipamento certificado que não careça de instalação, abaixo de 1,5 kW (n.º 2). Em baixa tensão até 41,4 kVA, um técnico responsável pode executar a título individual, com seguro de responsabilidade civil.

## Instalação e segurança (resumo)

- RTIEBT (Portaria 949-A/2006), secção 551.8: bateria fixa em local afeto a serviços elétricos ou recinto fechado de acesso condicionado. O local, a ventilação e as exceções estão em `seguranca-de-baterias`.
- Manual do fabricante: prevalece para temperatura, afastamentos, IP, humidade e orientação.
- Boas práticas de incêndio (ex.: PAS 63100:2024, Reino Unido, não é lei portuguesa): não instalar em dormitórios, vias de evacuação, sótãos ou caves sem acesso ao exterior; prever ventilação e deteção.
- Em Portugal não há norma específica para BESS residencial, mas a regra de incêndio das baterias acima de 1 000 VAh (cerca de 1 kWh), pela letra da lei, aplica-se **também dentro de casa** [leitura nossa]. Manda confirmar com quem fiscaliza, antes de instalar: ver `seguranca-de-baterias`.
- Local mais comum: garagem técnica ou compartimento técnico, longe de água, calor e colisão. Um sótão quente ou um armário pequeno costumam ser má ideia.

## IVA, IRS e apoios

- **IVA:** a taxa reduzida da verba 2.37 da Lista I do CIVA (equipamentos de aproveitamento solar) cessou em 30-06-2025 e não foi reposta pelo OE 2026. Desde então aplica-se a taxa normal (23 % no continente, 22 % na Madeira, 16 % nos Açores). Baterias vendidas em kit com solar beneficiaram dela até essa data; isoladas, só se a utilização se esgotasse na aplicação solar (informações vinculativas da AT). Não aceites um orçamento com 6 % sem justificação escrita. A partir de 1 de janeiro de 2027 confirma se o OE 2027 mudou isto (`incentivos`).
- **IRS:** não encontrámos dedução em vigor pela compra de painéis ou baterias; o antigo benefício foi revogado em 2011 (Estatuto dos Benefícios Fiscais, art. 73.º). Existe a exclusão de tributação dos rendimentos da venda de excedente de UPAC até 1 MW, até um limite anual (art. 12.º, n.º 11 do CIRS; acima disso entra uma parte no regime simplificado).
- **Apoios:** a 24-12-2026 não encontrámos nenhum apoio nacional aberto a novos candidatos para uma bateria em casa. O mecanismo simplificado do Vale Eficiência inclui painéis com ou sem bateria, mas só para famílias já dadas como elegíveis que aguardavam facilitador técnico, e com um prazo curto. Do "E-Lar fotovoltaico" só conhecemos declarações do Governo [imprensa]: não prometas o apoio. O que está fechado, o que foi anunciado, as ilhas e como confirmar estão em `incentivos`.

## Confusões a corrigir

- **«Tenho painéis e bateria, por isso tenho luz num apagão.»** Só com saída de backup/EPS e os circuitos certos ligados a ela.
- **«10 kWh de bateria são 10 kWh que posso usar.»** São nominais; com DoD e eficiência chegam menos, e a reserva de backup retira mais.
- **«100 % de profundidade de descarga quer dizer que a célula fica vazia.»** Não; o BMS guarda reservas e o 0 % da app é um limite operacional.
- **«Quanto mais kWh, melhor o backup.»** O backup depende também da potência contínua e de pico.
- **«As baterias pagam IVA a 6 %.»** A taxa reduzida terminou em 30-06-2025, salvo reposição.
- **«Há um apoio do Fundo Ambiental para baterias.»** Verifica a data: os avisos mudam e muitos estão encerrados.
- **«A bateria muda o regime da UPAC.»** Segue o procedimento da produção; pode mudar o escalão e o carregamento da rede.
- **«Até 30 kW não preciso de tratar de nada.»** Só até 800 W e sem injeção é que os painéis não têm procedimento na DGEG (art. 11.º, n.º 5, al. a)); com bateria, não é claro se há registo (`licenciamento-de-baterias`). Até 800 W com injeção, e daí até 30 kW, há comunicação prévia. Com armazenamento colocalizado, o procedimento pode ser registo prévio.
- **«O inversor híbrido é sempre a melhor escolha.»** Num retrofit, uma bateria AC pode ser mais simples e barata.
- **«Sódio é mais barato e dura mais.»** Em 2026 a oferta é escassa e os ciclos proclamados não são comparáveis sem as condições do ensaio.
- **«Alta tensão é sempre melhor.»** Depende da potência, da distância e do ecossistema.
- **«A bateria paga-se só com arbitragem tarifária.»** Muitas vezes a conta só fecha juntando backup e resiliência; outras não fecha de todo.
- **«Se 5 kWh poupam X, 10 kWh poupam o dobro.»** Não necessariamente, e com excedente solar raramente: os kWh a mais costumam fazer menos ciclos por ano. Só acompanha o tamanho se a bateria maior também encher e esvaziar todos os dias.
- **«O simulador diz que se paga em 7 anos.»** Um número sem pressupostos não chega: vê a lista em «Desconfiar de um simulador ou orçamento».
- **«O excedente vale o mesmo que o kWh que compro.»** Não; o preço de venda é muito menor.
- **«Uma garantia de 10 anos cobre tudo.»** Cobre o que o documento disser: anos, ciclos ou MWh, capacidade final e condições.

## Fontes

### Legislação

- Decreto-Lei n.º 15/2022, de 14 de janeiro (Sistema Elétrico Nacional, UPAC e armazenamento): https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/2022-177634029
- Despacho n.º 12991-A/2026, publicado a 23 de outubro e em vigor desde 24 (procedimentos de controlo prévio de armazenamento; revoga o Despacho n.º 1859/2025): https://files.diariodarepublica.pt/2s/2026/10/206000002/0000200009.pdf
- Decreto-Lei n.º 130/2026, de 29 de junho (alterações ao regime do SEN): https://diariodarepublica.pt/dr/detalhe/decreto-lei/130-2026-1139897687
- Código do IRS (art. 12.º, n.º 11, venda de excedente): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/Cod_download/Documents/cirs.pdf
- CIVA, Lista I (taxas reduzidas): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/civa_rep/Pages/c-iva-listas.aspx
- Lei n.º 14/2015, de 21 de fevereiro (exercício das atividades de instalação elétrica): https://diariodarepublica.pt/dr/detalhe/lei/14-2015-66528823
- Regulamento (UE) 2023/1542 (pilhas e baterias): https://eur-lex.europa.eu/eli/reg/2023/1542/oj

### Normas e standards

- IEC 60364-5-57:2022 (instalações BT: baterias secundárias estacionárias): https://webstore.iec.ch/en/publication/29235
- IEC 62485-5:2020 (operação segura de baterias estacionárias de iões de lítio): https://webstore.iec.ch/en/publication/29086
- EN 50549-1:2019+A1:2023 (ligação de geradores à rede de distribuição BT): https://www.evs.ee/en/evs-en-50549-1-2019-a1-2023-consolidated
- IEC 62116:2014 (ensaio de anti-ilhamento): https://webstore.iec.ch/en/publication/6479
- PAS 63100:2024 (instalação de baterias em edifícios, Reino Unido): https://www.bsigroup.com/siteassets/pdf/en/insights-and-media/insights/brochures/pas-63100-2024.pdf

### Outras fontes

- ERSE, Tarifas e preços 2027: https://www.erse.pt/media/nrzbuoja/tarifas-e-pre%C3%A7os-se-2027.pdf
- ERSE, Diretiva n.º 3/2026 (períodos horários): https://www.erse.pt/media/3hanbooq/diretiva-n%C2%BA-3_2026-19-de-agosto-aprova-os-per%C3%ADodos-hor%C3%A1rios.pdf
- [Energy Simulator, método] W.V.E. B.V., motor aberto de simulação (Países Baixos; validado com dados neerlandeses, não portugueses; a empresa também encaminha pedidos de orçamento): https://github.com/michaelversluis/energysimulator-engine
- ERSE, comunicado sobre os novos períodos horários (31-07-2026): https://www.erse.pt/media/4kply050/comunicado_novos-per%C3%ADodos-hor%C3%A1rios.pdf
- ERSE, FAQ do regime de autoconsumo: https://www.erse.pt/media/441ar2pe/faq-do-regime-de-autoconsumo_v20250513.pdf
- E-REDES, Guia explicativo do autoconsumo (07/2025): https://www.e-redes.pt/sites/eredes/files/2025-07/Guia_Explicativo_do_Autoconsumo.pdf
- DGEG, autoconsumo e CER (pedido de inscrição e registo): https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/producao-de-energia-eletrica/producao-descentralizada-autoconsumo-e-upp-mp-mn/autoconsumo-e-cer/1-pedido-de-inscricao-e-registo/
- Fundo Ambiental, apoios 2026: https://www.fundoambiental.pt/apoios-2026.aspx
- IEA-4E, eficiência energética de sistemas domésticos de armazenamento (01/2025): https://www.iea-4e.org/wp-content/uploads/2025/01/CD1-Energy-Efficiency-of-HESS-Final-Report.pdf
- Le Varlet et al., avaliação de ciclo de vida de baterias residenciais (Imperial College London): https://spiral.imperial.ac.uk/server/api/core/bitstreams/a6504751-5c2d-4376-87b7-c5cc41978890/content
- ENTSO-E, relatório final do incidente ibérico de 28-04-2025: https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/Final%20Report%20on%20the%20Grid%20Incident%20in%20Spain%20and%20Portugal%20on%2028%20April%202025.pdf
