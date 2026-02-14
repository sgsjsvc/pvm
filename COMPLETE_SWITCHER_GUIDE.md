# Python版本切换工具完整指南

## 🎯 目标
提供多种简单易用的Python版本切换方法，让您能够轻松在不同Python版本之间切换。

## 📦 工具套件

### 1. 简单Python切换器 (推荐新手)
**文件**: `easy_python_switcher.py`

**功能**:
- 自动检测系统中的Python版本
- 简单的命令行切换
- 实时显示可用版本

**使用方法**:
```cmd
# 查看系统中的Python版本
python easy_python_switcher.py list

# 切换到Python 3.9.7
python easy_python_switcher.py switch 3.9.7

# 查看当前版本
python easy_python_switcher.py current
```

### 2. Windows批处理切换器
**文件**: `switch_python_version.bat`

**功能**:
- Windows原生批处理脚本
- 直接修改当前会话PATH
- 搜索所有Python安装

**使用方法**:
```cmd
# 查看所有Python版本
switch_python_version.bat list

# 切换到Python 3.9
switch_python_version.bat switch 39

# 查看当前版本
switch_python_version.bat current
```

### 3. PowerShell切换器
**文件**: `python_version_switcher.ps1`

**功能**:
- PowerShell脚本
- 高级路径管理
- 详细的版本信息

**使用方法**:
```powershell
# 查看版本
.\python_version_switcher.ps1 list

# 切换版本
.\python_version_switcher.ps1 switch 39
```

## 🚀 快速上手

### 步骤1: 检测系统Python版本
```cmd
python easy_python_switcher.py list
```

### 步骤2: 选择要切换的版本
假设输出显示有Python 3.9.7可用

### 步骤3: 切换到目标版本
```cmd
python easy_python_switcher.py switch 3.9.7
```

### 步骤4: 验证切换结果
```cmd
python easy_python_switcher.py current
```

## 🔧 高级用法

### 批处理脚本 (适用于快速切换)
```cmd
# 切换到Python 3.9
switch_python_version.bat switch 39

# 切换到Python 3.10
switch_python_version.bat switch 310
```

### 永久设置 (需要管理员权限)
要永久更改Python版本，需要修改系统环境变量:

1. 打开"系统属性" -> "高级" -> "环境变量"
2. 在"系统变量"中找到"Path"
3. 将目标Python路径移到列表顶部
4. 重启终端

## 💡 提示和技巧

### 自动版本检测
工具会自动搜索以下位置的Python:
- `where python` (系统PATH)
- `C:\Python*`
- `%LOCALAPPDATA%\Programs\Python\*`
- Anaconda/Miniconda安装
- 其他常见安装路径

### 版本匹配
支持多种版本指定方式:
- `3.9` - 匹配Python 3.9.x系列
- `39` - 匹配Python 3.9.x系列
- `3.9.7` - 精确匹配Python 3.9.7

### 会话限制
- 所有切换只对当前终端会话有效
- 重新打开终端会恢复到默认Python
- 要永久更改需修改系统环境变量

## ⚠️ 注意事项

### 切换限制
- 切换只影响当前终端会话
- 新开终端会使用系统默认Python
- 某些IDE可能需要重启才能识别新版本

### 权限要求
- 切换本身不需要管理员权限
- 永久修改环境变量需要管理员权限

### 兼容性
- 所有工具均在Windows 10/11上测试
- 需要Python 3.6或更高版本运行切换器脚本

## 🛠️ 故障排除

### 问题1: 工具找不到Python版本
**解决**: 确认Python已正确安装并添加到系统PATH

### 问题2: 切换后版本未改变
**解决**:
- 检查是否重新打开了终端
- 验证PATH变量是否已更新
- 尝试使用绝对路径运行Python

### 问题3: 权限错误
**解决**: 以管理员身份运行命令提示符

## 🎉 推荐用法

**日常使用**: 使用 `easy_python_switcher.py` 进行版本切换
**快速切换**: 使用 `switch_python_version.bat`
**高级用户**: 使用 `python_version_switcher.ps1`

选择最适合您使用习惯的工具，享受简单快捷的Python版本切换体验！🐍