# PVM 发布包制作指南

## 打包为PyPI发布的步骤

如果你想将PVM发布到PyPI，需要执行以下步骤：

### 1. 安装打包工具
```bash
pip install build twine
```

### 2. 构建发布包
```bash
python -m build
```

### 3. 检查包信息
```bash
twine check dist/*
```

### 4. 上传到PyPI (需要账户)
```bash
twine upload dist/*
```

## 为不同操作系统创建便捷安装包

### Windows 安装包
- `double_click_install.bat` - 双击安装批处理
- `install_pvm.ps1` - PowerShell安装脚本

### Linux/macOS 安装包
- `install_pvm.sh` - Shell安装脚本

## 便携式安装

### 创建便携式版本
```bash
# 创建独立的可分发版本
pip install --target ./pvm_portable -r requirements.txt
```

### 创建requirements.txt文件
```txt
# F:\Project\pythonVerson\requirements.txt
# PVM 无外部依赖，仅使用标准库
```

## 项目结构总览

```
F:\Project\pythonVerson\
├── pvm/                    # 主模块目录
│   ├── __init__.py        # 主程序代码
│   └── __main__.py        # 支持python -m pvm
├── README.md              # 项目说明
├── CHANGELOG.md           # 更新日志
├── INSTALL.md             # 安装指南
├── EXAMPLES.md            # 使用示例
├── NEW_FEATURES_EXAMPLES.md # 新功能示例
├── TUTORIAL.md            # 完整教程
├── CHEATSHEET.md          # 快速参考
├── QUICK_START.md         # 快速开始
├── PACKAGING.md           # 打包指南
├── setup.py               # 安装配置
├── install_pvm.ps1        # Windows安装脚本
├── install_pvm.sh         # Linux/macOS安装脚本
├── double_click_install.bat # Windows双击安装
├── verify_install.py      # 安装验证脚本
└── ...
```

## 发布版本标签

### 版本号规则
- 主版本号：重大功能更新
- 次版本号：新增功能
- 修订号：错误修复

### 标签格式
```bash
git tag -a v1.1.0 -m "PVM v1.1.0: Enhanced ls-remote with grouped display"
git push origin v1.1.0
```

## 自动化安装脚本

### Windows自动化安装
```powershell
# 一键安装脚本
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/your-repo/pvm/main/install_pvm.ps1" -OutFile "install_pvm.ps1"
.\install_pvm.ps1
```

### Linux/macOS自动化安装
```bash
curl -fsSL https://raw.githubusercontent.com/your-repo/pvm/main/install_pvm.sh -o install_pvm.sh
chmod +x install_pvm.sh
./install_pvm.sh
```