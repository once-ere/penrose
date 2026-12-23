# Run one bounded stage in PowerShell from the Windows project checkout.
# Examples: .\notebooks\verify-windows11.ps1 prepare
#           .\notebooks\verify-windows11.ps1 1
#           .\notebooks\verify-windows11.ps1 collect
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("prepare", "1","2","3","4","5","6","7","8","9","collect")]
    [string]$Stage
)
$ErrorActionPreference = "Stop"
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) {
    throw "Windows 11 is required. No native tests were run."
}
$Root = Split-Path -Parent $PSScriptRoot
$Interpreter = Join-Path $Root "build\m31-env\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $Interpreter -PathType Leaf)) {
    throw "The project Python 3.12 environment is missing."
}
Push-Location -LiteralPath $Root
try {
    # The Python controller verifies OS, processor, clean sources and host
    # identity. Only the collect stage may produce the full verification file.
    if ($Stage -in @("prepare","collect")) {
        & $Interpreter -X utf8 notebooks/windows11.py $Stage
    } else {
        & $Interpreter -X utf8 notebooks/windows11.py batch $Stage
    }
    if ($LASTEXITCODE -ne 0) {
        throw "Windows verification failed at stage $Stage. Keep its diagnostic output."
    }
} finally {
    Pop-Location
}
