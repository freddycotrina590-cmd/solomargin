<#
.SYNOPSIS
    Registra una tarea semanal gratuita en el Programador de Tareas de Windows
    para ejecutar el ciclo completo de los 5 agentes de SoloMargin.
#>
$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$Orchestrator = Join-Path $ProjectRoot "orchestrator.py"

if (-not (Test-Path $PythonExe)) {
    throw "No se encontro $PythonExe. Crea primero el entorno virtual .venv."
}

$Action = New-ScheduledTaskAction `
    -Execute $PythonExe `
    -Argument "`"$Orchestrator`" --mode full" `
    -WorkingDirectory $ProjectRoot

$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At 9:00AM
$TaskName = "SoloMargin-Weekly-Agent-Cycle"

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $Action `
    -Trigger $Trigger `
    -Description "Ejecuta semanalmente los 5 agentes de SoloMargin (Research, Build, SEO, QA, Treasury)." `
    -Force

Write-Host "Tarea programada '$TaskName' registrada correctamente."
