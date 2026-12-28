---
title: "Shlink 长链转短链：前后端分离、GeoIP、数据库与访问统计"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章比较 Myurls、YOURLS 和 Shlink，最终选择 Shlink 自建短链服务。Shlink 由后端 server 和前端 web-client 组成，支持按访问设备返回不同长链接、限制访问次数/生效时间、URL 有效性检查、可爬取配置、访问统计和 GeoIP 定位；后端默认使用 SQLite，也可连接 MySQL/MariaDB/PostgreSQL/MSSQL。作者把后端部署在带 443 端口的腾讯云轻量服务器、前端部署在家庭环境，以兼顾公网短链和安全访问。本页保留部署结构、配置边界和重定向/性能限制，不补写未保留的容器命令。

## 详细内容

### 工具比较与选择理由

文章比较三款工具：

- **Myurls：** 界面极简，但部署仍需 Redis，作者认为性价比不高；
- **YOURLS：** 功能比 Myurls 多，可查看点击统计，并带登录认证，作者认为认证体验较好；
- **Shlink：** 支持按 Android/iOS/桌面返回不同长链接、设置最大访问次数和生效时间、验证长链接、配置可爬取行为，并提供多维度访问统计和访客位置；因此作者最终选择 Shlink。

这些比较是作者对当时版本的使用判断，不代表三款工具在所有安全、功能或维护维度上的完整评测。

### GeoLite2 与访问定位

Shlink 的访问来源定位需要 MaxMind GeoLite2 数据库和账号 key。作者提醒，key 只在首次创建时显示，必须及时保存；key 会作为后端环境变量传入。若不需要访客位置，仍可使用 Shlink 的基础短链和统计，但文章没有把 GeoLite2 描述成所有功能的前置条件。

### 后端 server 部署

后端 server 可单独部署，作者选择腾讯云轻量服务器，因为可以使用 443 端口和 HTTPS。关键配置包括：

- 容器映射端口（文章示例 `9040`，可按实际调整）；
- `DEFAULT_DOMAIN`：生成短链使用的域名，需要 DNS 解析到后端服务器；文章提醒若使用非标准端口，微信等客户端可能提示不是标准端口；
- HTTPS 开关：作者推荐 HTTPS，HTTP 在部分手机浏览器中会提示不安全；
- MaxMind GeoLite2 key；
- 数据库：默认 SQLite，也可通过 `DB_DRIVER=maria/mysql/postgres/mssql` 等变量连接已有数据库，并提前创建库和用户。

后端配置完成后，通过反向代理把短域名 443 转发到后端端口；访问后端根路径出现 404 在文章中被视为正常，然后执行命令获取 API key，供前端连接使用。当前输入未保留完整 Docker 命令、变量值、域名和 API key，本页不补写。

### 前端 web-client 与连接方式

前端 web-client 可以与后端同机或分开部署。作者把前端部署在家庭环境，避免额外映射端口；通过前端访问后端 API。前端有两种配置方式：

1. 创建容器时用环境变量写入 server 地址和 API key：更换登录设备后仍能看到已保存 server；
2. 创建后登录再 Add a server：server 信息保存在当前浏览器 cookie，清空 cookie 或换设备需重新添加。

连接后可在 Overview 查看短链、标签和访问统计，在 Create a short URL 中填写长链接和高级选项。当前输入未保留完整前端容器命令和界面截图。

### 重定向与性能边界

作者最后解释，短链访问本质是后端根据短码查找长链接，返回 301 或 302 重定向到原地址；访问量大时，服务器仍需承担重定向、统计和数据库查询压力，不能把短链服务当作零成本。短链还涉及公网域名、HTTPS、API key、GeoIP 和数据库权限，公开部署前应确认访问控制和数据保留边界。

## 关键认识

- Shlink 的后端负责短码、重定向、统计和数据库，前端 web-client 负责管理界面；两者可同机或分开部署。
- 设备分流、次数/时间限制、URL 校验、爬取设置和 GeoIP 是 Shlink 相对其他工具的主要差异；MaxMind key 需妥善保存。
- 后端默认 SQLite，也可连接已有 MariaDB/MySQL/PostgreSQL/MSSQL；数据库驱动、库/用户和连接参数必须匹配。
- 前端是否预置 server/API key 决定配置是否跨设备持久化；不预置时依赖浏览器 cookie。
- 短链只是 301/302 重定向和统计服务，高访问量仍需考虑服务器、数据库和 GeoIP 性能。

## 来源与依据

- 个人原始文章：**《搭建基于shlink的长链转短链工具》**，WordPress Post ID `222`，原文 URL：`https://blog.tangwudi.com/technology/docker222/`。本页依据原文对 Myurls/YOURLS/Shlink 比较、GeoLite2、后端/前端分离、端口/域名/HTTPS、数据库驱动、API key、连接方式和重定向性能的说明整理。
- 性质与范围：文章是作者在特定 Shlink、Docker、腾讯云、家庭环境和数据库配置下的实践；当前输入未保留完整命令、环境变量、域名、API key 和截图，本页未补写具体配置。

## 相关知识

- [家庭数据中心架构与应用地图：入口、存储、媒体和运维](./home-datacenter-architecture-and-application-map.md)：该页把 Shlink 作为可选短链组件。
- [MariaDB/MySQL 数据库初始化：新建库、用户、权限与 DBeaver/CLI 边界](./mysql-database-initialization.md)：该页讨论 Shlink 复用数据库时的库/用户初始化。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论后端 443 反向代理的发布路径。
