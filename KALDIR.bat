@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set "PY_CMD="
where py >nul 2>&1 && (
    py -3 --version >nul 2>&1 && set "PY_CMD=py -3"
)
if not defined PY_CMD (
    where python >nul 2>&1 && (
        python --version >nul 2>&1 && set "PY_CMD=python"
    )
)
if not defined PY_CMD (
    echo [HATA] Python 3 bulunamadi!
    pause
    exit /b 1
)

%PY_CMD% "%~dp0install.py" --uninstall --target all
echo.
pause
