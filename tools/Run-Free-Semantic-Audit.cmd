@echo off
setlocal
cd /d "%~dp0.."
echo APEX - free 2024/25 match statistics interpretation check
echo.
echo Confirm these conditions:
echo   1. Your API-Football plan is $0 and at least FOUR requests remain today.
echo   2. Private research use is permitted by provider terms.
echo   3. Local retention and sharing of the aggregate diagnostic report is permitted.
echo No API key, names, individual player records or raw API response will be saved.
echo No upgrade, payment or automatic retry.
choice /C YN /N /M "Confirm all three conditions? [Y/N] "
if errorlevel 2 goto done
if not errorlevel 1 goto done
where py >nul 2>nul
if not errorlevel 1 (
    py -3 -m engine.semantic_probe --confirm-free --save-report
    goto done
)
where python >nul 2>nul
if not errorlevel 1 (
    python -m engine.semantic_probe --confirm-free --save-report
    goto done
)
echo Python 3.10 or newer was not found. No requests were made.
:done
echo.
echo If successful, find the new JSON file under data\apex-private\reports.
echo Share only this diagnostic if permitted. Never share your API key.
pause
endlocal
