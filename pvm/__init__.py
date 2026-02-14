#!/usr/bin/env python3
"""
Python Version Manager - A tool to manage multiple Python versions
"""

import os
import sys
import argparse
import subprocess
import json
from pathlib import Path
import shutil
import platform
import urllib.request
import urllib.parse
import zipfile
import tarfile
from typing import Optional
import re


class PythonVersionManager:
    def __init__(self):
        self.home_dir = Path.home()
        self.manager_dir = self.home_dir / ".python_version_manager"
        self.versions_dir = self.manager_dir / "versions"
        self.configs_dir = self.manager_dir / "configs"
        self.downloads_dir = self.manager_dir / "downloads"

        self.global_config_file = self.configs_dir / "global_config.json"
        self.project_mappings_file = self.configs_dir / "project_mappings.json"
        self.installed_versions_file = self.configs_dir / "installed_versions.json"

        self.setup_directories()
        self.load_configs()

    def setup_directories(self):
        """创建必要的目录结构"""
        self.manager_dir.mkdir(exist_ok=True)
        self.versions_dir.mkdir(exist_ok=True)
        self.configs_dir.mkdir(exist_ok=True)
        self.downloads_dir.mkdir(exist_ok=True)

    def load_configs(self):
        """加载配置文件"""
        # 初始化全局配置
        if not self.global_config_file.exists():
            self.global_config = {
                "default_version": "system",
                "current_version": "system",
                "auto_switch": True
            }
            self.save_global_config()
        else:
            with open(self.global_config_file, 'r') as f:
                self.global_config = json.load(f)

        # 初始化项目映射配置
        if not self.project_mappings_file.exists():
            self.project_mappings = {}
            self.save_project_mappings()
        else:
            with open(self.project_mappings_file, 'r') as f:
                self.project_mappings = json.load(f)

        # 初始化已安装版本列表
        if not self.installed_versions_file.exists():
            self.installed_versions = []
            self.save_installed_versions()
        else:
            with open(self.installed_versions_file, 'r') as f:
                self.installed_versions = json.load(f)

    def save_global_config(self):
        """保存全局配置"""
        with open(self.global_config_file, 'w') as f:
            json.dump(self.global_config, f, indent=2)

    def save_project_mappings(self):
        """保存项目映射配置"""
        with open(self.project_mappings_file, 'w') as f:
            json.dump(self.project_mappings, f, indent=2)

    def save_installed_versions(self):
        """保存已安装版本列表"""
        with open(self.installed_versions_file, 'w') as f:
            json.dump(self.installed_versions, f, indent=2)

    def list_versions(self):
        """列出所有已安装的Python版本"""
        print("Available Python versions:")
        print(f"  system ({platform.python_version()})")

        for version_dir in self.versions_dir.iterdir():
            if version_dir.is_dir():
                version = version_dir.name
                marker = " *" if version == self.global_config.get('current_version') else ""
                print(f"  {version}{marker}")

        # 检查是否有孤立的安装目录
        for ver in self.installed_versions:
            version_path = self.versions_dir / ver
            if not version_path.exists():
                print(f"  {ver} (missing installation)")

    def install_version(self, version: str):
        """安装指定的Python版本"""
        if version in self.installed_versions:
            print(f"Python {version} is already installed.")
            return

        print(f"Installing Python {version}...")

        # 构建下载链接
        os_name = platform.system().lower()
        arch = platform.machine().lower()

        # 根据操作系统和架构构建下载链接
        download_url = self.build_download_url(version, os_name, arch)

        if not download_url:
            print(f"Could not determine download URL for Python {version} on {os_name} {arch}")
            print("Supported formats might be different, please check Python.org")
            return

        # 下载Python发行版
        download_path = self.download_python(version, download_url)
        if not download_path:
            print(f"Failed to download Python {version}")
            return

        # 解压并安装到版本目录
        version_path = self.versions_dir / version
        if self.extract_python(download_path, version_path, os_name):
            self.installed_versions.append(version)
            self.save_installed_versions()
            print(f"Successfully installed Python {version}")
        else:
            print(f"Failed to install Python {version}")

    def build_download_url(self, version: str, os_name: str, arch: str) -> Optional[str]:
        """根据版本号、操作系统和架构构建下载URL"""
        # 移除版本中的字母后缀 (如 3.9.7a1 -> 3.9.7)
        clean_version = ''.join([c for c in version if c.isdigit() or c == '.'])
        if clean_version.count('.') < 2:
            clean_version += ".0"  # 补全版本号格式

        if os_name == "windows":
            if arch in ['x86_64', 'AMD64']:
                arch_suffix = "amd64"
                installer_ext = ".exe"
            else:
                arch_suffix = "win32"
                installer_ext = ".exe"

            # 尝试多种URL格式
            url_options = [
                f"https://www.python.org/ftp/python/{clean_version}/python-{clean_version}-{arch_suffix}.exe",
                f"https://www.python.org/ftp/python/{clean_version}/python-{clean_version}{installer_ext}.{arch_suffix}",
                f"https://www.python.org/ftp/python/{clean_version}/python-{clean_version}-embed-{arch_suffix}.zip"
            ]

            for url in url_options:
                try:
                    urllib.request.urlopen(url)
                    return url
                except:
                    continue
            return None

        elif os_name == "darwin":  # macOS
            url_options = [
                f"https://www.python.org/ftp/python/{clean_version}/python-{clean_version}-macos11.pkg",
                f"https://www.python.org/ftp/python/{clean_version}/python-{clean_version}-macosx10.9.pkg"
            ]

            for url in url_options:
                try:
                    urllib.request.urlopen(url)
                    return url
                except:
                    continue
            return None

        elif os_name == "linux":
            # 对于Linux，下载源码包
            url = f"https://www.python.org/ftp/python/{clean_version}/Python-{clean_version}.tgz"
            try:
                urllib.request.urlopen(url)
                return url
            except:
                return None
        else:
            print(f"Unsupported operating system: {os_name}")
            return None

    def download_python(self, version: str, url: str) -> Optional[Path]:
        """下载Python发行版"""
        filename = url.split('/')[-1]
        download_path = self.downloads_dir / filename

        print(f"Downloading from {url}...")

        try:
            # 显示下载进度
            def reporthook(block_num, block_size, total_size):
                percent = min(100, (block_num * block_size * 100) / total_size) if total_size > 0 else 0
                print(f"\rDownload progress: {percent:.1f}%", end='', flush=True)

            urllib.request.urlretrieve(url, str(download_path), reporthook=reporthook)
            print("")  # 换行
            print(f"Downloaded to {download_path}")
            return download_path
        except Exception as e:
            print(f"\nDownload failed: {e}")
            return None

    def extract_python(self, archive_path: Path, target_dir: Path, os_name: str) -> bool:
        """解压Python发行版到目标目录"""
        try:
            target_dir.mkdir(parents=True, exist_ok=True)

            if archive_path.suffix == '.zip':
                with zipfile.ZipFile(archive_path, 'r') as zip_ref:
                    zip_ref.extractall(target_dir)
            elif archive_path.suffix == '.exe' and os_name == "windows":
                # Windows可执行文件安装 - 这可能需要管理员权限
                print(f"Installing {archive_path} to {target_dir}")
                print("This might take a few minutes...")
                # 使用静默安装参数
                result = subprocess.run([
                    str(archive_path),
                    f'/quiet',
                    f'TargetDir={target_dir}',
                    f'InstallAllUsers=0'
                ], check=True)
            elif archive_path.suffix == '.pkg' and os_name == "darwin":
                # macOS PKG安装 - 需要管理员权限
                print(f"Installing {archive_path} (may require password)")
                result = subprocess.run([
                    'installer',
                    '-pkg', str(archive_path),
                    '-target', str(target_dir)
                ], check=True)
            elif archive_path.suffix in ['.tgz', '.tar.gz']:
                # Linux源码包
                print("Extracting source code...")
                with tarfile.open(archive_path, 'r:gz') as tar_ref:
                    tar_ref.extractall(target_dir.parent)  # 解压到父目录

                # 源码包解压后通常会有包含版本号的目录名
                extracted_name = f"Python-{archive_path.stem.replace('.tgz', '')}"
                extracted_dir = target_dir.parent / extracted_name

                if extracted_dir.exists():
                    # 重命名到目标目录
                    extracted_dir.rename(target_dir)

                    # 如果是Linux，尝试编译安装
                    if os_name == "linux":
                        self.compile_python_from_source(target_dir)
            else:
                print(f"Unsupported archive format: {archive_path.suffix}")
                return False

            return True
        except Exception as e:
            print(f"Extraction/installation failed: {e}")
            # 清理失败的安装
            if target_dir.exists():
                import shutil
                shutil.rmtree(target_dir, ignore_errors=True)
            return False

    def compile_python_from_source(self, source_dir: Path):
        """从源码编译Python（主要用于Linux）"""
        print("Compiling Python from source...")

        try:
            # 进入源码目录
            os.chdir(source_dir)

            # 配置编译选项
            result = subprocess.run(['./configure', f'--prefix={source_dir}'], check=True)

            # 编译（使用多核加速）
            cpu_count = os.cpu_count() or 1
            result = subprocess.run(['make', f'-j{cpu_count}'], check=True)

            # 安装
            result = subprocess.run(['make', 'install'], check=True)

            print("Compilation and installation completed successfully")
        except subprocess.CalledProcessError as e:
            print(f"Compilation failed: {e}")
        except FileNotFoundError:
            print("Required build tools not found. Install gcc, make, libssl-dev, zlib1g-dev, etc.")
        finally:
            # 返回原始目录
            os.chdir(Path.cwd().parent)

    def use_version(self, version: str):
        """切换当前使用的Python版本"""
        if version == "system":
            self.global_config['current_version'] = "system"
            self.save_global_config()
            print("Switched to system Python")
            print(f"Version: {platform.python_version()}")
            return

        if version not in self.installed_versions:
            print(f"Python {version} is not installed. Available versions:")
            for v in self.installed_versions:
                print(f"  {v}")
            return

        # 更新全局配置
        self.global_config['current_version'] = version
        self.save_global_config()

        print(f"Switched to Python {version}")

        # 提供关于如何使更改永久生效的说明
        self.print_activation_instructions(version)

    def print_activation_instructions(self, version: str):
        """打印激活说明"""
        version_path = self.versions_dir / version
        if not version_path.exists():
            print(f"Warning: Python {version} installation directory not found!")
            return

        os_name = platform.system().lower()
        print(f"Python {version} is located at: {version_path}")

        if os_name == "windows":
            print("\nTo use this version in current session:")
            print(f"  Add {version_path} to your PATH environment variable")
            print("  Or create an alias/function in your shell")
        else:
            print("\nTo use this version in current session:")
            print(f"  export PATH=\"{version_path}/bin:$PATH\"")
            print("\nTo make this permanent, add the above line to your ~/.bashrc, ~/.zshrc, or ~/.profile")

    def set_project_version(self, project_path: str, version: str):
        """为特定项目设置Python版本"""
        if version != "system" and version not in self.installed_versions:
            print(f"Python {version} is not installed. Available versions:")
            for v in self.installed_versions:
                print(f"  {v}")
            return

        abs_project_path = Path(project_path).resolve()
        self.project_mappings[str(abs_project_path)] = version
        self.save_project_mappings()

        print(f"Set Python {version} for project: {abs_project_path}")

    def get_project_version(self, project_path: str):
        """获取特定项目的Python版本设置"""
        abs_project_path = Path(project_path).resolve()

        # 向上搜索父目录，直到找到匹配的项目路径
        current_path = abs_project_path
        while current_path.parent != current_path:  # 不是根目录
            path_str = str(current_path)
            if path_str in self.project_mappings:
                version = self.project_mappings[path_str]
                print(f"Project {project_path} uses Python {version}")
                return
            current_path = current_path.parent

        # 如果没找到项目级配置，则使用全局配置
        version = self.global_config.get('current_version', 'system')
        print(f"Project {project_path} uses global Python {version}")

    def uninstall_version(self, version: str):
        """卸载指定的Python版本"""
        if version == "system":
            print("Cannot uninstall system Python.")
            return

        if version not in self.installed_versions:
            print(f"Python {version} is not installed.")
            return

        confirm = input(f"Are you sure you want to uninstall Python {version}? (y/N): ")
        if confirm.lower() not in ['y', 'yes']:
            print("Uninstall cancelled.")
            return

        version_path = self.versions_dir / version
        if version_path.exists():
            try:
                import shutil
                shutil.rmtree(version_path)
                print(f"Successfully uninstalled Python {version}")
            except Exception as e:
                print(f"Failed to remove {version_path}: {e}")
                return
        else:
            print(f"Installation directory for Python {version} not found, but removing from records.")

        # 从已安装列表中移除
        self.installed_versions.remove(version)
        self.save_installed_versions()

        # 如果当前版本被删除，则切换回系统版本
        if self.global_config.get('current_version') == version:
            self.global_config['current_version'] = 'system'
            self.save_global_config()
            print("Switched back to system Python as current version was removed.")

    def activate_current_version(self):
        """激活当前Python版本，通过修改环境变量"""
        current_version = self.global_config.get('current_version', 'system')

        if current_version == 'system':
            print("Using system Python (no activation needed)")
            return

        version_path = self.versions_dir / current_version

        if not version_path.exists():
            print(f"Error: Python {current_version} installation not found at {version_path}")
            return

        # 根据操作系统构建Python可执行文件路径
        os_name = platform.system().lower()
        if os_name == 'windows':
            python_exec = version_path / 'python.exe'
            scripts_path = version_path / 'Scripts'
        else:
            python_exec = version_path / 'bin' / 'python'
            scripts_path = version_path / 'bin'

        if not python_exec.exists():
            print(f"Error: Python executable not found at {python_exec}")
            return

        # 输出激活命令，用户可以将其导出到环境变量
        if os_name == 'windows':
            print(f"Set PATH to use Python {current_version}:")
            print(f"  $env:PATH = \"{scripts_path};{version_path};$env:PATH\"")
            print(f"Or in Command Prompt: set PATH={scripts_path};{version_path};%PATH%")
        else:
            print(f"To use Python {current_version} in current session:")
            print(f"  export PATH=\"{scripts_path}:{version_path}/bin:$PATH\"")
            print(f"This modifies your PATH to prioritize Python {current_version}")

        print(f"\nVerification command: {python_exec}")
        print("After setting PATH, run 'python --version' to verify the change.")

    def list_remote_versions(self, major_version=None):
        """列出可以从Python.org获取的可用版本"""
        print("Available remote Python versions:")

        try:
            # 从Python官网获取发布页面
            url = "https://www.python.org/ftp/python/"
            response = urllib.request.urlopen(url)
            html = response.read().decode('utf-8')

            # 使用正则表达式查找版本号
            # 匹配形如 "3.9.7/" 或 "3.10.1/" 的模式
            pattern = r'href="(\d+\.\d+\.\d+)/"'
            versions = re.findall(pattern, html)

            # 过滤版本，如果指定了主版本号
            if major_version:
                versions = [v for v in versions if v.startswith(major_version)]

            # 按版本号排序
            versions.sort(key=lambda s: [int(u) for u in s.split(".")], reverse=True)

            # 按主版本分组
            version_groups = {}
            for version in versions:
                major_minor = '.'.join(version.split('.')[:2])  # 获取主次版本号，如 "3.9"
                if major_minor not in version_groups:
                    version_groups[major_minor] = []
                version_groups[major_minor].append(version)

            # 显示按主次版本分组的版本列表
            for major_minor in sorted(version_groups.keys(),
                                      key=lambda x: [int(u) for u in x.split(".")],
                                      reverse=True):
                versions_in_group = version_groups[major_minor]
                # 按版本号排序（降序，最新的在前）
                versions_in_group.sort(key=lambda s: [int(u) for u in s.split(".")], reverse=True)

                # 准备每行显示的版本（最多显示5个版本在一行）
                versions_line = []
                for version in versions_in_group:
                    installed_marker = " (installed)" if version in self.installed_versions else ""
                    versions_line.append(f"{version}{installed_marker}")

                # 分行显示，每行最多5个版本
                chunk_size = 5
                for i in range(0, len(versions_line), chunk_size):
                    chunk = versions_line[i:i+chunk_size]
                    if i == 0:  # 第一行显示主次版本标题
                        print(f"  {major_minor}.x: {' '.join(chunk)}")
                    else:  # 后续行不重复标题
                        print(f"        {' '.join(chunk)}")

        except Exception as e:
            print(f"Error fetching remote versions: {e}")
            # 提供一些常见的版本作为备选
            version_groups = {
                "3.12": ["3.12.4", "3.12.3", "3.12.2", "3.12.1", "3.12.0"],
                "3.11": ["3.11.9", "3.11.8", "3.11.7", "3.11.6", "3.11.5"],
                "3.10": ["3.10.14", "3.10.13", "3.10.12", "3.10.11", "3.10.10"],
                "3.9": ["3.9.19", "3.9.18", "3.9.17", "3.9.16", "3.9.15"],
                "3.8": ["3.8.19", "3.8.18", "3.8.17", "3.8.16", "3.8.15"]
            }

            for major_minor in sorted(version_groups.keys(),
                                      key=lambda x: [int(u) for u in x.split(".")],
                                      reverse=True):
                versions_in_group = version_groups[major_minor]
                versions_line = []
                for version in versions_in_group:
                    installed_marker = " (installed)" if version in self.installed_versions else ""
                    versions_line.append(f"{version}{installed_marker}")

                print(f"  {major_minor}.x: {' '.join(versions_line)}")


