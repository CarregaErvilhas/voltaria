# Especificações de veículos

Os dados técnicos de cada modelo elétrico, com fonte, data e mercado: bateria, carregamento, motor, autonomia, dimensões, massas e equipamento. Um ficheiro por modelo, em `<marca>/<modelo>.json`. Não há preços nem opiniões.

Para acrescentar um modelo, copia [docs/modelos/veiculo.json](../../docs/modelos/veiculo.json) e preenche só o que encontrares numa fonte. Um valor que falta é melhor do que um valor adivinhado. Depois corre:

```sh
scripts/check-vehicles.py
```

## Como se lê um ficheiro

- **`versions`**: uma entrada por versão à venda num mercado, num intervalo de anos (`years.to` a `null` quer dizer que ainda se vende). Se a bateria, o motor ou o equipamento mudam de um ano para o outro, ou de um país para o outro, é outra versão.
- **`market`**: o país para o qual os valores valem (`PT`, `DE`, ...), ou `EU` quando o documento é europeu. O mesmo carro pode ter outras especificações em Portugal: só leva `PT` quem tem pelo menos uma fonte portuguesa.
- **`sources`**: de onde vêm os valores. Cada grupo (`battery`, `charging`, ...) diz em `source` qual usou. Se um valor do grupo vem de outra, isso fica em `fieldSources`.
- **Os campos**, com unidades, limites e nomes em português e inglês, estão em [fields.json](fields.json). Para um campo novo, acrescenta-o lá no mesmo PR.

## Que fontes servem

| `kind` | O que é |
|---|---|
| `fabricante` | O site ou a ficha técnica da marca, de preferência a portuguesa |
| `homologacao` | Certificado de conformidade, ficha de homologação |
| `manual` | O manual do veículo |
| `medicao` | Medido por quem contribui, com ligação para o registo da medição |
| `base-aberta` | Uma base de dados com licença aberta compatível (`licence`: CC0 ou CC BY) |
| `terceiro` | Imprensa ou outro site, para um valor que a marca não publica. Nunca se apresenta como oficial |

Um número (a potência, o comprimento) é um facto e pode ser usado com a fonte indicada. O texto, as tabelas copiadas em bloco e as fotografias da marca não.

**As bases ev-database e evkx não servem de fonte** enquanto não houver autorização escrita, e a verificação recusa-as. O porquê está em [docs/fontes/bases-de-veiculos.md](../../docs/fontes/bases-de-veiculos.md).
