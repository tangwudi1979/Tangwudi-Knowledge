---
title: "Proxifier 与 gost：桌面应用局部代理、转发服务与代理链"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理桌面应用局部代理和代理链的两种工具。Post ID 11807 介绍 Proxifier：在 Windows/macOS 上接管系统出向连接，通过 Proxies、Rules、DNS 和代理链配置，让本身不支持代理设置的桌面应用走 SOCKS/HTTPS 代理；Post ID 11796 将补充 gost 的代理服务器、转发服务和多级代理链。作者把 gost、proxychains、Proxifier 分别定位为“提供代理/协议”“让 Linux CLI 应用使用代理”“让桌面应用使用代理”的互补工具；这些工具应仅用于合法合规的网络环境，本页不提供规避网络管理的操作指南。

## 详细内容

### Proxifier 的定位

作者认为，部分桌面软件没有代理设置或只支持特定协议；如果为它们把整台电脑流量都接管，又会影响迅雷等国内应用。Proxifier 的作用是接管系统出向连接，但通过规则只让指定应用/目标走代理，其余保持 Direct。

### Proxies、Rules 与 DNS

Proxifier 配置包括：

- **Proxies：** 添加代理服务器地址、端口、协议和认证。作者推荐 SOCKS5，因为 Proxifier 默认还提供 HTTPS 代理选项，而 HTTP 代理的支持受协议语义限制；如果必须使用 HTTP 代理，需要在设置中启用 HTTP 代理选项。
- **Rules：** Proxifier 启动后默认有一条 Direct 规则，允许所有连接直连；需要为 Telegram 等应用新增规则，把目标应用/地址匹配到代理。规则按从上到下顺序匹配，添加时要注意优先级；若把默认规则 Action 改为某个代理，就相当于全局代理。
- **DNS：** `Detect DNS settings automatically` 使用本机 DNS；`Resolve hostnames through proxy` 使用代理解析域名。作者认为后者适用于担心本机 DNS 污染、且信任代理解析的场景。
- **HTTP 代理技巧：** 如果只有 HTTP 代理且应用访问异常，可把同一代理分别添加为 HTTP 和 HTTPS，并在 Rules 中按目标端口 80/443 关联不同代理；这是作者的兼容性经验，不是所有代理/应用都适用。
- **代理链：** Proxifier 支持把多个代理串成链；文章未展开具体配置，参见 gost 代理链原理。

### gost 的后续内容

Post ID 11796 将补充 gost 在 Linux/Windows/桌面 GUI 的部署，`-L` 代理服务器、`-F` 转发服务、多个 `-F` 组成代理链，以及认证、TLS、自签证书和 Tailscale 配合等边界。当前页面先保留 Proxifier 的桌面局部代理部分，待后续文章补充 gost 后形成完整工具链。

### gost：代理服务器、转发服务与多级代理链

Post ID 11796 介绍 gost 的部署和基本用法。gost 支持 Linux/Windows/macOS，也有 `gost-ui-3` 图形界面；作者认为它把多种协议的代理服务器和转发链统一到一个工具中。

gost 的主要模式：

- **代理服务器（`-L`）：** 可提供 HTTP、HTTPS、SOCKS5、Shadowsocks 等代理服务；HTTP+SOCKS5 是默认组合，建议明确写全协议以便运维。HTTP/HTTPS/SOCKS5/SS 都可配合 TLS；gost 默认使用自签证书，如果客户端是 Chrome 等会校验证书的软件，需提供合法证书，可用运行目录的 `cert.pem`/`key.pem` 或命令参数指定。HTTP2 仅支持 TLS，且代理链中 HTTP2 节点有使用限制。
- **转发服务（`-F`）：** gost 作为本地转发入口，把请求转给上级代理；适合浏览器/插件不支持代理认证、或不信任自签证书的场景——本地 gost 完成认证/加密，应用只需连接本地代理。
- **代理链（多个 `-F`）：** 客户端 gost 可按顺序指定多个不同协议的代理节点，形成链式转发；也可以在代理服务器之间预先配置上游，让客户端只连接入口节点。前者灵活、适合按请求选择路径，后者便于统一管理。
- **代理链边界：** 链可隐藏客户端地址、固定最后一跳出口 IP，但会增加延迟/带宽/稳定性风险，安全性取决于最弱节点，链路更长不等于更安全；文章不把它写成匿名或规避网络管理的保证。结合 Tailscale 时，节点已有 WireGuard 虚拟组网地址，gost 可使用明文代理简化配置。

作者认为 gost 的代理服务器功能与 Tailscale 配合很实用；其他功能（反向代理隧道、文件服务）在作者环境中已有 Tailscale/Nginx 等替代，不一定都要用 gost。当前输入未保留完整命令和参数，本页不补写具体 `-L`/`-F` 命令。

## 关键认识

- Proxifier 通过系统级接管 + Rules 匹配，让不支持代理的桌面应用局部走代理，同时保留其他流量 Direct。
- Proxies 的协议选择（SOCKS5/HTTPS/HTTP）、Rules 顺序和 DNS 解析方式会直接影响应用兼容性与隐私边界。
- 使用 HTTP 代理时可能需要按端口分别配置 HTTP/HTTPS；代理链可以串联多个节点，但会增加延迟和故障点。
- gost 负责提供代理/转发服务，Proxifier/proxychains 负责让桌面/CLI 应用使用代理；三者是互补关系，不应在未授权网络环境中使用。
- gost 可用 `-L` 提供 HTTP/HTTPS/SOCKS5/Shadowsocks 代理，`-F` 做本地转发或连接上级代理，多个 `-F` 可组成代理链；TLS/证书和协议兼容是部署边界。
- 代理链可固定出口 IP/隐藏客户端地址，但增加延迟和故障点，安全性取决于最弱节点；Tailscale 虚拟组网可简化自有节点间的代理转发。
- gost 与 Proxifier/proxychains/Tailscale 是互补工具，应按合法合规的网络环境使用，不把代理链当作匿名或规避管理的保证。

## 来源与依据

- 个人原始文章：**《使用proxifier让不支持而又需要使用代理的应用走代理(桌面版)》**，WordPress Post ID `11807`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11807/`。本页依据原文对 Proxifier 定位、Proxies/Rules、DNS、HTTP 代理技巧和代理链的说明整理。
- 性质与范围：文章是作者在特定 Windows/macOS、代理工具和应用环境下的经验；当前输入未保留完整界面/配置，本页未补写或外部核实当前软件版本行为。
- 个人原始文章：**《使用gost搭建自己的代理服务器及转发代理链》**，WordPress Post ID `11796`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11796/`。本页依据原文对 gost 部署、`-L`/`-F`、协议、TLS/证书、代理链原理/方式和 Tailscale 配合的说明整理。
- 性质与范围：文章是作者在特定 Linux/Windows/macOS 和代理环境下的教程；当前输入未保留完整命令/配置，本页未补写或外部核实当前 gost 版本行为。

## 相关知识

- [MASQUE 与 WARP：QUIC/HTTP/3 传输、平台配置和 UDP 443 边界](./masque-and-warp.md)：该页讨论网络传输和 WARP；本页讨论桌面应用局部代理。
- [Docker 镜像拉取代理：systemd 代理配置与 proxychains 边界](./docker-proxy-image-pull.md)：该页讨论 daemon/CLI 代理；本页补充桌面应用代理。
- [跨境访问治理与“白名单”趋势：从协议、路径到主体](./cross-border-access-whitelist-trends.md)：该页讨论跨境网络治理；本页补充代理工具的合法使用边界。
