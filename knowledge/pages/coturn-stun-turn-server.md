---
title: "Coturn STUN/TURN 服务器：Docker 部署、IPv4/IPv6 与穿透边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍 STUN/TURN 的基本作用和用 Docker 部署 Coturn 的实践。STUN 通过帮助双方发现公网地址/端口实现打洞，使流量后续点对点传输；当双方无法直连时，TURN 作为中继转发全部流量，保证连接但消耗中继带宽。作者在腾讯云固定 IPv4 和家庭动态 IPv4/IPv6 环境测试 Coturn，讨论 `--network host`、端口范围、防火墙/端口映射、IPv6 AAAA 解析、浏览器测试和 Lucky 客户端测试，并指出 STUN 打洞得到的公网 IP/端口会变化，若没有动态 DNS 更新仍难以实用。本页是作者在特定网络和实验目的下的记录，不构成通用穿透/规避网络管理方案。

## 详细内容

### STUN 与 TURN 的作用

作者用“双方是否有公网号码/分机”的比喻解释：

- **双方都有公网地址：** 可以直接双向通信；
- **一方无公网地址：** 有公网的一方通常可直接访问另一方，但反向需要 NAT 穿透；
- **STUN：** 服务器帮助客户端发现自己的公网地址/端口并协调打洞；打洞成功后流量在双方之间点对点传输，STUN 不转发业务流量。前提是 NAT 类型允许打洞（Symmetric NAT 往往不行）。
- **TURN：** 双方无法打洞或无法直连时，TURN 服务器充当中继，所有流量经服务器转发；可靠性更高，但消耗服务器带宽和性能。

### Docker 部署 Coturn

作者用 Docker 运行 Coturn，并讨论两种网络方式：

- **host 模式：** 官方推荐，端口范围映射性能更好，但需要主机使用 3478 等端口；作者因 3478 被 Tailscale DERP 占用，没有采用 host。
- **端口映射模式：** 用 `-p` 映射 3478 和一段 relay 端口（作者示例缩小到 49160–49170），适合实验/轻量使用；端口范围过大会消耗较多 Docker 端口映射性能。

作者提到 Coturn 需要公网 IP/域名相关参数，推荐自动检测；防火墙/安全组需开放对应端口，NAT 后还需端口映射。当前输入未保留完整 Docker 命令和 Coturn 配置，本页不补写具体参数。

### IPv4、IPv6 与测试

Coturn 支持 IPv4/IPv6，自动检测可获取公网地址；IPv6 场景下，`stun.example.com` 需要有正确 AAAA 解析，客户端也要有 IPv6 并真正解析 AAAA；部分 DNS/代理可能禁用 AAAA，导致 IPv6 测试失败。

作者使用公开 STUN 测试页面和 Lucky 自带 STUN 客户端验证：

- 腾讯云固定 IPv4 服务器测试通过；
- 家庭动态 IPv4/IPv6 测试中，同时启用 A/AAAA 时可能看到多个 srflx/relay 节点，环境复杂时结果不易解读；只启用 IPv4 或只启用 IPv6 时结果更清晰；
- Lucky STUN 客户端能得到“STUN 穿透公网地址”和端口，但该 IP/端口会变化，直接用固定地址访问不可持续。

作者认为 STUN 服务器本身有实验/底层组件价值（如 Syncthing 使用 STUN），但要真正用于个人远程访问，还需要把变化的公网 IP/端口更新到动态 DNS；不同域名供应商 API 差异大，作者没有完成自动更新。文章最后再次推荐 Tailscale 等虚拟组网作为更省心的固定私有 IP 方案；STUN/TURN 的部署和使用应遵守网络/服务条款，不用于规避管理。

## 关键认识

- STUN 帮助 NAT 打洞并发现公网地址，成功后业务流量点对点；TURN 在无法直连时中继全部流量，可靠但消耗带宽。
- Coturn 可 Docker host 或端口映射部署；host 性能/端口更直接，端口映射需开放 3478 和 relay 端口范围，防火墙/NAT 要同步配置。
- IPv6 需要 AAAA 解析和客户端 IPv6 支持；DNS/代理禁用 AAAA 会导致测试失败。
- STUN 打洞得到的公网 IP/端口会变化，缺少动态 DNS 更新时实用性有限；Tailscale 等虚拟组网通常更简单稳定。
- 文章是特定实验环境记录，具体 Docker/Coturn 配置未完整保留，不构成通用穿透或规避网络管理指南。

## 来源与依据

- 个人原始文章：**《使用docker基于coturn搭建自己的stun/turn服务器》**，WordPress Post ID `11822`，原文 URL：`https://blog.tangwudi.com/technology/docker11822/`。本页依据原文对 STUN/TURN 原理、Docker 部署、IPv4/IPv6、端口范围、测试、Lucky 客户端和动态 IP/端口边界的说明整理。
- 性质与范围：文章是作者在特定腾讯云/家庭宽带、Docker/Coturn 和实验测试环境下的记录；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [家庭宽带 IPv6 入向访问：双栈/过渡方案、路由器中心化与 Lucky 网关](./ipv6-inbound-access-and-lucky-gateway.md)：该页讨论 IPv6 入向和 Lucky；本页补充 STUN/TURN 穿透原理。
- [Syncthing 多节点文件同步：Docker 部署、发现/中继与虚拟组网](./syncthing-multinode-file-sync.md)：该页讨论 Syncthing 发现/中继；本页补充 STUN/TURN 底层穿透。
- [MASQUE 与 WARP：QUIC/HTTP/3 传输、平台配置和 UDP 443 边界](./masque-and-warp.md)：该页讨论 WARP/虚拟网络；本页对比 STUN/TURN 与虚拟组网。
