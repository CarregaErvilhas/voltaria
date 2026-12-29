# Voltaria

Agent Skills com conhecimento atual e fiável sobre mobilidade elétrica e energia em Portugal, escritas para agentes (assistentes de IA), em pt-PT.

- `skills/<área>/<nome>/SKILL.md`: uma skill por tema, arrumada por área. As áreas estão em `areas.json`.
- `knowledge/`: factos com fonte e data de verificação.
- `knowledge/vehicles/`: as especificações de cada modelo de veículo elétrico. A skill `catalogo-ev` leva-as em tabelas.
- `glossario.md`: os termos a usar.
- `site/`: o site para pessoas, [voltaria.ocarroeletrico.com](https://voltaria.ocarroeletrico.com), que explica o que é o Voltaria e como o usar através do [ohmigo](https://ohmigo.ocarroeletrico.com).

## Plugin para o Claude

O Voltaria é também um plugin do Claude (chat, Cowork e Claude Code): as skills, os factos e o [ohmigo](https://ohmigo.ocarroeletrico.com), o servidor MCP com os preços de carregamento em Portugal. Está no diretório de plugins da Anthropic: [abre-o no Claude](https://claude.ai/customize/plugins/id/b5ae0f0c-81d0-4792-9bc0-393ac59b067f%40anthropic-plugin-directory?via=directory) ou procura Voltaria no diretório. Essa versão traz a mobilidade elétrica e a energia para casa. Para teres todas as skills, adiciona este repositório como marketplace (`.claude-plugin/marketplace.json`, que aponta para o branch `plugin`): em Plugins → Add → Add marketplace, escreve `CarregaErvilhas/voltaria` e depois adiciona o plugin Voltaria (adicionar o marketplace não instala o plugin). No Claude Code, corre `/plugin marketplace add CarregaErvilhas/voltaria` e `/plugin install voltaria@voltaria`. Com outros agentes, instala as skills deste repositório: `npx skills add CarregaErvilhas/voltaria`.

O `release.yml` gera dois branches em cada tag `vX.Y.Z`, com `scripts/build-plugin.py`, só com o que o Claude lê e sem as pastas das áreas: `plugin`, com todas as skills, e `marketplace`, a versão que o diretório da Anthropic segue. Esta é mais pequena porque o diretório não consegue rever mais de 500 KiB de texto; as skills que ficam de fora estão em `LEFT_OUT`, nesse script. O manifesto e o README do plugin estão em `plugin/`. Não se editam os branches à mão.

## Licença

- **Conteúdo** (`skills/`, `knowledge/`, `glossario.md` e o resto do texto): [CC-BY-4.0](LICENSE).
- **Código** (`scripts/`, testes, `.github/`, o HTML, CSS e JavaScript do `site/`): [MIT](LICENSE-CODE).

Podes usar, adaptar e redistribuir, incluindo para fins comerciais, desde que credites:

> Conteúdo do Voltaria (https://github.com/CarregaErvilhas/voltaria), CC-BY-4.0.

Num assistente ou num site, basta uma linha destas junto do conteúdo, no rodapé ou numa página de créditos. Se alterares o conteúdo, diz que foi alterado.

### O nome e a imagem ficam de fora

As licenças cobrem o conteúdo e o código, não a marca. Não estão licenciados:

- o nome **Voltaria**, a mascote (o livro azul com o raio), o ícone e as imagens feitas com eles, no `site/` (os desenhos em `index.html` e `og-card.html`, e os ícones e imagens em `site/static/`);
- a mascote do **ohmigo**, que aparece no site e é do ohmigo;
- as mascotes da página do grupo (`grupo/` no [Brand](https://github.com/CarregaErvilhas/Brand), o submódulo `brand/`), que são de cada um dos sites do grupo d'O Carro Elétrico.

Podes, e deves, usar o nome para dizer de onde vem o conteúdo, como pede a linha de crédito acima. Um fork ou uma obra derivada precisa de nome e de imagem próprios.

A fonte Nunito, servida pelo site, tem a sua licença: [SIL OFL 1.1](https://github.com/CarregaErvilhas/Brand/blob/main/fonts/OFL-Nunito.txt).

## Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md). Sem CLA: basta `git commit -s`.
