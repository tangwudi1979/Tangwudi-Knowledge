---
title: "Telegram 群验证：Policr Mini 自建机器人与 Webhook 部署边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者为 Telegram 群增加入群验证的实践：现成机器人 Group Help 使用简单，但需要把第三方机器人设为群管理员；自建 Policr Mini 需要自己的主机、PostgreSQL 和与 Telegram API 通信的网络环境，但控制权和安全性更高。作者选择 Docker Compose 部署稳定版 Policr Mini，完成 BotFather 建机器人、数据库与环境变量配置、Webhook 或长轮询模式选择，以及反向代理或 Cloudflare Tunnel 发布。本页是作者在特定 Telegram、Policr Mini 和网络环境下的部署记录，不提供规避平台规则的操作指南，也不把项目功能写成对所有版本的保证。

## 详细内容

### 方案选择与前置准备

作者比较两条路线：

- **现成机器人 Group Help：** 把机器人加入群并授予管理员权限即可，适合不想维护服务的人；代价是群管理依赖第三方机器人。
- **自建 Policr Mini：** 需要一台能访问 Telegram API 的主机，部署机器人、数据库和 Web 后台；优点是机器人由自己控制，缺点是安装和网络配置更折腾。

作者最终选择 Policr Mini 稳定版。部署前需要通过 Telegram 的 BotFather 创建机器人并保存 Bot token；Policr Mini 项目还要求按项目说明设置机器人信息。若主机无法直接访问 Telegram API，作者讨论了国外 VPS、国内 VPS 的全局或白名单网络，以及 Docker 层代理等路径；这些都属于作者当时的网络环境，具体可用性需要按实际情况核实。

### Docker 部署与后台

作者用 Docker Compose 管理 Policr Mini，并配合 PostgreSQL 数据库。部署目录中需要准备 `docker-compose.yml` 和 `.env` 文件；文章中的完整 Compose 和环境变量示例在当前摄入输入中没有保留，因此本页不补写具体配置。作者说明了若干环境变量的作用，包括：

- `POLICR_MINI_SERVER_ROOT_URL`：生成后台访问地址，必须与实际反向代理或 Cloudflare Tunnel 的 Public Hostname 对应；
- 数据库连接池大小：越小越节省数据库资源，但高并发场景需要更大连接池；作者的个人群实例采用较小值；
- 机器人显示名称相关变量：用于调整 Web 后台显示的机器人名称；
- 管理员 ID：用于识别后台最高管理员，是数字 ID 而非用户名；
- 自动生成机器人命令的开关：可控制是否在启动时同步命令列表。

容器启动后，作者通过浏览器访问配置的 Web 地址，使用机器人私聊命令获取后台令牌并登录。后台的“全局属性”和“方案定制”用于调整验证行为和机器人默认设置；文章没有展开全部选项。

### Webhook、长轮询与访问边界

Policr Mini 支持两种接收 Telegram 更新的方式：

- **Long Polling：** 机器人主动轮询 Telegram；配置简单，是作者默认推荐给普通用户的方式，但响应速度和请求频率受轮询机制影响。
- **Webhook：** Telegram 主动向 Webhook URL 推送更新；需要额外的 HTTP 服务和对外可达地址，响应更及时，但配置要求更高。

作者记录了启用 Webhook 时的两个易错点：一是 `POLICR_MINI_BOT_WEBHOOK_URL` 必须与反向代理或 Tunnel 配置匹配；二是在 `docker-compose.yml` 中需要取消 Webhook 服务端口和 URL 相关配置的注释，否则容器内部虽然启动了 HTTP 服务，外部端口却没有映射。Webhook 地址不能被人机验证拦截，否则 Telegram 的推送会失败；如果使用 Cloudflare Tunnel，作者建议在 WAF 中为 Telegram 的推送设置跳过或白名单规则。该规则只适用于作者的特定环境，具体 WAF 配置应自行验证。

### 本地 Telegram Bot API 与平台差异

文章还介绍可选的自建本地 Telegram Bot API：它位于机器人和 Telegram 官方 API 之间，可用于调整请求速率、并发、缓存、日志和本地处理。作者明确说明，本地 Bot API 与 Webhook 是两种互斥的更新接收方式：本地 API 通常主动拉取更新，而 Webhook 等待 Telegram 推送；本地 API 适合高流量、隐私或自定义控制场景，但会增加部署复杂度，作者本人没有采用。

Linux 下使用 Docker Compose 的 `docker-compose` 命令；macOS Docker Desktop 使用 `docker compose`。作者在 macOS 上遇到 `.env` 文件不能直接使用的问题，最终把环境变量直接写入 `docker-compose.yml`；这只是作者当时尝试出的做法，不是跨平台通用规范。文章还指出，Policr Mini 在启动阶段就会访问 Telegram API，因此仅在容器启动后设置代理可能来不及，Docker daemon 代理或镜像构建阶段的网络配置需要另行评估。

## 关键认识

- 自建群验证机器人的核心收益是控制权和安全边界，代价是主机、数据库、网络和后续维护成本。
- Policr Mini 的后台地址、Webhook URL 和实际反向代理/Tunnel 地址必须一致，否则后台或 Telegram 推送会失败。
- Webhook 模式需要同时处理外部可达性、端口映射和人机验证跳过；长轮询模式更简单，但响应与请求模式不同。
- 本地 Telegram Bot API 与 Webhook 不是叠加关系，而是两种更新接收架构；作者没有把它写成普通部署的必需项。
- 文章中的完整 Compose、环境变量和代理配置在当前摄入输入中没有保留，具体实现应以项目当前文档和实际环境为准。

## 来源与依据

- 个人原始文章：**《Policr Mini实战：构建安全高效的Telegram群验证系统》**，WordPress Post ID `12759`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12759/`。本页依据原文对 Group Help/Policr Mini 选择、BotFather、Docker Compose、PostgreSQL、Webhook/长轮询、本地 Bot API、Cloudflare Tunnel/WAF 和 macOS 差异的说明整理。
- 性质与范围：文章是作者在特定主机、Docker、Telegram 和网络环境下的实践记录；当前输入未保留完整配置、命令和截图，本页未补写，也未外部核实项目当前版本和平台条款。

## 相关知识

- [Telegram Passkey 登录：从短信验证码到设备信任根](./telegram-passkey-login.md)：该页讨论 Telegram 账号登录的 Passkey 与短信依赖；本页讨论群验证机器人和 Bot API 部署。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页说明 Tunnel 的传输协议与边缘入口端口；本页补充 Tunnel/反向代理承载 Telegram Webhook 的边界。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建与托管服务的控制、维护和成本取舍；本页是自建群验证机器人的具体案例。
