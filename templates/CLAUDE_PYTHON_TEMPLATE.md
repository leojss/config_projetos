# CLAUDE.md - [Nome do Projeto Python]

> **Instruções operacionais para agentes de programação (Claude Code) neste repositório.**
> Mantenha este documento conciso, denso em convenções reais e focado em evitar decisões ambíguas.

---

## 1. Visão Geral da Arquitetura
O projeto adota arquitetura em camadas (Clean / Hexagonal) com separação estrita de responsabilidades:
- `app/domain/`: Entidades de domínio, Enums, Value Objects e regras de negócio puras (sem dependências externas).
- `app/services/` (ou `use_cases/`): Casos de uso e lógica de aplicação. Orquestra models, repositórios e serviços externos.
- `app/models/`: Modelos ORM (SQLAlchemy 2.0 Declarative Base) representando tabelas do banco de dados.
- `app/schemas/`: Contratos de dados (Pydantic v2 `BaseModel`) separados para Request e Response.
- `app/api/v1/`: Controladores / Routers HTTP (FastAPI). Apenas validam entrada, chamam services e devolvem responses.
- `app/infrastructure/`: Implementações de banco de dados, clientes HTTP externos, cache Redis, filas.
- `alembic/`: Migrations de schema de banco de dados.
- `tests/`: Suíte automatizada espelhando a estrutura da aplicação.

---

## 2. Stack Técnica
- **Runtime**: Python 3.12+ (gerenciador: `uv` ou `poetry`)
- **Web Framework**: FastAPI (endpoints assíncronos `async def`)
- **Validação & DTOs**: Pydantic v2
- **Acesso a Dados**: SQLAlchemy 2.0 com sessão assíncrona (`AsyncSession`)
- **Migrations**: Alembic (`alembic revision --autogenerate`, `alembic upgrade head`)
- **Qualidade de Código**: `ruff check` e `ruff format`
- **Análise Estática de Tipos**: `mypy --strict`
- **Testes**: `pytest`, `pytest-asyncio`, `httpx.AsyncClient`, `pytest-mock`

---

## 3. Convenções de Nomenclatura e Estilo
- **Arquivos e Módulos**: `snake_case.py` (ex: `user_service.py`, `order_repository.py`)
- **Classes**: `PascalCase` (ex: `UserCreateSchema`, `OrderService`, `PaymentStatusEnum`)
- **Funções e Métodos**: `snake_case` com verbos no infinitivo (ex: `create_user`, `get_by_id`, `calculate_total`)
- **Variáveis e Atributos**: `snake_case` descritivo; booleanos com prefixos `is_`, `has_`, `can_`
- **Constantes**: `UPPER_SNAKE_CASE` em `app/core/config.py` ou módulo de domínio
- **Endpoints FastAPI**: Rotas em plural e kebab-case (ex: `/api/v1/user-accounts/{user_id}`)

---

## 4. Decisões Negativas (O que NÃO fazer)
> *Decisões negativas eliminam suposições e abordagens que o time já testou e rejeitou.*

1. ❌ **Nunca misturar lógica de negócio em routers FastAPI**: Routers devem ter menos de 20 linhas por rota e delegar para a camada de serviços.
2. ❌ **Nunca usar `print()` para debug**: Use `logger` configurado (`loguru` ou módulo `logging` padrão).
3. ❌ **Nunca usar datetime ingênuo (sem timezone)**: Sempre use `datetime.now(timezone.utc)`. O uso de `datetime.utcnow()` é expressamente proibido (depreciado no Python 3.12).
4. ❌ **Nunca silenciar exceções**: Proibido `except Exception: pass`. Exceções devem ser capturadas especificamente ou tratadas por exception handlers da API.
5. ❌ **Nunca usar `type: ignore` sem justificativa formal**: Se houver erro de tipagem, corrija a tipagem ou use `cast()` explícito.
6. ❌ **Nunca criar queries SQLAlchemy com concatenação manual de strings**: Sempre use a API de expressões do SQLAlchemy (`select(...)`, `update(...)`) para evitar SQL Injection.
7. ❌ **Nunca commitar migrations Alembic sem revisão manual do arquivo gerado**.

---

## 5. Checklist Transversal: Adição de Campos a Entidades
Ao adicionar um campo novo a uma entidade de domínio, as seguintes superfícies **devem** ser atualizadas simultaneamente:
1. Model SQLAlchemy em `app/models/` com tipo explícito e default/nullable definido.
2. Migration Alembic gerada e testada (`upgrade` e `downgrade`).
3. Schema Pydantic de Criação (`*CreateSchema`) em `app/schemas/`.
4. Schema Pydantic de Atualização (`*UpdateSchema`) se aplicável.
5. **Schema Pydantic de Leitura / Resposta (`*ResponseSchema`)**: Garanta que o campo apareça no retorno das rotas de busca/listagem.
6. Mapeamento de conversão no Service / Use Case.
7. Teste de integração em `tests/` verificando tanto o salvamento quanto o retorno no JSON da API.

---

## 6. Convenções de Testes
- Todos os testes residem em `tests/` e são nomeados `test_*.py`.
- Nomes dos testes contam uma história: `test_<ação>_quando_<condição>_deve_<resultado_esperado>()`.
- Padrão **Arrange-Act-Assert (AAA)** claramente estruturado com linhas em branco separando os blocos.
- Fixtures compartilhadas residem estritamente em `tests/conftest.py`.
- Mocks devem ser aplicados apenas na fronteira do sistema (`AsyncMock` para serviços externos de terceiros). Banco de dados e regras de negócio devem ser testados com banco SQLite em memória ou PostgreSQL de teste em container.

---

## 7. Comandos de Verificação Rápida
Antes de concluir qualquer tarefa, certifique-se de que os seguintes comandos passam com sucesso:
```bash
# Formatação e Linting
ruff check .
ruff format --check .

# Verificação de Tipos
mypy app tests

# Suíte de Testes
pytest -v
```
