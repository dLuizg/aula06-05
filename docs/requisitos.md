# Levantamento de Requisitos – Sistema de Venda de Ingressos

## Requisitos Funcionais

| Código | Descrição |
|--------|-----------|
| RF01 | O sistema deve permitir o cadastro de cinemas com nome, cidade, estado e capacidade. |
| RF02 | O sistema deve permitir o cadastro de filmes com título, duração, gênero e classificação indicativa. |
| RF03 | O sistema deve permitir a criação de sessões com cinema, filme, data, horário e preço do ingresso. |
| RF04 | O sistema deve realizar a venda de ingressos por sessão, com tipo inteira ou meia-entrada. |
| RF05 | O sistema deve calcular o valor do ingresso conforme o tipo selecionado. |
| RF06 | O sistema deve consultar o total arrecadado por sessão. |
| RF07 | O sistema deve consultar o total arrecadado por cinema. |

## Regras de Negócio

| Código | Descrição |
|--------|-----------|
| RN01 | O ingresso do tipo meia-entrada custa exatamente metade do preço cheio da sessão. |
| RN02 | Não é possível vender ingressos quando a sessão já atingiu a capacidade máxima do cinema. |
| RN03 | O tipo de ingresso aceito é apenas "inteira" ou "meia". |
| RN04 | A classificação indicativa do filme deve ser uma das opções: Livre, 10 anos, 12 anos, 14 anos, 16 anos ou 18 anos. |
| RN05 | O preço do ingresso deve ser maior que zero. |

## Atores do Sistema

- **Funcionário:** responsável por cadastrar cinemas, filmes, criar sessões e realizar vendas de ingressos.
- **Espectador:** consulta filmes em cartaz e horários de sessões disponíveis.
