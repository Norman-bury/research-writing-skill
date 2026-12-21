param(
    [string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
)

$ErrorActionPreference = "Stop"
$PyScript = Join-Path $PSScriptRoot "check_integrity.py"

if (Get-Command python3 -ErrorAction SilentlyContinue) {
    & python3 $PyScript --root $Root
    exit $LASTEXITCODE
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python $PyScript --root $Root
    exit $LASTEXITCODE
} else {
    throw "Python 3 is required to run scripts/check_integrity.py"
}
