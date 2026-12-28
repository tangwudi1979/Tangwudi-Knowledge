---
title: "Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录用 Docker 部署 Nextcloud 个人网盘的过程：MariaDB 数据库、public-net 网桥、Nextcloud 预部署/目录拷贝、正式容器、初始化、可信域名、反向代理/HTTPS 配置、Redis 缓存和多平台客户端。作者使用 `docker run` 是为了利旧已有 MariaDB/Redis 容器，并明确 Docker Compose 对一般用户更简单。文章还重点提醒 `linuxserver/nextcloud` 跨大版本升级容易出问题，以及 Nextcloud 会锁定初始化访问地址、需要配置可信域名/可信代理/HSTS。本页是作者在特定 Docker、MariaDB、Nextcloud 28.0.3 和反向代理环境下的实践，具体镜像/配置应以当前官方文档为准。

## 详细内容

### 数据库、网络和预部署

Nextcloud 可使用 SQLite、MariaDB 或 PostgreSQL；作者已有 MariaDB，因此选择 MariaDB，并新建 `nextcloud` 库和用户。为让 Nextcloud 通过容器名访问数据库/Redis，作者创建非默认 `public-net` bridge 网络，建议用 `--net` 而不是大量 `--link`，便于后续多容器管理和隔离。

Docker 部署时，先以简单方式启动 Nextcloud，把容器内 `config`、`app`、`data` 三个目录复制到宿主机 `/docker/nextcloud`，再删除临时容器；如果直接用空的宿主机目录挂载这些路径，容器可能无法启动。正式启动时挂载配置、应用和用户数据目录，并配置数据库连接、域名/端口、PUID/PGID 等；作者提醒 PUID/PGID 若引发权限问题可调整，但不要盲目使用 777。

### 初始化、可信域名与反向代理

初始化 Nextcloud 后，它会锁定初始化时使用的访问地址；如果之后通过反向代理域名访问，会出现“不受信任的域名”提示。解决方式是在 `config/config.php` 的 `trusted_domains` 中添加域名/IP；文章给出两种数组写法，注意域名后是否带端口/引号。配置完成后重启容器。

使用 HTTPS 反向代理时，还需要在 `config.php` 中配置可信代理（`trusted_proxies`）、根据代理头识别 HTTPS 等，否则 Nextcloud 可能判断协议/客户端地址错误。作者还讨论 HSTS、CDN 的 HSTS 设置、源码部署的 Web 服务器配置和 SSL 检测；HSTS 启用后浏览器会在有效期内只使用 HTTPS，若回退 HTTP 会导致无法访问，因此要谨慎设置过期时间。具体配置键和值在当前输入中未完整保留，本页不补写可直接复制的配置。

### Redis 与安全/优化警告

作者提到使用 Redis 优化 Nextcloud 性能，需要 Redis 容器、连接配置和相应 PHP 扩展/配置；具体参数未保留。Nextcloud 初始化后可能给出安全与优化警告（如 HTTPS、HSTS、可信代理、PHP 配置等），作者逐项处理，但也提到有些警告可能因镜像/版本或 bug 难以完全消除。文章中的“留尾巴”说明不应把作者配置当作全部警告清零的标准。

### 升级与客户端

作者使用 `linuxserver/nextcloud` 镜像，并引用其升级说明：更新 Nextcloud 应拉取新镜像并重新创建容器，但一次只能跨一个主版本；数据在 `/config`、`/data` 卷中，启动脚本会检查版本并运行升级。作者的实际经验是：如果很久不升级、跨多个大版本直接 pull/rebuild，失败概率较高；更稳妥是先在容器内逐步升级或按官方升级路径处理。文章中的镜像选择/版本（Nextcloud 28.0.3）具有时间背景，官方镜像和 linuxserver 镜像的文件组织/升级方式不同。

Nextcloud 支持 macOS/Windows/Linux/iOS/Android 客户端；客户端需要可访问的公网域名/服务器。作者以 macOS 客户端为例添加服务器，之后可把 Obsidian 工作目录等同步到本地 Nextcloud 文件夹，实现多设备共享。若要在 Mac/iPad/iPhone 间使用 Obsidian，作者还提到通过 iCloud 中转/同步本地 Nextcloud 目录，具体同步方案需注意冲突和离线编辑。Nextcloud 还可通过应用扩展音乐、OnlyOffice、多用户门户、公告、流程等，但需要额外容器/应用和网络条件，文章未展开。

