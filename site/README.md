# O site do Voltaria

O site para pessoas, em https://voltaria.ocarroeletrico.com: explica o que é o Voltaria, expõe o catálogo pesquisável das skills e factos, e mostra como o usar através do ohmigo (MCP) ou diretamente como Agent Skill. São quatro páginas, cada uma em português e em inglês: a principal (`/`, `/en/`), o glossário (`/glossario/`, `/en/glossary/`), a de privacidade (`/privacidade/`, `/en/privacy/`) e a do grupo (`/grupo/`, `/en/group/`), que apresenta os outros sites do grupo d'O Carro Elétrico.

## Como está feito

- `index.html`, `glossario.html`, `privacy.html` e `grupo.html` são os modelos; o cabeçalho, o rodapé, o CSS e os scripts, partilhados, estão em `partials/` (`<!--include:nome-->`).
- Um elemento com `data-i="chave"` recebe o texto de `strings.json`; uma chave entre chavetas duplas recebe-o escapado (para atributos e para o `<head>`). As chaves `page.*` vêm do `scripts/build-site.py`.
- `strings.json` tem o texto, com as mesmas chaves em `pt` e `en`. O português segue o `brand/VOZ.md` e o `glossario.md`, como as skills.
- `static/` é copiado tal e qual (`favicon.ico`, `icon.svg`, `apple-touch-icon.png`, `site.webmanifest`, `og-pt.png`, `og-en.png`, `404.html`).
- `og-card.html` é o desenho das imagens de pré-visualização. Não é publicado.

## O que vem do Brand

`brand/` é um submódulo do [Brand](https://github.com/CarregaErvilhas/Brand), o que os sites do grupo partilham, fixado numa release; o Dependabot propõe a seguinte. Depois de clonar, corre `git submodule update --init`.

- O build copia para o site as mascotes (`grupo/`; o `pano.svg` é o logótipo do Panoramax) e a fonte Nunito com a licença ao lado (`fonts/`).
- A lista da página do grupo (os sites, a ordem e os textos) vem do `brand/group.json`.
- Estes ficheiros mudam-se no Brand, por PR, nunca em `brand/`. O CI compara o site gerado com o submódulo (`brand/check.py --against _site grupo fonts`).

## O que vem das skills e do glossário

`scripts/build-site.py` junta tudo em `_site/`:

- os cartões do catálogo, o índice de secções e as fontes oficiais, extraídos de `skills/<área>/<nome>/SKILL.md`, com os filtros por área de `areas.json`;
- o explorador dos factos datados, extraído de `knowledge/incentives.json` (o estado «em vigor» ou «terminado» é calculado no browser, pela data de quem lê);
- a tabela do glossário, extraída de `glossario.md`, com uma âncora estável por termo (`#termo-…`);
- `robots.txt`, `sitemap.xml` (com `lastmod` e `hreflang`) e `llms.txt`.

## Mudar alguma coisa

```sh
scripts/build-site.py --check   # o mesmo que o CI: chaves iguais nas duas línguas, nenhuma por usar, glossário
scripts/build-site.py           # gera _site/; abre _site/index.html no browser para veres
```

Sem JavaScript, todo o conteúdo lê-se na mesma, o menu abre nativamente por `popover="auto"` onde suportado e o tema segue o do sistema. O script acrescenta a filtragem do catálogo, dos factos e do glossário, o realce da pesquisa, o diálogo de detalhes das skills (com os filtros e o diálogo no URL, `#q=…&area=…&skill=…`), os separadores de instalação e a sincronização do tema/visão.

## Cabeçalhos de segurança

O GitHub Pages não deixa mudar cabeçalhos HTTP. O build põe em cada página uma `<meta http-equiv="Content-Security-Policy">` (só a própria origem; scripts e estilos inline por hash, calculado no build, ignorando blocos `application/ld+json` e `application/json`, por isso não há `style=""` nem `on*=` no HTML) e `referrer`.
