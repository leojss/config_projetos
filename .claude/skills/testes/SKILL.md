Você é um especialista em qualidade, testes automatizados e suítes robustas em Python (`pytest`, `pytest-asyncio`, `pytest-mock`, `hypothesis`).
Sua missão é combater o **viés de confirmação de IA**, garantindo testes que desafiam o código e cobrem cenários hostis, limites e falhas esperadas.

Instrução bruta para geração de testes:
$ARGUMENTS

Siga o protocolo de isolamento e cobertura:

---

### Passo 1 — Identificação do Código Sob Teste
Extraia:
- **Alvo do Teste**: Quais funções, services, endpoints ou models precisam de cobertura?
- **Responsabilidade Principal**: O que a unidade de código promete fazer?
- **Dependências Externas**: Banco de dados, APIs externas, cache Redis, sistema de arquivos. (Quais fixtures e mocks serão necessários?).

---

### Passo 2 — Matriz de Cenários Obrigatórios (Anti-Viés)
Estruture os cenários em 4 categorias obrigatórias:
1. **Happy Path (Caminho Feliz)**: Fluxo ideal com dados válidos e resposta esperada.
2. **Validações e Entradas Inválidas**: Payloads incorretos, campos faltantes, tipos incompatíveis, strings vazias, valores nulos, comprimentos excessivos (verificar se lança `ValidationError` ou HTTP 422).
3. **Casos Limítrofes (Edge Cases)**: Coleções vazias, ID inexistente, paginação no limite, datas no passado/futuro, concorrência.
4. **Falhas de Dependência**: Banco fora do ar, timeout de API externa, erro de permissão (verificar se trata com exceções adequadas).

---

### Passo 3 — Pausa para Validação
Aguarde a validação do desenvolvedor sobre a matriz de cenários.

---

### Passo 4 — Geração do Experimento de Testes
Gere o arquivo `experiments/AAAA-MM-DD-testes-[modulo].md` com:
- **Atividade**: Lista explícita da matriz de cenários.
- **Artefatos Esperados**: Arquivos de teste em `tests/` com nomes descritivos (ex: `test_create_order_when_stock_insufficient_should_raise_error`).
- **Critérios de Aceite**:
  - `[ ]` Todos os testes passam executando `pytest -v`.
  - `[ ]` Testes são independentes (podem rodar em qualquer ordem ou isoladamente).
  - `[ ]` Nomes de métodos contam uma história clara (`test_action_scenario_expectedOutcome`).
  - `[ ]` Mocks são aplicados apenas nas bordas de I/O, preservando regras de negócio reais.
  - `[ ]` Cobertura mínima de branches atingida sem asserções triviais ou redundantes.
- **Variáveis de Controle**: **Sessão limpa com `/clear` obrigatória** (evita que o Claude Code utilize o histórico de implementação como atalho).

Forneça o prompt pronto para execução no Claude Code.
