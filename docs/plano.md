# Voltaria: plano

Só o trabalho em aberto: o que fica feito sai daqui. As decisões estão em [decisoes.md](decisoes.md).

- **Temas novos**, por área:
  - carregamento: escolher e comprar uma wallbox; V2H e V2G numa skill própria (hoje em `carregar-em-casa` e `instalacao-eletrica`);
  - veículos: comprar novo, comprar usado, importar; motas, bicicletas e pesados;
  - solar: painéis no chão do quintal para autoconsumo; casa sem ligação à rede;
  - energia: contrato de casa (escolher potência e opção horária, mudar de comercializador); a quem reclamar quando a rede, a DGEG ou o comprador do excedente atrasa ou não paga; gerador num apagão;
  - edifícios: segurança contra incêndio em garagens; certificação energética e isolamento (janelas e bolor).
- **Especificações de veículos:** AC, DC, fichas e bateria dos modelos à venda, a partir das páginas portuguesas das marcas; versões portuguesas para mais modelos; saber pelos dados da Agência Europeia do Ambiente que versões chegaram a Portugal; pedir autorização ao evkx; motas e quadriciclos; servi-las no ohmigo.
- **Mercado português (v2):** matrículas por mês, quota e importados usados. Falta uma fonte que deixe reutilizar: o robots.txt da ACAP proíbe a pasta dos ficheiros e a Autoinforma reserva os direitos. Perguntar à ACAP e à UVE.
- **Chave da app para o `sync-ev-data.yml`:** criar `SYNC_APP_CLIENT_ID` e `SYNC_APP_PRIVATE_KEY`, senão o workflow lê os dados mas não abre o PR.
- **Produção solar por kWp (janeiro de 2027):** quando o PVGIS voltar (anunciado para depois de 3 de janeiro), ler os termos da API e fazer com ela, em `paineis-solares`, uma tabela por cidade e orientação. Não usar o Global Solar Atlas por script: os termos proíbem o acesso automático.
- **Evals com data:** as perguntas com `review_by` em `evals/questions.json` só são verdadeiras até lá; `evals/run.py check` avisa quando passa.
- **Prompt base das evals:** ainda fala só de mobilidade elétrica. Mudá-lo para incluir energia obriga a pagar o `run` inteiro, por isso fica para a próxima vez que ele se correr todo.
- **Leilões de baterias (depois de 5 de janeiro de 2027):** rever o estado em `bateria-na-rede` e a pergunta `red-05`.
- **Apoios à energia, a rever:** 31-12-2026 (fecha o aviso dos edifícios públicos), início de janeiro (Orçamento do Estado para 2027 no Diário da República: IVA e IRS de painéis, baterias e bombas de calor), 25-01-2027 (Vale Eficiência II) e 31-05-2027 (Algarve).
- **Nome da ferramenta do ohmigo:** `ev_rules_portugal` e a sua descrição só falam de carros. Testar com evals se os assistentes a escolhem para perguntas de painéis, baterias, bombas de calor, vento, água ou geotermia, e mudar a descrição se não a escolherem. O mesmo para a descrição do plugin (`plugin/plugin.json` e `plugin/README.md`) e do site.
- **Fechar dúvidas:** o que não conseguimos verificar está em [por-verificar.md](por-verificar.md) e as fontes que se contradizem em [contradicoes.md](contradicoes.md), com quem pode responder.
- **Crédito em cada guia (ohmigo):** cada guia servido por `ev_rules_portugal` leva a linha de crédito do Voltaria, como pede a licença ([decisoes.md](decisoes.md), "Licença").
- **Verificação nos assistentes (ohmigo):** no Claude Code (limite de 2048 caracteres) e no ChatGPT, perguntar em português sobre uma wallbox em casa e sobre um incentivo, e confirmar que o assistente chama `ev_rules_portugal` e cita a fonte e a data.
- **Histórico 2017 e 2018:** os despachos n.º 1612-B/2017 e n.º 1607/2018 só foram encontrados em cópias da UVE. Falta a ligação oficial no Diário da República para os acrescentar.
- **Mecânica do cron mensal:** só scripts que comparam hashes das páginas, Claude a redigir a proposta, ou os dois em sequência.
