---
title: "家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章讨论家庭 DNS 如何按域名归属选择国内外上游，并避免依赖单一路由器插件或单一科学访问节点。作者比较 dnsmasq 和 SmartDNS：dnsmasq 轻量、稳定、规则生态成熟，但策略表达、DoH/DoT 和并发测速能力有限；SmartDNS 支持标签分组、DoH/DoT、并发查询、上游测速和缓存过滤，更适合复杂分流和多通路容错，但配置更复杂、资源占用更高。最终作者把 SmartDNS 设为内网首选 DNS，dnsmasq 作为备用，并保留不同上游通道的兜底。本页是作者在家庭数据中心和特定网络环境中的 DNS 架构实践，不是通用 DNS 或网络合规指南。

## 详细内容

### 为什么需要独立的 DNS 分流系统

作者此前在芝加哥 VPS 部署 dnscrypt-proxy 作为加密上游，家庭 AdGuard Home 作为下游；这种架构能提供加密 DNS，但无法方便地按域名做国内/国外分流，很多国内网站对来自国外的查询响应不佳。作者也使用过 AC86U 上 Merlin Clash 的 DNS 劫持和规则分流，部署简单，但依赖单一插件和科学访问服务：节点、规则或网络波动都可能导致整个 DNS 链路失效，作者因此不敢把主路由的上游 DNS 完全指向它。

作者希望构建一个独立、稳定、模块化的家庭 DNS 系统：按 geosite/china-list 等规则把国内域名交给国内上游、其他域名交给国外上游；组件职责清晰（如 dnsmasq 或 SmartDNS 负责分流/缓存，sing-box 或 dnscrypt-proxy 提供加密解析）；主路由可以放心把 DNS 请求交给它；未来还可与透明代理/tproxy 联动。这里的“科学访问”是作者个人网络环境用语，本页只讨论 DNS 分流架构，不提供规避网络限制的配置。

### dnsmasq：轻量稳定但策略能力有限

作者把 dnsmasq 描述为历史悠久、体积小、资源占用低、广泛集成于 OpenWrt/LEDE/Padavan 和 Linux 的 DNS 缓存/转发工具。其优势包括：

- 稳定、轻量，适合低性能路由器或嵌入式设备；
- 社区规则生态成熟，可配合 `accelerated-domains.china.conf`、`apple.china.conf`、`bogus-nxdomain.conf`、`ipset.conf` 等文件做国内域名分流、运营商假 IP 屏蔽和 IP 分流；
- 兼容性好，同时支持 DNS 缓存、PXE、DHCP 等功能。

其局限包括：

- 策略表达有限，分流依赖人工维护的规则文件，不能按线路优选、上游测速或动态 fallback；
- 不原生支持 DoH/DoT，需要 dnscrypt-proxy、SmartDNS、AdGuard Home 或 https-dns-proxy 等额外组件；
- 配置冗长，缺少标签/分组和“多上游并发后选最快”的能力。

文章把 dnsmasq 的 DNS 处理流程概括为：先查 `/etc/hosts` 或自定义 hosts，再查 `/etc/dnsmasq.d/` 等目录中的域名规则，最后未命中的请求交给 `dnsmasq.conf` 中 `server=` 指定的默认上游。dnsmasq 2.89 及之后版本不再推荐通过 `resolv-file` 指定上游，而建议显式使用 `server=`。作者在 Debian 12 上使用 apt 安装 2.90（当时官方最新 2.91），也讨论了 Docker 部署时 `listen-address` 不能填写宿主机地址、容器内应使用 `127.0.0.1` 或监听所有地址等注意事项；当前输入未保留完整命令和配置，本页不补写。

### SmartDNS：现代协议、分组和测速

SmartDNS 被作者描述为更现代的 DNS 分流工具，优势包括：

- 原生支持 DoH、DoT 等加密上游，不需要额外转发组件；
- 对上游服务器定期测速并按响应延迟排序，支持并发查询、选取最快响应；
- 通过标签、分组和规则按 TLD、域名关键字、客户端 IP 段等条件路由；
- 支持缓存、TTL 控制、缓存投毒防护、过滤无效 IP、拦截指定域名；
- 可监听多个端口，也可作为 DoH/DoT 服务端，适合本地私有 DNS 服务。

其局限包括：

