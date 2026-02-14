#!/usr/bin/env python3
"""
简单Python版本切换器 - 一键切换Python版本
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
import json
import shutil

class SimplePythonSwitcher:
    def __init__(self):
        self.home_dir = Path.home()
        self.switcher_dir = self.home_dir / ".simple_python_switcher"
        self.versions_dir = self.switcher_dir / "versions"
        self.current_link = self.switcher_dir / "current"

        self.setup_directories()
        self.detect_system_python()

    def setup_directories(self):
        """创建必要的目录"""
        self.switcher_dir.mkdir(exist_ok=True)
        self.versions_dir.mkdir(exist_ok=True)

    def detect_system_python(self):
        """检测系统Python"""
        system_python = Path(sys.executable)
        print(f"系统Python位置: {system_python}")

        # 创建符号链接或复制系统Python到版本目录
        system_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
        system_dest = self.versions_dir / f"system_{system_version}"

        if not system_dest.exists():
            system_dest.mkdir(exist_ok=True)
            # 复制Python可执行文件
            python_exe = system_python
            target_exe = system_dest / python_exe.name
            if not target_exe.exists():
                try:
                    shutil.copy2(python_exe, target_exe)
                    print(f"已复制系统Python到版本库: {system_dest}")
                except:
                    pass

    def list_versions(self):
        """列出所有可用的Python版本"""
        print("可用的Python版本:")
        print(f"  system - 系统Python ({sys.version})")

        for version_dir in self.versions_dir.iterdir():
            if version_dir.is_dir() and version_dir.name != "current":
                version_name = version_dir.name
                if version_name.startswith("system_"):
                    continue
                print(f"  {version_name}")

    def switch_to_version(self, version):
        """切换到指定版本"""
        if version == "system":
            # 恢复系统Python
            if self.current_link.exists():
                if self.current_link.is_symlink():
                    self.current_link.unlink()
                else:
                    shutil.rmtree(self.current_link)

            print("已切换回系统Python")
            return

        version_path = self.versions_dir / version
        if not version_path.exists():
            print(f"错误: Python版本 '{version}' 不存在")
            print("请先安装该版本或使用 'list' 查看可用版本")
            return

        # 删除当前链接
        if self.current_link.exists():
            if self.current_link.is_symlink():
                self.current_link.unlink()
            else:
                shutil.rmtree(self.current_link)

        # 创建新的符号链接或复制
        try:
            os.symlink(version_path, self.current_link)
            print(f"已切换到Python {version}")
        except:
            # 如果符号链接失败，创建副本
            shutil.copytree(version_path, self.current_link)
            print(f"已切换到Python {version} (使用副本)")

    def get_current_version_path(self):
        """获取当前版本的路径"""
        if self.current_link.exists():
            return str(self.current_link.resolve())
        else:
            return sys.executable

def main():
    if len(sys.argv) < 2:
        print("用法:")
        print("  python simple_python_switcher.py list          # 列出所有版本")
        print("  python simple_python_switcher.py switch <ver>  # 切换到指定版本")
        print("  python simple_python_switcher.py current       # 显示当前版本")
        return

    switcher = SimplePythonSwitcher()
    command = sys.argv[1]

    if command == "list":
        switcher.list_versions()
    elif command == "switch":
        if len(sys.argv) < 3:
            print("请指定要切换到的版本")
            return
        version = sys.argv[2]
        switcher.switch_to_version(version)
    elif command == "current":
        path = switcher.get_current_version_path()
        print(f"当前Python路径: {path}")
        # 尝试执行Python版本命令
        try:
            result = subprocess.run([path, "--version"], capture_output=True, text=True)
            print(f"版本信息: {result.stdout.strip()}")
        except:
            print("无法获取版本信息")
    else:
        print("未知命令。使用 'list', 'switch' 或 'current'")

if __name__ == "__main__":
    main()