#!/bin/bash

# Shell 安装脚本 for Linux/macOS
echo "=========================================="
echo "Python Version Manager (PVM) 安装脚本"
echo "=========================================="

# 检查是否已安装Python
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到python3"
    echo "请先安装Python 3.x"
    exit 1
fi

echo "检测到Python版本: $(python3 --version)"

# 检查当前目录是否存在必要文件
if [ ! -f "setup.py" ]; then
    echo "错误: 当前目录中未找到setup.py文件"
    exit 1
fi

echo
echo "正在安装PVM..."

# 安装PVM
if pip3 install -e . > /dev/null 2>&1; then
    echo "PVM 安装成功！"
else
    echo "安装过程中出现错误"
    exit 1
fi

echo
echo "=========================================="
echo "安装完成！"
echo "=========================================="
echo "现在你可以使用以下命令："
echo
echo "  pvm list          - 列出所有已安装的Python版本"
echo "  pvm ls-remote     - 查看可下载的Python版本"
echo "  pvm install 3.9.7 - 安装Python 3.9.7"
echo "  pvm use 3.9.7     - 切换到Python 3.9.7"
echo "  pvm --help        - 显示所有可用命令"
echo
echo "提示：如果无法使用pvm命令，请尝试重启终端或运行："
echo "  source ~/.bashrc  (或 ~/.zshrc)"