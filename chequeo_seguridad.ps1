# --- Script: chequeo_seguridad.ps1 ---
# Ejecutar como Administrador

$report = "C:\Users\Public\chequeo_seguridad.txt"
"--- Informe rápido de seguridad - $(Get-Date) ---`n" | Out-File $report

# Estado general de Windows Defender
"Estado general de Windows Defender:" | Out-File $report -Append
Get-MpComputerStatus | Select-Object AMServiceEnabled, AntispywareEnabled, AntivirusEnabled, RealTimeProtectionEnabled, AMRunningScan, QuickScanAge, FullScanAge, NISEnabled | Tee-Object -FilePath $report

# Procesos activos de Windows Defender
"`nProcesos MsMpEng (Defender):" | Out-File $report -Append
Get-Process -Name MsMpEng -ErrorAction SilentlyContinue | Select-Object Id, CPU, WS, Handles, StartTime | Tee-Object -FilePath $report -Append

# Preferencias de escaneo
"`nPreferencias de escaneo:" | Out-File $report -Append
Get-MpPreference | Select-Object ScanScheduleQuickScanTime, ScanScheduleDay, ScanScheduleTime, MAPSReporting, DisableRealtimeMonitoring | Tee-Object -FilePath $report -Append

# Tareas programadas de Windows Defender
"`nTareas programadas de Defender:" | Out-File $report -Append
Get-ScheduledTask -TaskPath '\Microsoft\Windows\Windows Defender\' | Select-Object TaskName, State, LastRunTime, NextRunTime | Tee-Object -FilePath $report -Append

# Archivos temporales MAS_*.cmd (si existieran)
"`nBuscar archivos temporales MAS_*.cmd (si existieran):" | Out-File $report -Append
Get-ChildItem -Path $env:TEMP -Filter 'MAS_*.cmd' -Recurse -ErrorAction SilentlyContinue | Select-Object FullName, LastWriteTime | Tee-Object -FilePath $report -Append
Get-ChildItem -Path "$env:SystemRoot\Temp" -Filter 'MAS_*.cmd' -Recurse -ErrorAction SilentlyContinue | Select-Object FullName, LastWriteTime | Tee-Object -FilePath $report -Append

# Eventos recientes (System y Application últimos 24h)
"`nEventos recientes (System & Application, últimas 24h, top 50):" | Out-File $report -Append
Get-WinEvent -FilterHashtable @{LogName=@('System','Application'); StartTime=(Get-Date).AddDays(-1)} -MaxEvents 50 | Select-Object TimeCreated, ProviderName, Id, LevelDisplayName, Message | Tee-Object -FilePath $report -Append

"`n--- Fin del informe ---`n" | Out-File $report -Append

Write-Host "Informe generado en $report"
