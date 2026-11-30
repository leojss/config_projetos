#!/usr/bin/env bash
# Script de Instalação e Inicialização do Método Empírico (Bash / Linux / macOS)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$SCRIPT_DIR/setup_empirico.py" "$@"
