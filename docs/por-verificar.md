# O que falta verificar

O que não conseguimos abrir, ler ou confirmar ao escrever as skills de energia, solar, armazenamento, renováveis, edifícios e apoios, e o que já vinha de trás nas outras. Serve a quem quiser fechar um ponto: diz o que falta, onde procurámos e a quem perguntar.

- **A última passagem foi em dezembro de 2026.** Um sítio que não abriu então pode abrir hoje.
- **«Não encontrámos» não quer dizer «não existe».** As skills dizem-no com estas palavras, e assim deve ficar até alguém confirmar.
- **Um ponto fechado sai daqui**, no mesmo PR que corrige a skill.
- Quando duas fontes dizem coisas diferentes, o caso está em [contradicoes.md](contradicoes.md). O trabalho por fazer está em [plano.md](plano.md).

## Sítios que não abriram

Testámos daqui, por script, todas as ligações citadas. Um 403 é o sítio a recusar programas: num browser costuma abrir. A coluna «Lido?» diz se chegámos a ler o conteúdo durante a pesquisa, por exemplo antes de o sítio deixar de responder. Um «não» quer dizer que a ligação já vinha de outra altura e não a conseguimos reabrir: os valores ficam como estavam. Nas normas (ISO), a ligação é só a página de venda.