- 资源占用比 dnsmasq 高，对内存很小的设备不友好；
- 配置语法更复杂，分组、标签和多规则组合容易配置错误；
- 不直接提供 ipset，需要 dnsmasq/nftables set 等前置工具做 IP 分流；
- 规则生态不如 dnsmasq 成熟，需要自行整理 geosite/CNList/GeoIP 等规则。

作者从 Loyalsoldier/v2ray-rules-dat 获取 `direct-list.txt` 和 `apple-cn.txt`，合并到 `/etc/smartdns/china.conf`，把 `full:` 等格式转换为 SmartDNS 可识别的规则并标记为 `cn` 组；然后通过 SmartDNS 配置将国内域名路由到国内上游，其他域名路由到国外上游。SmartDNS 支持 UDP、TCP、DoT、DoH、DoQ、DoH3 等上游协议，作者用定时任务每天更新 china.conf。当前输入未保留完整配置文件、命令和截图，本页不补写。

### 多上游与故障兜底

作者强调，SmartDNS 的价值不仅在分流，还在于多通路冗余。境外查询可以同时配置：

- 科学访问通道下的公共 DNS（如 1.1.1.1、8.8.8.8），通常延迟低、速度快，作为优先路径；
- 非科学通道下、通过家庭宽带原生出口访问自建境外 VPS 上的 DoH/DoT 服务，作为科学访问失效时的兜底。

SmartDNS 会并发查询并选取最快响应，正常情况下优先使用延迟更低的科学通道；通道异常时，另一条路径仍可提供解析。dnsmasq 若要达到类似容错，需要额外搭配支持 DoH/DoT 的 AdGuard Home 等组件，功能节点更多。作者也提到 MosDNS 功能更多、更复杂，但自己的家庭场景用不上 SmartDNS 已足够。

作者最终在爱快 DHCP 中把 SmartDNS 设为内网首选 DNS、dnsmasq 设为备用；只要两个 LXC 不是同时故障，内网就仍能保持国内外分流和解析能力。这是作者的家庭冗余设计，不代表任何网络都能获得同样的可用性。

### dnsmasq 与 SmartDNS 的取舍

文章结论是：如果只需要“指定国内域名走国内 DNS，其余走国外 DNS”，dnsmasq 和 SmartDNS 都能完成，dnsmasq 配置更直观、规则生态更成熟；但 SmartDNS 在现代协议、上游测速、并发查询、分组策略和多通路容错上更强，更适合资源较充裕的 LXC/PVE/旁路由环境。选择时应看设备内存、规则维护能力、是否需要 DoH/DoT、是否需要多上游兜底以及运维复杂度。

### dnscrypt-proxy 作为加密 DNS 中继

后续文章把 dnscrypt-proxy 2.1.8 作为家庭 DNS 架构中的加密中继进行讨论。作者强调，dnscrypt-proxy 不必机械地分成“Server 端”或“Client 端”：它既监听本地/公网端口接收 DNS 请求，也会把请求转发给 DNSCrypt 或 DoH 上游，本质上是一个 DNS 中继代理。关键不是软件名称，而是它部署在哪里、服务谁、上游是谁。

文章列出几类部署场景：

- **本地监听 + 加密上游：** 下游节点监听 53 端口，接收内网设备请求，再通过 DoH 或 DNSCrypt 转发给可信上游；适合家庭/本地加密 DNS。
- **本地监听 + 系统 DNS：** 不依赖外部加密协议，调用系统 resolver；作者认为只适合调试或临时环境，不提供加密，也可能遭遇污染劫持，不推荐生产使用。
- **公网监听 + 提供 DoH/DNSCrypt 服务：** 上游节点在海外 VPS 上提供加密 DNS，供内网下游访问。DoH 可配合 Cloudflare Tunnel 隐藏源站、不开放公网端口；DNSCrypt 通常需要公网 IP/端口和相应防火墙开放。作者在自己的“全封闭”偏好下选择 DoH，而不是 DNSCrypt v2。

dnscrypt-proxy 的配置涉及 `dnscrypt-proxy.toml`、监听地址、上游服务器、`server_names`、缓存和过滤等。作者使用 2.1.8 版本，并提醒 2.1.6 以后配置逻辑变化较大（例如旧版误导性的 `server = true/false` 被移除），建议版本、示例配置和文档保持一致；当前输入未保留完整配置、命令和截图，本页不补写。

