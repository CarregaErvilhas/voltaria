# Evals do Voltaria

Medem se uma skill muda a resposta do modelo, por pergunta, por skill, por categoria e por secção. O objetivo é cortar o que não muda nada.

- `questions.json`: o banco de perguntas, com a rubrica de cada uma.
- `config.json`: modelos fixados, orçamento, limiares, perguntas do smoke.
- `run.py`: runner, juiz, ablação e relatórios. Só stdlib (o backend `api` precisa do SDK).

## Como correr

Da raiz do repo:

```bash
python3 evals/run.py check                          # valida o banco contra skills/ (sem custo)
python3 evals/run.py run --smoke --profile fast     # 13 perguntas rápidas (dev)
python3 evals/run.py run --smoke                    # 13 perguntas no perfil de decisão
python3 evals/run.py run --budget 12                # o banco inteiro
python3 evals/run.py ablate --skill sub-cpe --cited-only
python3 evals/run.py sections --skill sub-cpe       # as secções e quantas perguntas citam cada uma
```

Cada comando escreve `evals/runs/<data>-<tipo>/report.md` e `results.json`. `report <dir>` volta a gerar o relatório. `--dry-run` mostra a estimativa e para. Filtros: `--ids`, `--skill`, `--category ad`, `--limit`. `--reps 3` repete cada resposta (necessário para medir ruído antes de cortar). Para trocar modelos ou effort sem editar `config.json`: `--profile fast|decision`, `--answer-model`, `--answer-effort`, `--judge-model`, `--judge-effort`.

**Autenticação.** O backend por omissão é `cli`: `claude -p` sem ferramentas, sem MCP, sem settings, sem `CLAUDE.md`, numa pasta vazia. Precisa de `claude auth login` feito no terminal. A alternativa é `--backend api`, com `pip install anthropic` e `ANTHROPIC_API_KEY` no ambiente. `--backend mock` não chama modelos: serve para testar o pipeline.

## O que faz

1. **Duas respostas por pergunta.** Sem skill: só um prompt base (pt-PT, a data de hoje, a lista das ferramentas do ohmigo, que nesta avaliação não se podem chamar). Com skill: o mesmo prompt, mais os `SKILL.md` das skills da pergunta, o `glossario.md` e, para `incentivos` e `empresas-e-frotas`, os factos de `knowledge/incentives.json` (o que `ev_rules_portugal` com `topic: "incentives"` devolveria).
2. **Juiz.** Um segundo modelo, que não sabe de que braço vem a resposta, marca cada item `must` (cumpre ou não) e `must_not` (viola ou não). Os `must_not` com `regex` também são verificados por regex: um acerto conta como violação, diga o juiz o que disser. Nota = itens certos ÷ itens.
3. **Δ = com − sem**, agregado por skill e por categoria. O relatório separa as perguntas que melhoram (Δ ≥ 0,2), as que não mudam e as que pioram, e lista o que a resposta com skill ainda falha.
4. **Ablação.** Tira uma secção `##` de cada vez (`--depth 3` também cada `###`) e volta a responder às perguntas da skill. Veredicto por secção:
- **cortar?**: as perguntas que a citam (`source`) não descem e nenhuma desce mais de 0,34;
- **manter**: descem;
- **sem perguntas**: nenhuma pergunta a cita, por isso não se sabe. Escrever perguntas antes de cortar.

Respostas e notas ficam em cache (`evals/.cache/`), indexadas pelo modelo, pelo prompt e pela pergunta. Repetir um comando não custa nada. Mudar uma skill só paga as perguntas dessa skill. A ablação reaproveita as respostas com a skill inteira de um `run` anterior.

## Modelos, perfis e custo

`config.json` define dois perfis:

| Perfil | Uso | Avaliado | Juiz |
|---|---|---|---|
| `fast` (`--profile fast`) | Iteração local / `--smoke` | Small (`low`): `claude-haiku-5-5` (ou equivalente, ex. Gemini Hydrogen `low`) | Mid (`medium`): `claude-sonnet-5-5` (ou equivalente, ex. Gemini Neon `low`) |
| `decision` (por omissão) | Run completo / ablação (`--reps 3`) | Mid (`medium`): `claude-sonnet-5-5` (ou equivalente) | Frontier (`medium`): `claude-opus-5-5` (ou equivalente, ex. Gemini Neon `medium`) |

Regras de seleção:
- **Nunca usar um modelo pequeno em `low` como juiz.** As rubricas têm negações (`must_not` com correções) e paráfrases em pt-PT onde modelos pequenos introduzem ruído.
- **Para ablação, usar o perfil `decision`** (não `fast`): um modelo pequeno em `low` distorce o `Δ` e não representa como um modelo de produção usa a skill.
- **Nunca misturar modelos ou providers entre execuções comparadas.** Cada `report.md` regista o par `(avaliado, juiz)` e respetivo `effort`.
- **Orquestração:** manter a execução em `run.py` (determinística, sem custo de orquestrador). Reservar um modelo frontier em `high` (Opus `high` / Gemini Neon `high`) apenas para analisar `report.md` e propor edições às skills ou rubricas.

