# 简单Python版本切换器

这是一个简单易用的Python版本切换工具，专门针对Windows用户设计，让切换Python版本变得非常简单。

## 🚀 快速开始

### 查看系统中的Python版本
```cmd
python easy_python_switcher.py list
```

### 切换到指定版本
```cmd
python easy_python_switcher.py switch 3.9
# 或
python easy_python_switcher.py switch 39
```

### 查看当前版本
```cmd
python easy_python_switcher.py current
```

## 💡 工具对比

| 工具 | 用途 | 使用方式 |
|------|------|----------|
| `easy_python_switcher.py` | 自动检测并切换系统中已安装的Python版本 | `python easy_python_switcher.py switch 39` |
| `python_version_switcher.bat` | Windows批处理版本切换 | `python_version_switcher.bat switch 39` |
| `python_version_switcher.ps1` | PowerShell版本切换 | `.\python_version_switcher.ps1 switch 39` |

## ⚡ 一键切换示例

```cmd
# 1. 查看可用版本
python easy_python_switcher.py list

# 2. 切换到Python 3.9
python easy_python_switcher.py switch 39

# 3. 验证切换结果
python easy_python_switcher.py current
```

## 🎯 特点

- **自动检测** - 自动搜索系统中已安装的Python版本
- **简单易用** - 只需一条命令即可切换版本
- **即时生效** - 切换后立即生效（当前会话）
- **Windows友好** - 针对Windows系统优化
- **无需安装** - 直接运行脚本即可使用

## ⚠️ 注意

- 切换只对当前终端会话有效
- 要永久更改，请将Python路径添加到系统环境变量
- 需要系统中已安装相应版本的Python

## 🔧 高级用法

### PowerShell版本（推荐）
```powershell
.\python_version_switcher.ps1 list
.\python_version_switcher.ps1 switch 39
.\python_version_switcher.ps1 current
```

### 批处理版本
```cmd
python_version_switcher.bat list
python_version_switcher.bat switch 39
python_version_switcher.bat current
```

享受简单快捷的Python版本切换体验！🐍