# Playbook: Método Empírico com Claude Code para Projetos Python
> **Baseado na metodologia de Daniel Portugal (*Claude Code com Método*), adaptado para Engenharia de Software Moderna em Python.**

---

## 1. O Grande Insight e a Falácia do "Vibe Coding"

A automação assistida por IA transformou o desenvolvimento de software, mas gerou uma ilusão comum: a ideia de que basta abrir o terminal, expressar desejos vagos em linguagem natural e aceitar o código resultante (*vibe coding*). 

Nos primeiros minutos, essa abordagem parece mágica. No entanto, em projetos profissionais reais, ela rapidamente desmorona:
- **Janela de contexto poluída**: Prompts vagos forçam o agente a ler dezenas de arquivos para tentar deduzir a intenção e a arquitetura, queimando tokens preciosos antes da primeira linha de código.
- **Suposições perigosas**: Sem diretrizes estritas, a IA adivinha nomes de funções, bibliotecas de teste, formato de responses e localização de arquivos.
- **Viés de confirmação nos testes**: O mesmo modelo que escreveu o código cria testes superficiais que apenas reafirmam suas próprias suposições, deixando *edge cases*, validações críticas e falhas de negócio sem cobertura.
- **Amnésia entre sessões**: Cada nova sessão começa zerada. Sem um repositório central de convenções (`CLAUDE.md`) e sem registro estruturado, o agente redescobre a roda a cada interação.
- **Erros silenciosos e retrabalho mascarado**: O código compila ou executa, mas não atende aos requisitos arquiteturais do ecossistema do time.

> **A Regra de Ouro da Metodologia:**
> *"O gargalo nunca foi a ferramenta; foi sempre a especificação."*
> O agente devolve exatamente a qualidade do direcionamento que recebe. Se você traz ambiguidade, recebe ambiguidade executada com velocidade e falsa confiança. Se traz método e estrutura, obtém engenharia de software de alto nível.

---

## 2. A Arquitetura do Modelo Empírico (Os 4 Pilares)

O Modelo Empírico estrutura cada demanda em quatro blocos rigorosos antes que o agente toque no código:

```
┌────────────────────────────────────────────────────────┐
│                   MODELO EMPÍRICO                     │
├────────────────────────────────────────────────────────┤
│  1. ATIVIDADE          (O quê, Onde, Como, Limites)    │
│  2. RESULTADOS         (Artefatos + Experiência)       │
│  3. CRITÉRIOS ACEITE   (Verificáveis, sem "parece bom")│
│  4. VARIÁVEIS          (Controle, Observação, Contexto)│
└────────────────────────────────────────────────────────┘
```

### 2.1. Atividade
Descreve a intenção técnica de forma denso-específica:
- **O que precisa ser feito?** (Sem termos abstratos como "melhore" ou "crie algo rápido").
- **Onde se encaixa no projeto?** (Módulos, camadas, padrões, namespaces).
- **Como o resultado deve se parecer?** (Formato de dados, schemas Pydantic, status codes HTTP).
- **Quais as superfícies tocadas?** (Models, schemas, migrations, routers, service layer, tests).

### 2.2. Resultados Esperados
- **Artefatos Concretos**: Lista exata dos arquivos a criar/modificar (ex: `app/services/billing.py`, `tests/test_billing.py`, migration Alembic).
- **Experiência Esperada**: Estimativa deliberada de iterações (ex: 1 a 2 interações), sessões (ex: 1 sessão limpa), e grau de intervenção (ajustes cosméticos vs refatoração).

### 2.3. Critérios de Aceite
Critérios booleanos e verificáveis por humanos e ferramentas automatizadas:
- *Código*: "Executa `ruff check` e `mypy` sem erros ou warnings", "Segue injeção de dependência via FastAPI", "Responde status code 400 em caso de payload inconsistente".
- *Testes*: "Cobre happy path, payload vazio e chave duplicada com `pytest`", "Mocks aplicados estritamente na borda I/O (`unittest.mock` / `pytest-mock`)".
- *Processo*: "Resolvido em no máximo 3 interações", "Causa-raiz identificada antes de qualquer patch".

