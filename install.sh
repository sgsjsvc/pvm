#!/bin/bash

# PVM (Python Version Manager) 安装脚本

set -e  # 遇到错误时退出

echo "Installing Python Version Manager..."

# 检查是否已安装Python
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed"
    exit 1
fi

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 检查当前目录是否存在setup.py
if [ ! -f "$SCRIPT_DIR/setup.py" ]; then
    echo "Error: setup.py not found in current directory"
    exit 1
fi

# 安装PVM
cd "$SCRIPT_DIR"
pip install -e .

echo "Python Version Manager installed successfully!"
echo "You can now use 'pvm' command from anywhere in your system."
echo ""
echo "Quick start:"
echo "  pvm list          # List all installed Python versions"
echo "  pvm install 3.9.7 # Install Python 3.9.7"
echo "  pvm use 3.9.7     # Switch to Python 3.9.7"
echo "  pvm --help        # Show all available commands"