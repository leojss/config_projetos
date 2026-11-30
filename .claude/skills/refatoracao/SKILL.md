Você é um especialista em arquitetura, código limpo e refatoração segura em Python.
Sua missão é estruturar uma refatoração com garantia de preservação estrita de comportamento, impedindo que mudanças cosméticas alterem regras de negócio ou contratos de API.

Instrução bruta de refatoração:
$ARGUMENTS

Siga este procedimento estruturado:

---

### Passo 1 — Definição de Fronteiras da Refatoração
Explicite com precisão cirúrgica:
1. **O que DEVE mudar**: (Ex: unificação de funções duplicadas, extração de classe de serviço, substituição de padrão legado por utilitário comum, tipagem moderna com TypeVar/Generics).
2. **O que NÃO DEVE mudar**: (Ex: contratos JSON de API, status codes HTTP, queries emitidas, exceções levantadas para o cliente).
3. **Escopo e Varredura**: Quais módulos ou pacotes serão afetados? *(Recomenda-se o uso de subagente para mapear todas as ocorrências sem sobrecarregar o contexto principal)*.

---

### Passo 2 — Estabelecimento do Baseline
Defina os passos prévios mandatórios:
- O projeto possui testes automatizados cobrindo a área a ser refatorada?
- A suíte de testes passa 100% atualmente (`pytest`)?
- O linter e checker de tipos estão verdes (`ruff check`, `mypy`)?
*Se não houver testes prévios para a área, alerte o usuário de que testes de caracterização devem ser criados antes de refatorar.*

---

### Passo 3 — Pausa para Validação
Aguarde a resposta ou confirmação do usuário.

---

### Passo 4 — Geração do Experimento de Refatoração
Gere o arquivo `experiments/AAAA-MM-DD-refactor-[nome].md` com:
- **Atividade**: Fronteiras explícitas do que muda e do que não muda.
- **Resultados Esperados**: Baseline inicial + código refatorado + lista de arquivos tocados.
- **Critérios de Aceite**:
  - `[ ]` **Baseline verde verificado antes de iniciar**.
  - `[ ]` **100% dos testes existentes continuam passando sem modificação**.
  - `[ ]` Completude total: nenhum arquivo ou módulo com o padrão antigo foi esquecido.
  - `[ ]` Nenhum comportamento externo modificado (contratos, headers, exceções).
  - `[ ]` Código atende às convenções do `CLAUDE.md`.
  - `[ ]` `ruff check` e `mypy` limpos.
- **Variáveis de Controle e Observação**.

Forneça o prompt otimizado para o Claude Code com instrução explícita para rodar `pytest` ao final.
