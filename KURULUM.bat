@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo.
echo  ============================================================
echo   2. Beyin (Second Brain) — Codex & Antigravity Tek Tik Kurulum
echo  ============================================================
echo.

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
    echo Lutfen https://www.python.org/downloads/ adresinden Python 3 kurup tekrar calistirin.
    echo.
    pause
    exit /b 1
)

%PY_CMD% "%~dp0install.py" --target all
if errorlevel 1 (
    echo.
    echo [HATA] Kurulum sirasinda bir sorun olustu. Yukaridaki hata mesajini kontrol edin.
    echo.
    pause
    exit /b 1
)
echo.
pause
