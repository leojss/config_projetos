#!/usr/bin/env python3
"""
Setup do Método Empírico para Claude Code em Projetos Python.
Baseado no livro 'Claude Code com Método' de Daniel Portugal.

Uso:
    python setup_empirico.py --global
    python setup_empirico.py --target /caminho/do/projeto --framework fastapi
    python setup_empirico.py --interactive
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SKILLS_DIR = BASE_DIR / ".claude" / "skills"
TEMPLATES_DIR = BASE_DIR / "templates"


def get_global_claude_skills_dir() -> Path:
    """Retorna o diretório global de skills do Claude Code para o SO atual."""
    home = Path.home()
    return home / ".claude" / "skills"


def install_global_skills() -> None:
    """Instala a família de skills na pasta global do usuário."""
    target_dir = get_global_claude_skills_dir()
    print(f"\n📦 Instalando skills globalmente em: {target_dir}")

    if not SKILLS_DIR.exists():
        print(f"❌ Erro: Diretório de skills não encontrado em {SKILLS_DIR}")
        sys.exit(1)

    target_dir.mkdir(parents=True, exist_ok=True)

    skills_installed = []
    for skill_path in SKILLS_DIR.iterdir():
        if skill_path.is_dir():
            dest = target_dir / skill_path.name
            dest.mkdir(parents=True, exist_ok=True)
            skill_file = skill_path / "SKILL.md"
            if skill_file.exists():
                shutil.copy2(skill_file, dest / "SKILL.md")
                skills_installed.append(f"/{skill_path.name}")

    print("✅ Skills globais instaladas com sucesso!")
    print(f"👉 Comandos disponíveis em qualquer projeto: {', '.join(skills_installed)}")


def setup_project(
    target_path: Path,
    framework: str = "fastapi",
    include_local_skills: bool = True,
    project_name: str = None,
) -> None:
    """Inicializa a estrutura do método empírico em um projeto alvo."""
    target_path = target_path.resolve()
    print(f"\n🚀 Inicializando Método Empírico em: {target_path}")

    if not target_path.exists():
        target_path.mkdir(parents=True, exist_ok=True)

    proj_name = project_name or target_path.name

    # 1. Pasta experiments/
    exp_dir = target_path / "experiments"
    exp_dir.mkdir(parents=True, exist_ok=True)
    exp_readme = exp_dir / "README.md"
    if not exp_readme.exists():
        exp_readme.write_text(
            f"# Experimentos do Projeto {proj_name}\n\n"
            "Guarde aqui os arquivos individuais de cada experimento no formato:\n"
            "`AAAA-MM-DD-[slug-da-atividade].md`\n\n"
            "Exemplo:\n"
            "- `2026-03-01-adicionar-autenticacao-jwt.md`\n"
            "- `2026-03-05-debug-concorrencia-estoque.md`\n",
            encoding="utf-8",
        )
    print("  ✓ Pasta 'experiments/' configurada")

    # 2. EXPERIMENTS.md na raiz
    experiments_log = target_path / "EXPERIMENTS.md"
    if not experiments_log.exists():
        template_log = TEMPLATES_DIR / "EXPERIMENTS_LOG_TEMPLATE.md"
        if template_log.exists():
            content = template_log.read_text(encoding="utf-8")
            experiments_log.write_text(content, encoding="utf-8")
        else:
            experiments_log.write_text(
                f"# Diário de Experimentos - {proj_name}\n\n"
                "| Data | ID / Título | Tipo | Interações | % Contexto | Status |\n"
                "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
                encoding="utf-8",
            )
        print("  ✓ Arquivo 'EXPERIMENTS.md' criado na raiz")
    else:
        print("  ℹ 'EXPERIMENTS.md' já existe (mantido)")

    # 3. CLAUDE.md com base no framework
    claude_md = target_path / "CLAUDE.md"
    if not claude_md.exists():
        template_file = TEMPLATES_DIR / f"CLAUDE_{framework.upper()}_TEMPLATE.md"
        if not template_file.exists():
            template_file = TEMPLATES_DIR / "CLAUDE_PYTHON_TEMPLATE.md"

        if template_file.exists():
            content = template_file.read_text(encoding="utf-8")
            content = content.replace("[Nome do Projeto Python]", proj_name)
            claude_md.write_text(content, encoding="utf-8")
            print(f"  ✓ Arquivo 'CLAUDE.md' gerado (Template: {framework})")
        else:
            print("  ⚠️ Template de CLAUDE.md não encontrado, pulando criação.")
    else:
        print("  ℹ 'CLAUDE.md' já existe no projeto (mantido para evitar sobrescrita)")

    # 4. Skills locais no projeto (para versionamento no Git do time)
    if include_local_skills:
        local_skills_dir = target_path / ".claude" / "skills"
        local_skills_dir.mkdir(parents=True, exist_ok=True)
        if SKILLS_DIR.exists():
            for skill_path in SKILLS_DIR.iterdir():
                if skill_path.is_dir():
                    dest = local_skills_dir / skill_path.name
                    dest.mkdir(parents=True, exist_ok=True)
                    skill_file = skill_path / "SKILL.md"
                    if skill_file.exists():
                        shutil.copy2(skill_file, dest / "SKILL.md")
            print("  ✓ Skills do Claude Code copiadas para '.claude/skills/' (pronto para git commit)")

    print(f"\n🎉 Projeto '{proj_name}' configurado com sucesso com o Método Empírico!")
    print("\nPróximos passos:")
    print(f"  1. Acesse o projeto: cd \"{target_path}\"")
    print("  2. Ajuste convenções específicas no 'CLAUDE.md' se necessário")
    print("  3. Abra o Claude Code: claude")
    print("  4. Execute seu primeiro comando: /feature ou /experimento")


def interactive_mode() -> None:
    """Executa assistente interativo no terminal."""
    print("=" * 65)
    print("  MÉTODO EMPÍRICO COM CLAUDE CODE PARA PYTHON - INSTALADOR")
    print("=" * 65)
    print("1. Instalar skills globalmente na minha máquina (~/.claude/skills)")
    print("2. Inicializar o Método Empírico em um projeto novo ou existente")
    print("3. Fazer ambos (Instalar globalmente + Configurar um projeto)")
    print("4. Sair")

    opcao = input("\nEscolha uma opção (1-4): ").strip()

    if opcao in ("1", "3"):
        install_global_skills()

    if opcao in ("2", "3"):
        caminho_str = input("\nDigite o caminho do projeto alvo (ex: C:/projetos/meu_app ou .): ").strip()
        if not caminho_str:
            caminho_str = "."
        target_path = Path(caminho_str)

        print("\nQual o framework principal do projeto?")
        print("  [1] FastAPI (SQLAlchemy + Pydantic + Alembic)")
        print("  [2] Django (Django ORM + DRF)")
        print("  [3] Flask (SQLAlchemy + Marshmallow/Pydantic)")
        print("  [4] Python Geral / CLI / Data Science")
        fw_choice = input("Opção (1-4) [default: 1]: ").strip()

        fw_map = {"1": "fastapi", "2": "django", "3": "flask", "4": "geral"}
        framework = fw_map.get(fw_choice, "fastapi")

        skills_locais_str = input("Deseja incluir as skills locais em .claude/skills/ para commit no Git? (S/n): ").strip().lower()
        include_local = skills_locais_str != "n"

        nome_projeto = input(f"Nome do projeto [{target_path.name}]: ").strip() or target_path.name

        setup_project(
            target_path=target_path,
            framework=framework,
            include_local_skills=include_local,
            project_name=nome_projeto,
        )


def main():
    parser = argparse.ArgumentParser(
        description="Instalador e Bootstrap do Método Empírico para Projetos Python"
    )
    parser.add_argument("--global", dest="is_global", action="store_true", help="Instala skills globalmente em ~/.claude/skills")
    parser.add_argument("--target", type=str, help="Caminho do projeto a inicializar")
    parser.add_argument("--framework", type=str, choices=["fastapi", "django", "flask", "geral"], default="fastapi", help="Framework do projeto")
    parser.add_argument("--name", type=str, help="Nome do projeto")
    parser.add_argument("--no-local-skills", action="store_true", help="Não copiar skills para .claude/skills/ do projeto")
    parser.add_argument("--interactive", action="store_true", help="Modo interativo")

    args = parser.parse_args()

    if len(sys.argv) == 1 or args.interactive:
        interactive_mode()
        return

    if args.is_global:
        install_global_skills()

    if args.target:
        setup_project(
            target_path=Path(args.target),
            framework=args.framework,
            include_local_skills=not args.no_local_skills,
            project_name=args.name,
        )


if __name__ == "__main__":
    main()
