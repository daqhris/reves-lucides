# Lists the files in media\films and media\sounds so the operator console can find them.
# Run by tools\make-manifest.bat. Writes media\manifest.js (git-ignored).
$root  = Split-Path -Parent $PSScriptRoot
$media = Join-Path $root 'media'
function Get-Names($sub, $ext) {
  $d = Join-Path $media $sub
  if (Test-Path $d) {
    Get-ChildItem $d -File | Where-Object { $ext -contains $_.Extension.ToLower() } | Sort-Object Name | ForEach-Object { $_.Name }
  }
}
function To-Js($a) {
  $items = @($a | ForEach-Object { '"' + ($_ -replace '\\','\\' -replace '"','\"') + '"' })
  '[' + ($items -join ',') + ']'
}
$films  = @(Get-Names 'films'  @('.mp4','.m4v','.mov','.webm'))
$sounds = @(Get-Names 'sounds' @('.wav','.mp3','.m4a','.ogg','.flac'))
$out = 'window.MEDIA = { films: ' + (To-Js $films) + ', sounds: ' + (To-Js $sounds) + ' };'
[System.IO.File]::WriteAllText((Join-Path $media 'manifest.js'), $out, (New-Object System.Text.UTF8Encoding $false))
Write-Host ('Films found : ' + $films.Count)
Write-Host ('Sounds found: ' + $sounds.Count)
Write-Host 'media\manifest.js written. Open console\index.html in Chrome or Edge.'
