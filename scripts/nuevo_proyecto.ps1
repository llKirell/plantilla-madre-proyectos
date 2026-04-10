param(
    [Parameter(Mandatory = $true)]
    [string]$NombreProyecto
)

$baseDir = Split-Path -Parent $PSScriptRoot
$origen = Join-Path $baseDir "src\\app_template"
$destino = Join-Path $baseDir "src\\$NombreProyecto"

if (Test-Path $destino) {
    throw "Ya existe la carpeta destino: $destino"
}

Copy-Item -Path $origen -Destination $destino -Recurse
Write-Host "Proyecto base creado en: $destino"
Write-Host "Recuerda ajustar pyproject.toml, README.md y las importaciones."
