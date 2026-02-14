# Python版本管理器 (PVM) - 完整版

PVM (Python Version Manager) 是一个强大的Python版本管理工具，可以帮助开发者轻松管理多个Python版本。

## 🌟 主要特性

- ✅ **多版本管理** - 安装、卸载、切换多个Python版本
- ✅ **项目隔离** - 为不同项目设置独立的Python版本
- ✅ **跨平台支持** - Windows, Linux, macOS
- ✅ **智能下载** - 自动从Python.org获取版本
- ✅ **增强显示** - 按大版本分组显示可下载版本
- ✅ **环境激活** - 通过环境变量激活Python版本

## 🚀 快速安装

### Windows 用户
双击运行：
- `double_click_install.bat` - 简单安装
- `install_pvm.ps1` - PowerShell安装

或手动安装：
```powershell
pip install -e .
```

### Linux/macOS 用户
```bash
chmod +x install_pvm.sh
./install_pvm.sh
```

或手动安装：
```bash
pip install -e .
```

## 🔧 基本使用

### 查看版本信息
```bash
pvm list          # 查看已安装版本
pvm current       # 查看当前版本
pvm version       # 查看PVM版本
```

### 版本管理
```bash
pvm install 3.9.7    # 安装Python 3.9.7
pvm use 3.9.7        # 切换到Python 3.9.7
pvm uninstall 3.9.7  # 卸载Python 3.9.7
```

### 项目配置
```bash
pvm local 3.8.10     # 为当前项目设置Python版本
pvm global 3.10.2    # 设置全局Python版本
```

## ✨ 增强功能

### 查看可下载版本（按大版本分组）
```bash
pvm ls-remote        # 查看所有可下载版本
pvm ls-remote 3.9    # 查看3.9.x系列版本
```

输出示例：
```
Available remote Python versions:
  3.12.x: 3.12.4 3.12.3 3.12.2 3.12.1 3.12.0
  3.11.x: 3.11.9 3.11.8 3.11.7 3.11.6 3.11.5
  3.10.x: 3.10.14 3.10.13 3.10.12 3.10.11 3.10.10
  ...
```

### 激活当前版本（修改环境变量）
```bash
pvm activate         # 激活当前设置的Python版本
```

## 📚 详细文档

- `README.md` - 项目概述
- `TUTORIAL.md` - 完整使用教程
- `EXAMPLES.md` - 使用示例
- `NEW_FEATURES_EXAMPLES.md` - 新功能示例
- `CHEATSHEET.md` - 快速参考
- `INSTALL.md` - 详细安装指南
- `CHANGELOG.md` - 更新日志

## 🛠️ 系统要求

- Python 3.6 或更高版本
- 网络连接（用于下载Python版本）
- 足够的磁盘空间（每个版本约100-300MB）

## 📦 安装脚本

根据不同操作系统提供多种安装方式：

- `install_pvm.ps1` - Windows PowerShell安装
- `install_pvm.sh` - Linux/macOS安装
- `double_click_install.bat` - Windows双击安装
- `verify_install.py` - 安装验证

## 🤝 贡献

欢迎提交Issue和Pull Request来改进PVM！

## 📄 许可证

MIT License

---

**享受使用PVM管理你的Python版本吧！** 🐍