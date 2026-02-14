@echo off
setlocal enabledelayedexpansion

rem 简单的Python版本切换工具
echo Python版本切换工具
echo ====================

if "%1"=="" goto :show_help
if "%1"=="list" goto :list_versions
if "%1"=="switch" goto :switch_version
if "%1"=="current" goto :show_current

goto :show_help

:show_help
echo.
echo 用法:
echo   python_version_switcher.bat list          - 列出所有Python版本
echo   python_version_switcher.bat switch VER    - 切换到指定版本
echo   python_version_switcher.bat current       - 显示当前版本
echo.
echo 示例:
echo   python_version_switcher.bat switch 39     - 切换到Python 3.9
echo   python_version_switcher.bat switch 310    - 切换到Python 3.10
goto :eof

:list_versions
echo.
echo 检测到的Python版本:
echo.

rem 检测系统安装的Python版本
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    echo   %%i
    for /f "tokens=*" %%j in ('"%%i" --version 2^>nul') do (
        echo     版本: %%j
    )
)

rem 检测常见安装路径
echo.
echo 常见安装路径:
for /d %%i in ("C:\Python*") do (
    if exist "%%i\python.exe" (
        echo   %%i\python.exe
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            echo     版本: %%j
        )
    )
)

for /d %%i in ("%LOCALAPPDATA%\Programs\Python\*") do (
    if exist "%%i\python.exe" (
        echo   %%i\python.exe
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            echo     版本: %%j
        )
    )
)

for /d %%i in ("%PROGRAMFILES%\Python*") do (
    if exist "%%i\python.exe" (
        echo   %%i\python.exe
        for /f "tokens=*" %%j in ('"%%i\python.exe" --version 2^>nul') do (
            echo     版本: %%j
        )
    )
)
goto :eof

:switch_version
if "%2"=="" (
    echo 错误: 请输入要切换到的版本号
    echo 示例: python_version_switcher.bat switch 39
    goto :eof
)

set VERSION=%2

echo 正在切换到Python !VERSION!

rem 根据版本号查找Python路径
if "!VERSION!"=="39" (
    set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python39\python.exe
) else if "!VERSION!"=="310" (
    set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python310\python.exe
) else if "!VERSION!"=="38" (
    set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python38\python.exe
) else if "!VERSION!"=="311" (
    set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python311\python.exe
) else if "!VERSION!"=="37" (
    set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python37\python.exe
) else (
    echo 未识别的版本号: !VERSION!
    echo 支持的版本: 37, 38, 39, 310, 311
    goto :eof
)

if not exist "!PYTHON_PATH!" (
    echo 错误: 找不到Python版本在 !PYTHON_PATH!
    echo 请确认该版本已安装
    goto :eof
)

rem 设置环境变量
set "PYTHONPATH=!PYTHON_PATH!"
echo.
echo 已切换到: !PYTHON_PATH!
echo.
echo 验证版本:
"!PYTHON_PATH!" --version

rem 提示用户如何使更改永久生效
echo.
echo 要使更改在新终端中生效，请将以下路径添加到系统PATH:
echo !PYTHON_PATH!
echo.
echo 或者，您可以在PowerShell中使用:
echo $env:PATH = "!PYTHON_PATH!;!PYTHON_PATH!\Scripts;$env:PATH"
goto :eof

:show_current
echo.
echo 当前Python版本:
python --version 2>nul || echo 未找到Python
echo.
echo 当前Python路径:
where python 2>nul || echo 未找到Python
goto :eof