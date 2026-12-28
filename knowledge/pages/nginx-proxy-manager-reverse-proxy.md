---
title: "Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录用 Docker 部署 Nginx Proxy Manager（NPM）作为反向代理的实践。NPM 提供 Web 管理界面，可管理代理主机、申请/配置 SSL 证书、设置高级转发头，并可反向代理自身 GUI。作者认为宝塔面板适合同时做源码部署和反代，但在 Mac mini 等只做反向代理的场景，NPM 更合适。文章重点解释 NPM 与被代理应用在不同主机、同主机不同 Docker bridge、默认 bridge 和 Docker Desktop 环境下的“Forward Hostname/IP”填法。本页是作者在特定 Docker、NPM、Mac/Linux 和域名/证书环境下的经验，具体镜像、端口和版本以当前项目文档为准。

## 详细内容

### 部署与初始化

NPM 以 Docker 容器运行，需要把配置和 SSL 证书目录挂载到宿主机。首次访问 Web 管理界面，使用默认管理员账号/密码登录后立即修改邮箱/密码并进入管理界面。当前输入未保留完整 Docker 命令和默认端口，本页不补写。

### SSL 证书

在 SSL Certificates 中添加 Let’s Encrypt 证书，可用域名 DNS 验证。作者提醒：

- 需要公网 IP/域名，且域名供应商支持 API；
- Cloudflare 建议使用限定到具体域名的 DNS API Token，而不是权限过大的 Global API Key；
- Let’s Encrypt 经 DNS 验证和腾讯云 1 年期免费证书可能都受同一主域名下证书数量限制（文章称亚洲诚信约20个主机名），应用多时要规划。

### 创建反向代理与 Forward Hostname/IP

在 Hosts 中新增 Proxy Host，填写域名、Forward Hostname/IP、Forward Port、scheme，并选择 SSL 证书。关键是 NPM 容器到后端应用的可达地址：

- **不同主机：** 填另一台主机的 IP 和映射端口；
- **同主机、同一非默认 bridge：** 可直接填应用容器名和容器真实端口；
- **同主机、默认 bridge（非 Docker Desktop）：** 可填 Docker 网关（如 `172.17.0.1`）和应用宿主机映射端口；其他 bridge 网关类似；
- **Docker Desktop：** 虚拟网卡与 Linux 不同，`172.17.0.1` 可能不可达，应填宿主机 IP 和映射端口；
- **源码/Nginx 反代：** `127.0.0.1` 通常适用，但对 Docker NPM 容器不一定适用。

### 高级配置与 GUI 反代

NPM 的 Advanced 可设置传给后端的 Host、端口等头，覆盖 Details 中的部分设置；例如外部域名与后端期望 Host 不同，可在高级参数中指定。公网访问 NPM GUI 不建议直接暴露 8181/81 等管理端口，可用 NPM 自己创建一条反向代理指向 GUI，再配合路由器端口映射/HTTPS；但管理界面仍应加访问控制/限制来源，不能只靠隐藏端口。

## 关键认识

- NPM 用 Web UI 管理反向代理、SSL 和高级头，适合只做反代的主机；Docker 部署需挂载配置/证书目录并修改默认凭据。
- Forward Hostname/IP 取决于 NPM 与后端的网络关系：跨主机用主机 IP、同 bridge 用容器名、默认 bridge 用网关/映射端口、Docker Desktop 用宿主机 IP，不能一律填 127.0.0.1。
- Cloudflare DNS API Token 应限制到具体域名；Let’s Encrypt/云厂商免费证书可能有主域名数量限制。
- Advanced 头配置可解决 Host/端口不一致，但会覆盖 Details 设置；NPM GUI 公网访问需要额外访问控制，不能只靠反代。
- 文章中的镜像、端口和默认账号具有版本背景，具体部署应以当前 NPM 文档为准。

## 来源与依据

- 个人原始文章：**《使用docker基于NPM搭建自己的反向代理》**，WordPress Post ID `8875`，原文 URL：`https://blog.tangwudi.com/technology/docker8875/`。本页依据原文对 NPM Docker 部署、初始化、SSL、Forward Hostname/IP 网络模式、Advanced 和 GUI 反代的说明整理。
- 性质与范围：文章是作者在特定 Mac mini/Debian、Docker/NPM、域名和证书环境下的实践；当前输入未保留完整命令/截图，本页未补写或外部核实当前项目行为。

## 相关知识

- [NginxWebUI：图形化 Nginx 反向代理、负载均衡、Stream 与证书管理](./nginxwebui-graphical-nginx.md)：该页讨论另一种 Nginx 图形化管理；本页讨论 NPM 反代。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 传输协议与边缘入口端口；本页补充 NPM 作为本地反代入口。
- [IT-Tools 自建在线工具箱：Docker 部署、工具分类与公网发布](./it-tools-self-hosted-toolbox.md)：该页是 NPM 可发布的应用案例。
