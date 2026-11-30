# Guia de Portabilidade: Adotando o Método Empírico em Qualquer Projeto Python

> Este guia ensina como exportar, implantar e escalar o **Método Empírico com Claude Code** em qualquer repositório Python novo ou existente.

---

## 🧭 Visão Geral dos 3 Modos de Adoção

```
                             ONDE VOCÊ QUER USAR?
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        ▼                              ▼                              ▼
  Modo 1: Máquina Local          Modo 2: Projeto Novo          Modo 3: Projeto Existente
  (Global em ~/.claude)          (Greenfield)                  (Brownfield / Legado)
  Disponível em qualquer         Gera CLAUDE.md do zero,       Faz onboarding assistido,
  terminal com 1 comando         pasta experiments/ e          cria baseline de testes e
                                 templates prontos             migra aos poucos
```

---

## 🛠️ 1. Instalação e Inicialização Automática

O repositório inclui a ferramenta universal `setup_empirico.py` e atalhos executáveis (`install.ps1`, `install.bat`, `install.sh`).

### A) Instalação Global (Recomendada para o seu computador)
Instala a família de skills diretamente no seu diretório de usuário (`~/.claude/skills/`).  
Assim, em **qualquer pasta** onde você abrir o Claude Code (`claude`), você terá acesso aos comandos `/experimento`, `/feature`, `/debug`, `/refatoracao`, `/testes` e `/revisao-experimento`.

```bash
# Via Python
python setup_empirico.py --global

# Ou via PowerShell no Windows
.\install.ps1 -Global
```

### B) Inicialização em Outro Projeto
Para preparar outro projeto com a estrutura completa (`CLAUDE.md`, pasta `experiments/`, `EXPERIMENTS.md` e skills locais no repositório):

```bash
# Exemplo 1: Projeto FastAPI
python setup_empirico.py --target "C:/meus_projetos/sistema_financeiro" --framework fastapi

# Exemplo 2: Projeto Django
python setup_empirico.py --target "C:/meus_projetos/portal_loja" --framework django

# Exemplo 3: Modo Interativo (Menu guiado)
python setup_empirico.py --interactive
```

---

## 🏗️ 2. Cenário A: Aplicando em um Projeto Novo (Greenfield)

Quando você for iniciar um projeto Python do zero:

1. **Rode o Bootstrap**:
   ```bash
   python setup_empirico.py --target . --framework fastapi --name "MeuNovoApp"
   ```
2. **Revise o `CLAUDE.md` gerado**:
   - Ajuste as pastas reais (ex: se usar `src/` em vez de `app/`).
   - Adicione regras do seu time na seção **Decisões Negativas** (ex: *"Proibido usar MongoDB, banco oficial é PostgreSQL"*).
3. **Commit Inicial**:
   ```bash
   git add CLAUDE.md EXPERIMENTS.md experiments/ .claude/
   git commit -m "chore: setup metodo empirico com claude code"
   ```
4. **Primeira Feature**:
   Abra o Claude Code e execute:
   ```text
   /feature Implementar cadastro de tenants com identificador slug único e status ativo
   ```

---

## 🔍 3. Cenário B: Aplicando em um Projeto Existente / Legado (Brownfield)

Em projetos legados, **o maior erro é tentar sair gerando código de imediato**. Siga a receita dos Capítulos 1, 6 e 7 do livro:

### Passo 1: Onboarding Assistido de 2 Minutos
Abra o Claude Code na raiz do projeto existente e execute o prompt clássico de onboarding:
```text
Analise este repositório e responda:
1. Qual é o padrão de arquitetura predominante?
2. Onde residem as regras de negócio e onde residem as rotas/APIs?
3. Qual ORM e banco de dados são utilizados?
4. Como o projeto gerencia migrations e configurações?
5. Quais linters e frameworks de teste estão configurados?
6. Quais são os comandos para rodar os testes localmente?
```

### Passo 2: Gere o Primeiro `CLAUDE.md` Baseado na Realidade
Peça ao Claude Code:
```text
Com base na análise do repositório, me ajude a gerar um CLAUDE.md inicial com:
- Arquitetura real do projeto e mapeamento de pastas
- Stack técnica e comandos de teste/lint
- 3 principais decisões negativas observadas no código
```
Revise manualmente o arquivo gerado para adicionar convenções que não estavam escritas no código.

### Passo 3: Estabeleça o Baseline Antes de Qualquer Refatoração
Antes de mexer em qualquer funcionalidade legada:
```bash
pytest
```
Se houver testes quebrando, documente-os no seu experimento. **Nunca inicie uma refatoração assistida por IA sem um baseline verde ou conhecido.**

---

## 👥 4. Cenário C: Adoção em Equipe e Governança

Para transformar o método individual em um **ativo coletivo do time** (Capítulos 10 e 11):

1. **Versionamento Central**:
   - O `CLAUDE.md` e a pasta `.claude/skills/` ficam commitados no repositório Git.
   - Qualquer novo membro da equipe que fizer `git clone` já herda todas as regras e comandos customizados.
2. **Revisão Prévia do Experimento (Shift-Left)**:
   - Para tarefas complexas ou refatorações de alto impacto, o desenvolvedor preenche o arquivo em `experiments/AAAA-MM-DD-tarefa.md` e pede para um colega revisar:
     ```text
     /revisao-experimento experiments/2026-03-10-migrar-auth.md
     ```
   - Uma conversa de 5 minutos antes da execução pega pontos cegos que levariam horas para consertar em code review.
3. **Diário de Experimentos (`EXPERIMENTS.md`)**:
   - Ao concluir uma tarefa, adicione uma entrada de 5 linhas no `EXPERIMENTS.md`.
   - Em pouco tempo, a equipe acumula uma base de dados real sobre quantas interações cada tipo de tarefa consome e quais partes do código costumam gerar falhas de critérios.

---

## 🧠 5. Como Criar Novas Skills Customizadas para a sua Empresa

Se sua empresa tiver processos próprios (ex: padrão de deploys, criação de workers Celery, consultas em APIs internas via MCP), basta criar uma nova subpasta em `.claude/skills/<nome-do-comando>/SKILL.md`:

```text
.claude/skills/worker-celery/SKILL.md
```

Conteúdo mínimo da nova skill:
```markdown
Você é um especialista em tarefas assíncronas com Celery e Redis neste projeto.
Instrução do usuário:
$ARGUMENTS

1. Verifique se o task está em `app/tasks/`.
2. Garanta que a task seja idempotente e use retry com backoff exponencial.
3. Crie o teste em `tests/test_tasks.py` usando celery em modo eager.
```
Agora, qualquer membro do time pode rodar `/worker-celery Nova task de envio de e-mails em lote` no terminal!
