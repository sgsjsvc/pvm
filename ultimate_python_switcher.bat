@echo off
setlocal EnableDelayedExpansion

echo Python Version Switcher
echo =======================

if "%1"=="" goto :help
if /i "%1"=="list" goto :list
if /i "%1"=="switch" goto :switch
if /i "%1"=="current" goto :current

:help
echo.
echo Usage:
echo   ultimate_python_switcher.bat list           - List all Python versions
echo   ultimate_python_switcher.bat switch VER     - Switch to specified version
echo   ultimate_python_switcher.bat current        - Show current version
echo.
echo Examples:
echo   ultimate_python_switcher.bat switch 39      - Switch to Python 3.9.x
echo   ultimate_python_switcher.bat switch 3.9     - Switch to Python 3.9.x
echo   ultimate_python_switcher.bat switch 3.9.7   - Switch to Python 3.9.7
goto :end

:list
echo.
echo Searching for Python installations...
echo.
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    set "PYTHON_EXE=%%i"
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        echo Found: !PYTHON_EXE!
        echo   Version: %%j
        echo.
    )
)
goto :end

:switch
if "%2"=="" (
    echo Error: Please specify version to switch to
    goto :help
)

set "TARGET_VERSION=%2"
echo Attempting to switch to Python !TARGET_VERSION!
echo.

rem Find Python executable with the target version
set "PYTHON_PATH="
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    set "PYTHON_EXE=%%i"
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        set "VERSION_INFO=%%j"
        rem Extract just the version number part
        for /f "tokens=2" %%v in ("!VERSION_INFO!") do (
            set "VERSION_NUM=%%v"
            rem Compare version numbers
            if "!VERSION_NUM!"=="!TARGET_VERSION!" (
                set "PYTHON_PATH=!PYTHON_EXE!"
                goto :found_exact
            )
            rem Partial match - check if target version is contained in the version number
            set "TEMP_VER=!VERSION_NUM!"
            if "!TEMP_VER:TARGET_VERSION=!" neq "!TEMP_VER!" (
                set "PYTHON_PATH=!PYTHON_EXE!"
                goto :found_partial
            )
        )
    )
)

:found_partial
if defined PYTHON_PATH (
    echo Found matching Python at: !PYTHON_PATH!
    goto :set_path
) else (
    echo Error: Could not find Python version '!TARGET_VERSION!'
    echo.
    echo Available versions:
    for /f "tokens=*" %%i in ('where python 2^>nul') do (
        for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
            echo   %%j
        )
    )
    goto :end
)

:found_exact
if defined PYTHON_PATH (
    echo Found exact match: !PYTHON_PATH!
    goto :set_path
)

:set_path
rem Extract Python directory from the executable path
for %%i in ("!PYTHON_PATH!") do set "PYTHON_DIR=%%~dpi"
set "SCRIPTS_DIR=!PYTHON_DIR!Scripts"

echo Python directory: !PYTHON_DIR!
echo Scripts directory: !SCRIPTS_DIR!
echo.

rem Show what we're doing (but don't actually modify PATH in batch file)
echo To switch to this Python version in your current session, run:
echo   set PATH=!SCRIPTS_DIR!;!PYTHON_DIR!;!PATH!
echo.
echo Or in PowerShell:
echo   $env:PATH = "!SCRIPTS_DIR!;!PYTHON_DIR!;$env:PATH"
echo.
echo Verification:
"!PYTHON_PATH!" --version

echo.
echo Note: This change only affects the current session.
echo To make it permanent, add these paths to your system environment variables:
echo   !PYTHON_DIR!
echo   !SCRIPTS_DIR!
goto :end

:current
echo.
echo Current Python version:
python --version 2>nul || echo Python not found in PATH
echo.
echo Current Python location:
where python 2>nul || echo Python not found in PATH
goto :end

:end