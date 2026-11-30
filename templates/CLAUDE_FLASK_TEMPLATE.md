# CLAUDE.md - [Nome do Projeto Python] (Flask)

> **Instruções operacionais para agentes de programação (Claude Code) neste repositório.**

---

## 1. Visão Geral da Arquitetura
O projeto adota o padrão Application Factory com Blueprints:
- `src/app.py` ou `create_app()`: Fábrica da aplicação Flask.
- `src/blueprints/<module>/`: Módulos da aplicação (rotas, controllers).
- `src/services/`: Camada de serviços e regras de negócio.
- `src/models/`: Modelos ORM (Flask-SQLAlchemy / SQLAlchemy 2.0).
- `src/schemas/`: Validação e serialização (Marshmallow ou Pydantic v2).
- `migrations/`: Migrations com Flask-Migrate (Alembic).
- `tests/`: Suíte automatizada com `pytest`.

---

## 2. Decisões Negativas (O que NÃO fazer)
1. ❌ **Nunca usar instâncias globais de `app`**: Sempre use `current_app` ou o padrão factory.
2. ❌ **Nunca misturar acesso a dados direto em rotas**: Isole em serviços ou repositórios.
3. ❌ **Nunca usar `datetime.utcnow()`**: Utilize `datetime.now(timezone.utc)`.
4. ❌ **Nunca expor tracebacks de erro ao usuário em produção**.

---

## 3. Comandos de Verificação Rápida
```bash
ruff check .
ruff format --check .
mypy src tests
pytest -v
```
