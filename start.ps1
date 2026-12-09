$ErrorActionPreference = 'Stop'
$harborExitCode = 1
Push-Location -LiteralPath $PSScriptRoot
try {
    Write-Host 'Starting Harbor Helpers at http://127.0.0.1:8765'
    Write-Host 'Keep this terminal open. Press Ctrl+C to stop the server.'
    & python server.py @args
    $harborExitCode = $LASTEXITCODE
}
finally {
    Pop-Location
}
exit $harborExitCode