### 2.4. Variáveis
Inspiradas na engenharia de software empírica:
1. **Variáveis de Controle (Você decide antes)**:
   - Modelo (ex: `Claude 3.7 Sonnet` ou `Claude 3.5 Sonnet`).
   - `CLAUDE.md` presente e atualizado.
   - Modo de permissão (`auto-accept edits` para código rápido ou `plan mode` para tarefas críticas).
   - Sessão (limpa com `/clear` ou contínua).
2. **Variáveis de Observação (O que você monitora)**:
   - Uso da janela de contexto (`/context` em % e tokens).
   - Número de interações necessárias.
   - Subagentes acionados (`Task` para varredura sem poluir contexto principal).
   - Ocorrência de compactação automática.
3. **Variáveis de Contexto (Circunstâncias do ambiente)**:
   - Tipo de tarefa (Feature, Debugging, Refatoração, Testes).
   - Complexidade da tarefa (Baixa, Média, Alta).
   - Domínio técnico do desenvolvedor sobre aquele código.

---

## 3. Adaptação do Método para o Ecossistema Python

Enquanto o livro original utilizou .NET 9 (C#, ASP.NET Core, EF Core, MediatR, FluentValidation, NUnit), os princípios aplicam-se com precisão cirúrgica ao ecossistema Python:

| Conceito / Padrão (.NET no livro) | Equivalente no Ecossistema Python Moderno |
| :--- | :--- |
| **CLI & Runtime** | `python 3.12+`, `uv` / `poetry` / `venv` |
| **Framework Web** | `FastAPI`, `Litestar`, `Flask`, `Django / DRF` |
| **Validação de Entrada & DTOs** | `Pydantic v2` (`BaseModel`, schemas de request/response) |
| **Acesso a Dados & ORM** | `SQLAlchemy 2.0` (async/sync), `SQLModel`, `Tortoise ORM` |
| **Migrations de Banco** | `Alembic` (`alembic revision --autogenerate`, `alembic upgrade head`) |
| **Testes Automatizados** | `pytest`, `pytest-asyncio`, `pytest-cov`, `httpx.AsyncClient` |
| **Asserções & Fixtures** | Fixtures nativas do `pytest`, plugins como `dirty-equals` |
| **Mocking & Isolamento** | `pytest-mock` (`mocker`), `unittest.mock.AsyncMock` |
| **Linting & Formatação** | `ruff check`, `ruff format`, `black`, `isort` |
| **Análise Estática de Tipos** | `mypy --strict`, `pyright` |
| **CQRS / Camadas** | Arquitetura Hexagonal / Clean Architecture (`domain/`, `application/services/`, `infrastructure/`, `adapters/api/`) |

---

## 4. Os 4 Ciclos Operacionais em Python

### Ciclo 1: Implementação de Nova Feature
1. **Mapeamento de Superfícies**: Listar todas as camadas antes de digitar o prompt:
   - Schema Pydantic (`app/schemas/...`)
   - Model SQLAlchemy (`app/models/...`)
   - Migration Alembic (`alembic/versions/...`)
   - Caso de Uso / Service (`app/services/...`)
   - Rota / Endpoint FastAPI (`app/api/v1/routers/...`)
   - Teste unitário e de integração (`tests/test_...`)
2. **Execução Controlada**: Prompt conciso e direto ancorado no `CLAUDE.md`.
3. **Checklist de Aceite**: Validar schemas, status codes (200, 201, 404, 422), migrations reversíveis e tipagem sem `Any`.

### Ciclo 2: Debugging Estruturado (6 Passos)
O erro mais grave em IA é instruir "tem um bug, conserte". Isso gera remendos frágeis (`try/except` vazio, `if obj is None: return None`) que silenciam o sintoma sem eliminar a causa.

```
┌─────────┐     ┌──────────┐     ┌────────────┐
│ SINTOMA │ ──> │ HIPÓTESE │ ──> │DIAGNÓSTICO │
└─────────┘     └──────────┘     └────────────┘
                                        │
┌───────────┐     ┌────────────┐        ▼
│ PREVENÇÃO │ <── │ VALIDAÇÃO  │ <── ┌──────────┐
│(Regressão)│     │(Causa-Raiz)│     │ CORREÇÃO │
└───────────┘     └────────────┘     └──────────┘
```

1. **Sintoma**: Descreva a discrepância observada (ex: "Ao enviar payload X, o endpoint retorna 500 com `KeyError`").
2. **Hipótese**: Sugira o provável foco de investigação, sem impor solução cega.
3. **Diagnóstico**: O agente inspeciona o código e valida a hipótese.
4. **Correção**: Implementação limpa da causa-raiz (ex: validação no schema Pydantic, e não no banco).
5. **Validação**: Verificação objetiva de que a causa foi eliminada.
6. **Prevenção (Mandatório)**: **Teste de regressão** criado em `tests/` que falha antes da correção e passa com a correção.

### Ciclo 3: Refatoração Segura
Em refatoração, o código muda, mas **o comportamento observável deve ser idêntico**.
1. **Baseline Obrigatório**: Rodar `pytest` e linters **antes** de alterar qualquer caractere. Se houver testes falhando, não refatore antes de consertá-los.
2. **Critério Central de Aceite**: "Todos os testes existentes continuam passando sem modificação".
3. **Varredura com Subagentes**: Usar subagentes para ler múltiplos arquivos de uma só vez, devolvendo apenas a lista de pontos a refatorar, evitando inflar o contexto principal.
4. **Verificação de Completude**: Garantir que 100% dos locais com código duplicado ou padrão legado foram atualizados.

### Ciclo 4: Quando o Experimento Falha (Falha como Dado)
Taxonomia de falhas de acordo com o método Daniel Portugal:
- **Falha de Execução**: O código gerado não roda, quebra imports ou falha no linter. (Causa: prompt vago ou contexto esgotado).
- **Falha de Critérios**: O código atende à letra do prompt, mas o prompt esqueceu requisitos fundamentais (ex: criou endpoint de escrita mas esqueceu de expor o campo no DTO de leitura).
- **Falha Silenciosa**: Testes passam, tudo parece correto, mas há um bug de negócio não coberto descoberto apenas em PR ou staging.

> **Ação Imediata após a Falha**:
> Não tente apenas "pedir de novo com mais carinho". Pergunte: *"Qual critério ou decisão negativa faltava no meu modelo ou no meu CLAUDE.md para impedir esse erro?"* Adicione a linha correspondente no `CLAUDE.md`.

---

## 5. Anatomia e Gestão do `CLAUDE.md` em Python

O arquivo `CLAUDE.md` é a **memória persistente do projeto**. Ele deve ser:
- **Denso em especificidade**: Convenções reais do projeto.
- **Leve em generalidades**: Não ensine o que é Python ou como funciona o `for`. O modelo já sabe.
- **Rico em Decisões Negativas**: Regras do que **NÃO** fazer economizam horas de alucinações (ex: "Não usar `datetime.utcnow()` depreciado; usar `datetime.now(timezone.utc)`").

### Sinais de Inchaço do `CLAUDE.md`
- Ultrapassou 150-200 linhas.
- Mais de 10% da janela de contexto já está ocupada logo no início da sessão.
- Existem seções que nunca são consultadas pelas tarefas do dia a dia.
- **Solução**: Modularizar via subdiretórios (`app/api/CLAUDE.md`, `tests/CLAUDE.md`) ou extrair referências com `@import`.

---

## 6. Adoção em Equipe, Shift-Left e o Playbook

1. **`CLAUDE.md` Versionado no Git**: Trate o `CLAUDE.md` como código. Qualquer aprendizado de um membro do time vira commit no repositório.
2. **Shift-Left da Revisão**: O Tech Lead ou colega revisa o arquivo de **Experimento antes** de ele ser executado no Claude Code. Pegar uma lacuna de critério em 5 minutos antes da execução evita um ciclo inteiro de retrabalho em Pull Request.
3. **Diário de Experimentos (`experiments/` e `EXPERIMENTS.md`)**:
   - Salvar o histórico de experimentos como artefatos versionados.
   - Fornece métricas reais para sprint planning: quantas sessões tarefas similares consumiram, percentual médio de janela de contexto e armadilhas recorrentes.
