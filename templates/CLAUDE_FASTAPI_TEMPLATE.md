# CLAUDE.md - [Nome do Projeto Python] (FastAPI)

> **Instruções operacionais para agentes de programação (Claude Code) neste repositório.**

---

## 1. Visão Geral da Arquitetura
O projeto adota arquitetura em camadas (Clean / Hexagonal) com FastAPI:
- `app/domain/`: Entidades de domínio, Enums, Value Objects e regras de negócio puras (sem dependências de framework).
- `app/services/`: Casos de uso e regras de aplicação.
- `app/models/`: Modelos ORM (SQLAlchemy 2.0 Declarative Base).
- `app/schemas/`: Contratos de dados Pydantic v2 (`*CreateSchema`, `*UpdateSchema`, `*ResponseSchema`).
- `app/api/v1/`: Routers FastAPI (`APIRouter`). Endpoints enxutos delegando para a camada de serviços.
- `app/infrastructure/`: Configuração de DB (`AsyncSession`), clientes externos, cache Redis.
- `alembic/`: Migrations de banco de dados (`alembic revision --autogenerate`, `alembic upgrade head`).
- `tests/`: Suíte automatizada com `pytest` e `httpx.AsyncClient`.

---

## 2. Stack Técnica & Ferramentas
- **Runtime**: Python 3.12+ com `uv` ou `poetry`
- **Web**: FastAPI + Uvicorn
- **Validação**: Pydantic v2
- **ORM & DB**: SQLAlchemy 2.0 (async) + PostgreSQL / SQLite
- **Migrations**: Alembic
- **Linters**: `ruff check` e `ruff format`
- **Tipagem**: `mypy --strict`
- **Testes**: `pytest`, `pytest-asyncio`, `pytest-cov`, `pytest-mock`

---

## 3. Decisões Negativas (O que NÃO fazer)
1. ❌ **Nunca colocar lógica de negócio dentro dos routers**: Routers apenas recebem request, chamam service e retornam response.
2. ❌ **Nunca usar `print()`**: Use o logger configurado.
3. ❌ **Nunca usar `datetime.utcnow()` ou datetime sem timezone**: Sempre use `datetime.now(timezone.utc)`.
4. ❌ **Nunca silenciar exceções com `except Exception: pass`**: Trate exceções específicas.
5. ❌ **Nunca commitar migrations Alembic sem verificar se há comandos indesejados no arquivo `.py` gerado**.
6. ❌ **Nunca omitir anotações de tipo**: Todo parâmetro e retorno de função deve ser tipado.

---

## 4. Checklist Transversal: Adição de Campos a Entidades
Ao adicionar um campo novo a uma entidade:
1. Atualize o Model SQLAlchemy (`app/models/`).
2. Gere a migration Alembic (`alembic revision --autogenerate -m "add_field"`).
3. Atualize o Schema de Criação (`*CreateSchema`).
4. **Atualize o Schema de Resposta (`*ResponseSchema`)**: Garanta que o campo apareça no retorno de listagens e detalhes.
5. Atualize o mapeamento no Service.
6. Adicione testes em `tests/` cobrindo gravação e retorno no JSON da API.

---

## 5. Comandos de Verificação Rápida
```bash
ruff check .
ruff format --check .
mypy app tests
pytest -v
```
