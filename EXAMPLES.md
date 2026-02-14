# PVM 使用示例

## 查看所有已安装的Python版本

```bash
pvm list
# 或者
pvm ls
```

输出示例：
```
Available Python versions:
  system (3.9.0)
  3.8.10
  3.10.2 *
```

星号(*)表示当前正在使用的版本。

## 安装新的Python版本

```bash
pvm install 3.8.10
```

此命令将：
1. 从Python官网下载Python 3.8.10
2. 解压并安装到 `~/.python_version_manager/versions/3.8.10/`
3. 将版本添加到已安装列表

## 切换到指定的Python版本

```bash
pvm use 3.8.10
```

此命令将切换当前会话使用的Python版本为3.8.10。

## 为当前项目设置Python版本

```bash
cd my-awesome-project
pvm local 3.9.7
```

这将在项目目录中创建一个本地Python版本设置，当您进入此项目目录时会自动使用Python 3.9.7。

## 设置全局Python版本

```bash
pvm global 3.10.2
```

这将设置系统范围内的默认Python版本。

## 查看当前使用的Python版本

```bash
pvm current
```

输出示例：
```
3.8.10
```

## 显示PVM版本

```bash
pvm version
```

输出示例：
```
Python Version Manager v1.0.0
```

## 卸载Python版本

```bash
pvm uninstall 3.8.10
# 或者
pvm rm 3.8.10
```

## 实际使用场景

### 场景1：项目开发
```bash
# 创建新项目
mkdir my-new-project
cd my-new-project

# 为项目设置特定的Python版本
pvm local 3.9.7

# 验证版本
python --version  # 应该显示 Python 3.9.7
```

### 场景2：多项目管理
```bash
# 项目A需要Python 3.8
cd project-a
pvm local 3.8.10
python --version  # Python 3.8.10

# 项目B需要Python 3.10
cd project-b
pvm local 3.10.2
python --version  # Python 3.10.2

# 回到项目A
cd ../project-a
python --version  # Python 3.8.10 (自动切换)
```

### 场景3：实验新版本
```bash
# 安装最新的Python版本进行测试
pvm install 3.11.0
pvm use 3.11.0
python --version  # Python 3.11.0

# 如果不喜欢，切换回稳定版本
pvm use 3.9.7
```

## 环境变量和路径

PVM将Python版本安装在以下位置：
- `~/.python_version_manager/versions/` - 所有Python版本
- `~/.python_version_manager/configs/` - 配置文件

注意：在Windows上，路径为 `%USERPROFILE%\.python_version_manager\`。

## 故障排除

如果遇到问题，请检查：
1. 网络连接是否正常（用于下载Python版本）
2. 磁盘空间是否充足
3. 是否有足够的权限访问安装目录
4. 防火墙或安全软件是否阻止下载

对于Windows用户，安装某些Python版本可能需要管理员权限。

对于Linux用户，编译Python源码需要安装构建工具：
```bash
# Ubuntu/Debian
sudo apt-get install build-essential libssl-dev zlib1g-dev libbz2-dev \
    libreadline-dev libsqlite3-dev wget curl llvm libncursesw5-dev \
    xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
```