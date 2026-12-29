# Voltaria: decisões

O que está decidido e porquê. O trabalho em aberto está em [plano.md](plano.md).

## Contexto

O Voltaria é um conjunto de **Agent Skills** com conhecimento **atual e fiável** sobre mobilidade elétrica e energia em Portugal: carregamento, veículos, solar, armazenamento, energia, edifícios e apoios. É a fonte única de conteúdo para dois consumidores, ambos agentes:

- o **MCP do ohmigo**, que serve as skills e os factos aos assistentes (ChatGPT, Claude, ...);
- um **agente construtor** do ocarroeletrico.com, que reconstrói o site a cada release do Voltaria.

As skills são sempre escritas para agentes, nunca como páginas para humanos. Cada consumidor decide o que usa, como o apresenta e em que idioma.

## Decisões

### Repo

- Repo próprio, **`CarregaErvilhas/voltaria`**, com licença, pipelines, contributors e releases próprios. O Voltaria não sabe quem o consome.
- **Semver**: atualizar factos ou especificações é patch, uma skill ou área nova é minor, e mudar o nome de uma skill, o formato dos factos ou a estrutura das pastas é major (os nomes das skills são os `topic` de `energy_ev_rules_portugal` no ohmigo).
- **Pastas por área** (`skills/<área>/<nome>/`), para cada perito ter a sua, com revisor e fronteiras próprios. O que se publica não tem áreas: o zip, o plugin e o `topic` do ohmigo usam só o nome, que é único. Assim qualquer assistente recebe o mesmo formato, e mudar uma skill de área não parte ninguém.
- **Quem escolhe o que publica é cada site**, com uma lista no seu repo. O Voltaria não marca skills por site nem por público: uma skill nova nunca parte um site, e um site novo não obriga a mexer aqui.
- Uma GitHub Action gera em cada release um **zip por skill**, para carregamento manual no Claude.ai / ChatGPT.

### Licença

- **Conteúdo** (skills, `knowledge/`, `glossario.md`): **CC-BY-4.0**. Uso livre, incluindo comercial, com crédito obrigatório: dá visibilidade ao projeto. Cobre também o direito sui generis das bases de dados da UE. Não é CC-BY-SA, porque o site é obra derivada e ficaria preso ao SA.
- **Código** (scripts, testes, Actions): **MIT**.
- **Contributos: DCO, sem CLA** (`git commit -s`). Os contributos entram sob a mesma licença com que o conteúdo sai, e as duas licenças são irrevogáveis: o projeto nunca depende dos direitos de quem contribui. A única coisa que se perde é poder tirar a exigência de crédito (passar a CC0), e isso não se quer.
- Atribuição sugerida: "Conteúdo do Voltaria (https://github.com/CarregaErvilhas/voltaria), CC-BY-4.0". O ohmigo e o site têm de a mostrar junto do conteúdo servido.
- **Especificações de veículos:** a mesma CC-BY-4.0. Uma licença que obrigasse a partilhar nos mesmos termos (ODbL, CC BY-SA) fecharia a porta ao site e ao ohmigo. Por isso também não entram dados com essas licenças.
- **Nome e imagem:** ficam fora das licenças, como no ohmigo. O nome Voltaria, a mascote, o ícone e as imagens feitas com eles não estão licenciados; um fork precisa de nome e imagem próprios. Usar o nome no crédito é o que a atribuição pede.

### Conteúdo

