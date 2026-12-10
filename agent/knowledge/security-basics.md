# Fundamentos de Segurança da Informação

## Vulnerabilidade

Fraqueza em software, configuração, processo ou controle que pode ser explorada por uma ameaça. Exemplo: montar uma consulta SQL concatenando diretamente texto recebido do usuário.

## Ameaça

Circunstância, evento ou agente com potencial de causar dano. Uma ameaça pode explorar uma vulnerabilidade, mas a existência de uma ameaça não prova que houve comprometimento.

## Risco

Combinação da probabilidade de um evento indesejado e de suas consequências. A avaliação considera ativo, ameaça, vulnerabilidade, exposição, controles existentes e impacto no negócio. Priorize riscos conforme contexto, não apenas pelo nome técnico da falha.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** serviços e informações ficam acessíveis quando necessários.

Uma falha pode afetar uma ou mais dimensões. SQL Injection, por exemplo, pode comprometer confidencialidade e integridade; dependendo do contexto, também disponibilidade.

## Boas práticas

1. Mantenha sistema operacional, bibliotecas e aplicações atualizados.
2. Use autenticação forte, MFA e gestão segura de segredos.
3. Aplique menor privilégio a usuários, processos e contas de banco.
4. Use consultas parametrizadas em vez de concatenar SQL.
5. Valide entradas conforme o contexto e codifique saídas adequadamente.
6. Segmente redes e exponha somente serviços necessários.
7. Configure firewall, logs, monitoramento e alertas.
8. Faça backups testados e mantenha plano de recuperação.
9. Revise permissões, dependências e configurações periodicamente.
10. Teste somente em laboratório ou com autorização formal e escopo definido.

## SQL Injection em termos simples

Acontece quando dados fornecidos por alguém são interpretados como parte da instrução SQL. A causa comum é concatenar entrada diretamente na consulta. A mitigação central é separar a instrução dos valores por meio de parâmetros preparados.

## MITRE ATT&CK e classificação

- **T1190 — Exploit Public-Facing Application:** técnica ATT&CK que descreve exploração de aplicação exposta publicamente para obter acesso inicial. É uma referência de comportamento adversário, não uma instrução de execução: https://attack.mitre.org/techniques/T1190/
- **CWE-89 — Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection'):** classificação da fraqueza associada à construção insegura de comandos SQL: https://cwe.mitre.org/data/definitions/89.html

## Referências

- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- MITRE CWE-89: https://cwe.mitre.org/data/definitions/89.html
