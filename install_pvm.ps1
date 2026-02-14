# PowerShell 安装脚本 for Windows
Write-Host "==========================================" -ForegroundColor Green
Write-Host "Python Version Manager (PVM) 安装脚本" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green

# 检查是否已安装Python
try {
    $python_version = python --version 2>&1
    Write-Host "检测到Python版本: $python_version" -ForegroundColor Green
}
catch {
    Write-Host "错误: 未找到Python。请确保Python已安装并添加到PATH环境变量中。" -ForegroundColor Red
    Read-Host "按任意键退出"
    exit 1
}

# 检查当前目录是否存在必要文件
if (-not (Test-Path "setup.py")) {
    Write-Host "错误: 当前目录中未找到setup.py文件" -ForegroundColor Red
    Read-Host "按任意键退出"
    exit 1
}

Write-Host "`n正在安装PVM..." -ForegroundColor Yellow

# 安装PVM
try {
    pip install -e . --quiet
    if ($LASTEXITCODE -ne 0) {
        throw "安装失败"
    }
    Write-Host "PVM 安装成功！" -ForegroundColor Green
}
catch {
    Write-Host "安装过程中出现错误: $_" -ForegroundColor Red
    Read-Host "按任意键退出"
    exit 1
}

Write-Host "`n==========================================" -ForegroundColor Green
Write-Host "安装完成！" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host "现在你可以使用以下命令：`n" -ForegroundColor White
Write-Host "  pvm list          - 列出所有已安装的Python版本" -ForegroundColor Cyan
Write-Host "  pvm ls-remote     - 查看可下载的Python版本" -ForegroundColor Cyan
Write-Host "  pvm install 3.9.7 - 安装Python 3.9.7" -ForegroundColor Cyan
Write-Host "  pvm use 3.9.7     - 切换到Python 3.9.7" -ForegroundColor Cyan
Write-Host "  pvm --help        - 显示所有可用命令" -ForegroundColor Cyan
Write-Host "`n提示：如果在新终端中无法使用pvm命令，请重启终端。" -ForegroundColor Yellow

Read-Host "`n按任意键退出"