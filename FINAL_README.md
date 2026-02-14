# 简单Python版本切换工具包

## 🎯 项目目标
提供一套简单易用的工具，让Windows用户能够轻松切换Python版本。

## 📦 工具包内容

### 1. 智能切换器 (推荐)
**文件**: `smart_python_switcher.bat`

**特点**:
- 智能版本匹配算法
- 支持多种输入格式 (39, 3.9, 3.9.7)
- 自动检测系统中所有Python版本
- 提供详细的切换指令

**使用示例**:
```cmd
# 查看所有Python版本
smart_python_switcher.bat list

# 切换到Python 3.9
smart_python_switcher.bat switch 39

# 切换到Python 3.9.7
smart_python_switcher.bat switch 3.9.7

# 查看当前版本
smart_python_switcher.bat current
```

### 2. Python脚本切换器
**文件**: `easy_python_switcher.py`

**特点**:
- 自动搜索Python安装
- 实时切换环境变量
- 跨平台兼容

**使用示例**:
```cmd
python easy_python_switcher.py list
python easy_python_switcher.py switch 3.9.7
python easy_python_switcher.py current
```

## 🚀 快速开始

### 步骤1: 检测Python版本
```cmd
smart_python_switcher.bat list
```

### 步骤2: 切换到目标版本
```cmd
smart_python_switcher.bat switch 39  # 切换到Python 3.9.x
```

### 步骤3: 按照提示更新环境变量
脚本会显示如何在当前会话中更新PATH的命令。

## 💡 使用技巧

### 版本指定方式
- `39` - 匹配Python 3.9.x系列
- `3.9` - 匹配Python 3.9.x系列
- `3.9.7` - 精确匹配Python 3.9.7

### 会话管理
- 切换只影响当前终端会话
- 重新打开终端会恢复默认Python
- 要永久更改需修改系统环境变量

## 🔧 永久设置

要永久切换Python版本:

1. 打开"系统属性" → "高级" → "环境变量"
2. 在"系统变量"中找到"Path"
3. 将目标Python路径移到列表顶部
4. 重启所有终端/IDE

## 🎉 优势

- ✅ **简单** - 一条命令即可切换
- ✅ **智能** - 自动匹配版本号
- ✅ **安全** - 不修改系统文件
- ✅ **即时** - 切换后立即可用
- ✅ **免费** - 无需安装第三方工具

## 📞 支持

如遇问题，请检查:
- Python是否正确安装
- 是否有管理员权限（永久更改时）
- 命令拼写是否正确

享受简单快捷的Python版本切换体验！🐍