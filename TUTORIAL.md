# PVM 完整使用教程

## 什么是PVM？

PVM (Python Version Manager) 是一个用于管理多个Python版本的命令行工具。它允许你在同一台计算机上安装和管理多个Python版本，并在它们之间轻松切换。

## 安装PVM

### 从源代码安装
```powershell
# 克隆或下载项目到本地
cd F:\Project\pythonVerson

# 安装PVM到Python环境
pip install -e .
```

安装完成后，你就可以直接使用 `pvm` 命令。

### 验证安装
```powershell
pvm --help
```

## 基础操作

### 1. 查看当前状态
```powershell
pvm list
```
这将显示所有已安装的Python版本，以及当前活动的版本（标记为*）。

### 2. 查看当前版本
```powershell
pvm current
```

### 3. 查看可下载的Python版本
```powershell
pvm ls-remote           # 查看所有可下载的Python版本
pvm ls-remote 3.9       # 查看3.9.x系列的Python版本
```

### 4. 安装新版本
```powershell
pvm install 3.9.7
```
这将下载并安装Python 3.9.7。注意：
- 需要网络连接
- 下载时间取决于网速
- 安装过程可能需要几分钟

### 5. 切换版本
```powershell
pvm use 3.9.7
```

### 6. 激活当前Python版本（修改环境变量）
```powershell
pvm activate
```
这将输出设置环境变量的命令，使当前Python版本在当前会话中生效。
这将切换当前会话使用的Python版本。

## 高级功能

### 项目级Python版本管理

当你在不同项目中需要使用不同Python版本时，可以使用：

```powershell
# 进入项目目录
cd my-project

# 设置该项目使用Python 3.8.10
pvm local 3.8.10
```

这样，无论你何时进入这个项目目录，都会自动使用指定的Python版本。

### 全局版本设置

设置全局默认Python版本：
```powershell
pvm global 3.10.2
```

### 卸载版本

不再需要某个版本时：
```powershell
pvm uninstall 3.9.7
```

## 实际使用案例

### 案例1：新项目开发
```powershell
# 创建新项目
mkdir my-web-app
cd my-web-app

# 为项目指定Python版本
pvm local 3.9.7

# 验证版本
python --version

# 创建虚拟环境
python -m venv venv
```

### 案例2：维护旧项目
```powershell
# 进入旧项目
cd legacy-project

# 检查项目需要的Python版本
cat requirements.txt  # 假设这里指定了Python版本要求

# 安装并使用相应版本
pvm install 3.7.12
pvm local 3.7.12

# 现在可以安全地运行旧项目
python manage.py runserver
```

### 案例3：测试兼容性
```powershell
# 安装多个版本进行测试
pvm install 3.8.10
pvm install 3.9.7
pvm install 3.10.2

# 测试代码在不同版本下的兼容性
pvm use 3.8.10
python test_script.py

pvm use 3.9.7
python test_script.py

pvm use 3.10.2
python test_script.py
```

## 最佳实践

### 1. 项目初始化
每个项目开始时都应设置Python版本：
```powershell
cd your-project
pvm local [version-number]
```

### 2. 版本记录
在项目的README中记录所需的Python版本：
```markdown
## 要求
- Python 3.9.7+
- pip 21.0+
```

### 3. 定期清理
定期卸载不再需要的Python版本以节省空间：
```powershell
pvm list  # 查看所有版本
pvm uninstall [old-version]
```

## 故障排除

### 常见问题

**Q: 安装新版本时出现网络错误**
A: 检查网络连接，或尝试使用代理

**Q: 版本切换后Python版本没有变化**
A: 可能需要重启终端或重新登录以刷新环境变量

**Q: 权限错误**
A: 在Windows上可能需要管理员权限，在Linux/Mac上可能需要sudo

### 验证设置
```powershell
# 检查PVM配置
pvm current

# 检查实际Python版本
python --version

# 检查Python路径
where python
```

## 小贴士

1. **快速安装**：使用别名安装常用版本
   ```powershell
   # 创建常用版本的快捷方式
   doskey py39=pvm use 3.9.7 $*
   ```

2. **版本锁定**：在生产环境中固定Python版本
   ```powershell
   pvm global [production-version]
   ```

3. **批量操作**：为团队项目统一版本
   ```powershell
   # 在项目文档中指定版本
   # 团队成员运行相同的pvm local命令
   ```

现在你已经掌握了PVM的全部功能，可以开始管理你的Python版本了！