#!/usr/bin/env python3
"""
简单Python版本切换器 - 自动检测并切换Python版本
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
import re

def find_python_versions():
    """自动搜索系统中的Python版本"""
    versions = {}

    # 首先检查系统PATH中的Python
    try:
        result = subprocess.run(["where", "python"], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            for line in result.stdout.strip().split('\n'):
                exe_path = Path(line.strip())
                if exe_path.exists():
                    try:
                        # 获取版本信息
                        ver_result = subprocess.run([str(exe_path), "--version"],
                                                  capture_output=True, text=True, timeout=5)
                        if ver_result.returncode == 0:
                            # 提取版本号
                            ver_text = ver_result.stdout.strip()
                            version_match = re.search(r'(\d+\.\d+(?:\.\d+)?)', ver_text)
                            if version_match:
                                version = version_match.group(1)
                                versions[version] = exe_path
                    except:
                        pass
    except:
        pass

    # 搜索常见路径
    search_paths = [
        Path.home() / ".pyenv" / "versions",
        Path("C:/Python*"),
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Python",
        Path(os.environ.get("PROGRAMFILES", "")) / "Python*",
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Python*",
    ]

    # Windows特定路径
    if platform.system() == "Windows":
        # 搜索用户安装的Python
        local_python_path = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Python"
        if local_python_path.exists():
            for python_dir in local_python_path.glob("*"):
                if python_dir.is_dir():
                    exe_path = python_dir / "python.exe"
                    if exe_path.exists():
                        # 提取版本号
                        version_match = re.search(r'(\d+\.\d+(?:\.\d+)?)', python_dir.name)
                        if version_match:
                            version = version_match.group(1)
                            if version not in versions:  # 避免重复
                                versions[version] = exe_path

        # 搜索系统安装的Python
        program_files = Path(os.environ.get("PROGRAMFILES", ""))
        for pf_path in [program_files, program_files.with_name(program_files.name + " (x86)")]:
            if pf_path.exists():
                for python_dir in pf_path.glob("Python*"):
                    if python_dir.is_dir():
                        exe_path = python_dir / "python.exe"
                        if exe_path.exists():
                            version_match = re.search(r'(\d+\.\d+(?:\.\d+)?)', python_dir.name)
                            if version_match:
                                version = version_match.group(1)
                                if version not in versions:  # 避免重复
                                    versions[version] = exe_path

    return versions

def list_versions():
    """列出所有找到的Python版本"""
    print("[SEARCH] Searching for Python versions in system...")
    versions = find_python_versions()

    if not versions:
        print("[ERROR] No Python versions found")
        print("\nTips:")
        print("- Make sure Python is properly installed")
        print("- Common paths: C:\\Python*, %LOCALAPPDATA%\\Programs\\Python")
        return

    print(f"\n[FOUND] Found {len(versions)} Python versions:")
    print("-" * 50)

    # 按版本号排序
    sorted_versions = sorted(versions.keys(), key=lambda x: [int(i) for i in x.split('.')])

    for version in sorted_versions:
        exe_path = versions[version]
        try:
            result = subprocess.run([str(exe_path), "--version"],
                                  capture_output=True, text=True, timeout=5)
            version_info = result.stdout.strip() if result.stdout else "Unknown"
        except:
            version_info = "Cannot get version info"

        print(f"  {version:<10} -> {exe_path}")
        print(f"{'':<12}    {version_info}")

    print("-" * 50)

def switch_python_version(target_version):
    """切换到指定版本（通过修改当前会话的PATH）"""
    versions = find_python_versions()

    if not versions:
        print("[ERROR] No Python versions found")
        return False

    # 查找最接近的版本
    matched_version = None
    for version in versions:
        if target_version in version or version.startswith(target_version):
            matched_version = version
            break

    if not matched_version:
        print(f"[ERROR] No matching version found for '{target_version}'")
        print("Available versions:")
        for version in sorted(versions.keys()):
            print(f"  - {version}")
        return False

    exe_path = versions[matched_version]
    python_dir = exe_path.parent
    scripts_dir = python_dir / "Scripts"

    # 更新当前会话的PATH
    current_path = os.environ.get("PATH", "").split(os.pathsep)

    # 移除现有的Python路径
    filtered_path = [p for p in current_path
                    if not re.search(r'python|Python|AppData.*Python', p, re.I)]

    # 添加新的Python路径到开头
    new_paths = [str(scripts_dir), str(python_dir)] + filtered_path
    os.environ["PATH"] = os.pathsep.join(new_paths)

    print(f"[SUCCESS] Switched to Python {matched_version}")
    print(f"[PATH] Python path: {exe_path}")
    print(f"[PATH] Scripts path: {scripts_dir}")

    # 验证切换
    try:
        result = subprocess.run(["python", "--version"],
                              capture_output=True, text=True, timeout=5)
        print(f"[VERIFIED] Result: {result.stdout.strip()}")
    except:
        print("[WARNING] Verification failed, may need to restart terminal")

    print("\n[INFO] Note: This change is only effective for current terminal session")
    print("   To make it permanent, add the following paths to system environment variables:")
    print(f"   - {python_dir}")
    print(f"   - {scripts_dir}")

    return True

def main():
    if len(sys.argv) < 2:
        print("[INFO] Simple Python Version Switcher")
        print("=" * 50)
        print("  python easy_python_switcher.py list           # List all Python versions")
        print("  python easy_python_switcher.py switch <ver>   # Switch to specified version")
        print("  python easy_python_switcher.py current        # Show current version")
        print("")
        print("Examples:")
        print("  python easy_python_switcher.py switch 3.9     # Switch to Python 3.9")
        print("  python easy_python_switcher.py switch 39      # Switch to Python 3.9")
        print("=" * 50)
        return

    command = sys.argv[1].lower()

    if command == "list":
        list_versions()
    elif command == "switch":
        if len(sys.argv) < 3:
            print("[ERROR] Please specify the version to switch to")
            print("   Example: python easy_python_switcher.py switch 3.9")
        else:
            target_version = sys.argv[2]
            switch_python_version(target_version)
    elif command == "current":
        try:
            result = subprocess.run(["python", "--version"],
                                  capture_output=True, text=True, timeout=5)
            print(f"[CURRENT] Current Python version: {result.stdout.strip()}")

            # 尝试获取Python路径
            which_result = subprocess.run(["where", "python"],
                                        capture_output=True, text=True, timeout=5)
            if which_result.returncode == 0:
                print(f"[PATH] Current Python path: {which_result.stdout.strip()}")
        except:
            print("[ERROR] Cannot find current Python version")
    else:
        print(f"[ERROR] Unknown command: {command}")
        print("   Use 'list', 'switch', or 'current'")

if __name__ == "__main__":
    main()