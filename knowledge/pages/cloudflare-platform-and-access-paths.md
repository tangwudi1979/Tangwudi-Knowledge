---
title: "Cloudflare 平台与接入路径：边缘网络、橙云、回源方式与 SSL 模式"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理 Cloudflare 的整体平台定位、用户请求如何进入边缘网络，以及回源方式的选择。Post ID 12329 解释边缘网络的全球分布、橙云接入、自选 IP/Workers/WARP 等进入方式、公网 IP 回源与 Tunnel 回源，以及 Cloudflare 的 SSL/TLS 模式；后续 Post ID 12303 将补充 Cloudflare 公司/产品和对个人站长的助益。文章中的节点数量、国内合作和产品状态具有时间背景。

## 详细内容

### 边缘网络与进入方式

作者把 Cloudflare 边缘网络描述为分布在全球 200 多个城市的数据中心和服务器：通过就近处理请求降低延迟，通过多点冗余提高可用性，并在边缘集成 DDoS、WAF、缓存和 Workers 等能力。理想情况下，用户请求会进入离用户较近的边缘节点，回源则由离源站较近的节点发起；但作者指出，国内 Free 用户实际可能被分配到美西 San Jose 等海外节点，且回源也可能从该节点发起，导致国内访问和回源变慢。

站长让请求进入 Cloudflare 边缘的常规方式是开启域名的“小橙云”代理：用户解析到的是 Cloudflare 的边缘 IP，而不是源站公网 IP。文章还讨论其他方式：

- **自选/优选 IP：** 通过自定义主机名、第三方 DNS 和探测工具寻找特定 Anycast IP；作者认为这是非官方、短期有效且不稳定的做法；
- **Workers：** 在边缘运行代码，按请求动态路由、缓存和处理，间接改善访问体验，但受 Free 计划请求额度限制；
- **WARP：** 访问者主动通过 WARP 接入 Cloudflare 边缘网络，理论上可改善访问 Cloudflare 站点的路径；作者也指出 WARP/WARP+ 在国内的可用性受 WireGuard 特征和网络策略影响。

### 回源方式：公网 IP 与 Tunnel

**回源**是 CDN 缓存未命中或过期时，边缘节点向源服务器请求内容。Cloudflare 支持两类主要回源：

- **公网 IP 回源：** 在 DNS 中配置源站公网 IPv4/IPv6 并开启橙云。配置简单，但源站需要公网地址和可用的 80/443 端口（或 Cloudflare 支持的特定端口），Free 计划主要通过 Origin Rules 调整回源端口，其他回源参数有限；源站若位于国内，还涉及备案和监管边界。作者不推荐将国内未备案云主机直接作为国外 CDN 源站。
- **Tunnel 回源：** 通过 `cloudflared` 建立从内网到 Cloudflare 的加密出站隧道，无需公网 IP、入站端口或直接暴露源站。Tunnel 可以把边缘请求转发到安装 cloudflared 的设备及其可达内网地址；例如 cloudflared 部署在 A 设备时，发布 B 设备上的服务应填写从 A 视角可达的 B 内网地址和端口。作者认为 Tunnel 在建站中更灵活，适合家庭数据中心、没有公网 IP 或无法开放 80/443 的环境；缺点是特殊时期稳定性仍受 Cloudflare 网络影响。

文章还列出 Cloudflare 支持的部分 HTTP/HTTPS 端口（如 8080、8880、2052、2082、2086、2095、2053、2083、2087、2096、8443 等），并提醒除部分端口外，Free 计划可能只支持回源而不支持缓存；具体端口和缓存能力应以当前文档为准。

### SSL/TLS 模式

开启橙云后，Cloudflare 会在边缘处理 HTTPS 证书和加解密，作者认为这减少了自建反向代理逐域续期证书的负担。Cloudflare 提供四种源站 SSL 模式：

