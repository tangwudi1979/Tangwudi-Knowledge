---
title: "Cryptgeon 阅后即焚：Redis、阅读次数/有效期与 PrivateBin 对照"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章比较 PasteMe、NaiveBoom、PrivateBin 和 Cryptgeon 等一次性/阅后即焚文本分享工具，并选择用 Docker 部署 Cryptgeon + Redis。Cryptgeon 支持设置阅读次数（文章称最多100次）、有效期（最长6小时）、手动/自动密码，内容主要保存在 Redis 内存中，重启后可能丢失，因此作者认为它比可长期存储的 PrivateBin 更适合短时分享；但两者都不支持注册/访问控制时，公网暴露可能被滥用。文章同时给出 PrivateBin 作为永久存储备选，并提到 Bitwarden Send 也可用于阅后即焚。本页是作者在特定工具版本和网络环境下的部署记录，不提供规避监管或匿名滥用的方法。

## 详细内容

### 工具比较

作者比较四类工具：

- **PasteMe：** 文本分享和 curl/wget 获取能力强，但作者称其被约谈后长期未更新，未登录状态限制阅读次数/时间，用户系统也不完善。
- **NaiveBoom：** 极简，只支持文本粘贴和一次性链接，选项少。
- **PrivateBin：** 支持有效期（文章称最长1小时）、阅后即焚、密码、附件、纯文本/源代码/Markdown 等格式；可配合 MariaDB/MySQL 长期存储，作者认为功能更强、可定制性更高，但长期存储也带来滥用/监管风险。
- **Cryptgeon：** 支持阅读次数（最多100次）、有效期（最长6小时）、手动或自动生成密码；内容在 Redis 内存中，重启可能丢失。作者最终选择 Cryptgeon，是因为它不具备长期存储能力，减少被用于长期传播内容的风险。

### Docker 部署

Cryptgeon 需要 Redis 加速，作者创建 `public-net` bridge 网络，让 Cryptgeon 通过容器名访问 Redis；在宿主机创建 Redis 挂载目录，分别启动 Redis 和 Cryptgeon 容器。当前输入未保留完整 Docker 命令、镜像和端口，本页不补写具体参数。

文章还附送 PrivateBin 的部署思路：创建宿主机挂载目录、运行 PrivateBin 容器，可配合数据库长期保存文本；作者没有把它作为主方案，因为永久存储带来管理和滥用风险。

### 公网发布与安全边界

Cryptgeon/PrivateBin 若要公网访问，需要反向代理、TLS、备案域名或 Cloudflare Tunnel 等发布方式；文章列出 NPM/宝塔非443端口、国内备案云主机、Cloudflare Tunnel 等路线，作者更倾向不直接暴露源站的 Tunnel。作者提醒，阅后即焚服务容易被用于分享不当内容，工具本身无法承担责任；应只在自己可控/合法用途下使用，限制访问和保留策略，不能把“阅后即焚”理解为绝对匿名或不可追溯。文章还提到 Bitwarden Send 可作为替代方案。

## 关键认识

- Cryptgeon 与 PrivateBin 的主要差异是存储位置和生命周期：Cryptgeon 依赖 Redis、内容易随重启丢失，适合短时分享；PrivateBin 可配合数据库长期存储，功能更强但滥用/管理风险更高。
- Cryptgeon 可设置阅读次数、有效期和密码；PrivateBin 支持阅后即焚/密码/附件/格式，但文章所述有效期和阅读次数选项不同。
- 部署 Cryptgeon 需要 Redis 和非默认 bridge 网络；公网发布仍需反向代理/TLS/备案或 Tunnel，不能只靠应用自身保证安全。
- 阅后即焚不是绝对匿名或不可追溯；工具应限制用途、访问和保留策略，遵守法律/平台条款，不提供规避监管的方法。
- 文章中的工具版本、阅读次数/有效期限制和部署命令具有时间背景，具体以当前项目文档为准。

## 来源与依据

- 个人原始文章：**《使用docker基于cryptgeon搭建自己的阅后即焚应用》**，WordPress Post ID `9156`，原文 URL：`https://blog.tangwudi.com/technology/docker9156/`。本页依据原文对 PasteMe/NaiveBoom/PrivateBin/Cryptgeon 比较、Redis/public-net、Docker 部署、PrivateBin 备选和公网发布边界的说明整理。
- 性质与范围：文章是作者在特定 Docker、Redis、Cryptgeon/PrivateBin 和网络环境下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前项目功能。

## 相关知识

- [自建文件分享工具：go-file、Pingvin Share 与轻量级分发边界](./self-hosted-file-sharing-tools.md)：该页讨论普通文件分享；本页讨论短时阅后即焚。
- [Vaultwarden/Bitwarden：Docker 密码管理与 Send 边界](./vaultwarden-password-manager.md)：该页讨论密码管理；本页提到 Bitwarden Send 作为阅后即焚替代。
- [Nginx Proxy Manager：Docker 反向代理、证书与高级配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论反向代理发布；本页补充 Cryptgeon/PrivateBin 的公网入口。
