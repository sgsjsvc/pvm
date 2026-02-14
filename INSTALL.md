# PVM 安装指南

## 自动安装脚本

### Windows (PowerShell)
运行以下命令之一：

**方法1: 使用PowerShell**
```powershell
# 在项目目录中运行
powershell -ExecutionPolicy Bypass -File .\install_pvm.ps1
```

**方法2: 双击运行**
双击 `install_pvm.ps1` 文件进行安装

### Linux/macOS
```bash
# 使脚本可执行
chmod +x install_pvm.sh

# 运行安装脚本
./install_pvm.sh
```

## 手动安装

### 1. 使用pip安装 (推荐)
```bash
# 确保在项目目录中
cd F:\Project\pythonVerson

# 安装PVM
pip install -e .
```

### 2. 使用pipx安装 (高级用户)
```bash
# 如果你有pipx
pipx install .
```

## 验证安装

安装完成后，运行以下命令验证：
```bash
pvm --help
```

你应该能看到PVM的帮助信息，包含所有功能，包括：
- `ls-remote` - 查看可下载版本
- `activate` - 激活当前版本
- 以及其他所有功能

## 系统要求

- Python 3.6 或更高版本
- 网络连接（用于下载Python版本）
- 足够的磁盘空间（每个Python版本约100-300MB）

## 常见问题

### Windows 用户
- 如果遇到执行策略错误，以管理员身份运行：
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

### Linux/macOS 用户
- 如果命令不可用，尝试重启终端或运行：
  ```bash
  hash -r  # 刷新命令缓存
  ```

## 卸载

如需卸载PVM：
```bash
pip uninstall python-version-manager
```

## 开始使用

安装完成后，即可开始使用PVM的强大功能：

```bash
# 查看可下载的Python版本
pvm ls-remote

# 查看当前已安装版本
pvm list

# 安装并使用新版本
pvm install 3.9.7
pvm use 3.9.7
pvm activate
```