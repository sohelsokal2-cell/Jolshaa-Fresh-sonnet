@echo off
echo ==============================
echo   Jolshaa GitHub Push
echo ==============================
echo.

git status
echo.

set /p msg="Commit message: "
if "%msg%"=="" (
    echo No message entered. Exiting.
    pause
    exit /b 1
)

git add -A
git commit -m "%msg%"
git push

echo.
echo ==============================
echo   Push complete!
echo ==============================
pause
