# Diário de Experimentos (EXPERIMENTS.md)

> **Registro contínuo e histórico empírico de experimentos realizados com Claude Code no projeto.**  
> Este acervo calibra estimativas de sprint, evita a repetição de erros e orienta o onboarding de novos desenvolvedores.

---

## Índice de Experimentos

| Data | ID / Título | Tipo | Complexidade | Interações | % Contexto | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-03-01 | [EXP-001](#exp-001--feature-cadastro-de-usuarios) | Feature | Média | 2 | 28% | ✅ Sucesso |
| 2026-03-02 | [EXP-002](#exp-002--debug-duplicacao-de-pedidos) | Debugging | Alta | 3 | 32% | ✅ Sucesso |

---

## Histórico Detalhado

### EXP-001 — Feature: Cadastro de Usuários
- **Data**: 2026-03-01
- **Autor**: Leonardo Silva
- **Arquivo Completo**: `experiments/2026-03-01-cadastro-usuarios.md`
- **Tipo**: Implementação de Feature
- **Sessões / Interações**: 1 sessão / 2 interações
- **Consumo de Contexto**: 28%
- **Resultado dos Critérios**: 12/12 atendidos
- **Falhas / Desvios**: O primeiro retorno omitiu o campo `created_at` no schema de resposta (`UserResponseSchema`). Corrigido na 2ª interação cirúrgica.
- **Aprendizado**: Ao expor entidades de banco, sempre declarar no prompt os campos que devem ser visíveis no DTO de leitura.
- **CLAUDE.md Atualizado**: Sim (adicionada nota no checklist transversal de leitura/escrita).

---

### EXP-002 — Debug: Duplicação de Pedidos Concorrentes
- **Data**: 2026-03-02
- **Autor**: Leonardo Silva
- **Arquivo Completo**: `experiments/2026-03-02-duplicacao-pedidos.md`
- **Tipo**: Investigação e Correção de Bug
- **Sessões / Interações**: 1 sessão / 3 interações
- **Consumo de Contexto**: 32%
- **Resultado dos Critérios**: 10/10 atendidos
- **Falhas / Desvios**: A 1ª hipótese supôs erro de front-end. O diagnóstico identificou concorrência na transação do banco sem lock otimista/pessimista.
- **Prevenção / Regressão**: Criado teste assíncrono com `asyncio.gather` simulando 5 requisições simultâneas para o mesmo checkout.
- **Aprendizado**: Bugs de concorrência exigem isolamento com lock explícito no SQLAlchemy (`with_for_update()`).
- **CLAUDE.md Atualizado**: Sim (adicionada regra de concorrência na seção de regras do SQLAlchemy).