### 为 Nextcloud 部署 OnlyOffice 容器

后续文章补充了 Nextcloud 在线文档编辑的部署。前置条件是先部署 Redis 容器，并提前创建 `public-net` bridge；OnlyOffice 和 Redis 应加入同一非默认网络，以便通过容器名通信。OnlyOffice 容器映射宿主机 `9020`（容器 80）和 `9023`（容器 443）端口，作者建议为所有容器统一规划 `/docker/<service>/` 挂载目录，便于迁移和维护。

OnlyOffice 的 `JWT_SECRET` 必须固定：不指定时每次容器重启会重新生成 secret，导致 Nextcloud 与 OnlyOffice 认证失败；作者建议自行设定固定值。Redis 地址通过容器名和端口指定，避免依赖 `--link`。部署后默认没有启用 example 页面，需要执行启用操作；若要容器重启后自动启用，也要把该设置持久化。当前输入未保留完整 Docker 命令、secret 值、容器名和启用命令，本页不补写。

Nextcloud 侧需先安装 OnlyOffice 插件，再按部署环境填写地址：

- **纯内网 HTTP：** 在“用于服务器内部的 ONLYOFFICE Docs 地址”和“用于 ONLYOFFICE Docs 内部请求的服务器的地址”中分别填写 OnlyOffice 和 Nextcloud 的内网 IP/域名及端口；
- **公网 HTTPS：** OnlyOffice 必须能通过公网域名打开 example 页面，Nextcloud 中填写 OnlyOffice 的 HTTPS 地址和自定义 secret；如果 OnlyOffice 在反向代理后，反向代理上游应指向 HTTPS 端口 `9023`，并确保证书与域名匹配。

OnlyOffice 的 `data` 挂载目录可用于放置公网域名证书：在 `data/certs` 中放入重命名为 `onlyoffice.crt`/`onlyoffice.key` 的证书文件并重启容器。文章也指出，Nextcloud 与 OnlyOffice 可能分别处于内网、公网、反向代理等不同组合，必须按实际访问链路分析；当前输入未保留完整配置和界面截图。

## 关键认识

- Nextcloud Docker 部署涉及数据库、网络、config/app/data 挂载、初始化、可信域名和可信代理；直接挂载空目录会导致启动失败。
- Nextcloud 会锁定初始化地址，反代/HTTPS 场景必须配置 `trusted_domains`、`trusted_proxies`/HTTPS 识别；HSTS 过期时间和回退风险需要谨慎设置。
- Redis 可优化性能，但需要额外容器/配置；安全与优化警告应逐项核实，不能把“警告消失”当作唯一目标。
- `linuxserver/nextcloud` 跨大版本升级可能失败，应遵循官方逐步升级路径并备份 config/data；不要简单 pull/rebuild 跨多个版本。
- Nextcloud 多平台客户端需要公网可访问地址；Obsidian 等目录同步要注意冲突、iCloud 中转和离线编辑边界。

## 来源与依据

- 个人原始文章：**《使用docker基于nextcloud搭建自己的个人网盘》**，WordPress Post ID `11827`，原文 URL：`https://blog.tangwudi.com/technology/docker11827/`。本页依据原文对 MariaDB/public-net、预部署/目录挂载、初始化、可信域名、反向代理/HSTS、Redis、升级、客户端和 Obsidian 同步的说明整理。
- 个人原始文章：**《为nextcloud部署onlyoffice容器》**，WordPress Post ID `289`，原文 URL：`https://blog.tangwudi.com/technology/docker289/`。本页依据原文对 Redis/public-net、OnlyOffice 端口、固定 JWT secret、挂载目录、example、Nextcloud 插件、内网/公网 HTTPS、证书和反向代理的说明整理。
- 性质与范围：文章是作者在特定 Docker、MariaDB、Redis、Nextcloud、OnlyOffice 和反向代理环境下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前镜像/版本行为。

## 相关知识

- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./obsidian-picgo-core-chevereto-image-upload.md)：该页讨论 Obsidian/图床；本页补充 Nextcloud 作为多设备文件同步/网盘。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建服务维护；本页是自建 Nextcloud 的部署和升级案例。
- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论缓存/反向代理；本页补充 Nextcloud 的 Redis/反代配置边界。
