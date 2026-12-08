# Contribuir para o Voltaria

Obrigado. Não há papelada: não assinas nenhum acordo nem cedes direitos.

## Por onde começar

- **Sabes do assunto e não usas git?** [Abre uma issue](https://github.com/CarregaErvilhas/voltaria/issues/new/choose) com o que sabes e de onde vem. Alguém a transforma em texto e tu revês.
- **Corrigir ou atualizar uma skill:** edita `skills/<área>/<nome>/SKILL.md` e abre um PR.
- **Uma skill nova:** vê [abaixo](#uma-skill-nova).
- **As especificações de um carro:** copia o modelo e preenche-o, como explica [knowledge/vehicles](knowledge/vehicles/README.md).

As áreas estão em [areas.json](areas.json), e cada pasta em `skills/` tem um README que diz o que lá cabe e o que é de outra área.

## Uma skill nova

1. **Escolhe a área** pelo README de cada uma. Se o tema toca em duas, fica na área de onde parte a pergunta, e a outra aponta para lá. Nenhum conceito é explicado em dois sítios.
2. **Escolhe o nome** com as palavras que as pessoas usam (`bateria-em-casa`, não `bess-residencial`). É único em todo o repo e fica para sempre: mudá-lo parte quem usa o Voltaria.
3. **Copia [docs/modelos/skill.md](docs/modelos/skill.md)** para `skills/<área>/<nome>/SKILL.md`. Escreve para um assistente de IA, não para uma pessoa: regras, condições e exceções, sem introduções.
4. **Escreve a `description` com cuidado.** É só por ela que o assistente escolhe a skill. Diz quando a usar e não repitas o que outra já promete.
5. **Acrescenta perguntas** a `evals/questions.json`: três ou mais que um assistente sem a skill erre, com a secção que as responde.
6. **Termos novos** vão para o `glossario.md`.

## Independência

Muitos dos que mais sabem também vendem ou instalam. São bem-vindos, com três regras:

- **Diz no PR ou na issue** se tens interesse comercial no tema (vendes, instalas, representas uma marca).
- **Não se recomendam marcas, lojas nem instaladores.** Explica o que distingue um bom equipamento de um mau, com critérios que se possam verificar.
- **Sem ligações de afiliado nem códigos de desconto.** A verificação recusa ligações com parâmetros de seguimento.

O que sabes da prática vale muito, mesmo quando não está em nenhuma lei nem norma. Marca-o com `[prática, instalador]` (ou projetista, condutor, ...), para o assistente não o apresentar como regra.

## Fotografias

As fotografias não entram no repo. Uma skill liga-as na secção `## Imagens`, uma por linha, com descrição, autor e licença:

```md
- [Etiqueta de um diferencial tipo B, com o símbolo assinalado](https://example.com/foto.jpg). Ana Silva, CC BY 4.0.
```

Há assistentes que só leem texto: a skill tem de se perceber sem as imagens. A fotografia tem de ser tua, ter uma licença que permita usá-la, ou ter autorização do autor (`com autorização`, registada em `docs/fontes/`). Escreve a licença pelo nome curto: `CC0`, `CC BY 4.0`, `CC BY-SA 3.0 PT`, `domínio público`. As dos sites das marcas e das lojas não servem.

## Assinar os commits (DCO)

Cada commit leva uma linha `Signed-off-by`, que o git acrescenta com `-s`:

```sh
git commit -s -m "incentivos: atualiza o apoio do Fundo Ambiental"
```

Com ela certificas o [Developer Certificate of Origin](DCO): que o contributo é teu, ou que tens o direito de o enviar, sob a licença do projeto. O nome e o email têm de ser reais e iguais aos do autor do commit. Esqueceste-te? `git commit --amend -s` no último commit, ou `git rebase --signoff main` para todos os do branch.

Uma verificação automática recusa PRs com commits sem assinatura.

## Licença dos contributos

O que envias fica com a licença do resto do repo: [CC-BY-4.0](LICENSE) para o conteúdo, [MIT](LICENSE-CODE) para o código. As duas são irrevogáveis: o projeto e quem o usa podem continuar a usar o teu contributo, e tu continuas a ser o autor. O crédito fica no histórico do git.

Isto vale também para as especificações dos veículos. A CC-BY-4.0 cobre o direito sobre bases de dados da União Europeia, por isso quem usa a base sabe com o que conta.

**O que não podes enviar**, porque não é teu para licenciar:

- dados copiados de uma base de dados que não permita reutilização (em [docs/fontes/bases-de-veiculos.md](docs/fontes/bases-de-veiculos.md) está o que se sabe de cada uma);
- conteúdo com licença que obrigue a partilhar nos mesmos termos ou proíba usos (CC BY-SA, ODbL, CC BY-NC, CC BY-ND): não pode sair daqui como CC-BY-4.0. Podes ligá-lo, não copiá-lo;
- o texto de normas pagas (IEC, ISO, EN). Cita o número e a secção e explica por palavras tuas;
- o que escreveste no trabalho, sem o teu empregador concordar.

## Conteúdo de terceiros

As FAQ e os guias de outros (UVE, MOBI.E, ...) são **fontes, não texto**. Escreve por palavras tuas e indica a origem em `source{url,name}` com `checkedAt`. Para copiar texto tal e qual, é preciso autorização escrita do autor, registada no repo.

As autorizações ficam em `docs/fontes/<autor>.md`, com o que veio de cada página e para onde foi. A UVE autorizou o uso do seu conteúdo com crédito ([docs/fontes/uve.md](docs/fontes/uve.md)). Mesmo assim reescrevemos: a autorização não cobre pôr o texto da UVE sob a licença do Voltaria. A exceção é o manual da UVE para novos condutores, que tem licença CC BY 4.0: pode ser adaptado, com crédito e indicando que foi alterado. Os pontos que vêm da UVE levam a marca `[UVE, …]` na skill.

Fontes dos incentivos: só oficiais (Fundo Ambiental, AT, Diário da República). Exceção: os benefícios municipais de estacionamento vêm da lista da UVE, com a ligação da câmara em `official`.

## Verificações

Antes de abrir um PR, corre na raiz do repo (só precisam de `sh` e `python3`; o do site precisa também do submódulo `brand/`: `git submodule update --init`):

```sh
scripts/check-skills.py      # pastas, frontmatter, imagens, sem preços, termos do glossário
scripts/check-knowledge.py   # estrutura e datas de knowledge/incentives.json
scripts/check-vehicles.py    # especificações dos veículos: campos, limites e fontes
scripts/check-sources.sh     # cada skill tem fontes, legislação e, nas áreas técnicas, normas
python3 evals/run.py check   # as perguntas apontam para secções que existem (grátis)
scripts/build-site.py --check   # o site: textos PT e EN com as mesmas chaves, termos do glossário
```

A Action `checks.yml` corre as mesmas em cada PR.

## Revisão

Tudo entra por PR, revisto pelos [CODEOWNERS](.github/CODEOWNERS). Uma área pode ter o seu responsável, que revê o que lá entra.
