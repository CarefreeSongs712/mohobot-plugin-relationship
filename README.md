# mohobot-plugin-relationship

QQ 好友与群聊管理插件：群列表、好友列表、退群、删好友、审批员管理、好友申请与群邀请审批、入群通知。

## 安装

在 Mohobot 面板「插件市场」安装，或把仓库内容放到 `data/plugins/relationship/`，重启/重载插件。

## 配置

配置存档为 `data/plugins_config/relationship.json`，面板可编辑审批群、审批员、黑名单、欢迎语等字段。

## 开发

```bash
python -m compileall -q main.py relationship_core tests scripts
# PYTHONPATH 指向 Mohobot 主仓库；依赖使用主仓 requirements-dev.txt。
python -m pytest -q tests
```

插件只依赖 `mohobot.api`。

## 1.0.1 修复与发布验收

- 审批卡片保留协议端 flag 的冒号，同时继续净化用户可写文本与防止伪造字段。
- 手动和自动审批区分确认成功、明确失败、未确认；超时、断连及畸形回执不宣称完成，不提前写入黑名单。
- 本版同步主仓 `25964d2` 的审批回执修复，仍通过 `mohobot.api` 访问宿主公共接口。

构建：`python scripts/build_release.py --output <新输出目录>`。脚本不发布 tag、release 或索引。相同源码生成固定 ZIP 字节和 SHA256。
将 ZIP 解压后设置 `RELATIONSHIP_PLUGIN_ROOT=<解压目录>`，再次执行同一测试命令；测试会加载候选包本身。CI 同时覆盖源码和候选包。正式发布后须下载实际 release 资产，再验算哈希并复跑这一步，然后才能合并索引更新。
