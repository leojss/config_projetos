# Método Empírico com Claude Code para Python 🐍⚡

> **Kit Profissional de Engenharia com Agentes de IA baseado na obra *"Claude Code com Método: Como tirar melhor proveito de agentes de programação em .NET"* de Daniel Portugal (Casa do Código, 2026), adaptado integralmente para o ecossistema Python.**

---

## 🎯 O Que É Este Projeto?

Este repositório fornece uma **metodologia formal, documentação completa e uma família de skills prontas para Claude Code** voltadas ao desenvolvimento de software profissional em **Python** (FastAPI, SQLAlchemy, Pydantic, Alembic, Django, pytest, ruff, mypy).

O método substitui o *vibe coding* (interações caóticas e improvisadas que geram código com bugs e esgotam o contexto do agente) por um **processo empírico estruturado**, onde cada tarefa é tratada como um **experimento reprodutível, mensurável e com critérios de aceite explícitos**.

> *"O gargalo nunca foi a ferramenta; foi sempre a especificação."* — Daniel Portugal

---

## 📂 Estrutura do Repositório

```text
├── PLAYBOOK_METODO_EMPIRICO_PYTHON.md  # O Guia Definitivo: metodologia, fundamentos e arquitetura
├── README.md                           # Este manual de introdução e instalação rápida
│
├── .claude/                            # Configurações do Claude Code
│   └── skills/                         # Família de Skills Executáveis no Terminal
│       ├── experimento/SKILL.md        # /experimento: Transforma pedidos brutos em experimentos formais
│       ├── feature/SKILL.md            # /feature: Estrutura novas features mapeando todas as 6 superfícies
│       ├── debug/SKILL.md              # /debug: Ciclo de 6 passos (sintoma -> causa-raiz -> teste regressão)
│       ├── refatoracao/SKILL.md        # /refatoracao: Refatoração segura com baseline e testes intactos
│       ├── testes/SKILL.md             # /testes: Matriz de testes (happy path, edge cases) anti-viés
│       ├── revisao-experimento/SKILL.md# /revisao-experimento: Shift-left e auditoria prévia do experimento
│       └── security-audit/             # /security-audit: Revisão e auditoria completa de segurança e vulnerabilidades
│
└── templates/                          # Templates de Documentação e Governança
    ├── CLAUDE_PYTHON_TEMPLATE.md       # Modelo de CLAUDE.md para repositórios Python
    ├── EXPERIMENTO_TEMPLATE.md         # Template do artefato individual (experiments/AAAA-MM-DD-*.md)
    └── EXPERIMENTS_LOG_TEMPLATE.md     # Template do diário de bordo coletivo (EXPERIMENTS.md)
```

---

## 🚀 Como Instalar e Usar as Skills

O Claude Code carrega automaticamente as skills customizadas localizadas no diretório do projeto ou na pasta global do usuário.

### Opção 1: Uso Local (Recomendado para Times e Projetos Específicos)
As skills já estão na pasta `.claude/skills/` deste repositório. Ao abrir o Claude Code dentro desta pasta:
```bash
claude
```
O Claude Code já terá acesso imediato aos comandos `/experimento`, `/feature`, `/debug`, `/refatoracao`, `/testes`, `/revisao-experimento` e `/security-audit`.

### Opção 2: Uso Global (Disponível em Qualquer Projeto na sua Máquina)
Para ter essas skills disponíveis em **qualquer terminal e projeto Python da sua máquina**, copie a pasta de skills para o seu diretório home de configuração:

**No Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse -Force ".claude\skills\*" "$HOME\.claude\skills\"
```

**No Linux / macOS:**
```bash
mkdir -p ~/.claude/skills
cp -r .claude/skills/* ~/.claude/skills/
```

---

## 💡 Exemplos Práticos de Uso no Dia a Dia

### 1. Criando uma Nova Feature com o `/feature`
Em vez de digitar *"Cria um endpoint de pagamento"*, invoque:
```text
/feature Quero adicionar pagamento PIX com confirmação webhook e retorno do QRCode em SVG
```
**O que acontece:**
1. O agente analisa o pedido nas 6 superfícies Python (Model, Migration, Schema Pydantic in/out, Service, Router e Pytest).
2. Aponta lacunas (ex: tempo de expiração do QRCode, idempotência do webhook).
3. Aguarda sua resposta.
4. Gera o arquivo `experiments/2026-03-XX-feature-pagamento-pix.md` pronto para execução segura.

---

### 2. Investigando Defeitos com o `/debug`
Em vez de digitar *"O endpoint de checkout tá dando erro 500"*, invoque:
```text
/debug O endpoint POST /checkout retorna 500 com IntegrityError quando dois usuários compram o último item ao mesmo tempo
```
**O que acontece:**
1. O agente formaliza o Sintoma e a Hipótese (concorrência no estoque / race condition).
2. Estabelece a exigência de teste de regressão antes de qualquer patch.
3. Exige que a correção trate a causa-raiz (lock otimista/pessimista com `with_for_update()`) e não mascare o erro.

---

### 3. Refatorando Código sem Quebrar Produção com o `/refatoracao`
```text
/refatoracao Quero unificar as validações de CPF e CNPJ espalhadas pelos services em um validator customizado do Pydantic
```
**O que acontece:**
1. O agente exige a execução do **baseline verde** (`pytest` deve passar 100% antes de mexer).
2. Usa subagentes para varrer o projeto sem estourar sua janela de contexto.
3. Adiciona como critério de aceite central: *100% dos testes existentes continuam passando sem modificação*.

---

### 4. Criando Testes Anti-Viés com o `/testes`
```text
/testes Crie testes para o service de cálculo de frete em app/services/shipping.py
```
**O que acontece:**
1. O agente solicita uma sessão limpa com `/clear` para não ser contaminado pelo histórico.
2. Monta uma matriz cobrindo Happy Path, CEPs inválidos, dimensões negativas, timeout na API dos Correios e tabela de frete vazia.

---

### 5. Revisando o Experimento Antes de Rodar (Shift-Left) com o `/revisao-experimento`
```text
/revisao-experimento experiments/2026-03-05-feature-pagamento-pix.md
```
**O que acontece:**
O agente atua como Tech Lead: audita se você esqueceu algum campo de leitura, se há risco de performance ou se os critérios de aceite estão realmente verificáveis.

---

## 📜 Os 10 Mandamentos do Método Empírico em Python

1. **Nunca inicie uma tarefa sem atividade e critérios de aceite escritos.**
2. **Separe tarefas distintas em sessões distintas com `/clear`.**
3. **Mantenha um `CLAUDE.md` vivo, conciso e versionado no Git.**
4. **Inclua decisões negativas no `CLAUDE.md`** (*o que NÃO fazer vale ouro*).
5. **Nunca faça refatoração sem rodar a suíte de testes antes como baseline.**
6. **Em refatoração, o critério supremo é: nenhum comportamento observável muda.**
7. **Em debugging, nunca aceite remendos: teste de regressão é obrigatório.**
8. **Ao adicionar campos em entidades, atualize leitura e escrita simultaneamente.**
9. **Trate falhas como dados: toda falha silenciosa deve gerar uma atualização no `CLAUDE.md`.**
10. **Revisar o experimento antes da execução custa 5 minutos; consertar o código errado no PR custa horas.**
