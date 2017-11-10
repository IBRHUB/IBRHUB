# same as clean.bat but in powershell
$folders = $env:TEMP, "$env:windir\Temp"

foreach ($folder in $folders) {
    Remove-Item "$folder\*" -Recurse -Force
}

Write-Host "done"
