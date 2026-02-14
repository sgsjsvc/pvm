@echo off
echo.
echo ================================
echo Python版本管理器 (PVM) 安装脚本
echo ================================
echo.

echo 正在安装Python Version Manager...
echo.

:: 检查是否已安装Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python。请确保Python已安装并添加到PATH环境变量中。
    pause
    exit /b 1
)

:: 检查当前目录是否存在setup.py
if not exist "setup.py" (
    echo 错误: 当前目录中未找到setup.py文件
    pause
    exit /b 1
)

:: 安装PVM
echo 正在安装PVM...
pip install -e . >nul 2>&1

if errorlevel 1 (
    echo 安装过程中出现错误
    pause
    exit /b 1
)

echo.
echo Python Version Manager 安装成功！
echo.
echo 现在你可以使用以下命令：
echo.
echo   pvm list          - 列出所有已安装的Python版本
echo   pvm install 3.9.7 - 安装Python 3.9.7
echo   pvm use 3.9.7     - 切换到Python 3.9.7
echo   pvm --help        - 显示所有可用命令
echo.
echo 提示：如果你在新终端中无法使用pvm命令，请重启终端或重新打开PowerShell。
echo.
pause