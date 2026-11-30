# Experimento: [Nome Conciso da Tarefa]
**Data**: [AAAA-MM-DD]  
**Autor**: [Nome do Desenvolvedor]  
**Branch / Commit Base**: [main / hash]  

---

## 1. Atividade
*Descrição detalhada do que precisa ser feito, onde no projeto se encaixa e como o resultado deve se comportar.*

**O que fazer**:  
[Descrever a tarefa específica]

**Onde se encaixa**:  
[Camadas, diretórios e módulos afetados]

**Como deve se comportar**:  
[Regras de negócio, contratos de entrada/saída, status codes HTTP]

**Superfícies afetadas**:  
- [ ] Models / Banco de Dados
- [ ] Migrations
- [ ] Schemas Pydantic (Request / Response)
- [ ] Services / Regras de negócio
- [ ] Routers / Endpoints
- [ ] Testes Automatizados

---

## 2. Resultados Esperados

### Artefatos Concretos
- `app/...`: [Descrição do arquivo a criar/alterar]
- `tests/...`: [Descrição do teste a criar/alterar]

### Experiência Esperada
- **Número de Interações Estimado**: [Ex: 1 a 2 interações]
- **Número de Sessões**: [Ex: 1 sessão limpa]
- **Grau de Intervenção**: [Baixo (apenas validação) | Médio | Alto]

---

## 3. Critérios de Aceite

### Para o Código
- [ ] Executa `ruff check .` e `ruff format --check .` sem erros
- [ ] Executa `mypy app` sem erros de tipagem
- [ ] [Critério específico de negócio 1]
- [ ] [Critério específico de negócio 2]

### Para os Testes
- [ ] Todos os testes passam com `pytest -v`
- [ ] Cobre Happy Path
- [ ] Cobre Edge Cases e Entradas Inválidas
- [ ] Teste de Regressão obrigatório (se for bug)

### Para o Processo
- [ ] Resolvido em no máximo [N] interações
- [ ] Sem necessidade de refatoração estrutural pós-entrega

---

## 4. Variáveis

### Variáveis de Controle (Fixadas Antes da Execução)
| Variável | Valor Definido |
| :--- | :--- |
| **Modelo Utilizado** | [Claude 3.7 Sonnet / Claude 3.5 Sonnet / Opus] |
| **CLAUDE.md** | [Presente e atualizado / Ausente] |
| **Modo de Permissão** | [Auto-accept edits / Default / Plan mode] |
| **Sessão** | [Nova e limpa (`/clear`) / Continuação] |

### Variáveis de Contexto
| Variável | Valor Observado |
| :--- | :--- |
| **Tipo de Tarefa** | [Feature / Debugging / Refatoração / Testes] |
| **Complexidade** | [Baixa / Média / Alta] |
| **Domínio da Tecnologia** | [Alto / Médio / Aprendendo] |

---

## 5. Resultados Observados (Preencher Após a Execução)

### Tabela de Observação
| Métrica | Valor Real Observado |
| :--- | :--- |
| **% da Janela de Contexto Utilizada** | [Ex: 24%] |
| **Número Real de Interações** | [Ex: 2] |
| **Ferramentas Acionadas pelo Agente** | [Read, Edit, Bash, Task, etc.] |
| **Compactações Automáticas Ocorridas** | [Nenhuma / 1 / 2] |
| **Resultado dos Critérios de Aceite** | [X de Y critérios atendidos] |

### Diagnóstico de Desvios (se houver)
- **Houve falha de execução, de critérios ou silenciosa?**  
  [Explicar se houve discrepâncias]
- **O que foi aprendido com esse experimento?**  
  [Lição técnica aprendida]
- **O `CLAUDE.md` precisou ser atualizado?**  
  [Sim (qual linha foi adicionada?) / Não]
