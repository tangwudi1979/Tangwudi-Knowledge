---
title: "理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章认为，学习 iptables 的关键不是先背“4 表 5 链”和命令，而是理解数据包在 Linux 内核 netfilter 中的实际行走路径。外部流量先进入 PREROUTING，再根据目的地址进入 INPUT 或 FORWARD；本机发出的流量经过 OUTPUT，地址转换常发生在 PREROUTING 的 DNAT 和 POSTROUTING 的 SNAT。iptables 只是用户空间写入内核规则的工具，规则分散在不同表、链和 hook 点；Docker、CNI 等系统组件也会自动插入 DNAT、FORWARD 和 SNAT 规则，因此只写 INPUT 可能挡不住已经进入容器转发路径的流量。文章结合真实 VPS 场景说明如何从需求推导规则、把数据库绑定到私有网络接口，并用规则顺序、命中计数和 DOCKER-USER 排查；同时指出 NAT、conntrack 和 mangle 等会带来比“规则数量”更重要的性能开销。本页是网络与安全技术解释，不是可直接照搬的生产防火墙配置。

## 详细内容

### 为什么先理解路径，而不是先背表链

传统教程常先罗列 filter、nat、mangle、raw 四张表和 INPUT、FORWARD、OUTPUT、PREROUTING、POSTROUTING 五条链，再讲参数和命令。作者认为这像先认识汽车零件，却不知道道路和车流：即使记住名词，也无法预测一条规则是否会命中。

iptables 本身不直接处理数据包，而是由用户空间把规则写入内核 netfilter；真正执行放行、丢弃、NAT 和连接跟踪的是内核。因此规则必须放在数据包真实经过的路径上，否则看起来写了 DROP，实际可能从未命中。

### 内核中的基本数据包路径

作者把主路径概括为：

- 外部流量从网卡进入，先经过 **PREROUTING**；这里可能发生 DNAT、透明代理等早期处理。
- 随后根据目的地址分流：目标是本机则进入 **INPUT**；目标需要转发则进入 **FORWARD**。
- 本机自身发起的流量经过 **OUTPUT**。
- 离开本机的流量最后经过 **POSTROUTING**，这里可能做 SNAT 或 MASQUERADE。

在这条路径中，PREROUTING 和 POSTROUTING 是流量最常经过的节点；INPUT 并不是“第一道门”，Docker 等组件可能在更早的 PREROUTING 插入 DNAT，使流量根本不按直觉进入 INPUT。

### 表、链与执行顺序

链不是独立存在的，而是隶属于表；不同表包含的链也不相同：

- **raw：** 最原始的处理，涉及连接跟踪前的能力；
- **mangle：** 修改数据包元数据，出现在多个链中；
- **nat：** 地址转换，典型位置是 PREROUTING 的 DNAT 和 POSTROUTING 的 SNAT；
- **filter：** 最终访问控制，主要对应 INPUT、FORWARD、OUTPUT。

表之间还有固定处理顺序，通常为 raw → mangle → nat → filter。作者强调，“4 表 5 链”只是默认骨架，不是完整现实；系统组件会继续插入自定义链和跳转规则，因此实际服务器上的规则图往往比教材复杂。

### Docker、系统组件与责任边界

Docker 发布端口时会自动添加 DNAT、FORWARD 转发和 MASQUERADE/SNAT 等规则。一个外部请求可能先在 PREROUTING 被 DNAT 到容器，再走 FORWARD，而不是进入宿主机 INPUT；因此“我在 INPUT 里拒绝了 3306”并不必然等于数据库不暴露。

作者用真实 VPS 场景说明：

- 先明确需要开放的 Web 80/443、SSH 端口和内部数据库；
- 公网入站以 INPUT 的允许列表加末尾默认拒绝为主要策略；
- 内部数据库不应被写进公网 INPUT 放行规则；
- 更关键的是在端口绑定阶段就不要让它暴露到 0.0.0.0，例如只绑定 Tailscale 私有 IP；
- 如果确实需要控制容器流量，应在 Docker 实际经过的 DOCKER-USER 等位置做规则，而不是只依赖 INPUT；
- 排错时应查看 nat 的 PREROUTING、filter 的 FORWARD/INPUT、规则顺序、命中计数以及系统组件插入的链。

