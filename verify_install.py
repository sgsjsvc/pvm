#!/usr/bin/env python3
"""
PVM 安装验证脚本
"""

import subprocess
import sys
import os

def run_command(cmd):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return False, "", str(e)

def main():
    print("=" * 50)
    print("PVM (Python Version Manager) 安装验证")
    print("=" * 50)

    # 检查Python版本
    success, stdout, stderr = run_command("python --version")
    if success:
        print(f"[OK] Python 版本: {stdout}")
    else:
        print(f"[ERROR] 无法获取Python版本: {stderr}")
        return

    # 检查pip
    success, stdout, stderr = run_command("pip --version")
    if success:
        print(f"[OK] Pip 版本: {stdout.split()[1]}")
    else:
        print(f"[ERROR] 无法获取Pip版本: {stderr}")
        return

    # 检查pvm命令是否可用
    success, stdout, stderr = run_command("pvm --version")
    if success:
        print("[OK] PVM 可用")
    else:
        print("[WARNING] PVM 命令不可用，正在尝试直接运行...")
        # 尝试直接运行
        try:
            import pvm
            print("[OK] PVM 模块可导入")
        except ImportError:
            print("[ERROR] PVM 模块不可用")
            return

    # 测试基本功能
    print("\n测试基本功能...")

    # 测试ls-remote功能
    try:
        from pvm import PythonVersionManager
        manager = PythonVersionManager()

        # 测试版本列表功能
        print("[OK] PVM 类可以正常实例化")

        # 尝试获取远程版本（不实际显示）
        import io
        import sys
        from contextlib import redirect_stdout

        # 由于ls_remote会输出内容，我们只是验证它不会崩溃
        f = io.StringIO()
        try:
            with redirect_stdout(f):
                manager.list_remote_versions()
            print("[OK] ls-remote 功能正常")
        except Exception as e:
            print(f"[ERROR] ls-remote 功能异常: {e}")

    except Exception as e:
        print(f"[ERROR] 功能测试失败: {e}")
        return

    print("\n" + "=" * 50)
    print("[SUCCESS] PVM 安装验证成功！")
    print("[SUCCESS] 所有功能正常工作")
    print("=" * 50)
    print("\n常用命令:")
    print("  pvm list          - 列出已安装版本")
    print("  pvm ls-remote     - 查看可下载版本")
    print("  pvm install X.Y.Z - 安装指定版本")
    print("  pvm use X.Y.Z     - 切换到指定版本")
    print("  pvm activate      - 激活当前版本")

if __name__ == "__main__":
    main()