@echo off
echo Python Version Switcher
echo =======================

if "%1"=="" goto help
if "%1"=="list" goto list
if "%1"=="switch" goto switch
if "%1"=="current" goto current

:help
echo.
echo Usage:
echo   simple_python_switch.bat list           - List all Python versions
echo   simple_python_switch.bat switch VER     - Switch to specified version
echo   simple_python_switch.bat current        - Show current version
echo.
echo Examples:
echo   simple_python_switch.bat switch 39      - Switch to Python 3.9
echo   simple_python_switch.bat switch 3.9.7   - Switch to Python 3.9.7
goto end

:list
echo.
echo Searching for Python installations...
echo.
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    echo Found: %%i
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        echo   Version: %%j
    )
    echo.
)
goto end

:switch
if "%2"=="" (
    echo Error: Please specify version to switch to
    goto help
)

set TARGET_VERSION=%2
echo Attempting to switch to Python %TARGET_VERSION%
echo.

rem Find Python executable with the target version
set PYTHON_PATH=
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        set VERSION_LINE=%%j
        if "!VERSION_LINE:~7!" geq "%TARGET_VERSION%" (
            if "!VERSION_LINE:~7,3!"=="%TARGET_VERSION%" (
                set PYTHON_PATH=%%i
                goto :found
            )
            if "!VERSION_LINE:~7,2!"=="%TARGET_VERSION%" (
                set PYTHON_PATH=%%i
                goto :found
            )
        )
    )
)

:found
if defined PYTHON_PATH (
    echo Found Python at: %PYTHON_PATH%
    for %%i in ("%PYTHON_PATH%") do set PYTHON_DIR=%%~dpi
    set SCRIPTS_DIR=%PYTHON_DIR%Scripts
    echo Python directory: %PYTHON_DIR%
    echo Scripts directory: %SCRIPTS_DIR%
    echo.
    echo Switching to Python %TARGET_VERSION%...
    echo Note: This affects only the current session.
) else (
    echo Error: Could not find Python version '%TARGET_VERSION%'
    echo Available versions:
    for /f "tokens=*" %%i in ('where python 2^>nul') do (
        for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
            echo   %%j
        )
    )
)

goto end

:current
echo.
echo Current Python version:
python --version 2>nul || echo Python not found in PATH
echo.
echo Current Python location:
where python 2>nul || echo Python not found in PATH
goto end

:end