文章还解释 DNSCrypt 的 stamp：它是一串紧凑的 base64 变体字符串，描述上游协议类型、IP、可选主机名、DoH 路径、公钥和标志，供下游 dnscrypt-proxy 连接自建上游使用。stamp 包含公网 IP/端口等信息，因此作者认为它不利于通过 Cloudflare 代理隐藏真实源站；这也是他最终没有让家庭 dnscrypt-proxy 直接连接自建上游的原因之一。

在 Cloudflare Tunnel 暴露 DoH 服务时，作者提醒：Tunnel 服务类型应选择 HTTPS；必须正确设置 Origin Server Name（作为 SNI 发送给本地服务），否则严格证书校验下 TLS 握手可能失败；必要时还要设置 HTTP Host Header，确保本地服务收到正确 Host。具体值取决于证书和本地服务配置，本页不提供可照搬的参数。

作者最终选择：San Jose 小 VPS 运行 dnscrypt-proxy 作为上游节点，并通过 Cloudflare Tunnel 发布 DoH；家庭内网使用已有的 AdGuard Home 作为下游，通过标准 DoH URL 连接上游，同时为内网提供 53 端口 DNS 服务。原因在于 AdGuard Home 有 Web UI、日志和规则管理，配置 DoH URL 比维护 stamp 更直观；dnscrypt-proxy 的优势则在于轻量、无 UI、依赖少，适合资源极小的设备，以及“无需域名解析、基于 IP + 公钥 + 端口建立 DNSCrypt 连接”的备用场景。

作者也提到，GFW/SNI 封锁等网络环境是其个人背景；dnscrypt-proxy 的 IP+公钥连接方式可作为某些极端情况下的备用思路。本页只记录其技术特性和部署架构，不把绕过网络限制写成推荐目标；DNS 加密、代理和 Cloudflare Tunnel 的使用仍需遵守当地法律、平台条款和服务协议。

### AdGuard Home：本地 DNS、DoH/DoT 与广告过滤

Post ID 9943 介绍用 Docker 部署 AdGuard Home，作为本地 DNS 转发器、广告过滤器和 DoH/DoT 服务。作者此前用 bind9 做内网测试 DNS，但认为对家庭日常转发器而言过于臃肿；AdGuard Home 同时提供 DNS 上游/后备、过滤器、DoH/DoT 和 Web 管理。

部署要点：宿主机创建映射目录，Docker 运行 AdGuard Home；常规使用只需 TCP/UDP 53、TCP 443（DoH/DoT）和 3000（初始 Web 管理）等端口，完整端口映射不必全开。首次访问 Web 界面选择语言、初始化管理端口 3000、设置管理员账号密码；初始化后进入仪表盘，在“设置—DNS 设置”配置上游 DNS 和后备 DNS。国内访问可选腾讯/阿里公共 DNS；如果网络环境可访问国外 DNS，可选 8.8.8.8/1.1.1.1 或 DoH 地址，作者用其解决 Emby/TMDB 等 DNS 污染问题，但明确 DNS 污染与 DNS 劫持不同，DoH/DoT 只能防止本地运营商篡改，不能解决 IP/ASN/SNI 层限制。

国内外分流：使用国外上游时，国内网站可能解析不佳；AdGuard Home 可通过 `upstream_dns_file` 加载国内域名/DNS 白名单（作者引用 `ChinaListForAdGuardHome` 项目）做分流，需定期更新白名单并重启容器。过滤器用于广告/黑名单过滤；具体规则和上游配置未完整保留，本页不补写。

对外发布方面，作者主要把 AdGuard Home 作为局域网无污染 DNS，以及对外 DoH 服务：DoH 基于 HTTPS，可经 Cloudflare/Tencent CDN 和家庭出口反向代理发布，避免直接暴露家庭公网 IP；DoT/DoQ 则通常暴露主机 IP/端口，需要额外安全防范。DoH 发布链路中，CDN、家庭总反代和 AdGuard 本身可能需要不同证书；Cloudflare WAF 可能对 `/dns-query` 请求触发质询，需要为 Chrome DoH 校验放行，Tunnel 以 HTTPS 回源时还可能需配置 Origin Server Name 以匹配 AdGuard 合法证书。客户端（Win11/Chrome/Android/iOS/macOS）可通过 DoH/DoT 配置或描述文件使用，但 Chrome 会校验地址，WAF/证书/网络问题都可能导致校验失败。

## 关键认识

