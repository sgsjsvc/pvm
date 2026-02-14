# PVM 快速参考卡片

## 基本命令
| 命令 | 说明 |
|------|------|
| `pvm list` | 查看已安装版本 |
| `pvm current` | 查看当前版本 |
| `pvm version` | 查看PVM版本 |

## 版本管理
| 命令 | 说明 |
|------|------|
| `pvm install 3.9.7` | 安装Python 3.9.7 |
| `pvm use 3.9.7` | 切换到Python 3.9.7 |
| `pvm uninstall 3.9.7` | 卸载Python 3.9.7 |

## 项目配置
| 命令 | 说明 |
|------|------|
| `pvm local 3.8.10` | 为当前项目设置Python版本 |
| `pvm global 3.10.2` | 设置全局Python版本 |

## 新增功能
| 命令 | 说明 |
|------|------|
| `pvm ls-remote` | 查看可下载版本（按大版本分组） |
| `pvm ls-remote 3.9` | 查看3.9.x系列版本 |
| `pvm activate` | 激活当前版本（修改环境变量） |

## 实用工作流
```bash
# 新项目设置
mkdir my-project && cd my-project
pvm local 3.9.7
pvm activate
python --version

# 版本测试
pvm ls-remote 3.11
pvm install 3.11.9
pvm use 3.11.9
pvm activate
```

## 系统路径
- **数据存储**: `~/.python_version_manager/`
- **Windows**: `C:\Users\[用户名]\.python_version_manager\`
- **Linux/macOS**: `~/.python_version_manager/`