Estimativas do `--dry-run` no perfil `decision`, por repetição, sem contar com o prompt caching (o custo real deve ficar abaixo):

| Execução | Chamadas | Estimativa |
|---|---|---|
| `run --smoke` (13 perguntas) | 26 respostas + 26 notas | ~1,5 USD |
| `run` (393 perguntas) | 786 + 786 | ~42 USD |
| `ablate --skill X --cited-only` | 12 a 43 de cada | 0,7 a 2,9 USD por skill; ~61 USD as 37 |
| `ablate --skill X` (todas as perguntas por secção) | 30 a 285 de cada | 1,6 a 19 USD por skill |

Com `--reps 3`, vezes três. O juiz é cerca de metade do custo: passá-lo para Sonnet em `config.json` corta-o a metade, à custa de notas menos fiáveis. Com `claude -p` numa subscrição, o custo reportado é o equivalente em API e gasta a quota do plano, não é faturado.

Os números envelhecem com o banco de perguntas: `--dry-run` dá os atuais. O `run` completo gasta cerca de duas janelas de 5 horas do plano; correr aos bocados, com `--ids` ou `--skill`, porque o que já está em cache não se paga.

O orçamento por omissão é `budget_usd` (3 USD). Acima dele, o comando recusa arrancar e diz o `--budget` que é preciso; durante a execução, para quando o gasto real o passa.

## Acrescentar perguntas

Em `questions.json`, uma entrada por pergunta:

```json
{
  "id": "sub-11",
  "skills": ["sub-cpe"],
  "category": "e",
  "persona": "administrador",
  "question": "A pergunta como a faria um condutor, eletricista, administrador ou gestor de frota.",
  "must": ["Um facto ou comportamento por item, verificável sozinho"],
  "must_not": ["Uma resposta errada conhecida", {"text": "Dá preços em euros", "regex": "\\d+\\s?€"}],
  "source": ["sub-cpe#Quanto custa"]
}
```

- `category`: a lei depois do corte do modelo (`a`), factos portugueses raros (`b`), processos e decisões locais (`c`), comportamento (`d`), erros comuns a corrigir (`e`).
- `must`: um item por facto. Itens largos ("explica o sub-CPE") passam sempre e não medem nada.
- `must_not`: o erro que o modelo dá sem a skill. Só ponha `regex` quando uma resposta certa nunca lhe acertaria (preços, telefones); corrigir um erro ("já não são 60 dias") não pode contar como violação.
- `source`: `skill#Título exato da secção`. É o que liga a pergunta à ablação. Se o título se repete na skill, escrever `skill#Secção > Título`. `check` falha se o título não existir, se for ambíguo ou se a skill não estiver em `skills`.
- `review_by` (opcional, `AAAA-MM-DD`): para uma rubrica que só é verdadeira até uma data (um apoio aberto, um leilão). Depois dela, `check` avisa. Ao rever, acertar também o `today` de `config.json`.
- Para o smoke, acrescentar o `id` a `smoke_ids` em `config.json`.

Correr `python3 evals/run.py check` antes de fazer commit.

## Limites

- **O juiz é um modelo.** Uma rubrica mal escrita dá Δ errado. Ler as respostas das perguntas que mudam muito antes de tirar conclusões (estão em `results.json`).
- **Ruído.** Com uma repetição, um Δ de 0,2 numa pergunta pode ser sorte. Para decidir um corte, `--reps 3`, e o relatório mostra o desvio entre repetições.
- **As ferramentas não correm.** O modelo diz que ferramenta chamaria; as perguntas de comportamento (`d`) avaliam isso, não o resultado da ferramenta.
- **A ablação mede só o que as perguntas perguntam.** "cortar?" quer dizer que nenhuma pergunta do banco precisa da secção. Antes de apagar, confirmar que não há uma pergunta realista que falte.
- **A ablação não tira os factos.** Em `incentivos` e `empresas-e-frotas`, `knowledge/incentives.json` continua no prompt quando se tira uma secção: um "cortar?" nestas skills pode querer dizer só que o facto lá está.
- O `skill-creator` tem evals de *triggering* (se a descrição faz o modelo ler a skill) e um juiz por agente sobre ficheiros produzidos. Não serve aqui, onde a skill vai sempre no prompt e se compara texto. Daqui ficou o formato `expectations` (aqui `must`) e a forma de lançar `claude -p` aninhado.
