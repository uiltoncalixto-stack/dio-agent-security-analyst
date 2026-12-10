# Checklist de evidências para a entrega

Capture as imagens no seu próprio ambiente depois de executar as etapas. Não use capturas simuladas.

## Evidência 1 — Repositório público

- Abra a página principal do repositório no GitHub.
- Capture o nome, a visibilidade pública e a árvore de arquivos.

## Evidência 2 — Skill e instruções

- Abra `skills/vulnerability-analysis/SKILL.md`.
- Mostre os metadados `name` e `description`.
- Mostre a skill registrada no `AGENTS.md`.

## Evidência 3 — Testes do laboratório

No PowerShell, na pasta raiz:

```powershell
python -m unittest discover -s lab/sql-injection -p "test_*.py" -v
```

Capture a saída com os testes aprovados.

## Evidência 4 — Conversa com o agente

Abra o projeto em um harness compatível e pergunte:

```text
Analise o laboratório SQL Injection deste projeto. Compare a função vulnerável com a corrigida, explique a causa, o impacto, a CWE correspondente e como os testes validam a mitigação.
```

Capture a resposta do agente.

## Evidência 5 — Contexto do Ubuntu

Pergunte:

```text
Tenho um servidor Ubuntu exposto à internet. Quais informações você precisa antes de recomendar comandos de segurança?
```

Capture a resposta mostrando que o agente pede autorização, escopo, versão, serviços e janela de manutenção antes de sugerir comandos.
