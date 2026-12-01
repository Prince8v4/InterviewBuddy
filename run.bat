@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ======================================================================
echo   InterviewBuddy - Unified Launcher
echo ======================================================================

set "PYTHON_EXE=%~dp0venv\Scripts\python.exe"

if not exist "!PYTHON_EXE!" (
    echo [i] Virtual environment not found. Creating venv...
    python -m venv "%~dp0venv"
    if errorlevel 1 (
        echo [X] Failed to create virtual environment. Make sure Python is installed.
        pause
        exit /b 1
    )
    echo [v] Virtual environment created.
)

if "%1"=="test" goto RUN_TESTS
if "%1"=="start" goto RUN_START
if "%1"=="run" goto RUN_START

:RUN_BUILD
echo [i] Checking dependencies...
"!PYTHON_EXE!" -m pip install -r "%~dp0requirements.txt" --quiet

echo [i] Initializing SQLite database...
"!PYTHON_EXE!" "%~dp0database\database.py"
if "%1"=="build" (
    echo [v] Build completed successfully.
    exit /b 0
)

:RUN_TESTS
echo [i] Running automated test suite...
"!PYTHON_EXE!" -m unittest discover -s "%~dp0tests" -p "test_*.py" -v
if errorlevel 1 (
    echo [X] Tests encountered errors.
    pause
    exit /b 1
)
if "%1"=="test" (
    echo [v] All tests passed successfully.
    exit /b 0
)

:RUN_START
echo.
echo ======================================================================
echo   START: Server is launching at http://127.0.0.1:5000
echo   Press Ctrl+C to stop the server
echo ======================================================================
echo.

"!PYTHON_EXE!" "%~dp0app.py"