作者强调，iptables 是交通调度系统，不是弥补端口暴露设计错误的万能挡板。服务是否在公网接口监听，比事后在 INPUT 写 DROP 更早、更关键。

### 性能与扩展性

作者指出，iptables 的性能瓶颈不只是“规则数量”：

- NAT 会引入连接跟踪 conntrack，高并发下哈希表查询、状态维护和表满都会产生开销；
- PREROUTING/POSTROUTING 是所有流量经过的繁忙节点，复杂规则会影响更多请求；
- mangle/raw 中的改动可能让数据包离开快路径，进入更多检查的慢路径；
- Docker 容器多时，DNAT、FORWARD 和 MASQUERADE 规则与 conntrack 条目会迅速增长；
- 优化方式包括把常命中规则前置、使用 multiport/ipset、减少不必要 NAT、避免在敏感路径堆叠复杂规则等。

文章最后给出常用操作类别：查看某表某链规则和命中计数、追加/插入规则、按行号删除、清空链、保存和恢复规则。核心不是背命令，而是知道命令对应数据包路径的哪一段，并用命中计数验证规则是否真正执行。

### 透明代理旁路网关：iptables 与 redsocks2 的职责分工

后续文章讨论一种不依赖出口路由器、部署在内网 LXC/虚拟机上的“轻量旁路网关”。作者先重新界定“网关”：它要能接收目标 MAC 指向自己、但目标 IP 并非自己的数据帧，在 L3 按策略处理，必要时进行协议转换，再转发到下一站。普通消费级设备（如 Apple TV）默认并不具备这种转发能力；文章提到 Apple TV 开启 HomeKit 家庭中枢后可能临时出现类似共享上网/NAT 的行为，但作者认为这是附带机制，不适合作为长期、稳定、高性能的网关。

作者区分了“单臂旁路由”和本文的“旁路网关”：前者往往让内网设备的默认网关指向 OpenWrt/Apple TV，所有流量经过它，设备故障会影响整个网络，还会处理大量不需要代理的直连流量；本文方案则把旁路网关定位为专职的“代理转发节点”，只负责接收被导入的流量，将其转换为 HTTP/SOCKS 代理协议并转发给上游，不承担主路由的 NAT、DNS 劫持和全局流量调度。它部署在独立 LXC/虚拟机上，与主路由解耦；只有把默认网关指向它的终端会受其故障影响，影响范围局部可控。

在工具分工上，文章把工作拆成两层：

- **流量截获/重定向：** iptables 或 nftables 负责把目标流量拦截并重定向到本地 redsocks2 端口；需要开启内核 `net.ipv4.ip_forward`，否则即使有 NAT/REDIRECT 规则也无法完成转发。
- **协议转换/上游转发：** redsocks2 将收到的 TCP 流量转换为上游 HTTP 或 SOCKS5 代理请求；它本身是社区维护的增强版，支持 HTTP/SOCKS5 等上游，配置和部署相对轻量。tun2socks 则通过 TUN 虚拟网卡做更完整的透明代理，适合需要 UDP 或整机代理的场景，但架构和资源开销更高。

作者选择 redsocks2，是因为已有 HTTP 代理可用，且希望不修改路由表、不引入 TUN 网卡、组件少、资源占用低、便于排错；iptables 规则和 redsocks2 可以部署在同一 LXC，上游 HTTP/SOCKS5 代理部署在另一台设备，三者解耦，任一层故障都更容易定位和替换。作者提醒，iptables 规则默认重启后丢失，需要额外持久化；DNS 建议继续指向主路由，由主路由处理解析/劫持，旁路网关主要处理 TCP 流量，避免额外引入 UDP 和 ebtables 复杂性。

文章也列出了方案边界：

