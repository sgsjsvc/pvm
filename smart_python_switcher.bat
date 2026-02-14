@echo off
setlocal EnableExtensions EnableDelayedExpansion

echo Smart Python Version Switcher
echo =============================

if "%1"=="" goto :help
if /i "%1"=="list" goto :list
if /i "%1"=="switch" goto :switch
if /i "%1"=="current" goto :current

:help
echo.
echo Usage:
echo   smart_python_switcher.bat list           - List all Python versions
echo   smart_python_switcher.bat switch VER     - Switch to specified version
echo   smart_python_switcher.bat current        - Show current version
echo.
echo Examples:
echo   smart_python_switcher.bat switch 39      - Switch to Python 3.9.x
echo   smart_python_switcher.bat switch 3.9     - Switch to Python 3.9.x
echo   smart_python_switcher.bat switch 3.9.7   - Switch to Python 3.9.7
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
set "MATCH_FOUND="

rem Loop through all python executables
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    set "PYTHON_EXE=%%i"
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        set "VERSION_INFO=%%j"
        rem Extract just the version number part (after "Python ")
        for /f "tokens=1,*" %%a in ("!VERSION_INFO!") do (
            set "VERSION_PART=%%b"
            if defined VERSION_PART (
                rem Check for exact match
                if "!VERSION_PART!"=="!TARGET_VERSION!" (
                    set "PYTHON_PATH=!PYTHON_EXE!"
                    set "MATCH_FOUND=exact"
                    goto :found
                )

                rem Check for partial match (e.g., "3.9" in "3.9.7")
                set "TEMP_CHECK=!VERSION_PART!"
                if "!TEMP_CHECK:TARGET_VERSION=!" neq "!TEMP_CHECK!" (
                    set "PYTHON_PATH=!PYTHON_EXE!"
                    set "MATCH_FOUND=partial"
                    goto :found
                )

                rem Special handling for cases like "39" matching "3.9.7"
                if "!TARGET_VERSION!"=="39" (
                    if "!VERSION_PART:~0,3!"=="3.9" (
                        set "PYTHON_PATH=!PYTHON_EXE!"
                        set "MATCH_FOUND=partial"
                        goto :found
                    )
                )
                if "!TARGET_VERSION!"=="310" (
                    if "!VERSION_PART:~0,4!"=="3.10" (
                        set "PYTHON_PATH=!PYTHON_EXE!"
                        set "MATCH_FOUND=partial"
                        goto :found
                    )
                )
                if "!TARGET_VERSION!"=="311" (
                    if "!VERSION_PART:~0,4!"=="3.11" (
                        set "PYTHON_PATH=!PYTHON_EXE!"
                        set "MATCH_FOUND=partial"
                        goto :found
                    )
                )
                if "!TARGET_VERSION!"=="312" (
                    if "!VERSION_PART:~0,4!"=="3.12" (
                        set "PYTHON_PATH=!PYTHON_EXE!"
                        set "MATCH_FOUND=partial"
                        goto :found
                    )
                )
            )
        )
    )
)

:found
if defined PYTHON_PATH (
    if "!MATCH_FOUND!"=="exact" (
        echo Found exact match: !PYTHON_PATH!
    ) else (
        echo Found partial match: !PYTHON_PATH!
    )

    rem Extract Python directory from the executable path
    for %%i in ("!PYTHON_PATH!") do set "PYTHON_DIR=%%~dpi"
    set "SCRIPTS_DIR=!PYTHON_DIR!Scripts"

    echo Python directory: !PYTHON_DIR!
    echo Scripts directory: !SCRIPTS_DIR!
    echo.

    echo To use this Python in current session, run these commands:
    echo   set "PATH=!SCRIPTS_DIR!;!PYTHON_DIR!;!PATH!"
    echo.
    echo In PowerShell:
    echo   $env:PATH = "!SCRIPTS_DIR!;!PYTHON_DIR!;$env:PATH"
    echo.
    echo Verification:
    "!PYTHON_PATH!" --version

    echo.
    echo Note: This change only affects the current session.
    echo To make it permanent, add these paths to your system environment variables:
    echo   !PYTHON_DIR!
    echo   !SCRIPTS_DIR!
) else (
    echo Error: Could not find Python version matching '!TARGET_VERSION!'
    echo.
    echo Available versions:
    for /f "tokens=*" %%i in ('where python 2^>nul') do (
        for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
            echo   %%j
        )
    )
)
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