# PVM (Python Version Manager) 完整使用指南

## 目录
1. [简介](#简介)
2. [安装方法](#安装方法)
3. [基本命令](#基本命令)
4. [版本管理](#版本管理)
5. [项目配置](#项目配置)
6. [增强功能](#增强功能)
7. [实用示例](#实用示例)
8. [故障排除](#故障排除)

## 简介

PVM (Python Version Manager) 是一个强大的Python版本管理工具，允许您在多个Python版本之间轻松切换，特别适合需要在不同项目中使用不同Python版本的开发者。

### 主要特性
- ✅ 安装、卸载、切换多个Python版本
- ✅ 为不同项目设置独立的Python版本
- ✅ 跨平台支持 (Windows, Linux, macOS)
- ✅ 智能下载和安装机制
- ✅ 按大版本分组显示可下载版本
- ✅ 环境变量激活功能

## 安装方法

### Windows 安装

**方法1: 双击安装**
- 双击 `double_click_install.bat` 文件

**方法2: PowerShell安装**
```powershell
powershell -ExecutionPolicy Bypass -File .\install_pvm.ps1
```

**方法3: 手动安装**
```powershell
cd F:\Project\pythonVerson
pip install -e .
```

### Linux/macOS 安装

```bash
# 使脚本可执行
chmod +x install_pvm.sh

# 运行安装脚本
./install_pvm.sh
```

### 验证安装
```bash
pvm --help
```

## 基本命令

### 查看版本信息
```bash
# 查看所有已安装的Python版本
pvm list
# 或
pvm ls

# 查看当前使用的Python版本
pvm current

# 查看PVM版本
pvm version
```

**输出示例:**
```
Available Python versions:
  system (3.12.4)
  3.9.7 *
```
星号(*)表示当前使用的版本。

## 版本管理

### 安装新版本
```bash
# 安装特定版本
pvm install 3.9.7

# 安装多个版本
pvm install 3.8.10
pvm install 3.10.2
```

### 切换版本
```bash
# 切换到指定版本
pvm use 3.9.7
```

### 卸载版本
```bash
# 卸载指定版本
pvm uninstall 3.9.7
# 或
pvm rm 3.9.7
```

## 项目配置

### 为项目设置Python版本
```bash
# 进入项目目录
cd my-project

# 设置项目专用Python版本
pvm local 3.9.7
```

### 设置全局Python版本
```bash
# 设置全局默认版本
pvm global 3.10.2
```

## 增强功能

### 查看可下载的Python版本

**查看所有可用版本 (按大版本分组):**
```bash
pvm ls-remote
```

**输出示例:**
```
Available remote Python versions:
  3.12.x: 3.12.4 3.12.3 3.12.2 3.12.1 3.12.0
  3.11.x: 3.11.9 3.11.8 3.11.7 3.11.6 3.11.5
  3.10.x: 3.10.14 3.10.13 3.10.12 3.10.11 3.10.10
  ...
```

**按主版本过滤:**
```bash
# 查看3.9.x系列版本
pvm ls-remote 3.9

# 查看3.10.x系列版本
pvm ls-remote 3.10
```

**输出示例:**
```
Available remote Python versions:
  3.9.x: 3.9.19 3.9.18 3.9.17 3.9.16 3.9.15
         3.9.14 3.9.13 3.9.12 3.9.11 3.9.10
         3.9.9 3.9.8 3.9.7 3.9.6 3.9.5
         ...
```

### 激活当前Python版本

**激活当前设置的版本:**
```bash
pvm activate
```

**Windows PowerShell输出示例:**
```
Set PATH to use Python 3.9.7:
  $env:PATH = "C:\Users\username\.python_version_manager\versions\3.9.7\Scripts;C:\Users\username\.python_version_manager\versions\3.9.7;$env:PATH"
Or in Command Prompt: set PATH=C:\Users\username\.python_version_manager\versions\3.9.7\Scripts;C:\Users\username\.python_version_manager\versions\3.9.7;%PATH%
```

**Linux/macOS输出示例:**
```
To use Python 3.9.7 in current session:
  export PATH="/home/user/.python_version_manager/versions/3.9.7/bin:/home/user/.python_version_manager/versions/3.9.7/bin:$PATH"
This modifies your PATH to prioritize Python 3.9.7
```

## 实用示例

### 示例1: 新项目开发
```bash
# 创建新项目
mkdir my-web-app
cd my-web-app

# 为项目设置Python版本
pvm local 3.9.7

# 激活版本
pvm activate

# 验证版本
python --version

# 创建虚拟环境
python -m venv venv
```

### 示例2: 多项目管理
```bash
# 项目A需要Python 3.8
cd project-a
pvm local 3.8.10
pvm activate
python --version  # 输出: Python 3.8.10

# 项目B需要Python 3.10
cd project-b
pvm local 3.10.2
pvm activate
python --version  # 输出: Python 3.10.2
```

### 示例3: 版本测试
```bash
# 查看最新版本
pvm ls-remote | head -10

# 安装几个版本进行测试
pvm install 3.11.9
pvm install 3.10.14

# 在版本间切换测试
pvm use 3.11.9
pvm activate
python -c "import sys; print(sys.version)"

pvm use 3.10.14
pvm activate
python -c "import sys; print(sys.version)"
```

### 示例4: 项目迁移
```bash
# 查看项目当前Python版本需求
cat requirements.txt

# 查找兼容的Python版本
pvm ls-remote 3.9

# 安装并设置
pvm install 3.9.19
pvm local 3.9.19
pvm activate
```

## 故障排除

### 常见问题

**Q: 安装后pvm命令不可用**
A: 重启终端或重新打开PowerShell/CMD窗口

**Q: 安装新版本失败**
A: 检查网络连接，某些版本可能需要管理员权限

**Q: 版本切换后python版本未改变**
A: 运行 `pvm activate` 来激活当前版本

**Q: 磁盘空间不足**
A: 卸载不需要的Python版本 `pvm uninstall [version]`

**Q: 权限错误**
A: Windows上可能需要管理员权限，Linux上可能需要sudo

### 验证设置
```bash
# 检查PVM配置
pvm current

# 检查实际Python版本
python --version

# 检查Python路径
where python  # Windows
which python  # Linux/macOS
```

### 重置配置
```bash
# 切换回系统Python
pvm use system

# 清理配置（谨慎使用）
# 删除 ~/.python_version_manager/ 目录
```

## 命令速查表

| 命令 | 描述 | 示例 |
|------|------|------|
| `pvm list` / `pvm ls` | 列出已安装版本 | `pvm list` |
| `pvm current` | 显示当前版本 | `pvm current` |
| `pvm version` | 显示PVM版本 | `pvm version` |
| `pvm install <version>` | 安装版本 | `pvm install 3.9.7` |
| `pvm use <version>` | 切换版本 | `pvm use 3.9.7` |
| `pvm uninstall <version>` | 卸载版本 | `pvm uninstall 3.9.7` |
| `pvm local <version>` | 项目级设置 | `pvm local 3.8.10` |
| `pvm global <version>` | 全局设置 | `pvm global 3.10.2` |
| `pvm ls-remote` | 查看可下载版本 | `pvm ls-remote` |
| `pvm ls-remote <filter>` | 按版本过滤 | `pvm ls-remote 3.9` |
| `pvm activate` | 激活当前版本 | `pvm activate` |

## 高级用法

### 批量操作
```bash
# 一次性安装多个版本
for version in 3.8.10 3.9.7 3.10.2; do
    pvm install $version
done
```

### 脚本集成
```bash
# 在部署脚本中使用
#!/bin/bash
pvm use 3.9.7
pvm activate
python deploy.py
```

### CI/CD 集成
```yaml
# GitHub Actions 示例
- name: Setup Python
  run: |
    pvm install 3.9.7
    pvm use 3.9.7
    pvm activate
```

## 卸载PVM

### 卸载PVM本身
```bash
pip uninstall python-version-manager
```

### 清理PVM数据 (可选)
删除用户目录下的配置文件夹：
- Windows: `C:\Users\[用户名]\.python_version_manager\`
- Linux/macOS: `~/.python_version_manager/`

## 小贴士

1. **最佳实践**: 每个项目开始时都使用 `pvm local [version]` 设置Python版本
2. **版本锁定**: 在项目文档中记录所需Python版本
3. **定期清理**: 定期卸载不再需要的Python版本以节省空间
4. **环境激活**: 使用 `pvm activate` 确保当前会话使用正确的Python版本

---

**祝您使用PVM愉快！** 🐍