- **Uma skill por tema**, `skills/<área>/<nome>/SKILL.md` (formato Agent Skills; `name` igual ao nome da pasta; minúsculas, números e hífens).
- **`incentivos`** cita sempre a fonte e a data e encaminha para a página oficial.
- **`regime-2010`**: o regime revogado (DL 39/2010, na redação do DL 90/2014), como funcionava o modelo CEME/OPC/EGME, o período transitório até 31-12-2027 e o que mudou com o DL 93/2025. Serve para referências ao modelo anterior e a factos anteriores a 19-08-2025.
- **Tudo em pt-PT**, incluindo o SKILL.md, com os termos que o público usa, mesmo quando são em inglês (eMSP, kilowatt em vez de quilowatt). Os agentes traduzem para o idioma do utilizador.
- **`glossario.md`** na raiz: o termo a usar, os sinónimos a evitar e uma definição curta. Um teste falha quando uma skill usa um sinónimo proibido.
- Os SKILL.md contêm só como fazer, sem preços nem contagens.
- **Fotografias: só ligações**, com descrição, autor e licença. Há assistentes que só leem texto, e o diretório de plugins do Claude retém para revisão o que não é texto.
- **O plugin do Claude vai sem endereços.** A política do diretório recusou a versão 2.0.0 por ter endereços web, emails e domínios nas skills e nos factos (2026-12-10). As skills no repo mantêm as ligações: são a prova de cada regra, e o ohmigo, o site e os zips usam-nas. É o `build-plugin.py` que as tira ao montar os branches do plugin (uma ligação fica só com o texto, os campos `url` dos factos saem e fica o nome da fonte) e falha se sobrar alguma. Quem quer as ligações tem-nas no ohmigo (`energy_ev_rules_portugal`), que o plugin já liga.
- **O plugin também vai sem o que parece um endereço.** O diretório recusa qualquer atualização de texto num plugin com blocos de código ou com algo em forma de endereço, e foi assim que recusou a 2.1.5 e a 2.2.1. Só diz os ficheiros; pela comparação das versões, o que apanhou foram secções do guia da DGEG como 5.1.2.1.1 (forma de endereço IP), o nome MOBI.DATA e as fórmulas em blocos de código. O `build-plugin.py` escreve "5.1.2, ponto 1.1" e "MOBI DATA", passa as fórmulas a lista, e falha se sobrar algum. No repo fica a forma original.
- **O plugin tem duas versões.** A completa vai para o branch `plugin`, para onde aponta o `marketplace.json` do repo. A do diretório vai para o branch `marketplace` e é mais pequena, para um tema novo no repo nunca depender do que cabe no diretório. O diretório avisa que não consegue rever mais de 500 KiB de texto como um todo. As versões acima disso (2.3.0, 2.3.2 e 2.4.1, com 822 KiB ou mais) acabaram em "Review didn't finish"; a 2.2.1, com 393 KiB, teve uma recusa com motivo. Que seja o tamanho é uma dedução: o portal não o diz e a documentação não fala deste limite (2026-12-29). Ficam a mobilidade elétrica e a energia para casa; saem o catálogo de carros, o NAP, a tecnologia e as tarifas de acesso dos postos, as garantias de origem, as tarifas de energia e as skills para promotores, empresas e casos menos comuns. O ohmigo, que o plugin liga, serve-as todas; dos carros dá os mesmos dados por marca, modelo e ano, mas não procura por autonomia, tamanho ou lugares. A lista é `LEFT_OUT`, no `build-plugin.py`, que falha se esta versão passar dos 500 KiB. Uma skill que aponte para uma que ficou de fora diz só que o plugin não a traz. A 3.0.0 mandava pedi-la ao ohmigo, e o README explicava como instalar a versão completa; o diretório acabou a revisão, mas recusou-a ("Needs a person's approval": buscar instruções a um servidor ou mandar instalar outro plugin estão entre os exemplos que dá). A 3.0.1 saiu sem as duas coisas e esse motivo desapareceu. Foi recusada por outro: o diretório não consegue verificar imagens quando o texto muda, por isso a versão dele vai sem o ícone, que era a única. Nesta versão os factos vão só em português, um por linha.
- **Uma recusa do diretório vira issue.** O `release.yml` acaba quando atualiza os branches do plugin; a verificação do diretório vem depois, e uma recusa só aparece no portal, com login (não há API nem webhook de estado documentados, 2026-12-27). O `directory-check.yml` compara de hora a hora o commit que o diretório serve, que é público, com o do branch `marketplace`, e abre uma issue se ao fim de 2 horas não forem o mesmo. Não sabe o motivo: esse lê-se no portal.
- **Sem reviews nem opiniões sobre modelos.** O que é experiência de quem trabalha no setor entra com a marca `[prática, ...]`.

### Factos

- `knowledge/incentives.json` vive no Voltaria. Cada entrada tem id, texto pt + en curto, `source{url,name}`, `checkedAt` e `validFrom`/`validTo`; as do Fundo Ambiental têm também `series` e `edition`.
- **Histórico:** as entradas com `validTo` no passado não são descartadas. Ficam como apoios fechados, para comparar edições e responder a quem já se candidatou, e nunca se apresentam como abertas. `stale` marca só as entradas em vigor cujo `checkedAt` é antigo. O histórico do Fundo Ambiental vem sempre do aviso ou despacho oficial.
- Fontes dos incentivos: só oficiais (Fundo Ambiental, AT, Diário da República).
- **Apoios anunciados:** um apoio anunciado pelo Governo e ainda sem aviso entra com `status: "anunciado"`, só com o que está no anúncio oficial, sem `validFrom` no passado. Não conta como em vigor. Quando sair o aviso, a entrada é substituída por uma normal. Valores ditos em declarações e publicados na imprensa ficam fora dos factos; a skill pode dizer que existem, marcados [imprensa], mas nunca como regra.
- **Benefícios municipais:** entradas `kind: "municipal"` em `incentives.json`, com `municipality`, `benefit` (`isenção` ou `desconto`) e `official{url,name}`, a ligação da câmara. A fonte (`source`) é a lista de estacionamento da UVE, a única exceção à regra das fontes oficiais: nenhuma fonte oficial junta os municípios.
- Índices de terceiros (por exemplo a lista de legislação da UVE) servem para encontrar diplomas, nunca como fonte: cada facto aponta para o texto oficial. A lista da UVE vai até 2020 e boa parte foi revogada pelo DL 93/2025.
- **Especificações de veículos:** em `knowledge/vehicles/`, construídas a partir das fichas dos fabricantes e de contributos, com fonte, data e mercado em cada valor. As bases de terceiros mais completas não permitem reutilização ([fontes/bases-de-veiculos.md](fontes/bases-de-veiculos.md)). A pasta não depende do resto, para poder sair para um repo próprio.
- **Catálogo a partir do registo holandês (2026-12-28):** para cobrir usados e comerciais, as versões que ninguém escreveu à mão vêm do registo automóvel dos Países Baixos (RDW, CC0), lido todos os meses por `scripts/sync_ev_data.py`. São dados de homologação, válidos em toda a União Europeia, mas levam o mercado `NL`: não provam que a versão se vendeu em Portugal. A ficha portuguesa, quando existe, vem primeiro. O reboque só entra quando a maioria dos carros da versão o tem registado: uma minoria pode ser uma homologação especial (há Zoe com 750 kg, e a Renault diz que o Zoe não reboca).
- **As tabelas vão dentro da skill `catalogo-ev`**, geradas de `knowledge/vehicles/` e guardadas no repo, para o zip e o plugin completo as levarem. O CI falha se não estiverem a par.

