# CLAUDE.md - [Nome do Projeto Python] (Geral / CLI / Lib)

> **Instruções operacionais para agentes de programação (Claude Code) neste repositório.**

---

## 1. Visão Geral da Arquitetura
- `src/` ou `[pacote]/`: Código-fonte principal da aplicação ou biblioteca.
- `src/cli/`: Comandos e interfaces de linha de comando (ex: Typer, Click, argparse).
- `src/core/`: Configurações, constantes e utilitários transversais.
- `tests/`: Suíte de testes automatizados com `pytest`.

---

## 2. Decisões Negativas (O que NÃO fazer)
1. ❌ **Nunca usar funções sem anotações de tipo completas**.
2. ❌ **Nunca usar caminhos de arquivo como strings puras**: Utilize `pathlib.Path`.
3. ❌ **Nunca deixar variáveis não utilizadas ou imports mortos**: Verifique com `ruff`.
4. ❌ **Nunca usar dependências externas pesadas quando a biblioteca padrão do Python resolve o problema**.
5. ❌ **Nunca criar efeitos colaterais ao importar módulos** (código executável fora de blocos `if __name__ == '__main__':` ou funções).

---

## 3. Comandos de Verificação Rápida
```bash
ruff check .
ruff format --check .
mypy src tests
pytest -v
```
