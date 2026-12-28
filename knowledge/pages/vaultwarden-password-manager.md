---
title: "Vaultwarden/Bitwarden 密码管理：Docker 部署、客户端接入、导入与高可用边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者用 Docker 部署 Vaultwarden（Bitwarden 兼容的自建服务）作为个人密码管理系统。作者此前使用 Chrome 和 macOS 自带密码管理，存在分散、自动生成能力不足、自动填充不稳定等问题；Vaultwarden 支持多平台客户端、密码生成、导入导出和 Send，适合家庭数据中心自建。文章介绍容器目录、域名发布、账号/主密码、语言、Chrome/macOS 密码导入、浏览器扩展和 iOS/iPadOS 客户端，并讨论高可用/同步边界。本页是作者在特定 Vaultwarden、Docker、浏览器/苹果生态下的实践；密码库属于高敏感数据，具体版本/安全配置应以当前官方文档为准。

## 详细内容

### 部署与发布

Vaultwarden 通过 Docker 运行，需要把数据目录挂载到宿主机；作者提醒 Bitwarden 官方镜像长期未更新，社区使用 Vaultwarden 镜像。文章列出多种发布方式：NPM/宝塔反向代理（非443端口）、国内备案云主机、Cloudflare Tunnel；作者倾向无公网 IP 时用 Tunnel，避免直接暴露源站。假设发布域名为 `bitwarden.example.com`，后续客户端都填该地址。

### 初始化、语言与导入

首次访问 `/admin` 创建账号：邮箱是登录账号，Master Password 是唯一需要记住的主密码；作者建议主密码足够复杂且能记住，或在账户安全中启用二次验证。登录后在 Account settings/Preferences 设置中文语言。

通过“账户设置—工具—导入数据”导入 Chrome/macOS 等密码库，选择对应 CSV/文本格式并上传导出文件。作者演示了 Chrome 和 macOS 导出/导入；不同应用导出格式不同，导入前应备份原密码库，并注意 CSV 明文文件的保管/删除。

### 客户端与自动填充

Chrome 扩展安装后在登录界面选择“自托管”，填写自建服务器 URL；未备案域名可能需带端口。登录邮箱/主密码后，扩展连接自建服务器。作者建议调整：

- **自动填充：** 默认自动填充可能不好用，可设置快捷键；
- **URI 匹配：** 默认“主域”在同二级域名多主机/多端口时可能误匹配，作者改为“主机”；
- **安全/解锁：** 可设置主密码解锁频率，但个人电脑也不应无限期不锁定；
- **Send/密码生成器：** 可发送文本/文件并设置过期、阅读次数、密码，生成复杂密码。

iOS/iPadOS 客户端可从 App Store 安装，并在系统“密码—密码选项”中把默认密码管理从 iCloud 钥匙串切换为 Vaultwarden/Bitwarden；作者认为 macOS 客户端在系统密码选项中受限，Mac/Windows 更倾向用浏览器扩展。上述客户端/系统行为具有版本背景。

### 高可用与同步边界

作者认为密码管理成为唯一入口后，稳定性很重要：可在本地不同 Docker 环境运行两个 Vaultwarden 实例，用负载均衡/热备，或利用 Cloudflare/云 CDN 热备源站，把家庭实例和云主机实例作为主/备。但多实例需要解决密码库数据同步/一致性，不能只做无状态负载均衡；Vaultwarden 的数据目录/数据库备份和高可用方案需要单独设计。文章未展开完整同步实现，本页不补写。

## 关键认识

- Vaultwarden 可作为 Bitwarden 兼容的自建密码管理服务，支持多平台客户端、密码生成、导入导出和 Send；高敏感数据需要强主密码、二次验证、TLS 和访问控制。
- Docker 部署需挂载数据目录；公网发布可用 NPM/宝塔、备案云主机或 Cloudflare Tunnel，Tunnel 可减少源站暴露但不能替代密码库自身安全。
- 密码导入应确认 CSV 格式、先备份原数据并妥善处理明文导出文件；浏览器扩展的 URI 匹配、自动填充和解锁频率需要按环境调整。
- iOS/iPadOS 可替换系统密码管理；macOS/Windows 的客户端体验和系统集成不同，不能假设所有平台一致。
- 多实例高可用必须同时解决密码库数据同步/备份，否则负载均衡可能导致数据不一致；文章中的具体镜像/版本/界面具有时间背景。

## 来源与依据

- 个人原始文章：**《使用docker基于bitwarden搭建自己的密码管理系统》**，WordPress Post ID `7812`，原文 URL：`https://blog.tangwudi.com/technology/docker7812/`。本页依据原文对 Vaultwarden 部署、域名发布、账号/主密码、语言、Chrome/macOS 导入、扩展/移动客户端、Send 和高可用边界的说明整理。
- 性质与范围：文章是作者在特定 Vaultwarden、Docker、浏览器/苹果生态下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [Cryptgeon 阅后即焚：Redis、阅读次数/有效期与 PrivateBin 对照](./cryptgeon-self-destructing-notes.md)：该页讨论阅后即焚；本页补充 Vaultwarden Send 作为替代。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论反向代理发布；本页补充密码管理服务的域名/HTTPS 边界。
- [Telegram Passkey 登录：从短信验证码到设备信任根](./telegram-passkey-login.md)：该页讨论账号登录信任根；本页讨论密码库和主密码管理。