### Fontes de terceiros (FAQ da UVE, da MOBI.E, outros guias)

- São **fontes, não texto**. Escrevemos as respostas por palavras nossas, e cada facto tem `source{url,name}` + `checkedAt`.
- Alimentam as **skills por tema**, não há uma skill por FAQ. A origem fica em `source`.
- Para usar texto tal e qual, é preciso autorização escrita do autor, registada no repo.
- **UVE:** autorizou por escrito o uso com crédito; registo e inventário em `docs/fontes/uve.md`. Continuamos a reescrever, porque a autorização não cobre relicenciar o texto em CC-BY-4.0. Cada ponto leva a marca `[UVE, …]`.
- **Manual da UVE (jul. 2024):** está sob CC BY 4.0, a mesma licença do Voltaria, e pode ser adaptado com crédito. A parte dos pagamentos é anterior ao DL 93/2025 e não é usada.
- O conteúdo é redigido pelo Agente a partir das fontes, com ligação em cada facto, e revisto pelos CODEOWNERS num PR.
- **Cron mensal**: propõe as alterações por **PR**, e o merge é sempre manual. O `checkedAt` só muda quando o PR é aprovado. A mecânica está por decidir ([plano.md](plano.md)).

### Site (repo do ocarroeletrico.com)

- O **system prompt do agente construtor vive no repo do site**.
- O agente publica por **PR**, com o site gerado guardado no repo.
- O site é multilingue (PT/EN).

### Site do Voltaria (voltaria.ocarroeletrico.com)

- Uma página para pessoas, em PT (`/`) e EN (`/en/`), que explica em termos simples o que é o Voltaria e manda instalar o ohmigo para o usar. O público é quem percebe pouco de tecnologia; os detalhes de Agent Skills e MCP ficam numa secção que se abre. Não repete o conteúdo das skills, que continuam escritas só para agentes. Não confundir com o ocarroeletrico.com, acima.
- Alojada no **GitHub Pages** deste repo, sem custos: `scripts/build-site.py` gera as páginas a partir de `site/`, e `pages.yml` publica a cada push para `main`.
- Design da família do ohmigo (escolhido entre três mockups): letra arredondada, uma mascote (um livro com um raio), claro e escuro. Sem analytics e sem pedidos a terceiros: a fonte é servida pelo site.
- O texto não fala em IA na escrita do conteúdo; diz que é revisto por pessoas.

### ohmigo (ohmigo.ocarroeletrico.com)

- As regras de apresentação (ordenar opções, promoções, preços de ponta, créditos, estado em tempo real) passam das `INSTRUCTIONS` para as **descrições das ferramentas de preço** (`find_cheapest_charging`, `estimate_charging_cost`). São regras de uso das ferramentas do ohmigo, não do Voltaria, e assim chegam sempre ao modelo.
- O ohmigo serve **todos os temas** do Voltaria, os de mobilidade elétrica e os de energia (decidido em 2026-12-29), para quem não usa o plugin, como no ChatGPT e no Grok. Até aí servia só os de mobilidade elétrica, como o ocarroeletrico.com. O assistente encontra o tema com uma pesquisa, em vez de o ter enumerado na descrição da ferramenta, que tem limite de tamanho: um tema novo não gasta nada. Os factos datados continuam todos disponíveis.
- O ohmigo recebe o Voltaria por **git submodule**: a versão que serve fica fixada no repo dele e muda por PR.
- Os temas chegam por uma só ferramenta, **`energy_ev_rules_portugal`** (`query` sozinha encontra os temas; `topic` devolve a skill; `topic` + `query` os factos). Chamava-se `ev_rules_portugal`; o nome antigo continua a funcionar, sem aparecer na lista, até o diretório servir um plugin com o novo. As skills de mobilidade elétrica são servidas também pela extensão de skills do MCP, a quem a suporta; as outras não, porque esses clientes põem a descrição de cada uma em todas as conversas.
