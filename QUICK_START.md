# PVM 快速启动指南

## 当前状态
你的PVM已经准备就绪，可以通过以下方式使用：

```powershell
python -m pvm [command]
```

## 安装到系统（推荐）
运行安装脚本将PVM安装到你的Python环境中：

```powershell
# 在项目目录中运行
pip install -e .
```

安装后，你就可以直接使用 `pvm` 命令。

或者运行项目中的安装批处理文件：
```cmd
INSTALL_WINDOWS.bat
```

## 基本命令示例

### 查看当前Python版本
```powershell
python -m pvm current
```

### 查看所有可用版本
```powershell
python -m pvm list
```

### 安装新版本（示例）
```powershell
# 这将下载并安装Python 3.9.7
python -m pvm install 3.9.7
```

### 切换到指定版本
```powershell
# 切换到已安装的版本
python -m pvm use 3.9.7
```

### 为当前项目设置Python版本
```powershell
# 进入项目目录后运行
python -m pvm local 3.9.7
```

## 使用技巧

1. **首次使用**：先运行 `pvm list` 查看当前状态
2. **版本切换**：使用 `pvm use <version>` 快速切换
3. **项目隔离**：使用 `pvm local <version>` 为项目设置专用版本
4. **验证版本**：切换后运行 `python --version` 验证

## 注意事项

- 安装新版本需要网络连接（下载Python发行版）
- 每个Python版本大约占用100-300MB磁盘空间
- Windows上安装某些版本可能需要管理员权限
- Linux上编译Python源码需要构建工具

现在你已经准备好使用PVM来管理你的Python版本了！