---
title: "NginxWebUI：图形化 Nginx 反向代理、负载均衡、Stream 与证书管理"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍作者为解决长亭雷池社区版不支持负载均衡、又不愿手写 Nginx 配置的问题，部署 NginxWebUI 图形化管理 Nginx。NginxWebUI 支持反向代理、TCP/UDP Stream、upstream 负载均衡、静态网页上传、Let’s Encrypt 证书申请/续签、配置生成和远程服务器管理；它可覆盖常见 Nginx 配置，但高级功能仍需手改生成的 `nginx.conf`。本页是作者在特定 Docker、NginxWebUI 和负载均衡拓扑下的实践，具体镜像、端口、命令和证书配置以当前项目文档为准。

## 详细内容

### 部署与预配置目录

NginxWebUI 支持 Linux/Windows 和 Docker；作者选择 Docker。由于直接把宿主机空目录挂载到容器内部会导致容器无法启动，作者先用简单容器启动，把容器内 `/home/nginxWebUI` 等目录复制到宿主机，再删除临时容器，用这些已包含初始文件的目录正式挂载启动。当前输入未保留完整 Docker 命令和挂载参数，本页不补写具体命令。

启动后访问 Web 界面，初始化管理员账号并登录；界面提供使用教程。NginxWebUI 的配置大多属于“预配置”，修改后需要在“启用配置”中点击“替换文件”才会生成/替换 `nginx.conf` 并重载 Nginx；也可开启“按域名分解文件”让配置分文件管理。

### 反向代理、Stream 和负载均衡

- **反向代理（server）：** 配置域名、监听端口、代理目标等，支持 HTTP 反向代理；作者示例把某个域名代理到内网服务。
- **Stream：** Nginx 1.9.0+ 的 stream 模块支持 TCP/UDP 四层转发/代理/负载均衡。作者比较 stream proxy 与 LVS 直接转发：stream 性能略逊于 LVS，但在某些链路负载均衡/广域网场景下，proxy 模式比直接转发更稳定；不同环境可能需要选择 tcp、tcp proxy 或 udp 类型。
- **Upstream 负载均衡：** 添加 upstream 组，再在反向代理中选择该组；四层负载均衡需创建 tcp/udp 类型的 upstream 组。作者用它弥补长亭雷池社区版没有多上游负载均衡的限制，具体权重/健康检查参数未保留。
- **静态网页：** 代理类型选“静态 HTML”，用 root/alias 指定目录；源码需先压缩为 zip 上传到挂载目录，NginxWebUI 会解压。作者提醒 root 与 alias 的路径语义不同，应按习惯选择。
- **证书管理：** 可添加证书、通过 Let’s Encrypt 签发（文章称仅 Linux 支持）和定时续签；自动续签通常只处理超过一定有效期的证书。文章中的具体 ACME 模式/参数未保留。
- **其他设置：** 包括全局/日志/缓存等常见 Nginx 选项，文章未逐一展开。

### 远程服务器与适用边界

NginxWebUI 支持添加多台 Nginx 服务器，在一台机器上管理远程服务器，并可把配置/证书同步到其他服务器；适合多节点统一管理。作者认为对不熟悉 Nginx 配置的人，图形界面直观、便于展示；但他自己更习惯直接写 Docker Nginx 配置，NginxWebUI 反而降低效率。该工具主要覆盖常见 Nginx 功能，复杂/高级配置仍需在生成的 `nginx.conf` 中手动补充；因此它适合作为辅助管理工具，不应被理解为完整替代 Nginx 配置能力。

## 关键认识

- NginxWebUI 把反向代理、Stream、upstream、静态站点、证书和远程服务器管理集中到 Web UI，并生成 `nginx.conf`。
- Docker 部署需先准备容器内部初始目录，不能直接挂载空目录；修改配置后要执行“替换文件”才生效。
- Stream proxy 与 LVS 直接转发、tcp/tcp proxy/udp 等模式在性能和特殊链路下有差异，需按场景选择。
- 静态站点 root/alias、zip 上传解压和证书自动续签有具体路径/环境边界；文章未保留完整配置，不能机械照搬。
- NginxWebUI 覆盖常见功能，复杂配置仍需手改生成的 `nginx.conf`；对熟悉 Nginx 的用户不一定比直接编辑配置高效。

## 来源与依据

- 个人原始文章：**《使用docker基于nginxWebUI搭建图形化的nginx》**，WordPress Post ID `11904`，原文 URL：`https://blog.tangwudi.com/technology/docker11904/`。本页依据原文对 Docker 预部署、反向代理、Stream、upstream、静态网页、证书、替换文件、远程服务器和适用边界的说明整理。
- 性质与范围：文章是作者在特定 Docker、NginxWebUI 和负载均衡拓扑下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前项目能力。

## 相关知识

- [Traefik 文件动态配置：家庭内网负载均衡与优先级热备](./traefik-file-provider-load-balancing.md)：该页讨论另一种负载均衡工具；本页讨论 Nginx 图形化管理。
- [家庭数据中心 DDoS 攻击与内部防护演进：Cloudflare、WAF、负载均衡与限流](./home-datacenter-ddos-defense-evolution.md)：该页记录 NginxWebUI/Zevenet 在内部防护中的位置；本页补充 NginxWebUI 的配置能力。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./debian-disk-space-cleanup.md)：该页讨论 Docker/主机维护；本页补充容器化 Nginx 管理。
