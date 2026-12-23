@echo off
chcp 65001 >nul
title CHAY 1 CHAM KC2027.life — XUÂN HOÀ XE ĐẦU KÉO
setlocal
pushd "%~dp0"

echo ============================================================================
echo   CHAY 1 CHAM KC2027.life — XUÂN HOÀ XE ĐẦU KÉO
echo   Thu muc: %~dp0
echo   Phim dung khan cap: Ctrl + Shift + Q (hoac dong cua so nay / Ctrl + C)
echo ============================================================================

set "PY_CMD="
where py >nul 2>&1
if %errorlevel%==0 (
    py -c "import sys; print(sys.version)" >nul 2>&1
    if %errorlevel%==0 set "PY_CMD=py"
)
if not defined PY_CMD (
    where python >nul 2>&1
    if %errorlevel%==0 (
        python -c "import sys; print(sys.version)" >nul 2>&1
        if %errorlevel%==0 set "PY_CMD=python"
    )
)

if not defined PY_CMD (
    echo [CANH BAO] Khong tim thay Python kha dung. Mo truc tiep index.html offline...
    start "" "%~dp0index.html"
    popd
    exit /b 0
)

set "URL=http://127.0.0.1:8207/"
echo [1/2] Dang mo trinh duyet den: %URL%
start "" powershell -NoProfile -Command "Start-Sleep -Milliseconds 1200; Start-Process '%URL%'"
echo [2/2] Dang khoi dong may chu cuc bo bang %PY_CMD%...
%PY_CMD% "%~dp0custom\server_kc2027_local.py"
popd
pause