- 家庭 DNS 分流的核心是按域名规则选择上游，而不是把所有查询都交给单一插件或单一科学访问节点；独立 DNS 组件能减少对路由器固件的依赖。
- dnsmasq 轻量稳定、规则生态成熟，适合简单分流和资源受限设备；它不原生支持 DoH/DoT，也缺少并发测速和复杂分组。
- SmartDNS 支持 DoH/DoT、标签分组、并发查询、上游测速、缓存过滤和多端口服务，更适合复杂分流和多通路容错；代价是资源占用和配置复杂度更高。
- 境外 DNS 可以同时配置科学通道下的公共 DNS 和非科学通道下自建 DoH/DoT，通过并发最快响应实现兜底；具体网络路径需遵守当地法律和服务条款。
- SmartDNS 不直接提供 ipset，需要 dnsmasq/nftables 等配合；规则文件需要定期更新，geosite/china-list 也可能不完整或过时。
- 最终把 SmartDNS 设为首选、dnsmasq 设为备用，是一种家庭冗余方案；DNS 分流本身不等于内容访问或网络合规的保证。
- dnscrypt-proxy 本质是 DNS 中继，可按部署位置和上游选择作为本地下游或公网加密上游；DoH 可配合 Cloudflare Tunnel，DNSCrypt 通常需要公网 IP/端口。
- DNSCrypt stamp 便于标准化连接信息，但包含公网地址等字段，可能妨碍隐藏源站；家庭下游若已有 AdGuard Home 等支持 DoH URL 的工具，配置和维护通常更简单。
- AdGuard Home 可作为本地 DNS 转发/广告过滤/DoH/DoT 服务；上游 DNS、后备 DNS、过滤器和国内白名单决定解析结果，配置不当会影响国内/国外访问。
- DNS 污染与 DNS 劫持不同，DoH/DoT 只能防止运营商篡改，不能解决 IP/ASN/SNI 层限制；解决 TMDB 等污染需结合可用的上游网络。
- 对外 DoH 可经 CDN/反向代理发布并隐藏源站，但 WAF 对 `/dns-query` 的质询、TLS/Origin Server Name 和客户端证书校验都可能造成失败；DoT/DoQ 更直接暴露主机。

## 来源与依据

- 个人原始文章：**《从 dnsmasq 到 smartdns：打造一个靠谱的家庭 DNS 国内外查询分流系统》**，WordPress Post ID `13412`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13412/`。本页依据原文对 DNS 分流目标、dnsmasq/SmartDNS 优劣、部署配置、规则文件、上游协议、多通路兜底和最终架构的说明整理。
- 个人原始文章：**《dnscrypt-proxy(v2.1.8) 多场景配置指南：从上游部署到下游集成》**，WordPress Post ID `13376`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13376/`。本页依据原文对 dnscrypt-proxy 中继定位、部署场景、2.1.8 配置、stamp、DoH/Cloudflare Tunnel 和 AdGuard Home 下游选择的说明整理。
- 性质与范围：文章是作者在家庭数据中心、LXC、爱快/AC86U 和特定网络环境下的 DNS 实践，不是 DNS 标准文档或通用网络合规指南；版本、软件包、规则文件、配置命令和网络环境均具有时间背景，当前输入未保留完整配置，本页未开展外部核实。
- 个人原始文章：**《docker系列 使用docker基于ADguard home搭建自己的无广告、无污染且支持DOH(DOT)的DNS服务器》**，WordPress Post ID `9943`，原文 URL：`https://blog.tangwudi.com/technology/docker9943/`。本页依据原文对 AdGuard Home 部署、上游/后备 DNS、过滤器、国内外分流、DoH/DoT 发布、WAF/证书和客户端配置的说明整理。
- 性质与范围：文章是作者在特定 Docker、AdGuard Home、家庭宽带、Cloudflare/腾讯云 CDN 和客户端环境下的实践；当前输入未保留完整配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机](./home-soft-router-hardware-and-firmware.md)：该页记录家庭主路由和软路由硬件/固件实践；本页补充 DNS 国内外分流、SmartDNS 与 dnsmasq 的独立服务架构。
- [跨境访问治理与“白名单”趋势：从协议、路径到主体](./cross-border-access-whitelist-trends.md)：该页讨论跨境访问的协议、路径和主体层限制；本页的 DNS 多通路设计同样受到网络路径和策略环境影响，但只处理域名解析层。
