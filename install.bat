@echo off
REM Windows批处理脚本，用于设置PVM（Python Version Manager）

echo Installing Python Version Manager...

REM 复制pvm到Python Scripts目录
for /f "delims=" %%i in ('python -c "import sys; print(sys.executable)"') do set PYTHON_PATH=%%i
for /f "delims=" %%i in ("%PYTHON_PATH%") do set PYTHON_DIR=%%~dpi
copy pvm "%PYTHON_DIR%Scripts\pvm.exe"

if errorlevel 1 (
    echo Installation failed. Make sure you have write permissions to the Python Scripts directory.
    pause
    exit /b 1
)

echo Python Version Manager installed successfully!
echo You can now use 'pvm' command from anywhere in your system.
pause