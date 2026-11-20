# mohobot-plugin-relationship

QQ 好友与群聊管理插件：群列表、好友列表、退群、删好友、审批员管理、好友申请与群邀请审批、入群通知。

## 安装

在 Mohobot 面板「插件市场」安装，或把仓库内容放到 `data/plugins/relationship/`，重启/重载插件。

## 配置

配置存档为 `data/plugins_config/relationship.json`，面板可编辑审批群、审批员、黑名单、欢迎语等字段。

## 开发

```bash
python -m compileall -q .
python -m pytest -q tests
```

插件只依赖 `mohobot.api`。
