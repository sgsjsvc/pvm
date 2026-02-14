@echo off
REM Windows 双击安装批处理文件

echo ==========================================
echo Python Version Manager (PVM) 安装程序
echo ==========================================

echo.
echo 检查Python安装...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python。请确保Python已安装并添加到PATH环境变量中。
    echo 请安装Python 3.6或更高版本，然后重试。
    pause
    exit /b 1
)

echo 检测到Python版本:
for /f "tokens=*" %%i in ('python --version') do echo %%i

echo.
echo 检查必要文件...
if not exist "setup.py" (
    echo 错误: 当前目录中未找到setup.py文件
    pause
    exit /b 1
)

echo.
echo 正在安装PVM...

pip install -e . >nul 2>&1
if errorlevel 1 (
    echo 安装失败。正在显示详细错误信息...
    pip install -e .
    pause
    exit /b 1
)

echo.
echo ==========================================
echo 安装成功！
echo ==========================================
echo.
echo 现在你可以使用以下命令：
echo.
echo   pvm list          - 列出所有已安装的Python版本
echo   pvm ls-remote     - 查看可下载的Python版本
echo   pvm install 3.9.7 - 安装Python 3.9.7
echo   pvm use 3.9.7     - 切换到Python 3.9.7
echo   pvm --help        - 显示所有可用命令
echo.
echo 提示：如果在新终端中无法使用pvm命令，请重启终端。
echo.
pause