- **关闭（不安全）：** 访问者到边缘、边缘到源站都使用 HTTP；
- **灵活：** 访问者到边缘使用 HTTPS，边缘到源站使用 HTTP；
- **完全：** 两端都使用 HTTPS，但不校验源站证书是否合法；作者提到可在源站使用 Cloudflare 提供的长期证书；
- **完全（严格）：** 两端都使用 HTTPS，并校验源站证书合法。

作者提醒，“完全”模式会跳过源站证书校验，适用于受控环境；若源站证书和域名需要严格验证，应使用“完全（严格）”。SSL 模式的选择应与源站实际能力、证书和安全要求匹配。

### Cloudflare 平台定位与个人站长助益

Post ID 12303 作为 Cloudflare 系列的开篇，介绍 Cloudflare 公司及主要解决方案。文章把 Cloudflare 定位为全球互联网安全和性能优化服务商，强调其 Anycast 网络覆盖 200 多个城市、100 多个国家，以及 CDN、DDoS 防护、DNS、WAF、SSL/TLS、边缘计算和零信任等一体化能力。作者认为 Cloudflare 相对其他厂商的优势包括全球网络覆盖、全栈集成、免费/低成本计划、边缘计算、DDoS 防护、管理界面、社区支持和持续产品迭代；这些是文章当时的介绍，公司规模、节点和产品线会变化。

作者从个人站长角度列出自己最常用的能力：

- **DDoS 防护：** 作者称其帮助拦截多次攻击和大部分流量，为源站架构调整争取时间；但残余流量仍可能影响源站；
- **WAF：** 拦截盗链、恶意爬虫和常见攻击，并可用速率限制辅助 DDoS 防护；
- **Zero Trust/Tunnel：** 无需公网 IP 即可发布内网应用，适合家庭数据中心和未备案建站，但国内访问速度受海外节点影响；
- **R2：** 用作图床/对象存储，减少本地图床冗余和同步负担，但仍需关注额度和访问控制；
- **Workers：** 可编写边缘脚本改善国内访问或实现缓存/代理，受 Free 计划请求额度限制；
- **Cloudflare Pages：** 用于托管静态页面，作者认为国内可达性相对较好；
- 重定向、自定义主机名、Tunnel 多站点冗余等能力也在特定场景有价值。

文章最后提到腾讯云 EdgeOne 等竞品，但认为 Cloudflare 的免费/整体方案对个人站长仍有较高吸引力。作者也提醒，WARP 等产品的国内可用性会随网络环境变化，不能把当时的体验当成长期保证。

### Cloudflare Origin Rules：非 80/443 源站端口

Post ID 7416 讨论有公网 IP 但没有合法 80/443 端口时的建站问题：家庭宽带通常封禁 80/443，未备案云主机的 80/443 HTTP/HTTPS 请求也可能被备案监测拦截；使用非标准端口则访问者需要手动加端口，体验较差。作者比较国内 CDN（可配置源站地址/端口/回源 Host）与 Cloudflare 默认 DNS 代理（通常只能回源到标准端口、不能像国内 CDN 那样任意指定回源 Host），指出 Cloudflare 的 **Origin Rules** 可以覆盖回源目标端口（以及 Host/SNI/DNS 记录等参数）。

Origin Rules 的常见配置是：匹配传入请求的 HTTPS/主机名等条件，将目标端口改为实际源站端口（文章示例为 55555）；也可用 AND/OR 组合主机名、SSL/HTTPS 等条件，为不同域名指定不同源站端口。这样 Cloudflare 边缘仍通过标准 HTTPS 接收访问，回源时转到家庭/云主机的非标准端口。

边界：

- 域名 DNS 必须托管/解析到 Cloudflare；
- 国内访问速度仍受 Cloudflare 海外节点/回源路径影响，作者称“比较看脸”；
- 有公网 IP 但无合法 80/443 时可用 Origin Rules，无公网 IP 时只能用 Tunnel；作者认为 Tunnel 对有/无公网 IP 都适用且不直接暴露源站，但需配置 Cloudflare DDoS/WAF 等安全策略；
- 文章中的端口/规则示例和速度对比是作者特定环境，不能当作所有网络的速度结论。

## 关键认识

