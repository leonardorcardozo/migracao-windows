# Instala as ferramentas e copia skills e agentes para o Claude no Windows.
# Rode no PowerShell, dentro da pasta deste repositório:  .\instalar-windows.ps1
$ErrorActionPreference = "Stop"

Write-Host "1/4 Instalando ferramentas (Git, Node, Python, ffmpeg)..."
winget install --id Git.Git -e --accept-source-agreements
winget install --id OpenJS.NodeJS.LTS -e
winget install --id Python.Python.3.13 -e
winget install --id Gyan.FFmpeg -e

Write-Host "2/4 Copiando skills e agentes para $env:USERPROFILE\.claude ..."
$dest = Join-Path $env:USERPROFILE ".claude"
New-Item -ItemType Directory -Force -Path "$dest\skills", "$dest\agents" | Out-Null
Copy-Item -Recurse -Force ".\claude\skills\*" "$dest\skills\"
Copy-Item -Force ".\claude\agents\*" "$dest\agents\"

Write-Host "3/4 Instalando dependências dos projetos..."
Push-Location ".\projetos\vs"; npm install; Pop-Location
Push-Location ".\projetos\agencia-sites\templates\angular-base"; npm install; Pop-Location

Write-Host "4/4 Pronto. Feche e abra o terminal para as ferramentas novas valerem."
