@echo off
setlocal
cd /d "%~dp0.."
echo APEX - free 2024/25 La Liga player data audit
echo.
echo Before continuing:
echo   1. Confirm your API-Football dashboard shows a $0 plan.
echo   2. Confirm at least five requests remain in today's quota.
echo   3. Review provider terms and confirm private research use is permitted.
echo No raw match response or API key is saved. No payment or upgrade is attempted.
echo.
choice /C YN /N /M "Have you confirmed all three conditions? [Y/N] "
if errorlevel 2 goto done
if not errorlevel 1 goto done
where py >nul 2>nul
if not errorlevel 1 (
    py -3 -m engine.free_sample --request --confirm-free
    goto done
)
where python >nul 2>nul
if not errorlevel 1 (
    python -m engine.free_sample --request --confirm-free
    goto done
)
echo Python 3.10 or newer was not found. No requests were made.
:done
echo.
echo If permitted, share only the report or error shown here. Never share your API key.
pause
endlocal
