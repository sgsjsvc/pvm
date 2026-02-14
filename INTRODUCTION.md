# Python版本管理器 (PVM)

PVM (Python Version Manager) 是一个轻量级的Python版本管理工具，旨在帮助开发者轻松地在不同Python版本之间切换。

## 主要特性

- ✅ 跨平台支持 (Windows, macOS, Linux)
- ✅ 简单的命令行界面
- ✅ 支持安装、卸载Python版本
- ✅ 项目级Python版本配置
- ✅ 全局Python版本设置
- ✅ 自动化下载和安装流程

## 安装

### 方法1：直接使用（无需安装）
```bash
python -m pvm [command]
```

### 方法2：通过pip安装（推荐）
```bash
pip install python-version-manager
```

然后就可以直接使用：
```bash
pvm [command]
```

## 快速开始

1. 查看当前Python版本：
```bash
pvm current
```

2. 安装一个新的Python版本：
```bash
pvm install 3.9.7
```

3. 切换到该版本：
```bash
pvm use 3.9.7
```

4. 查看所有已安装的版本：
```bash
pvm list
```

## 命令概览

| 命令 | 描述 |
|------|------|
| `pvm list` / `pvm ls` | 列出所有已安装的Python版本 |
| `pvm install <version>` / `pvm i <version>` | 安装指定版本的Python |
| `pvm use <version>` | 切换到指定版本 |
| `pvm local <version>` | 为当前项目设置Python版本 |
| `pvm global <version>` | 设置全局Python版本 |
| `pvm current` | 显示当前Python版本 |
| `pvm version` | 显示PVM版本 |
| `pvm uninstall <version>` / `pvm rm <version>` | 卸载指定版本 |

## 使用场景

PVM特别适合以下场景：
- 需要在多个Python版本间切换的开发者
- 维护多个使用不同Python版本的项目
- 测试代码在不同Python版本下的兼容性
- 快速尝试新的Python版本

## 许可证

MIT License