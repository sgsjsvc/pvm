# Python版本管理器 (PVM) - 终极版

![Python Version Manager](https://placehold.co/800x200/369/fff?text=PVM+-+Python+Version+Manager)

> 一个强大而灵活的Python版本管理工具，让您可以轻松管理多个Python版本

## 🌟 特性

### 核心功能
- ✅ **多版本管理** - 安装、卸载、切换多个Python版本
- ✅ **项目隔离** - 为不同项目设置独立的Python版本
- ✅ **跨平台支持** - Windows, Linux, macOS 全支持
- ✅ **智能下载** - 自动从Python.org获取版本
- ✅ **环境激活** - 通过环境变量激活Python版本

### 增强功能
- ✨ **分组显示** - 按大版本分组显示可下载版本
- ✨ **过滤功能** - 支持按主版本过滤
- ✨ **已安装标识** - 自动标识已安装版本
- ✨ **多行显示** - 智能分行显示大量版本

## 🚀 快速开始

### 安装

**Windows:**
```powershell
# 双击运行
double_click_install.bat
```

**Linux/macOS:**
```bash
chmod +x install_pvm.sh
./install_pvm.sh
```

**手动安装:**
```bash
pip install -e .
```

### 基本使用

```bash
# 查看所有功能
pvm --help

# 查看已安装版本
pvm list

# 查看可下载版本
pvm ls-remote

# 安装新版本
pvm install 3.9.7

# 切换版本
pvm use 3.9.7

# 激活版本
pvm activate
```

## 🔧 详细功能

### 版本管理
```bash
pvm install 3.9.7     # 安装Python 3.9.7
pvm use 3.9.7         # 切换到Python 3.9.7
pvm uninstall 3.9.7   # 卸载Python 3.9.7
pvm list              # 查看所有已安装版本
```

### 项目配置
```bash
cd my-project
pvm local 3.8.10      # 为项目设置Python版本
pvm global 3.10.2     # 设置全局Python版本
```

### 增强功能
```bash
pvm ls-remote         # 查看所有可下载版本（按大版本分组）
pvm ls-remote 3.9     # 查看3.9.x系列版本
pvm activate          # 激活当前版本（修改环境变量）
```

### 分组显示示例
```
Available remote Python versions:
  3.12.x: 3.12.4 3.12.3 3.12.2 3.12.1 3.12.0
  3.11.x: 3.11.9 3.11.8 3.11.7 3.11.6 3.11.5
  3.10.x: 3.10.14 3.10.13 3.10.12 3.10.11 3.10.10
  ...
```

## 📚 文档

### 快速参考
- [快速参考卡片](QUICK_REFERENCE_CARD.md) - 常用命令速查
- [完整使用指南](PVM_USAGE_GUIDE.md) - 详细使用说明
- [命令速查表](CHEATSHEET.md) - 所有命令汇总

### 详细文档
- [完整教程](TUTORIAL.md) - 逐步学习指南
- [使用示例](EXAMPLES.md) - 实际应用场景
- [新功能示例](NEW_FEATURES_EXAMPLES.md) - 增强功能演示
- [安装指南](INSTALL.md) - 安装方法详解

### 技术文档
- [项目结构](PROJECT_STRUCTURE.md) - 代码组织说明
- [更新日志](CHANGELOG.md) - 版本更新记录
- [打包指南](PACKAGING.md) - 发布包制作说明

## 🛠️ 系统要求

- **Python**: 3.6 或更高版本
- **内存**: 至少 512MB 可用空间
- **磁盘**: 每个Python版本约 100-300MB
- **网络**: 用于下载Python版本

## 📦 安装包

### Windows
- `double_click_install.bat` - 一键安装
- `install_pvm.ps1` - PowerShell脚本

### Linux/macOS
- `install_pvm.sh` - Shell脚本

### 手动
- `pip install -e .` - 直接安装

## 🤝 贡献

欢迎提交Issue和Pull Request来改进PVM！

### 贡献指南
1. Fork项目
2. 创建功能分支
3. 提交更改
4. 发起Pull Request

## 🐛 故障排除

### 常见问题
- **命令不可用**: 重启终端或重新安装
- **权限错误**: 管理员权限运行安装
- **网络错误**: 检查网络连接
- **版本冲突**: 卸载冲突版本后重试

### 调试命令
```bash
# 验证安装
python verify_install.py

# 检查版本
pvm version

# 查看配置
pvm current
```

## 📄 许可证

MIT License - 免费使用

## 🆘 支持

如有问题，请查看:
- [完整使用指南](PVM_USAGE_GUIDE.md)
- [故障排除](PVM_USAGE_GUIDE.md#故障排除)
- 提交GitHub Issue

---

**开始使用PVM管理您的Python版本吧！** 🐍

*享受无缝的Python版本切换体验！*