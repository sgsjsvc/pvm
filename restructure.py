import os
import shutil

# 重命名现有文件
os.rename('pvm', 'pvm_main.py')

# 创建包目录
os.makedirs('pvm', exist_ok=True)

# 读取主文件内容并添加入口函数
with open('pvm_main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 添加入口函数
content = content + '''

def cli():
    """Command line interface function"""
    main()

if __name__ == "__main__":
    cli()
'''

# 写入到pvm/__init__.py
with open('pvm/__init__.py', 'w', encoding='utf-8') as f:
    f.write(content)

# 创建__main__.py以支持python -m pvm
with open('pvm/__main__.py', 'w', encoding='utf-8') as f:
    f.write('''from . import cli

if __name__ == "__main__":
    cli()
''')

print("项目结构已更新！")