$deadline = (Get-Date).AddMinutes(35)
$dDir = "D:\HermesVideosPull\machine-room-renders"
$cDir = "C:\Users\jpana\Documents\HermesTools\autosocial\queue\the-machine-room\youtube\pending"
$flag = "C:\Users\jpana\Documents\HermesVault\50-YouTube\machine-room\work\SVB_DROP_FLAG.txt"
$log = "C:\Users\jpana\Documents\HermesVault\50-YouTube\machine-room\work\SVB_WATCH.log"
function Write-Log($m) { $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Add-Content $log $line; Write-Output $line }
Write-Log "WATCH_START"
while ((Get-Date) -lt $deadline) {
  $d = @(Get-ChildItem $dDir -EA SilentlyContinue | Where-Object { $_.Name -match 'SVB|svb|B2_SVB|mr-svb' -and $_.Extension -eq '.mp4' })
  $c = @(Get-ChildItem $cDir -EA SilentlyContinue -Filter *.mp4)
  $mimo = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" -EA SilentlyContinue | Where-Object { $_.CommandLine -match 'mimo' })
  Write-Log "poll D=$($d.Count) C=$($c.Count) MIMO=$($mimo.Count)"
  if ($d.Count -ge 1 -or $c.Count -ge 1) {
    foreach ($f in $d) {
      $dest = Join-Path $cDir $f.Name
      if (-not (Test-Path $dest)) { Copy-Item $f.FullName $dest -Force; Write-Log "STAGED $($f.FullName) -> $dest" }
      Get-ChildItem $dDir -EA SilentlyContinue | Where-Object { $_.BaseName -eq $f.BaseName -and $_.Extension -match 'txt|json|description' } | ForEach-Object {
        Copy-Item $_.FullName (Join-Path $cDir $_.Name) -Force
      }
    }
    $report = @()
    $report += "FOUND $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
    $d2 = @(Get-ChildItem $dDir -EA SilentlyContinue | Where-Object { $_.Name -match 'SVB|svb|B2_|mr-svb' })
    $c2 = @(Get-ChildItem $cDir -EA SilentlyContinue)
    foreach ($x in ($d2 + $c2)) { $report += "$($x.FullName)|$($x.Length)|$($x.LastWriteTime)" }
    $report | Set-Content $flag -Encoding utf8
    Write-Log "FLAG_WRITTEN $flag"
    Write-Output ($report -join "`n")
    exit 0
  }
  Start-Sleep -Seconds 45
}
Write-Log "TIMEOUT_EMPTY"
"STILL_EMPTY $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Set-Content $flag -Encoding utf8
exit 2