- Cloudflare 边缘网络通过全球节点提供就近处理、缓存、安全和 Workers；但国内 Free 用户可能被分配到海外节点，实际速度受节点和回源路径影响。
- 小橙云是常规接入方式；自选 IP、Workers 和 WARP 是不同层次的补充或替代，其中自选 IP 非官方且不稳定，Workers 受额度限制，WARP 受网络环境影响。
- 公网 IP 回源配置简单但要求源站公网可达；Tunnel 回源无需公网 IP，适合内网/家庭环境，但依赖 Cloudflare 网络和 cloudflared 的可达性。
- Cloudflare SSL 模式从“关闭”到“完全（严格）”对应不同的加密和源站证书校验要求；不能用“完全”模式误以为源站证书已经严格验证。
- 文章中的节点数量、国内合作、端口和套餐能力具有时间背景，应以当前官方文档为准。
- 有公网 IP 但无合法 80/443 时，可用 Cloudflare Origin Rules 覆盖回源目标端口（及 Host/SNI/DNS 等）；无公网 IP 时 Tunnel 是更通用的方案。
- Origin Rules 要求域名使用 Cloudflare DNS，且不能改善国内访问的海外节点/回源路径；Tunnel 不直接暴露源站，但仍需 DDoS/WAF/安全策略。
- Cloudflare 的平台价值在于把 CDN、DNS、DDoS/WAF、SSL、边缘计算和零信任整合到同一网络；个人站长常用能力集中在防护、Tunnel、R2、Workers 和 Pages。
- 免费/低成本能力有额度和产品边界，DDoS 残余流量、国内访问速度、WARP 可用性和对象存储费用仍需单独评估。

## 来源与依据

- 个人原始文章：**《cloudflare教程(三) 如何进入CF的边缘网络及如何选择适合的回源方式》**，WordPress Post ID `12329`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12329/`。本页依据原文对边缘网络、橙云、自选 IP/Workers/WARP、公网 IP/Tunnel 回源、端口和 SSL 模式的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare 套餐、国内网络和家庭数据中心环境下的教程；当前输入未保留完整配置和截图，本页未补写或外部核实当前产品状态。
- 个人原始文章：**《通过cloudflare的Origin Rules解决建站有公网IP却没有合法的80、443端口的问题》**，WordPress Post ID `7416`，原文 URL：`https://blog.tangwudi.com/technology/skill7416/`。本页依据原文对家庭宽带/未备案云主机端口问题、CDN 源站、Origin Rules 目标端口/Host/SNI、Tunnel 对比和国内速度边界的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare、家庭宽带/云主机和国内网络环境下的实践；当前输入未保留完整规则/截图，本页未补写或外部核实当前产品行为。
- 个人原始文章：**《cloudflare教程(一) CF相关介绍及其对个人站长的助益》**，WordPress Post ID `12303`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12303/`。本页依据原文对 Cloudflare 公司/网络、CDN/DDoS/DNS/WAF/SSL/边缘计算/零信任、平台优势和个人站长使用场景的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare 套餐、国内网络和家庭数据中心环境下的教程；当前输入未保留完整配置和截图，本页未补写或外部核实当前产品状态。

## 相关知识

- [Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级](./cloudflare-cdn-ip-selection.md)：该页深入解释 Anycast、国内回源和优化优先级；本页补充边缘接入和回源方式的选择。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 的传输协议与边缘入口端口；本页把 Tunnel 作为回源方式之一，并区分公网 IP/Origin Rules 的源站端口与 Cloudflare 边缘入口端口。
- [Cloudflare Zero Trust：Tunnel、Connector、Routes 与 Access 访问控制](./cloudflare-zero-trust-access.md)：该页讨论 Tunnel/connector 和 Access；本页补充公网 IP 回源与 SSL 模式。
- [acme.sh 与 ACME 协议：SSL 证书自动申请、验证、部署和续期](./acme-sh-certificate-automation.md)：该页讨论源站证书自动续期；本页讨论 Cloudflare 边缘证书和源站 SSL 模式。
