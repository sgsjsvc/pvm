# PowerShell Python版本切换工具
param(
    [Parameter(Position=0)]
    [ValidateSet("list", "switch", "current", "help")]
    [string]$Action = "help",

    [Parameter(Position=1)]
    [string]$Version
)

# 定义Python版本路径映射
$PythonVersions = @{
    "37" = "$env:LOCALAPPDATA\Programs\Python\Python37\python.exe"
    "38" = "$env:LOCALAPPDATA\Programs\Python\Python38\python.exe"
    "39" = "$env:LOCALAPPDATA\Programs\Python\Python39\python.exe"
    "310" = "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe"
    "311" = "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe"
    "312" = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
}

function Show-Help {
    Write-Host "PowerShell Python版本切换工具" -ForegroundColor Green
    Write-Host "=============================" -ForegroundColor Green
    Write-Host ""
    Write-Host "用法:"
    Write-Host "  .\python_version_switcher.ps1 list          # 列出所有Python版本"
    Write-Host "  .\python_version_switcher.ps1 switch VER    # 切换到指定版本"
    Write-Host "  .\python_version_switcher.ps1 current       # 显示当前版本"
    Write-Host ""
    Write-Host "示例:"
    Write-Host "  .\python_version_switcher.ps1 switch 39     # 切换到Python 3.9"
    Write-Host "  .\python_version_switcher.ps1 switch 310    # 切换到Python 3.10"
    Write-Host ""
    Write-Host "支持的版本: 37, 38, 39, 310, 311, 312" -ForegroundColor Yellow
}

function Get-PythonVersions {
    Write-Host "`n检测到的Python版本:" -ForegroundColor Cyan
    Write-Host ""

    foreach ($version in $PythonVersions.Keys | Sort-Object) {
        $path = $PythonVersions[$version]
        if (Test-Path $path) {
            Write-Host "  Python $version : $path" -ForegroundColor Green
            # 获取版本信息
            $versionInfo = & $path --version 2>$null
            if ($versionInfo) {
                Write-Host "    $versionInfo" -ForegroundColor Gray
            }
        }
    }

    # 搜索其他可能的Python安装
    Write-Host "`n搜索其他Python安装位置:" -ForegroundColor Cyan
    $searchPaths = @(
        "C:\Python*",
        "$env:PROGRAMFILES\Python*",
        "$env:PROGRAMFILES(x86)\Python*"
    )

    foreach ($searchPath in $searchPaths) {
        $potentialPaths = Get-ChildItem -Path $searchPath -Directory -ErrorAction SilentlyContinue
        foreach ($path in $potentialPaths) {
            $pythonExe = Join-Path $path.FullName "python.exe"
            if (Test-Path $pythonExe) {
                Write-Host "  $($path.Name) : $pythonExe" -ForegroundColor Green
                $versionInfo = & $pythonExe --version 2>$null
                if ($versionInfo) {
                    Write-Host "    $versionInfo" -ForegroundColor Gray
                }
            }
        }
    }
}

function Switch-PythonVersion {
    param([string]$VersionNum)

    if (-not $PythonVersions.ContainsKey($VersionNum)) {
        Write-Host "错误: 不支持的版本 '$VersionNum'" -ForegroundColor Red
        Write-Host "支持的版本: $($PythonVersions.Keys -join ", ")" -ForegroundColor Yellow
        return
    }

    $targetPath = $PythonVersions[$VersionNum]
    if (-not (Test-Path $targetPath)) {
        Write-Host "错误: 找不到Python $VersionNum 在 $targetPath" -ForegroundColor Red
        Write-Host "请确认该版本已安装" -ForegroundColor Yellow
        return
    }

    # 获取Python安装目录和Scripts目录
    $pythonDir = Split-Path $targetPath -Parent
    $scriptsDir = Join-Path $pythonDir "Scripts"

    if (-not (Test-Path $scriptsDir)) {
        Write-Host "警告: Scripts目录不存在: $scriptsDir" -ForegroundColor Yellow
    }

    # 更新当前会话的PATH
    $newPath = "$scriptsDir;$pythonDir;$($env:PATH -split ';' | Where-Object {$_ -notmatch '\\Python\\?|\\AppData\\Local\\Programs\\Python\\'})" -join ';'
    $env:PATH = $newPath

    Write-Host "`n✓ 已切换到Python $VersionNum" -ForegroundColor Green
    Write-Host "Python路径: $targetPath" -ForegroundColor Cyan
    Write-Host "Scripts路径: $scriptsDir" -ForegroundColor Cyan

    # 验证版本
    Write-Host "`n验证版本:" -ForegroundColor Yellow
    & $targetPath --version

    Write-Host "`n提示: 此更改仅对当前PowerShell会话有效。" -ForegroundColor Yellow
    Write-Host "要永久更改，请将以下路径添加到系统环境变量:" -ForegroundColor Yellow
    Write-Host "  $pythonDir" -ForegroundColor White
    Write-Host "  $scriptsDir" -ForegroundColor White
}

function Show-CurrentVersion {
    Write-Host "`n当前Python版本:" -ForegroundColor Cyan
    try {
        $version = python --version 2>&1
        Write-Host $version -ForegroundColor Green

        Write-Host "`n当前Python路径:" -ForegroundColor Cyan
        $path = Get-Command python -ErrorAction SilentlyContinue
        if ($path) {
            Write-Host $path.Path -ForegroundColor Green
        } else {
            Write-Host "未找到Python" -ForegroundColor Red
        }
    } catch {
        Write-Host "未找到Python" -ForegroundColor Red
    }
}

# 执行对应操作
switch ($Action) {
    "help" { Show-Help }
    "list" { Get-PythonVersions }
    "switch" {
        if (-not $Version) {
            Write-Host "错误: 请指定要切换到的版本号" -ForegroundColor Red
            Show-Help
        } else {
            Switch-PythonVersion -VersionNum $Version
        }
    }
    "current" { Show-CurrentVersion }
}