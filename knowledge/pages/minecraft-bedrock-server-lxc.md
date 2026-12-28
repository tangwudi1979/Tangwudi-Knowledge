---
title: "TurnKey GameServer LXC：Minecraft 基岩版服务器部署与运行边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录在 PVE 中使用 TurnKey GNU/Linux 的 `turnkey-gameserver` CT 模板创建 LXC，并部署 Minecraft 基岩版服务器。TurnKey 是基于 Debian、预集成软件的 CT 模板库，GameServer 模板提供百余种游戏服务器安装选项；作者选择 Minecraft Bedrock（安装代码 `mcb`），建议用命令行安装而非 GUI，并记录初始化、gameuser、安装目录、依赖、运行/监控和 UDP 19132 端口边界。本页是作者在特定 PVE/TurnKey 模板和 Minecraft 版本下的实践，游戏授权、版本和网络环境需自行确认。

## 详细内容

### 创建 LXC 与初始化

在 PVE 中下载/使用 `turnkey-gameserver` CT 模板创建 LXC，启动后通过 root 登录控制台；初始化向导会创建 `gameuser` 账号并设置密码，随后可选择配置 Hub services（备份/迁移/域名等，作者跳过）、通知邮箱、安全更新。初始化完成后控制台显示 LXC IP 和高级命令行入口，可用 SSH 管理。

### 安装 Minecraft Bedrock

作者先说明 GUI 安装（Webmin/Game Server 菜单选择游戏代码）虽可操作，但容易安装不全，官方/作者更推荐命令行。命令行安装会询问游戏代码（Minecraft Bedrock 为 `mcb`）、绑定用户 `gameuser` 和安装目录；默认目录可用回车接受。安装后需检查依赖，缺少时可在 root 下 `apt install`，或在游戏目录运行自动安装依赖的脚本。

安装完成后用 `gameuser` 登录并进入安装目录，执行游戏可执行文件的 `start` 参数运行；可用 `monitor` 检查服务状态。当前输入未保留完整命令、默认安装路径和依赖列表，本页不补写。

### 公网访问与边界

若对外提供 Minecraft 服务，需要域名解析（可选）和 UDP 19132 端口映射/防火墙放行；具体端口以 Minecraft Bedrock 服务器配置为准。TurnKey 模板的预集成/自动更新和 GUI 安装可能带来版本/依赖差异；国内网络环境还可能需要额外网络条件。游戏服务器应遵守 Minecraft EULA/授权、版权、服务器安全和访问控制，不应把模板的“一键部署”理解为无维护成本。

## 关键认识

- TurnKey GameServer 是基于 Debian 的预集成 LXC 模板，可在 PVE 中快速创建游戏服务器；初始化会创建 `gameuser` 并可选配置备份/通知/安全更新。
- Minecraft Bedrock 安装代码为 `mcb`；作者建议命令行安装而非 GUI，安装后需检查依赖，并以 `gameuser` 运行 start/monitor。
- 公网访问需要 UDP 19132 端口映射/防火墙；具体端口、路径和依赖以当前模板/游戏版本为准。
- 一键模板仍需维护、依赖检查、备份和授权合规；国内网络/游戏服务访问具有环境边界。

## 来源与依据

- 个人原始文章：**《使用LXC基于Turnkey-gameserver架设我的世界(Minecraft)基岩版服务器》**，WordPress Post ID `2133`，原文 URL：`https://blog.tangwudi.com/technology/docker2133/`。本页依据原文对 TurnKey GameServer CT 模板、LXC 初始化、GUI/命令行安装、`mcb`、gameuser、start/monitor 和 UDP 19132 的说明整理。
- 性质与范围：文章是作者在特定 PVE、TurnKey 模板和 Minecraft Bedrock 版本下的实践；当前输入未保留完整命令/路径/截图，本页未补写或外部核实当前模板/游戏行为。

## 相关知识

- [TrinityCore 私服：版本选择与长期维护](./trinitycore-server-version-and-maintenance.md)：该页讨论另一类游戏服务器；本页补充 TurnKey LXC/Minecraft。
- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./embedding-service-pve-lxc.md)：该页讨论 PVE/LXC 服务；本页补充 GameServer CT 模板。
- [Home Assistant OS on PVE：小米设备接入、HomeKit Bridge 与智能家居边界](./home-assistant-pve-smart-home.md)：该页讨论 PVE 虚拟机；本页补充 PVE LXC 游戏服务。
