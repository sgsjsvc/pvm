# PVM (Python Version Manager) 更新日志

## v1.1.0 - 2026-02-14

### 新增功能
- **ls-remote功能增强**: `pvm ls-remote` 现在以更清晰的格式显示所有可下载的Python版本
  - 按主次版本号分组显示 (如 3.9.x, 3.10.x, 3.11.x 等)
  - 同一大版本的所有小版本显示在同一行
  - 已安装的版本会标记 `(installed)`
  - 支持按主版本过滤，如 `pvm ls-remote 3.9`

- **环境变量激活**: `pvm activate` 命令现在可以生成适当的环境变量设置命令
  - 支持Windows PowerShell和CMD
  - 支持Linux/macOS bash/zsh
  - 提供具体的命令来修改当前会话的PATH

### 改进
- 优化了版本显示格式，更加清晰易读
- 改进了错误处理机制
- 增强了网络请求的稳定性

### 文档更新
- 更新了所有相关文档
- 添加了新功能的详细示例
- 创建了快速参考卡片 (CHEATSHEET.md)
- 更新了变更日志 (CHANGELOG.md)

---

## v1.0.0 - 初始版本

### 功能
- 安装多个Python版本
- 在不同Python版本之间快速切换
- 为特定项目设置独立的Python版本
- 查看所有已安装的Python版本
- 卸载不需要的Python版本
- 全局和局部版本设置