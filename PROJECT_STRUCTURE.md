# PVM 项目结构

## 目录结构
```
F:\Project\pythonVerson\
├── pvm/                           # PVM主模块
│   ├── __init__.py               # 主程序代码
│   └── __main__.py               # 支持python -m pvm
├── README.md                     # 项目概述
├── PVM_USAGE_GUIDE.md            # 完整使用指南
├── EXAMPLES.md                   # 使用示例
├── NEW_FEATURES_EXAMPLES.md      # 新功能示例
├── TUTORIAL.md                   # 完整教程
├── INTRODUCTION.md               # 快速入门
├── QUICK_START.md                # 快速启动
├── QUICK_REFERENCE_CARD.md       # 快速参考卡片
├── CHEATSHEET.md                 # 命令速查
├── INSTALL.md                    # 安装指南
├── INSTALLATION_GUIDE.md         # 详细安装说明
├── CHANGELOG.md                  # 更新日志
├── PACKAGING.md                  # 打包指南
├── PROJECT_STRUCTURE.md          # 本文档
├── FULL_README.md                # 完整README
├── requirements.txt              # 依赖文件（空）
├── setup.py                      # 安装配置
├── verify_install.py             # 安装验证脚本
├── create_structure.py           # 结构创建脚本
├── restructure.py                # 重构脚本
├── install_pvm.ps1               # Windows安装脚本
├── install_pvm.sh                # Linux/macOS安装脚本
├── double_click_install.bat      # Windows双击安装
└── ...
```

## 核心功能文件

### pvm/__init__.py
- 主要功能实现
- PythonVersionManager类
- 所有命令行功能

### setup.py
- 包安装配置
- 控制台脚本入口点
- 元数据定义

### 安装脚本
- `install_pvm.ps1` - Windows PowerShell安装
- `install_pvm.sh` - Linux/macOS Shell安装
- `double_click_install.bat` - Windows便捷安装

## 配置和数据存储

### 用户配置目录
```
~/.python_version_manager/
├── versions/                     # 安装的Python版本
│   ├── 3.9.7/
│   ├── 3.10.2/
│   └── ...
├── configs/                      # 配置文件
│   ├── global_config.json        # 全局配置
│   ├── project_mappings.json     # 项目版本映射
│   └── installed_versions.json   # 已安装版本列表
└── downloads/                    # 下载缓存
```

## 命令行接口

### 主要命令
- `list` / `ls` - 列出版本
- `install` / `i` - 安装版本
- `use` - 切换版本
- `local` - 项目级设置
- `global` - 全局设置
- `current` - 当前版本
- `version` - PVM版本
- `uninstall` / `rm` - 卸载版本
- `ls-remote` / `list-remote` - 查看可下载版本
- `activate` - 激活当前版本

## 功能特点

### 版本管理
- 安装、卸载、切换Python版本
- 支持项目级和全局版本配置
- 自动版本检测和下载

### 增强功能
- 按大版本分组显示可下载版本
- 环境变量激活功能
- 智能路径管理

### 跨平台支持
- Windows (PowerShell, CMD)
- Linux (bash, zsh)
- macOS (bash, zsh)

## 依赖关系

### 标准库依赖
- os - 文件系统操作
- sys - 系统相关
- argparse - 命令行解析
- subprocess - 子进程管理
- json - 配置文件处理
- pathlib - 路径操作
- platform - 平台识别
- urllib - 网络请求
- zipfile/tarfile - 压缩文件处理

### 无外部依赖
PVM使用纯Python标准库，无需安装额外包。

## 扩展性

### 模块化设计
- PythonVersionManager类封装核心功能
- 易于扩展新功能
- 清晰的代码结构

### 可定制性
- 配置文件可自定义
- 支持项目级配置
- 灵活的版本管理策略