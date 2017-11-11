# same as clean.bat but in powershell
$folders = $env:TEMP, "$env:windir\Temp"
$before = (Get-PSDrive C).Free

foreach ($folder in $folders) {
    # files in use can not be deleted, skip them
    Remove-Item "$folder\*" -Recurse -Force -ErrorAction SilentlyContinue
}

$freed = ((Get-PSDrive C).Free - $before) / 1MB
Write-Host ("done, freed {0:N0} MB" -f $freed)
