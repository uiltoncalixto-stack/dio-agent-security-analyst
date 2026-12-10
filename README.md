# DIO Agent — Security Analyst

> Especialização educacional do DIO Agent em fundamentos de cibersegurança e análise defensiva de vulnerabilidades.

Este repositório adapta a estrutura do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) para apoiar estudos seguros de segurança da informação. O foco é explicar riscos, revisar pequenos trechos de código, demonstrar falhas em laboratório local e validar correções.

## O que foi acrescentado

- Skill `vulnerability-analysis` para conduzir análises autorizadas e documentadas.
- Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA e boas práticas.
- Laboratório didático de SQL Injection com exemplo vulnerável isolado e versão corrigida por consultas parametrizadas.
- Testes automatizados que comparam o comportamento vulnerável e o corrigido.
- Orientações para avaliar exposição de um servidor Ubuntu antes de recomendar qualquer comando.

## Estrutura

```text
AGENTS.md
agent/
  persona.md
  knowledge/security-basics.md
skills/
  README.md
  vulnerability-analysis/
    SKILL.md
    README.md
lab/
  README.md
  sql-injection/
    vulnerable_app.py
    fixed_app.py
    test_sql_injection.py
docs/
  evidence-checklist.md
```

## Como executar no Windows

Requer Python 3.10 ou superior. Não precisa de Kali Linux, VirtualBox, internet, servidor externo ou banco de dados instalado: o laboratório usa SQLite em memória.

1. Instale o Python pelo site oficial: https://www.python.org/downloads/
2. Abra PowerShell na pasta do projeto.
3. Confira a instalação:

```powershell
python --version
```

4. Execute os testes:

```powershell
python -m unittest discover -s lab/sql-injection -p "test_*.py" -v
```

Consulte [lab/README.md](lab/README.md) para entender o resultado esperado.

## Como usar o agente

Abra a pasta deste repositório em um harness compatível com instruções `AGENTS.md` (por exemplo, Codex, Claude Code ou outro compatível). O harness deve carregar as instruções do projeto. Faça perguntas como:

- "Analise este trecho Python em busca de SQL Injection e explique como corrigir."
- "Explique a diferença entre ameaça, vulnerabilidade e risco."
- "Tenho um servidor Ubuntu exposto à internet. Que informações você precisa antes de sugerir medidas defensivas?"

A skill orienta o agente a pedir contexto antes de propor comandos que possam afetar um sistema real.

## Segurança e escopo

Todo teste deste repositório é destinado exclusivamente ao laboratório local e controlado. Não use exemplos contra sistemas de terceiros. A demonstração não abre portas, não envia tráfego de rede e não acessa dados reais. Para sistemas reais, obtenha autorização formal, defina escopo e janela de teste e priorize medidas defensivas.

## Referências

- Projeto-base: https://github.com/digitalinnovationone/dio-agent
- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- MITRE ATT&CK — Exploit Public-Facing Application (T1190): https://attack.mitre.org/techniques/T1190/
- MITRE CWE-89: https://cwe.mitre.org/data/definitions/89.html
- Python sqlite3 — placeholders: https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries

## Evidências para entrega

Use [docs/evidence-checklist.md](docs/evidence-checklist.md) para capturar prints da estrutura, dos testes e das conversas com o agente. Não há imagens fictícias neste repositório: as evidências devem ser capturadas após executar o projeto no seu ambiente.

## Créditos

Projeto de especialização educacional baseado na estrutura pública do DIO Agent, mantida pela Digital Innovation One. Esta adaptação não é um produto oficial nem é afiliada à DIO.
