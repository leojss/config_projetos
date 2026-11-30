# CLAUDE.md - [Nome do Projeto Python] (Django / DRF)

> **Instruções operacionais para agentes de programação (Claude Code) neste repositório.**

---

## 1. Visão Geral da Arquitetura
O projeto adota Django estruturado por apps modulares:
- `apps/<app_name>/models.py`: Modelos do Django ORM.
- `apps/<app_name>/services.py`: Camada de serviços com regras de negócio (evitando *fat models* e *fat views*).
- `apps/<app_name>/serializers.py`: Serializers do Django REST Framework (DRF) para entrada e saída.
- `apps/<app_name>/views.py`: APIViews / ViewSets do DRF.
- `apps/<app_name>/selectors.py` (opcional): Queries de leitura isoladas.
- `apps/<app_name>/migrations/`: Migrations do Django geradas com `python manage.py makemigrations`.
- `tests/` ou `apps/<app_name>/tests/`: Testes automatizados com `pytest-django`.

---

## 2. Stack Técnica & Ferramentas
- **Runtime**: Python 3.12+
- **Framework**: Django 5.x + Django REST Framework (DRF)
- **Banco de Dados**: PostgreSQL com `psycopg3`
- **Linters**: `ruff check` e `ruff format`
- **Tipagem**: `django-stubs` e `mypy`
- **Testes**: `pytest`, `pytest-django`, `model_bakery`

---

## 3. Decisões Negativas (O que NÃO fazer)
1. ❌ **Nunca colocar regras de negócio complexas dentro de `serializers.py` ou `views.py`**: Utilize a camada de serviços (`services.py`).
2. ❌ **Nunca rodar queries dentro de loops em templates ou serializers**: Evite problema de N+1 queries; use `select_related()` e `prefetch_related()`.
3. ❌ **Nunca usar `datetime.now()` sem timezone**: Utilize `django.utils.timezone.now()`.
4. ❌ **Nunca commitar código sem executar migrations correspondentes**.
5. ❌ **Nunca utilizar `null=True` em campos de texto (`CharField`, `TextField`)**: Use apenas `blank=True` para evitar duplicidade de representação nula.

---

## 4. Checklist Transversal: Adição de Campos a Models
Ao adicionar um campo novo a um Model do Django:
1. Adicione o campo em `apps/<app_name>/models.py`.
2. Gere a migration: `python manage.py makemigrations <app_name>`.
3. Atualize os Serializers de escrita (`UserCreateSerializer`) e **leitura (`UserDetailSerializer`, `UserListSerializer`)**.
4. Atualize a função de serviço se o campo for calculado ou exigir validação de negócio.
5. Adicione testes com `pytest` verificando persistência e resposta da API via APIClient.

---

## 5. Comandos de Verificação Rápida
```bash
ruff check .
ruff format --check .
mypy .
python manage.py test --dry-run  # ou pytest
```