| O quê | Resposta | Lido? | Skills |
|---|---|---|---|
| [MOBI.E, ponto de acesso nacional, inventário](https://pgm.mobie.pt/integration/nap/evChargingInfra) | não responde | não | `afir-nap` |
| [ERSE, simulador de preços](https://simuladorprecos.erse.pt/) | não responde | não | `tarifas-de-eletricidade`, `tarifas-de-gas` |
| [Ministério da Saúde do Canadá, estudo sobre ruído de turbinas](https://www.canada.ca/en/health-canada/services/health-risks-safety/radiation/everyday-things-emit-radiation/wind-turbine-noise/wind-turbine-noise-health-study-summary-results.html) | não responde | sim | `parques-eolicos` |
| [ENSE, acidentes](https://www.ense-epe.pt/comunicacao-acidentes/) | não responde | não | `carregamento-publico` |
| [ENSE, denúncias](https://www.ense-epe.pt/denuncias/) | não responde | não | `carregamento-publico` |
| [ENSE, garantias de origem (2019)](https://www.ense-epe.pt/news/garantias-de-origem/) | não responde | não | `garantias-de-origem` |
| [ENSE, reclamações](https://www.ense-epe.pt/reclamacoes/) | não responde | não | `carregamento-publico` |
| [ERSE, página do autoconsumo](https://www.erse.pt/atividade/regulamentos-eletricidade/autoconsumo/) | não responde | sim | `autoconsumo-coletivo` |
| [ERSE, Garantias de origem](https://www.erse.pt/eletricidade/garantias-de-origem-e-rotulagem/garantias-de-origem/) | não responde | não | `garantias-de-origem` |
| [ERSE, Rotulagem](https://www.erse.pt/eletricidade/garantias-de-origem-e-rotulagem/rotulagem/) | não responde | não | `garantias-de-origem` |
| [ERSE, Diretiva n.º 3/2026, de 19 de agosto (períodos horários)](https://www.erse.pt/media/3hanbooq/diretiva-n%C2%BA-3_2026-19-de-agosto-aprova-os-per%C3%ADodos-hor%C3%A1rios.pdf) | não responde | não | `bateria-em-casa`, `bateria-na-empresa`, `tarifas-de-eletricidade` |
| [ERSE, perguntas sobre autoconsumo (maio de 2025)](https://www.erse.pt/media/441ar2pe/faq-do-regime-de-autoconsumo_v20250513.pdf) | não responde | sim | `autoconsumo-coletivo`, `bateria-em-casa`, `licenciamento-de-baterias`, `licenciamento-de-paineis` |
| [ERSE, comunicado sobre os novos períodos horários (31-07-2026)](https://www.erse.pt/media/4kply050/comunicado_novos-per%C3%ADodos-hor%C3%A1rios.pdf) | não responde | sim | `bateria-em-casa`, `bateria-na-empresa` |
| [ERSE, Regulamento n.º 1218/2025 (Regulamento Tarifário 2026-2029)](https://www.erse.pt/media/4xwh3all/regulamento-2-2025-numera%C3%A7%C3%A3o-erse-_aprova-rt-se.pdf) | não responde | sim | `bateria-na-empresa`, `bombagem-hidroeletrica`, `licenciamento-de-baterias` |
| [Texto consolidado do Regulamento Tarifário publicado pela ERSE (janeiro de 2026)](https://www.erse.pt/media/5ewbseeb/articulado_rt-se_publicado-dr-com-dretif.pdf) | não responde | não | `tarifas-de-acesso` |
| [ERSE, Diretiva n.º 3/2026, de 26 de junho (tarifas e preços de gás, ano gás 2026-2027)](https://www.erse.pt/media/5qsdue1v/diretiva-3_2026-tep-gn.pdf) | não responde | não | `knowledge/incentives.json`, `tarifas-de-gas` |
| [ERSE, Diretiva n.º 6/2026 (atualização da tarifa de energia do gás desde 1 de janeiro de 2027)](https://www.erse.pt/media/a11j225c/diretiva-erse-6-2026-vs-portal.pdf) | não responde | não | `knowledge/incentives.json`, `tarifas-de-gas` |
| [EEM, sistema elétrico da Madeira (2025)](https://www.erse.pt/media/iraf5mce/painel-i-4%C2%BA-orador_-francisco-taboada_eem.pdf) | não responde | sim | `bombagem-hidroeletrica` |
| [ERSE, Relatório da Consulta Pública n.º 135 (modelo sub-CPE e modelo acordado, adesão opcional)](https://www.erse.pt/media/kfinmy0t/relatorio_cp135.pdf) | não responde | não | `sub-cpe` |
| [ERSE, Diretiva n.º 10/2025 (tarifas e preços da energia elétrica para 2026; TAR no art. 15.º e TAR ME no art. 23.º)](https://www.erse.pt/media/lamnmp31/diretiva-erse-10-2025-tep-se-2026.pdf) | não responde | não | `knowledge/incentives.json`, `tarifas-de-acesso` |
| [ERSE, Diretiva n.º 7/2026 (tarifas e preços da energia elétrica para 2027; TAR no art. 15.º e TAR ME no art. 23.º)](https://www.erse.pt/media/m12pdhw4/diretiva-erse-7-2026-tep-se-2027.pdf) | não responde | não | `knowledge/incentives.json`, `tarifas-de-acesso`, `tarifas-de-eletricidade` |
| [ERSE, parecer sobre a transposição da Diretiva (UE) 2024/1711](https://www.erse.pt/media/ndbjfsmr/parecer-erse-projeto-de-dl-que-transp%C3%B5e-diretiva-emd-p-site.pdf) | não responde | sim | `autoconsumo-coletivo` |
| [ERSE, Tarifas e preços para a energia elétrica e outros serviços em 2027 (documento justificativo)](https://www.erse.pt/media/nrzbuoja/tarifas-e-pre%C3%A7os-se-2027.pdf) | não responde | sim | `bateria-em-casa`, `bateria-na-empresa`, `knowledge/incentives.json`, `tarifas-de-eletricidade` |
| [Guia de Medição, Leitura e Disponibilização de Dados do setor elétrico, versão consolidada](https://www.erse.pt/media/o3anwdre/gmld-se-consolidado.pdf) | não responde | sim | `sub-cpe` |
| [ERSE, estrutura tarifária do setor elétrico em 2027](https://www.erse.pt/media/pnuf1vi1/estrutura-tarif%C3%A1ria-se-2027.pdf) | não responde | não | `tarifas-de-acesso` |
| [ERSE, Manual de Procedimentos da Gestão Global do Sistema (Diretiva n.º 9/2025)](https://www.erse.pt/media/q10chfti/mpggs_articulado-250911.pdf) | não responde | sim | `bateria-na-rede` |
| [ERSE, avaliação de necessidades de flexibilidade para Portugal (jul. 2026)](https://www.erse.pt/media/q5adgd4g/report-flexibility-needs-assessment-for-portugal.pdf) | não responde | não | `bateria-na-rede` |
| [ERSE, Tarifas e preços de gás para o ano gás 2026-2027 (documento justificativo)](https://www.erse.pt/media/rbzn40k1/tep-g%C3%A1s-2026-2027.pdf) | não responde | não | `knowledge/incentives.json`, `tarifas-de-gas` |
| [ERSE, Regulamento n.º 8/2026](https://www.erse.pt/media/wgrn0h3x/reg_8_2026.pdf) | não responde | sim | `autoconsumo-coletivo`, `sub-cpe` |
| [ERSE, Declaração de Retificação n.º 889/2026/2 (à Diretiva n.º 3/2026)](https://www.erse.pt/media/wxjme3wb/dr-889_2026_2-periodos-hor%C3%A1rios.pdf) | não responde | sim | `tarifas-de-eletricidade` |
| [ERSE, Diretiva n.º 5/2026 (altera o MPGGS, encargos de regulação)](https://www.erse.pt/media/wzubmom1/diretiva-n%C2%BA-5_2026.pdf) | não responde | sim | `licenciamento-de-baterias` |
| [ERSE, Regulamento n.º 7/2026 (Regulamento da Mobilidade Elétrica)](https://www.erse.pt/media/xelfooyw/rme-reg-7_2026.pdf) | não responde | sim | `bateria-em-postos` |
| [APA, certificação de empresas](https://apambiente.pt/avaliacao-e-gestao-ambiental/certificacao-de-empresas-avacr) | 403 | sim | `bombas-de-calor` |
| [APA, baterias e resíduos de baterias](https://apambiente.pt/residuos/baterias-e-residuos-de-baterias) | 403 | sim | `seguranca-de-baterias` |
| [APA, plano ECO.AP 2030, fatores dos combustíveis e PCS do gás natural](https://apambiente.pt/sites/default/files/_A_APA/Informacao_institucional/Programa%20ECO.AO%202030/ped_eco.ap2030_25-27_apa.pdf) | 403 | sim | `aquecer-a-casa` |
| [APA, nota sobre a aplicabilidade do regime de AIA a sistemas BESS (28-05-2025)](https://apambiente.pt/sites/default/files/_Avaliacao_Gestao_Ambiental/AAE/nota-bess_28.05.2025.pdf) | 403 | sim | `bateria-em-postos`, `bateria-na-empresa`, `licenciamento-de-baterias` |
| [APA, reconhecimento de certificados de gases fluorados (dezembro de 2025)](https://apambiente.pt/sites/default/files/_Clima/Gases%20Fluorados/Cerfifica%C3%A7%C3%A3o%20de%20Gases%20Fluorados/Reconhecimentos%20M%C3%BAtuos/Minutas%20e%20Reconhecimentos%20RM/procedimento-reconhecimento-mutuo-apc-04122025_no-site-10-dez-2025.pdf) | 403 | sim | `bombas-de-calor` |
| [APA, fator de emissão da eletricidade, edição 2025](https://apambiente.pt/sites/default/files/_Clima/Inventarios/20250808/fe_gee_eletricidade_2025_final_apc.pdf) | 403 | sim | `aquecer-a-casa` |
| [Participa.pt, página inicial](https://participa.pt) | 403 | não | `bateria-na-rede`, `centrais-solares`, `licenciamento-de-renovaveis` |
| [ENAE, consulta pública](https://participa.pt/pt/consulta/estrategia-nacional-de-armazenamento-de-energia-enae) | 403 | sim | `bateria-na-rede` |
| [UNECE, Regulamento n.º 100 (segurança das baterias nos veículos elétricos)](https://unece.org/transport/documents/2022/03/standards/regulation-no-100-rev3) | 403 | não | `baterias` |
| [UNECE, Regulamento n.º 101 (consumo de energia e autonomia dos veículos elétricos)](https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-101-120) | 403 | não | `autonomia`, `incentivos` |
| [UNECE, GTR n.º 15 (WLTP)](https://unece.org/transport/vehicle-regulations-wp29/standards/united-nations-global-technical-regulations) | 403 | não | `autonomia` |
| [EIA, rendimento medido de baterias e bombagem nos Estados Unidos em 2019](https://www.eia.gov/todayinenergy/detail.php?id=46756) | 403 | sim | `bombagem-hidroeletrica` |
| [ISO 15118-2 (comunicação carro-posto, Plug & Charge)](https://www.iso.org/standard/55366.html) | 403 | não | `afir`, `carregamento-publico`, `carregar-em-casa`, `empresas-e-frotas`, `incentivos`, `tecnologia-de-carregamento` |
| [ISO 12405-4 (baterias de tração, ensaios de desempenho)](https://www.iso.org/standard/71407.html) | 403 | não | `baterias` |
| [ISO 15118-20 (comunicação carro-posto, bidirecional e V2G)](https://www.iso.org/standard/77845.html) | 403 | não | `afir`, `afir-nap`, `bateria-em-postos`, `carregar-em-casa`, `tecnologia-de-carregamento` |
| [Imprensa: inquérito suíço a inversores](https://www.pv-magazine.com/2023/02/08/survey-shows-34-3-failure-rate-for-residential-inverters-over-15-years/) | 403 | sim | `paineis-solares` |
| [Imprensa: estudo de 2026 sobre incêndios com painéis](https://www.pv-magazine.com/2026/07/31/study-shows-consequences-of-pv-related-fires-are-generally-limited-in-severity/) | 403 | sim | `instalar-paineis` |
| [Imprensa: Comissão Europeia e inversores de alto risco](https://www.pv-magazine.com/2026/12/10/eu-targets-solar-inverters-in-push-to-cut-high-risk-dependencies) | 403 | sim | `paineis-solares` |
| [AIE Eólica, fim de vida das pás (2024)](https://zenodo.org/records/11172546/files/IEA%20Wind%20Task%2045%20-%20Deliverable%204.2%20-%20Guideline%20for%20Legislation%20and%20Policy%20on%20End-of-Life%20Wind%20Turbine%20Blade%20Waste%20.pdf) | 403 | sim | `parques-eolicos` |
| [Ground-Med, geotermia em oito edifícios (2016)](https://zenodo.org/records/1459666/files/GroundMed-EGC2016%20paper%20revised.pdf) | 403 | sim | `geotermia` |

### Sítios que não conseguimos consultar

Não estão citados, mas faziam falta:

| Sítio | O que lá procurávamos | Skills |
|---|---|---|
| `azores.gov.pt` e Jornal Oficial dos Açores | Regulamentação complementar do DLR n.º 2/2026/A (arts. 62.º e 118.º), alterações ao DLR n.º 20/2025/A, estado do SOLENERGE e do PROENERGIA, ampliações das centrais geotérmicas | `licenciamento-de-paineis`, `licenciamento-de-renovaveis`, `autoconsumo-coletivo`, `licenciamento-de-baterias`, `mini-hidrica`, `geotermia`, `incentivos` |
| `prociv.gov.pt` (ANEPC) | Notas técnicas sobre incêndio com painéis e com baterias; conselhos sobre extensões e aquecedores | `instalar-paineis`, `seguranca-de-baterias`, `aquecer-a-casa` |
| `anac.pt` | Circular de Informação Aeronáutica n.º 10/03 (balizagem) e regras para turbinas pequenas | `parques-eolicos`, `eolica-em-casa` |
| `lneg.pt` | Rendimento medido de bombas de calor em casas portuguesas, atlas do vento | `aquecer-a-casa`, `bombas-de-calor`, `eolica-em-casa` |
| `dgsi.pt` | Um acórdão sobre ruído de uma unidade exterior, que lemos em `jurisprudencia.pt` | `bombas-de-calor` |
| `nrel.gov` | Relatórios completos sobre sombra e degradação de painéis; só lemos os resumos na OSTI | `paineis-solares` |
| EGEC (associação europeia de geotermia) | Dados do setor | `geotermia` |
| PVGIS (Comissão Europeia) | Produção solar por cidade; em manutenção até ao início de janeiro de 2027 | `paineis-solares` |

### Sítios que não usamos por script

- **Global Solar Atlas e Global Wind Atlas:** os termos proíbem o acesso automático; só se consultam à mão. `paineis-solares` manda lá o utilizador, e a tabela de produção por cidade está por fazer com o PVGIS ([plano.md](plano.md)).
- **APREN (`apren.pt`):** não lemos os termos de uso, por isso não a consultámos. Ficou por ler a cópia que lá há do Despacho DGEG n.º 12/DG/2025, sobre o fim da tarifa da microprodução e da miniprodução.

## Documentos que não lemos

### Normas pagas

Citamo-las pelo nome e pela página de venda. O que dizemos do conteúdo vem de outra fonte, que está identificada na skill.

- **Edifícios:** EN 1264 (chão radiante, só lido o âmbito), EN 14825 e EN 14511 (ensaio de bombas de calor), EN 16147 (água quente), ISO 7730 (conforto), EN 13229, EN 13240, EN 14785 e EN 16510 (lareiras e salamandras).
- **Solar:** IEC 60364-7-712:2025, IEC 62548-1, IEC 62109-1, DIN SPEC 91434 (agrivoltaico, lida pelo guia do Fraunhofer ISE).
- **Baterias:** IEC 62933-5 e partes, IEC 62619, IEC 63056, IEC 60364-5-57, IEC 60364-8-82, IEC 62485-5, IEC 62477-1.

O que fica por confirmar por causa disto:

- Que tipo de diferencial a norma de 2025 pede no lado do inversor (`instalar-paineis`). A única regra explícita que lemos é britânica.
- Os 29 °C no pavimento e os 6 bar do ensaio, atribuídos à EN 1264 por um guia britânico de 2016. Não lemos a edição de 2021 (`chao-radiante`).
- A resistência térmica máxima do revestimento do chão radiante. O valor que circula, 0,15 m²K/W, não entrou na skill por falta de fonte lida.

### Outros documentos

| Documento | O que falta | Skill |
|---|---|---|
| Orçamento do Estado para 2027 | Promulgado a 23-12-2026, sem o encontrarmos publicado a 24-12-2026. Só lemos a proposta | `incentivos`, `empresas-e-frotas` |
| ENAE, Estratégia Nacional de Armazenamento | Os PDF da consulta pública dão 403 | `bateria-na-rede`, `bombagem-hidroeletrica` |
| Decisões finais (DIA) dos processos 3740 e 3797 da APA | Só lemos os pareceres das comissões | `parques-eolicos`, `licenciamento-de-renovaveis` |
| Documento da APA com condições harmonizadas para centrais fotovoltaicas | 403 | `centrais-solares` |
| Guia da APA sobre caudais ecológicos | 403 | `mini-hidrica` |
| Restrições da UE a inversores de alto risco | Só lidas na imprensa; falta o texto da Comissão | `paineis-solares` |
| Relatório da OMS sobre ruído | Lido o compêndio e uma revisão de 2021, não o relatório completo | `parques-eolicos` |
| Tese da Universidade de Pádua (282 bombas de calor) | Só o resumo | `bombas-de-calor`, `chao-radiante` |
| Dissertação sobre geotermia na Figueira da Foz | Só o resumo | `geotermia` |
| Inquérito suíço a avarias de inversores e estudo de 2026 sobre incêndios | Lidos na imprensa ou em resumo | `paineis-solares`, `instalar-paineis` |
| Relatórios do Energy Saving Trust e de Warwick (turbinas em casa) | Lidos em cópias alojadas por terceiros; não encontrámos a original | `eolica-em-casa` |
| Despacho Normativo n.º 21/2019 (norma do lastro e vento) | Lido numa cópia de uma universidade; falta a ligação oficial e saber se o LNEC atualizou as normas | `instalar-paineis` |
| Despachos n.º 1612-B/2017 e n.º 1607/2018 | Só em cópias da UVE; falta a ligação no Diário da República | `incentivos` |
| Orientação ERSE n.º 1/2026 | A ligação dá 404; saiu das fontes | `licenciamento-de-baterias` |

## Regras que não encontrámos

Procurámos no Diário da República e nos sítios das entidades. Pode já ter saído, ou estar noutro sítio.

| O que falta | A quem perguntar | Skill |
|---|---|---|
| Reabertura dos pedidos de ligação por acesso geral, e se a suspensão apanha as baterias autónomas | DGEG, apoio.renovaveis@dgeg.gov.pt | `licenciamento-de-renovaveis`, `licenciamento-de-baterias`, `bateria-na-rede` |
| Regulamentos técnicos e de inspeção mandados fazer em 180 dias pelo Despacho n.º 5825/2026 | DGEG | `licenciamento-de-paineis`, `instalar-paineis` |
| Portaria com o capital mínimo do seguro da UPAC (DL 15/2022, art. 98.º, n.º 4) | DGEG ou ASF | `licenciamento-de-paineis` |
| Portaria do plano de participação das comunidades (DL 15/2022, art. 17.º-A) | DGEG | `licenciamento-de-renovaveis` |
| Portaria com as condições do contrato de aproveitamento energético renovável (CAER) | DGEG | `autoconsumo-coletivo`, `licenciamento-de-paineis` |
| Despacho conjunto que dispense da análise caso a caso até 1 MVA (DL 15/2022, art. 42.º, n.º 4) | DGEG e APA | `licenciamento-de-renovaveis` |
| Licença de agregador de último recurso: nenhuma atribuída, que saibamos | ERSE ou DGEG | `licenciamento-de-paineis` |
| Revisão do Regulamento do Autoconsumo depois do DL 130/2026, e fim do projeto-piloto de partilha | ERSE | `autoconsumo-coletivo` |
| Regras para ter vários contratos de fornecimento ou de partilha na mesma casa | ERSE | `autoconsumo-coletivo` |
| Portaria n.º 16/2020 (taxas), do regime anterior: se ainda é a que se aplica ao registo | DGEG | `licenciamento-de-paineis` |
| DL 126/2010 (concursos de mini-hídricas): se está em vigor | DGEG | `mini-hidrica` |
| Prazo novo para as pequenas barragens antigas se porem em ordem; o de três anos já passou | APA | `mini-hidrica` |
| Regime próprio da geotermia superficial, e que título pede um circuito fechado | DGEG e APA | `geotermia` |
| Regime da Madeira para a geotermia | Direção regional com a tutela dos recursos geológicos | `geotermia` |
| Leilão de eólica no mar | DGEG e DGRM | `parques-eolicos` |
| Distância legal entre furos geotérmicos, de uma unidade com R290, de uma central solar ou de um parque eólico a uma casa | Câmara (plano diretor), DGEG | `geotermia`, `bombas-de-calor`, `centrais-solares`, `parques-eolicos` |
| Limite legal para a sombra das pás, e proibição de pôr pás em aterro | APA | `parques-eolicos` |
| Caução que garanta ao dono do terreno a desmontagem da central | DGEG | `centrais-solares` |
| Transposição das Diretivas (UE) 2024/825, 2024/1799 e 2023/2225 (consumidores e crédito) e do resto da 2024/1275 (edifícios) | Direção-Geral do Consumidor; ADENE | `paineis-solares`, `bombas-de-calor`, `instalar-paineis` |
| Diploma que substitua o DL 145/2017 (gases fluorados), em revisão | APA | `bombas-de-calor` |
| Regras próprias da ERSE para o acesso às redes de postos fora da MOBI.E | ERSE | `tarifas-de-acesso` |
| Guia técnico novo da DGEG para carregamento, previsto na Portaria n.º 128/2026/1 | DGEG | `carregar-em-casa`, `instalacao-eletrica` |

## Leituras nossas que falta alguém confirmar

A lei não é clara ou não encontrámos posição oficial. A skill diz que a leitura é nossa.

### Painéis e autoconsumo

- **Bateria numa UPAC até 800 W, sem injeção:** se precisa de registo prévio. O Despacho n.º 12991-A/2026, art. 1.º, não fixa mínimo, mas junta a bateria ao procedimento da produção, que aí não existe. Perguntar à DGEG.
- **Kits entre 800 W e 1,5 kW, ou até 800 W com injeção:** se a DGEG exige o termo de responsabilidade de um técnico (DL 15/2022, art. 59.º, n.º 4). Perguntar a autoconsumo@dgeg.gov.pt.
- **Kit ligado à tomada:** não encontrámos posição da DGEG nem da E-REDES. Só fizemos pesquisa, nenhum pedido de esclarecimento.
- **Aviso de início dos trabalhos à câmara:** se vale para um kit sem obra (RJUE, arts. 6.º, n.º 12, e 80.º-A). Perguntar a uma câmara.
- **Condomínio, maioria simples:** se conta por cabeças ou por permilagem (Código Civil, art. 1425.º, n.º 3). Procurar doutrina ou jurisprudência.
- **IVA e imposto especial de consumo** do que a entidade gestora (EGAC) cobra aos membros. Perguntar à AT.
- **Limites de 30 e 100 kW na partilha:** se contam por UPAC ou pela soma. Perguntar à DGEG.
- **Onde se carrega o regulamento interno** de um autoconsumo coletivo novo. Perguntar a acc.cer@dgeg.gov.pt.
- **Painéis já montados e direito de livre resolução:** quem paga a desmontagem e a desvalorização. Perguntar à Direção-Geral do Consumidor.
- **Casa da simulação de Évora:** os cerca de 2000 kWh por ano são dedução nossa; o artigo não o diz.

### Centrais, licenças e ambiente

- **Pedidos feitos antes de 28-08-2026:** que prazos e que deferimento tácito valem, e se um TRC anterior conta como procedimento novo. Perguntar a apoio.renovaveis@dgeg.gov.pt.
- **Limiar de 20 MW em área sensível:** se se aplica ao solar. Perguntar à APA.
- **Preferência do dono do terreno** quando se vende a sociedade e não o contrato. É para um advogado.
- **Pastagem permanente debaixo de painéis:** se perde o apoio da PAC (OTE GPP/2023/5). Perguntar ao IFAP.
- **DL 294/2009 (arrendamento rural):** o Diário da República não tem versão consolidada. Não vimos alterações, mas não o garantimos.
- **Desconto de 50 % no IMI (EBF, art. 44.º-A)** para prédios afetos a renováveis: se apanha uma central. Perguntar à AT.
- **Solo agrícola e fogos nos Açores e na Madeira:** não lemos os regimes regionais.

### Vento, água e geotermia

- **Turbina em casa:** se conta como atividade ruidosa permanente ou ruído de vizinhança. Perguntar à APA ou à CCDR.
- **Fórmula da produção de uma turbina pequena:** é a de um guia dos EUA, convertida por nós. Não há ensaio português que a confirme.
- **Turbinar numa conduta que já existe:** se chega rever o título ou se é concessão nova. Perguntar à APA.
- **Açude antigo:** se cabe no regime dos moinhos (DL 49/2015). Perguntar à APA.
- **Prazo da licença de um moinho:** o diploma não o diz; usamos os dez anos da Lei da Água. Perguntar à APA.
- **Autoconsumo hídrico de um particular nos Açores.** Perguntar à direção regional da energia.
- **Centrais geotérmicas dos Açores:** as potências são de 2019, e não há medições públicas de gás sulfídrico que tenhamos encontrado. Perguntar à EDA Renováveis.

### Armazenamento

- **Central reversível nova, em circuito fechado:** se é armazenamento autónomo ou centro eletroprodutor. Perguntar à DGEG.
- **Dispensa de AIA do armazenamento autónomo:** lemos que não cobre a bombagem; o texto não o diz. Perguntar à APA.
- **Rendimento de 80 % da bombagem em Portugal:** conta nossa com os totais da REN, que não explica como os apura. Perguntar à REN.
- **Lista das centrais com bombagem:** vem de uma apresentação de 2020 e do PNEC. Confirmar com a REN.

### Aquecer a casa

- **Rendimento medido em casas portuguesas:** não encontrámos nenhum, nem para ar condicionado nem para bombas de calor. Os 2,5 e 3,5 das contas são hipóteses nossas. Perguntar ao LNEG ou à ADENE.
- **Lareiras e recuperadores:** só temos o mínimo legal e os valores da ZERO, sem medição citada.
- **Emissões por kWh útil do gás e passagem de PCI a PCS:** contas nossas com valores da APA.
- **SCOP a partir da eficiência sazonal da etiqueta:** aproximação nossa, que ignora correções do regulamento.
- **Unidades exteriores de ar condicionado e licença da câmara:** o RJUE não as menciona; lemos à letra.
- **Primeiro aquecimento da betonilha:** vem de protocolos de fabricantes.
- **Solar térmico ou fotovoltaico para água quente:** não encontrámos estudo português.
- **Extensões elétricas e aquecedores:** a única fonte oficial lida é dos EUA.

## Apoios e prazos a confirmar

- **IFAP, aviso 04/2026:** se ainda aceita candidaturas. Perguntar ao IFAP.
- **Garantia do Banco de Fomento (Portaria n.º 442-A/2025/1):** o prazo de um ano acabou a 12-12-2026. Perguntar ao Banco de Fomento.
- **IVA das empreitadas em habitação (verba 2.27)** na instalação de painéis ou bombas de calor: sem posição da AT.
- **Madeira, +ENERGIA:** o último aviso que lemos é de 2025. Perguntar à direção regional.
- **Açores, SOLENERGE e PROENERGIA:** estado por ler. Ver o Portal da Energia dos Açores.
- **Portugal 2030:** só lemos dois avisos para empresas; faltam os outros regionais.
- **Municípios:** só confirmámos Cascais em página oficial. Braga aparece como aberto só numa fonte não oficial e não entrou.
- **Leilões de baterias:** rever depois de 5 de janeiro de 2027.

## Veículos e carregamento

- **Dados da Agência Europeia do Ambiente:** licença do conjunto por confirmar ([bases-de-veiculos.md](fontes/bases-de-veiculos.md)).
- **evkx e ev-database:** sem autorização escrita, não se usam.
- **ISO, UNECE e MOBI.E** recusam programas ou não respondem (tabela acima): estas ligações têm de ser vistas num browser.
- **Garantias de origem:** que regras do Despacho n.º 6560-B/2021 ficam depois do DL 219-A/2026. Perguntar à DGEG.
- **Carros com carregamento bidirecional:** a skill `carregar-em-casa` diz "menos de 10 % dos modelos" em 2026, sem fonte. Procurar uma ou tirar o número.
- **Quem é o IDRO em Portugal:** a skill `afir-nap` diz que a função "se enquadra na DGEG e na estrutura da MOBI.E", sem artigo nem fonte. Perguntar à DGEG.
