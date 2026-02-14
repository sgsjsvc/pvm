# Python版本管理器 (PVM)

一个简单易用的Python版本管理工具，可以帮助您在不同Python版本之间快速切换。

## 功能特性

- 安装多个Python版本
- 在不同Python版本之间快速切换
- 为特定项目设置独立的Python版本
- 查看所有已安装的Python版本
- 卸载不需要的Python版本
- 查看可下载的Python版本 (类似nvm ls-remote)
- 通过环境变量激活Python版本

## 安装

### 快速安装

**Windows用户：**
- 双击运行 `double_click_install.bat` 或 `install_pvm.ps1`

**Linux/macOS用户：**
```bash
chmod +x install_pvm.sh
./install_pvm.sh
```

### 手动安装

在项目目录中运行：
```bash
pip install -e .
```

更多安装选项请参见 `INSTALL.md`。

## 使用方法

### 查看所有已安装的Python版本

```bash
python pvm list
```

或者使用别名：

```bash
pvm list
```

### 安装新的Python版本

```bash
pvm install 3.9.7
pvm install 3.10.2
```

### 切换到指定的Python版本

```bash
pvm use 3.9.7
```

### 为当前项目设置Python版本

```bash
cd my-project
pvm local 3.8.10
```

### 查看当前使用的Python版本

```bash
pvm current
```

### 设置全局Python版本

```bash
pvm global 3.10.2
```

### 卸载Python版本

```bash
pvm uninstall 3.9.7
```

### 显示PVM版本

```bash
pvm version
```

### 查看可下载的Python版本

```bash
pvm ls-remote          # 查看所有可下载的Python版本
pvm ls-remote 3.9      # 查看3.9.x系列的Python版本
pvm list-remote        # ls-remote的别名
```

### 激活当前Python版本（修改环境变量）

```bash
pvm activate           # 激活当前设置的Python版本
```

## 完整使用指南

更多信息和详细使用方法，请参见完整使用指南：

- [PVM完整使用指南](PVM_USAGE_GUIDE.md)

## 工作原理

PVM将所有Python版本安装在 `~/.python_version_manager/versions/` 目录下，并通过修改环境变量来切换版本。它还支持项目级别的Python版本配置，可以在不同项目中使用不同的Python版本。

## 注意事项

- Windows用户可能需要管理员权限才能安装某些Python版本
- Linux用户需要安装构建工具（如gcc、make）来编译Python源码
- macOS用户可能需要确认安全设置以允许安装PKG包