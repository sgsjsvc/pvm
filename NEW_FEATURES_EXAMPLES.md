# PVM 新功能使用示例

## 1. 查看可下载的Python版本 (ls-remote)

### 查看所有可用版本
```bash
pvm ls-remote
```

输出示例：
```
Available remote Python versions:
  3.12.x: 3.12.4 3.12.3 3.12.2 3.12.1 3.12.0
  3.11.x: 3.11.9 3.11.8 3.11.7 3.11.6 3.11.5
  3.10.x: 3.10.14 3.10.13 3.10.12 3.10.11 3.10.10
  3.9.x:  3.9.19 3.9.18 3.9.17 3.9.16 3.9.15
  ...
```

### 按主版本过滤
```bash
pvm ls-remote 3.9
```

输出示例：
```
Available remote Python versions:
  3.9.x: 3.9.19 3.9.18 3.9.17 3.9.16 3.9.15
        3.9.14 3.9.13 3.9.12 3.9.11 3.9.10
        3.9.9 3.9.8 3.9.7 3.9.6 3.9.5
        3.9.4 3.9.3 3.9.2 3.9.1 3.9.0
```

### 查看特定版本是否已安装
在输出中，已安装的版本会标记 `(installed)`：
```
  3.11.x: 3.11.9 (installed) 3.11.8 3.11.7 3.11.6 3.11.5
  3.10.x: 3.10.14 (installed) 3.10.13 3.10.12 3.10.11 3.10.10
```

## 2. 激活当前Python版本 (activate)

### 激活当前设置的版本
```bash
pvm use 3.9.7
pvm activate
```

输出示例（Windows）：
```
Set PATH to use Python 3.9.7:
  $env:PATH = "C:\Users\username\.python_version_manager\versions\3.9.7\Scripts;C:\Users\username\.python_version_manager\versions\3.9.7;$env:PATH"
Or in Command Prompt: set PATH=C:\Users\username\.python_version_manager\versions\3.9.7\Scripts;C:\Users\username\.python_version_manager\versions\3.9.7;%PATH%
```

输出示例（Linux/macOS）：
```
To use Python 3.9.7 in current session:
  export PATH="/home/user/.python_version_manager/versions/3.9.7/bin:/home/user/.python_version_manager/versions/3.9.7/bin:$PATH"
This modifies your PATH to prioritize Python 3.9.7
```

## 实际使用场景

### 场景1：查找并安装最新版本
```bash
# 查看最新版本
pvm ls-remote | head -10

# 安装最新版本
pvm install 3.12.4

# 切换到新安装的版本
pvm use 3.12.4

# 激活版本（修改环境变量）
pvm activate

# 验证版本
python --version
```

### 场景2：为项目选择合适版本
```bash
# 查看3.9系列的所有版本
pvm ls-remote 3.9

# 选择一个稳定版本进行安装
pvm install 3.9.19

# 为当前项目设置该版本
cd my-project
pvm local 3.9.19

# 激活版本
pvm activate
```

### 场景3：比较不同版本
```bash
# 查看所有Python 3.10版本
pvm ls-remote 3.10

# 安装几个版本
pvm install 3.10.11
pvm install 3.10.14

# 在版本间切换测试
pvm use 3.10.11
pvm activate
python -c "import sys; print(sys.version)"

pvm use 3.10.14
pvm activate
python -c "import sys; print(sys.version)"
```

## 重要提示

1. **ls-remote功能**：此功能会从Python官网获取最新的版本信息，需要网络连接。

2. **activate功能**：此功能只影响当前shell会话。要使更改永久生效，需要将输出的命令添加到shell配置文件中：
   - Windows: 添加到系统PATH或用户PATH环境变量
   - Linux/macOS: 添加到 `~/.bashrc`, `~/.zshrc`, 或 `~/.profile`

3. **版本过滤**：可以使用主版本号（如3.9）或次版本号（如3.10.14）进行过滤。

4. **性能**：ls-remote首次运行可能稍慢，因为它需要从网络获取数据。

## 命令别名

- `pvm ls-remote` 等同于 `pvm list-remote`
- 两个命令都可以接受可选的版本过滤参数