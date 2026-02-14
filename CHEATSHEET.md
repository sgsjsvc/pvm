# PVM (Python Version Manager) 快速参考

## 基本命令

| 命令 | 描述 | 示例 |
|------|------|------|
| `pvm list` / `pvm ls` | 列出所有已安装的Python版本 | `pvm list` |
| `pvm current` | 显示当前Python版本 | `pvm current` |
| `pvm version` | 显示PVM版本 | `pvm version` |

## 版本管理

| 命令 | 描述 | 示例 |
|------|------|------|
| `pvm install <version>` / `pvm i <version>` | 安装指定版本 | `pvm install 3.9.7` |
| `pvm use <version>` | 切换到指定版本 | `pvm use 3.9.7` |
| `pvm uninstall <version>` / `pvm rm <version>` | 卸载指定版本 | `pvm uninstall 3.9.7` |

## 项目配置

| 命令 | 描述 | 示例 |
|------|------|------|
| `pvm local <version>` | 为当前项目设置Python版本 | `pvm local 3.8.10` |
| `pvm global <version>` | 设置全局Python版本 | `pvm global 3.9.7` |

## 新增功能

| 命令 | 描述 | 示例 |
|------|------|------|
| `pvm ls-remote` / `pvm list-remote` | 查看可下载的Python版本（按大版本分组） | `pvm ls-remote` |
| `pvm ls-remote <filter>` | 按主版本过滤查看 | `pvm ls-remote 3.9` |
| `pvm activate` | 激活当前版本（修改环境变量） | `pvm activate` |

## 实用示例

### 查找并安装版本
```bash
# 查看所有可用版本
pvm ls-remote

# 查看特定主版本
pvm ls-remote 3.11

# 安装最新版本
pvm install 3.11.9

# 切换到新版本
pvm use 3.11.9

# 激活版本（修改当前会话的环境变量）
pvm activate
```

### 项目级版本管理
```bash
# 进入项目目录
cd my-project

# 设置项目专用版本
pvm local 3.9.7

# 激活版本
pvm activate

# 验证
python --version
```

### 版本切换工作流
```bash
# 查看当前状态
pvm list

# 查看可用版本
pvm ls-remote 3.10

# 安装版本
pvm install 3.10.11

# 切换版本
pvm use 3.10.11

# 激活版本
pvm activate

# 验证
python --version
```

## 环境变量说明

- **Windows PowerShell**: 使用 `$env:PATH = "..."`
- **Windows CMD**: 使用 `set PATH=...`
- **Linux/macOS**: 使用 `export PATH="..."`

## 故障排除

- 如果版本切换后Python版本未改变：运行 `pvm activate` 或重启终端
- 如果无法下载版本：检查网络连接
- 如果找不到命令：确认PVM已正确安装