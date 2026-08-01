@echo off
echo ==============================
echo   Jolshaa GitHub Push
echo ==============================
echo.

git status --short
echo.

set /p msg="Commit message: "
if "%msg%"=="" (
    echo No message entered. Using default: "update files"
    set msg=update files
)

git add -A
git commit -m "%msg%"
git push

echo.
echo ==============================
echo   Push complete!
echo ==============================
pause
