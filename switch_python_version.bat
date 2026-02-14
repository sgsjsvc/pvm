@echo off
rem Python版本切换批处理脚本
echo Python Version Switcher
echo =======================

if "%1"=="" goto :show_help
if "%1"=="list" goto :list_versions
if "%1"=="switch" goto :switch_version
if "%1"=="current" goto :show_current

goto :show_help

:show_help
echo.
echo Usage:
echo   switch_python_version.bat list           - List all Python versions
echo   switch_python_version.bat switch VER     - Switch to specified version
echo   switch_python_version.bat current        - Show current version
echo.
echo Examples:
echo   switch_python_version.bat switch 39      - Switch to Python 3.9
echo   switch_python_version.bat switch 3.9.7   - Switch to Python 3.9.7
goto :eof

:list_versions
echo.
echo Searching for Python installations...
echo.

rem Get all python locations from PATH
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    echo Found: %%i
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        echo   Version: %%j
    )
    echo.
)

rem Search common Python installation directories
echo Additional installations:
for /d %%i in ("C:\Python*") do (
    if exist "%%i\python.exe" (
        echo Found: %%i\python.exe
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            echo   Version: %%j
        )
        echo.
    )
)

for /d %%i in ("%LOCALAPPDATA%\Programs\Python\*") do (
    if exist "%%i\python.exe" (
        echo Found: %%i\python.exe
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            echo   Version: %%j
        )
        echo.
    )
)

goto :eof

:switch_version
if "%2"=="" (
    echo Error: Please specify version to switch to
    echo Example: switch_python_version.bat switch 39
    goto :eof
)

set TARGET_VERSION=%2
echo Attempting to switch to Python !TARGET_VERSION!

rem Try to find the specified Python version
set PYTHON_FOUND=0

rem Search in PATH first
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        if "%%j"=="Python !TARGET_VERSION!" (
            echo Found matching Python at: %%i
            set PYTHON_PATH=%%i
            set PYTHON_FOUND=1
            goto :found_path
        )
        rem Check if version partially matches (e.g., 3.9 matches Python 3.9.7)
        if "%%j"=="Python !TARGET_VERSION!.0" (
            echo Found matching Python at: %%i
            set PYTHON_PATH=%%i
            set PYTHON_FOUND=1
            goto :found_path
        )
        rem More flexible matching
        set VERSION_LINE=%%j
        if "!VERSION_LINE:Python !TARGET_VERSION!!=!" neq "!VERSION_LINE!" (
            echo Found matching Python at: %%i
            set PYTHON_PATH=%%i
            set PYTHON_FOUND=1
            goto :found_path
        )
    )
)

rem Search in common directories
for /d %%i in ("%LOCALAPPDATA%\Programs\Python\*") do (
    if exist "%%i\python.exe" (
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            set VERSION_LINE=%%j
            if "!VERSION_LINE:Python !TARGET_VERSION!!=!" neq "!VERSION_LINE!" (
                echo Found matching Python at: %%i\python.exe
                set PYTHON_PATH=%%i\python.exe
                set PYTHON_FOUND=1
                goto :found_path
            )
        )
    )
)

for /d %%i in ("C:\Python*") do (
    if exist "%%i\python.exe" (
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            set VERSION_LINE=%%j
            if "!VERSION_LINE:Python !TARGET_VERSION!!=!" neq "!VERSION_LINE!" (
                echo Found matching Python at: %%i\python.exe
                set PYTHON_PATH=%%i\python.exe
                set PYTHON_FOUND=1
                goto :found_path
            )
        )
    )
)

:found_path
if !PYTHON_FOUND!==0 (
    echo Error: Could not find Python version '!TARGET_VERSION!'
    echo Run 'list' to see available versions
    goto :eof
)

rem Extract Python directory from path
for %%i in ("!PYTHON_PATH!") do set PYTHON_DIR=%%~dpi
set SCRIPTS_DIR=!PYTHON_DIR!Scripts

echo.
echo Python directory: !PYTHON_DIR!
echo Scripts directory: !SCRIPTS_DIR!

rem Modify PATH for current session
set "PATH=!SCRIPTS_DIR!;!PYTHON_DIR!;%PATH%"

echo.
echo Successfully switched to Python !TARGET_VERSION! for current session
echo.
echo Verifying:
"!PYTHON_PATH!" --version

echo.
echo Note: This change only affects current session.
echo To make it permanent, add these paths to your system PATH:
echo   !PYTHON_DIR!
echo   !SCRIPTS_DIR!

goto :eof

:show_current
echo.
echo Current Python version:
python --version 2>nul || echo Python not found in PATH
echo.
echo Current Python location:
where python 2>nul || echo Python not found in PATH
goto :eof