# Laboratório local: SQL Injection

## Objetivo

Comparar uma consulta insegura, que concatena entrada, com uma consulta parametrizada. O exercício usa SQLite em memória e registros fictícios. Não há rede, servidor web, credenciais reais ou dependências externas.

## Requisitos

Python 3.10+ no Windows, macOS ou Linux. Nenhuma biblioteca adicional é necessária.

## Executar

Na raiz do repositório:

```powershell
python -m unittest discover -s lab/sql-injection -p "test_*.py" -v
```

O teste demonstra que uma entrada de laboratório altera indevidamente o resultado na função vulnerável e é tratada como valor literal na função corrigida.

## Arquivos

- `sql-injection/vulnerable_app.py`: exemplo intencionalmente inseguro, somente para estudo local.
- `sql-injection/fixed_app.py`: mesma consulta com placeholder parametrizado.
- `sql-injection/test_sql_injection.py`: testes automatizados de comparação.

## Entenda a falha

A função vulnerável concatena o texto informado pelo usuário à instrução SQL. Assim, caracteres especiais podem mudar a lógica da consulta. Na versão corrigida, o SQL e o valor são enviados separadamente ao driver, impedindo que o valor seja interpretado como sintaxe.

A fraqueza é classificada como CWE-89. Em cenários reais, o impacto depende dos privilégios da conta de banco, dos dados acessíveis e da arquitetura da aplicação.

## Segurança

Não transforme este exercício em teste contra sites, APIs ou servidores de terceiros. Não exponha a função vulnerável em rede. Use somente dados fictícios e ambiente isolado.
