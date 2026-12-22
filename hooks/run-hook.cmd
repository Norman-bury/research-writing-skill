: << 'CMDBLOCK'
@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
where python3 >nul 2>nul && (python3 "%SCRIPT_DIR%rw_hook.py" %* & exit /b %ERRORLEVEL%)
where python >nul 2>nul && (python "%SCRIPT_DIR%rw_hook.py" %* & exit /b %ERRORLEVEL%)
where py >nul 2>nul && (py -3 "%SCRIPT_DIR%rw_hook.py" %* & exit /b %ERRORLEVEL%)
exit /b 0
CMDBLOCK
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "${SCRIPT_DIR}/rw_hook.py" "$@"
elif command -v python >/dev/null 2>&1; then
  exec python "${SCRIPT_DIR}/rw_hook.py" "$@"
fi
exit 0