- redsocks2 + HTTP/SOCKS5 主要适合 HTTP/HTTPS 类 TCP 流量，浏览器、curl、wget、apt、HTTPS Git 等通常可用；SSH、SMTP、IMAP、MySQL、Redis、RDP、WebSocket 等非 HTTP 协议兼容性差或不支持。
- UDP 代理需要 SOCKS5 上游支持 UDP，且需要额外 redudp/ebtables 规则；Tailscale、ZeroTier 等自带隧道/路由表的应用可能被旁路劫持破坏，接入设备应保持干净。
- 与传统 TProxy/TUN 方案相比，redsocks2 方案部署更简单、资源占用更低、排错更直观，但功能覆盖较窄；如果追求 TCP+UDP 全透明或更完整代理体系，应考虑 tun2socks、sing-box 等现代方案。
- 文章中的“科学上网”是作者个人网络背景；旁路网关涉及流量转发、代理协议和网络策略，应在自有网络、授权服务和符合当地法律/平台条款的前提下使用。本页只保留架构、组件职责和兼容性边界，不转载 iptables/redsocks2 配置命令。

以上是作者在特定 PVE/LXC、Apple TV HTTP 代理和家庭网络环境下的实践；redsocks2 是社区维护版本，协议、代理软件和系统行为具有版本背景，本页未开展外部核实。

## 关键认识

- iptables 是写入内核 netfilter 规则的用户空间工具；真正处理数据包的是内核，规则必须放在实际经过的链上才会生效。
- 外部流量先经过 PREROUTING，再按目的地址进入 INPUT 或 FORWARD；本机出站经过 OUTPUT，离开主机前经过 POSTROUTING。
- 表与链不是对称结构：filter 管放行，nat 管地址转换，mangle 改元数据，raw 做更早期处理；表有固定处理顺序。
- Docker 会自动插入 DNAT、FORWARD 和 SNAT 规则，容器端口可能绕过宿主机 INPUT；只写 INPUT 规则不等于阻止容器端口暴露。
- 配置防火墙应先从业务需求推导流量路径，再选择必经链；内部服务应优先在端口绑定阶段限制到私有网络接口。
- DOCKER-USER 等容器路径位置适合做容器流量控制；排错应查看规则顺序、命中计数和系统组件插入的规则。
- 性能瓶颈不只看规则数量，NAT、conntrack、繁忙链和 mangle 慢路径可能带来更大开销；ipset、multiport 和减少不必要 NAT 更有针对性。
- 本文是个人技术解释和场景示例，不是可直接复制的生产安全配置；实际规则需结合系统版本、Docker 网络和安全要求验证。

## 来源与依据

- 个人原始文章：**《理解 iptables：你真正需要掌握的不是规则，而是数据包的流向》**，WordPress Post ID `14037`，原文 URL：`https://blog.tangwudi.com/technology/skill14037/`。本页依据原文对 netfilter 路径、表链关系、Docker/NAT、VPS 场景、DOCKER-USER、排错命令和性能原理的说明整理。
- 个人原始文章：**《基于 HTTP 代理的轻量旁路网关搭建：redsocks2 + iptables 实战指南》**，WordPress Post ID `13305`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13305/`。本页依据原文对网关定义、单臂旁路由/旁路网关区别、iptables/nftables、redsocks2/tun2socks、IP 转发、DNS/UDP 边界和协议兼容性的说明整理；未转载配置命令。
- 性质与范围：原文是作者面向普通工程师的技术解释和实践记录，具体命令、Docker 规则和系统行为具有环境与版本背景；本页未开展外部官方文档核实，不将示例配置写成通用生产安全规范。

## 相关知识

- [WordPress SSRF 防护与 Fake-IP 冲突：一次联网请求失败排查](./wordpress-ssrf-and-fake-ip.md)：该页记录应用层 SSRF 安全检查与透明代理 Fake-IP 对同一 IP 的不同解释；本页从内核数据包路径、NAT 和 Docker 转发说明网络规则与流量实际路径同样不能只看单一层。
