param(
    [string]$ProjectRoot = (Get-Location).Path
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$KbInit = Join-Path $ScriptDir "kb_init.py"

if (Get-Command python3 -ErrorAction SilentlyContinue) {
    & python3 $KbInit $ProjectRoot
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python $KbInit $ProjectRoot
} else {
    throw "Python 3 is required to run scripts/kb_init.py"
}
