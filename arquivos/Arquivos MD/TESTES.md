# Matriz de testes funcionais

Os testes automatizados em `testes/teste_robustez.py` usam mocks para não depender da rede. Execute-os e atualize “Resultado” conforme o ambiente local.

| ID | Cenário | Entrada | Esperado | Resultado / status |
|---|---|---|---|
| T01 | Texto válido | “Chamado” | Texto normalizado | A validar na execução |
| T02 | Texto vazio | espaços | Rejeitado | A validar na execução |
| T03 | Prioridade inválida | urgente | Rejeitada | A validar na execução |
| T04 | CEP formato válido | 12.345-678 | 12345678 | A validar na execução |
| T05 | CEP inválido | 123 | Erro sem requisição | A validar na execução |
| T06 | Valor válido com vírgula | 125,50 | 125.50 | A validar na execução |
| T07 | Valor inválido | abc / zero / negativo | Rejeitado | A validar na execução |
| T08 | Converter BRL/USD | R$100 / câmbio 5 | US$20 | A validar na execução |
| T09 | Cadastro CRUD | campos válidos | Cria ID único | A validar na execução |
| T10 | Cadastro inválido | título vazio | Não cadastra | A validar na execução |
| T11 | Buscar | ID existente | Retorna registro | A validar na execução |
| T12 | Filtrar | prioridade alta | Lista correspondente | A validar na execução |
| T13 | Atualizar status | “em andamento” | Atualiza | A validar na execução |
| T14 | Status inválido | inventado | Recusa | A validar na execução |
| T15 | Excluir | ID válido | Remove registro | A validar na execução |
| T16 | API offline | conexão indisponível | Mensagem amigável | A validar manualmente |

## Execução automatizada

```bash
py -m unittest discover -v
```

Não declarar Code Freeze nem aprovação 100% antes de executar todos os casos no computador de entrega e preencher os resultados observados.
