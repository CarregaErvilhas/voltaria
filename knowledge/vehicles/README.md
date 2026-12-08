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

## Como se preenche quando a fonte não é clara

Cada campo quer dizer o mesmo em todas as marcas. Se a fonte não diz o suficiente para saber em que campo o valor entra, o valor fica de fora.

- **Capacidade da bateria**: `usableKwh` e `grossKwh` só quando a fonte diz qual é. Um valor sem essa indicação, ou só com "nominal", vai para `statedKwh`.
- **Massa**: `kerbKg` é a massa em ordem de marcha, que na União Europeia conta com 75 kg de condutor. Quando a marca escreve "tara", o valor vai para `tareKg`. "Peso em vazio" sem mais explicação não entra.
- **Intervalos** (autonomia de 460 a 516 km, conforme as jantes e o equipamento): fica o lado prudente, a menor autonomia e o maior consumo. Na altura, fica a maior.
- **Carregador de bordo**: a potência de série. A opcional não vai para `acKw`.
- **Tempo em DC**: só no campo com o mesmo intervalo de carga. 20 a 80 % não é 10 a 80 %, e 15 a 80 % não entra.
- **0 a 100 km/h**: desde parado. Um tempo com o arranque descontado (*rollout*) não entra.
- **Largura**: `widthMm` é sem espelhos. Uma largura sem essa indicação só entra se a mesma fonte der também a largura com espelhos.
- **Equipamento**: uma versão aqui é um motor com uma bateria. Só entra o que vale para todos os níveis de equipamento dessa versão. Não aparecer na lista da marca não quer dizer `nao`.
- **`years.from`**: o primeiro ano em que estes valores se venderam. Se a fonte não o diz, o ano em que foi lida.
- **Conversões**: só de unidade dentro do mesmo sistema (kWh/100 km para Wh/km). De cavalos para kW, não.
- **Erros da própria marca**, como uma altura ao solo igual à distância entre eixos: o valor não entra.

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
