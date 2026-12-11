@echo off
setlocal
cd /d "%~dp0"
echo Running the under-stair drawing review demo...
where py >nul 2>&1
if errorlevel 1 (
    python stair_review.py
) else (
    py -3 stair_review.py
)
if errorlevel 1 echo Could not run the demo. Check that Python 3 is installed. See README.md.
echo.
pause
