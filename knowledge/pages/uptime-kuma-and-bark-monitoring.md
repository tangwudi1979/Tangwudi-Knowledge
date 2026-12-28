---
title: "Uptime Kuma 与 Bark：应用健康监测、Webhook 推送和通知链路"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整合作者对应用健康监测与实时通知的实践：Uptime Kuma 负责定时探测、状态码/关键字判断和故障状态变化，Bark 负责把 Webhook 通知推送到 iPhone、iPad、macOS 等 Apple 设备。Uptime Kuma 可以配置多种监控类型和通知方式；作者最终选择自建 Bark，是因为邮件、Telegram、阿里云短信、钉钉/飞书/企业微信等方式在即时性、审核或使用习惯上不适合自己。本页保留部署、通知链路和公网发布边界，不把某个监控配置当作所有服务的健康标准。

## 详细内容

### Uptime Kuma 的部署与数据目录

文章通过 Docker 部署 Uptime Kuma，把宿主机 `/docker/uptime-kuma/data` 挂载到容器 `/app/data`；该目录保存监控项、通知和其他配置，迁移容器时复制该目录即可保留数据。容器端口映射可按实际环境修改；当前输入未保留完整 Docker 命令、端口号和镜像版本，本页不补写。部署后可通过 Portainer 或 Docker 状态命令检查容器是否 `up` 和 `healthy`。

首次通过浏览器访问时创建管理员用户名和密码，登录后在 Settings → Appearance → Language 中选择简体中文。作者认为 Uptime Kuma 适合个人应用的常规 HTTP(S) 健康检查，但不能替代对应用内部资源和日志的集中观测。

### 监控项与判断条件

Uptime Kuma 支持多种监控类型。作者重点介绍 HTTP(S) 常规类型，并列出以下关键设置：

- **显示名称和 URL：** 添加监控项的基本信息；
- **有效状态码：** 默认 `200—299`，可按应用返回码调整；
- **关键字/JSON 查询：** HTTP(S) 除状态码外，还可用页面关键字或 JSON 查询判断应用是否正常；
- **通知：** 状态改变时发送到已配置的通知渠道；
- **代理：** 被监控站点需要经过代理时填写；
- **HTTP 选项：** 默认 GET，可改其他方法；
- **验证：** 网页需要认证时，可把登录结果作为健康判断的一部分。

文章主要演示最基础的 HTTP(S) 配置，具体监控类型、认证和阈值应结合应用实际行为设置；单一状态码不能覆盖所有业务故障。

### 通知渠道与 Bark 的引入

Uptime Kuma 支持多种通知方式，作者比较后认为：

- 邮件适合作为存档，但不适合自己即时查看；
- 通用 Webhook 需要现成接收端，完全自建较麻烦；
- Telegram 在国内使用不便；
- 阿里云短信的模板审核和变量限制使其无法按预期使用；
- 钉钉、飞书、企业微信机器人不适合作者当时的个人环境。

因此作者选择 Bark：它是自建 Webhook 推送服务，并有 Apple 设备客户端，可在 iPhone、iPad、Mac 上实时接收通知。作者把 Bark 作为 Uptime Kuma 的告警出口，而不是把 Uptime Kuma 本身当作推送服务。

### 公网访问与告警链路边界

Uptime Kuma 和 Bark Server 可以通过 NPM、宝塔非 443、备案云主机或 Cloudflare Tunnel 等方式发布。作者在没有公网 IP 时更推荐 Tunnel，因为不需要直接暴露家庭 HTTPS；但如果 Bark Server 需要被外部监控服务或设备调用，仍要确保其 API 入口可达。公网发布只解决“能访问通知入口”，不等于通知必达；网络、客户端注册、服务端状态和 Webhook 格式都需要验证。

### Bark Server：服务端、iOS 注册与 Webhook 链路

文章补充了 Bark Server 的部署与客户端使用。Bark Server 推荐部署在有公网地址的家庭宽带或云服务器上，使用 Docker 映射容器 `8080` 端口（可修改），并挂载宿主机数据目录（文章示例 `/docker/bark-server/data`）。启动后通过浏览器访问服务地址，若返回预期响应即表示服务端可用；当前输入未保留完整 Docker 命令、镜像版本和响应文本，本页不补写。

Bark 在 App Store 提供 Apple 客户端。作者提醒，Bark 默认提供的公共服务器 `api.day.app` 虽然可用，但属于公用服务，推送内容可能被他人看到，因此为了安全应使用自建服务器。客户端添加服务器地址后注册设备，系统会请求通知权限；注册成功后获得该设备的唯一 token/接入地址，这个 token 相当于设备的“地址”。

在 Uptime Kuma 的通知设置中选择 Bark，把客户端注册页面提供的接入点地址粘贴到 Bark 通知配置中，并可按需要修改推送正文。作者为 iPhone、iPad、MacBook、Mac mini 等设备分别配置 Bark 通知，状态变化时同时推送。Bark 服务端本质上是一个轻量 HTTP Webhook 接收 API：请求路径中的 token 用于匹配已注册客户端，服务端提取通知内容并通过 APNs 推送给设备；文章称它不负责用户认证、不持久化数据，只做请求接收和推送中转。因此自建 Bark 仍需保护服务入口和 token，不能因为客户端注册成功就认为服务天然安全。

## 关键认识

- Uptime Kuma 负责“探测和判断状态变化”，Bark 负责“把通知推送到客户端”，两者职责不同。
- 监控项不能只看 HTTP 状态码；关键字/JSON 查询、认证、代理和请求方法都可能影响健康判断。
- Uptime Kuma 的数据目录应持久化，迁移时复制数据目录比重新配置更可靠。
- Bark 的选择是作者针对 Apple 生态和即时通知需求做出的取舍；邮件、短信、Telegram 和机器人渠道各有网络、审核或使用习惯限制。
- 公网发布和通知可达是工程条件，不能据此保证所有故障都能被检测或推送成功。

## 来源与依据

- 个人原始文章：**《搭建基于uptime和bark的应用实时健康监测及报警系统》**，WordPress Post ID `452`，原文 URL：`https://blog.tangwudi.com/technology/docker452/`。本页依据原文对 Uptime Kuma Docker、数据目录、初始化、监控类型、状态码、通知、代理、HTTP 选项、验证和 Bark 引入的说明整理。
- 个人原始文章：**《搭建基于bark server的消息推送服务器》**，WordPress Post ID `169`，原文 URL：`https://blog.tangwudi.com/technology/docker169/`。本页依据原文对 Bark Server Docker/8080、数据目录、公共服务器与自建、iOS 注册、token、Uptime Kuma 通知和 Webhook/APNs 流程的说明整理。
- 性质与范围：文章是作者在特定 Uptime Kuma、Docker、Portainer、Bark Server、iOS 客户端和家庭网络环境下的实践；当前输入未保留完整 Docker 命令、监控截图和配置参数，本页未补写具体值。

## 相关知识

- [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./wordpress-availability-monitoring-and-frontend-incident.md)：该页讨论 WordPress 可用性边界；本页讨论通用应用健康监测与通知。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建服务维护；本页是监控和告警链路。
- [家庭数据中心架构与应用地图：入口、存储、媒体和运维](./home-datacenter-architecture-and-application-map.md)：该页把监控/Bark 放入运维层。
