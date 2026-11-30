# Script de Instalação e Inicialização do Método Empírico (PowerShell)
param (
    [switch]$Global,
    [string]$Target = "",
    [string]$Framework = "fastapi",
    [switch]$Help
)

if ($Help) {
    Write-Host "Uso:"
    Write-Host "  .\install.ps1 -Global                      Instala skills globalmente em ~/.claude/skills"
    Write-Host "  .\install.ps1 -Target 'C:\MeuProjeto'      Inicializa o método em outro projeto"
    Write-Host "  .\install.ps1                              Modo interativo com menu"
    exit 0
}

$scriptPath = Join-Path $PSScriptRoot "setup_empirico.py"

if ($Global) {
    python $scriptPath --global
} elseif ($Target -ne "") {
    python $scriptPath --target "$Target" --framework "$Framework"
} else {
    python $scriptPath --interactive
}
