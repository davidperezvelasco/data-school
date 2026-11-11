#!/usr/bin/env pwsh
# Empaqueta el código de un proyecto en <slug>-codigo.zip para poder descargarlo desde la ficha.
#
# Uso:
#   powershell tools/empaquetar-codigo.ps1 -Proyecto p66-homelab-docker
#   powershell tools/empaquetar-codigo.ps1 -Todos
param(
  [string]$Proyecto = '',
  [switch]$Todos
)

$ErrorActionPreference = 'Stop'
$raiz = Split-Path -Parent $PSScriptRoot
$proyectos = Join-Path $raiz 'proyectos'

function Empaquetar([string]$slug) {
  $carpeta = Join-Path $proyectos $slug
  $codigo = Join-Path $carpeta 'codigo'
  if (-not (Test-Path $codigo)) { throw "No existe $codigo" }

  $zip = Join-Path $carpeta "$slug-codigo.zip"
  if (Test-Path $zip) { Remove-Item $zip -Force }

  # Contenido de codigo/ en la raíz del ZIP, sin incluir la carpeta contenedora.
  # Se excluye lo que no debe viajar: secretos, resultados generados y cachés.
  $temporal = Join-Path $env:TEMP ("empaquetar-" + [guid]::NewGuid().ToString('N'))
  New-Item -ItemType Directory -Path $temporal | Out-Null
  try {
    Copy-Item -Path (Join-Path $codigo '*') -Destination $temporal -Recurse -Force
    $excluir = @('.env', 'copias', '__pycache__', '.pytest_cache', 'lakehouse', '.lakehouse', 'node_modules')
    foreach ($nombre in $excluir) {
      Get-ChildItem $temporal -Recurse -Force -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -eq $nombre } |
        Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    }
    Get-ChildItem $temporal -Recurse -Force -File -ErrorAction SilentlyContinue |
      Where-Object { $_.Name -match '\.(pyc|pyo|db|duckdb|sqlite3|log)$' } |
      Remove-Item -Force -ErrorAction SilentlyContinue
    # El ZIP se lee fuera del repositorio: los enlaces del README a la ficha o a los conceptos se
    # convierten en su texto para que no queden enlaces muertos dentro del paquete.
    node (Join-Path $raiz 'tools\preparar-readme-zip.mjs') $temporal | Out-Null
    Compress-Archive -Path (Join-Path $temporal '*') -DestinationPath $zip -CompressionLevel Optimal
  } finally {
    Remove-Item $temporal -Recurse -Force -ErrorAction SilentlyContinue
  }

  $kb = [math]::Round((Get-Item $zip).Length / 1kb, 1)
  $ficheros = (Get-ChildItem $codigo -Recurse -File).Count
  Write-Output ("OK  {0}  {1} KB  {2} ficheros" -f (Split-Path -Leaf $zip), $kb, $ficheros)
}

if ($Todos) {
  Get-ChildItem $proyectos -Directory |
    Where-Object { Test-Path (Join-Path $_.FullName 'codigo') } |
    ForEach-Object { Empaquetar $_.Name }
} elseif ($Proyecto) {
  Empaquetar $Proyecto
} else {
  throw 'Indica -Proyecto <slug> o -Todos.'
}