def main():
    parser = argparse.ArgumentParser(description="Python Version Manager")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # List command
    list_parser = subparsers.add_parser('list', aliases=['ls'], help='List all installed Python versions')

    # Install command
    install_parser = subparsers.add_parser('install', aliases=['i'], help='Install a Python version')
    install_parser.add_argument('version', help='Python version to install (e.g., 3.9.7)')

    # Use command
    use_parser = subparsers.add_parser('use', help='Switch to a Python version')
    use_parser.add_argument('version', help='Python version to use (e.g., 3.9.7)')

    # Local command (for project-specific version)
    local_parser = subparsers.add_parser('local', help='Set Python version for current project')
    local_parser.add_argument('version', help='Python version to use (e.g., 3.9.7)')

    # Global command
    global_parser = subparsers.add_parser('global', help='Set global Python version')
    global_parser.add_argument('version', help='Python version to use (e.g., 3.9.7)')

    # Current command
    current_parser = subparsers.add_parser('current', help='Show current Python version')

    # Version command
    version_parser = subparsers.add_parser('version', help='Show PVM version')

    # Uninstall command
    uninstall_parser = subparsers.add_parser('uninstall', aliases=['rm'], help='Uninstall a Python version')
    uninstall_parser.add_argument('version', help='Python version to uninstall')

    # Remote command (to list available versions to download)
    remote_parser = subparsers.add_parser('ls-remote', aliases=['list-remote'], help='List available Python versions to download')
    remote_parser.add_argument('major_version', nargs='?', help='Filter by major version (e.g., 3.9, 3.10)')

    # Activate command (to activate the version by modifying environment variables)
    activate_parser = subparsers.add_parser('activate', help='Activate current Python version in shell (modify PATH)')

    args = parser.parse_args()

    manager = PythonVersionManager()

    if args.command in ['list', 'ls']:
        manager.list_versions()
    elif args.command in ['install', 'i']:
        manager.install_version(args.version)
    elif args.command == 'use':
        manager.use_version(args.version)
    elif args.command == 'local':
        manager.set_project_version(os.getcwd(), args.version)
    elif args.command == 'global':
        manager.use_version(args.version)  # Global is similar to use for now
    elif args.command == 'current':
        version = manager.global_config.get('current_version', 'system')
        print(f"{version}")
    elif args.command == 'version':
        print("Python Version Manager v1.0.0")
    elif args.command in ['uninstall', 'rm']:
        manager.uninstall_version(args.version)
    elif args.command in ['ls-remote', 'list-remote']:
        manager.list_remote_versions(args.major_version)
    elif args.command == 'activate':
        manager.activate_current_version()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

def cli():
    """Command line interface function"""
    main()

if __name__ == "__main__":
    cli()
