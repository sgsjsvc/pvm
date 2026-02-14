import os
import shutil

# 创建pvm包目录
os.makedirs('pvm', exist_ok=True)

# 读取原pvm文件内容
with open('pvm', 'r', encoding='utf-8') as f:
    content = f.read()

# 修改内容 - 将main函数改为cli入口
modified_content = content.replace(
    'if __name__ == "__main__":\n    main()',
    '''def cli():
    """Command line interface function"""
    main()


if __name__ == "__main__":
    cli()'''
)

# 写入到pvm/__init__.py
with open('pvm/__init__.py', 'w', encoding='utf-8') as f:
    f.write(modified_content)

# 更新setup.py
setup_content = '''"""
Setup script for Python Version Manager
"""

from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

setup(
    name="python-version-manager",
    version="1.0.0",
    author="AI Assistant",
    author_email="ai@example.com",
    description="A tool to manage multiple Python versions",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/python-version-manager",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'pvm = pvm:cli',  # 正确的入口点
        ],
    },
    install_requires=[
        # No external dependencies required for basic functionality
    ],
    python_requires='>=3.6',
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
'''

with open('setup.py', 'w', encoding='utf-8') as f:
    f.write(setup_content)

print("项目结构已更新！")