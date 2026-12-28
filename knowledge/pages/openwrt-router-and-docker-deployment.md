---
title: "OpenWrt 路由与容器部署：旁路由、Docker、PVE 和插件边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理作者对 OpenWrt 在家庭网络中的多种部署方式及用途的看法。当前先记录 Post ID 11873：所谓“旁路由”本质上是单臂/混杂模式收包、转发并做 NAT 的实现，虽然配置简单，但会增加网络复杂度、让 OpenWrt 承担大量正常流量，并在 OpenWrt 故障时影响全网；Docker 版 OpenWrt 更适合作为提供代理服务的节点，而不是承担主网关职责。后续 Post ID 11859 将补充爱快+OpenWrt 多拨分流方案，11855 补充 OpenWrt 必装软件，11853 补充 PVE 部署 OpenWrt。作者的观点带有其家庭网络和运维经验，不代表所有旁路由/Docker OpenWrt 部署都不适用。

## 详细内容

### “旁路由”的网络本质与问题

作者认为“旁路由”不是严格的网络术语，更接近一种单臂部署：设备通过一个三层接口连接同一网段，接收非本机目标流量并转发/NAT。类似负载均衡设备的单臂模式，需要 DNAT/SNAT；如果服务器默认网关指向旁路由，就会出现额外的转发跳数。

作者列出的代价包括：

- 旁路由故障会直接影响客户端上网；
- OpenWrt 大量性能消耗在正常上网流量处理，而不只是需要代理的流量；
- 主路由端口映射到客户端时可能失败；
- 需要修改客户端默认网关或 DHCP 网关，增加网络结构复杂度和排错难度；
- 旁路由/单臂模式容易引入“莫名其妙多一跳”的异常。

作者也承认旁路由的唯一优点是简单：客户端默认网关指向 OpenWrt 即可。对于应急场景（新装 Linux 无法联网更新、需要临时代理下载软件），旁路由仍可作为临时手段；但不建议把它作为长期主网络架构。

### Docker 版 OpenWrt 的定位

作者认为 Docker 的优势是持续部署、版本控制、可移植性、隔离和安全，但稳定性和性能并不是单容器的天然优势，需要集群/编排才能体现；在其经验中，Cloudflare Tunnel 等需要频繁访问外部网络的容器偶有波动，原生部署更稳定。Docker 更适合对外提供内容的应用（Nginx、MySQL），而不是需要频繁从容器内部访问外部网络的 OpenWrt/Lucky/Cloudflare Tunnel 等。

因此，作者不推荐 Docker OpenWrt 作为旁路由网关，而建议把它作为“代理服务节点”：正常上网仍走原主路由，只有需要代理的浏览器/App/CLI 流量显式使用 OpenWrt 提供的代理。这样：

- 不需要修改客户端默认网关或网络结构；
- Docker OpenWrt 故障不影响普通上网；
- 不需要把宿主机网卡设为混杂模式；
- 流量逻辑更清晰，便于抓包/排错；
- OpenWrt 可专注于代理/科学访问本身，减少正常流量负担。

作者建议浏览器可用 SmartProxy 等代理插件，桌面 App 可用 Proxifier，Linux CLI 可用 proxychains；OpenWrt/OpenClash 等提供 SOCKS5/HTTP 代理，必要时可用 gost 转换/转发。这里“科学访问”是作者个人网络环境用语，本页不展开规避网络管理的配置。

### 爱快 + OpenWrt 的分流架构：默认网关与代理职责分离

Post ID 11859 记录作者从“爱快主路由 + 梅林/华硕二级路由”演进到“爱快主路由 + PVE OpenWrt”的过程。早期结构把部分客户端的默认网关指向二级路由，形成类似旁路由的转发；后来作者把爱快作为所有客户端的默认网关和策略分流入口，OpenWrt 只处理需要代理的流量。

最终方案的关键点：

- **爱快负责多拨、默认网关和策略路由：** 多条宽带拨号、IPTV、基于源 IP/域名的分流由爱快统一管理；普通上网流量直接走爱快，不需要经过 OpenWrt。
- **OpenWrt 作为代理节点：** 在 PVE 中运行双网卡 OpenWrt，LAN 口连接爱快侧，WAN 口连接内网用户侧（或通过虚拟交换机连接）；OpenClash 等提供 SOCKS5/HTTP 代理，供需要代理的客户端显式使用。
- **客户端默认网关指向爱快，而不是 OpenWrt：** 爱快根据策略把特定源 IP 的流量送到 OpenWrt，OpenWrt 再代理；这样 OpenWrt 故障不影响普通上网，也无需修改每个客户端的默认网关。
- **OpenWrt 防火墙区域：** 因为 LAN/WAN 两侧都可能接收流量，作者提醒不能照搬普通“LAN 进、WAN 出”的防火墙区域设置；需要按实际接口和流量方向配置 input/output/forward 规则，否则代理或转发可能异常。
- **物理/虚拟灵活：** 爱快可以是独立硬件或虚拟机，OpenWrt 可以是 PVE 虚拟机，也可以通过 vSwitch/物理网线连接；关键不是固定设备形态，而是爱快与 OpenWrt 之间的分流逻辑和默认网关归属。

作者认为，相比把客户端默认网关指向 OpenWrt 的旁路由模式，让爱快作为默认网关、OpenWrt 只做代理，虽然多了一跳策略分流，但换来了客户端无需改网关、OpenWrt 故障不影响正常上网、便于新 Linux 主机临时走代理等好处。该方案依赖爱快支持多 WAN/策略路由；其他支持多 WAN/源 IP/域名分流的系统也可参考，但作者认为爱快在这方面的功能较完整。文章中的拓扑、接口和防火墙配置未完整保留，本页不补写具体规则。

### OpenWrt 常用插件：OpenClash、SFTP、Tailscale 与 tcpdump

Post ID 11855 记录作者在 PVE OpenWrt 上安装常用软件的经验：

- **OpenClash：** 作者选择 OpenClash 是因为习惯 Clash/梅林 Clash；安装 IPK 前需准备 iptables/nftables 依赖。安装时出现 dnsmasq 相关报错，作者先卸载/处理 dnsmasq 后重新安装成功；重启 OpenWrt 后服务菜单出现 OpenClash。文章提到 SSRPlus、PassWall 等替代插件，但作者未展开配置；OpenClash 作者删库/后续维护状态在当时不确定。
- **openssh-sftp-server：** OpenWrt 默认 dropbear 支持 SSH/SCP 但不支持 SFTP；安装 `openssh-sftp-server` 后，Termius 等客户端的 SFTP 功能可用于上传文件。
- **Tailscale：** 可在软件包管理器安装，也可从 GitHub 下载新版 `.tgz` 手动安装并配置开机启动；作者提到软件包版本可能落后，手动安装后可自动升级到较新版本。若要把 OpenWrt 作为 exit node，需要先宣告并启用相应选项；认证通过链接登录。文章中的版本号（1.58.2/1.60.0/1.62.0）具有时间背景。
- **tcpdump（可选）：** 可实时抓包或保存 pcap，再用 Wireshark/Sniffer 分析；作者示例按接口、源地址和端口过滤，适合排查代理/转发问题。

作者最后强调，路由器应以稳定为主，非必要插件尽量少装；能在路由器外用 Docker/专门设备实现的功能，不必都塞进 OpenWrt，以降低硬件要求和故障面。文章中的安装命令、包名和版本未完整保留，本页不补写。

### PVE 部署 OpenWrt：镜像导入、基础网络和单/双网卡边界

Post ID 11853 记录在 PVE 上安装官方 OpenWrt 23.05.2 的步骤。作者选择官方纯净版，需要的软件后续自行安装。

流程：

1. 从 OpenWrt 官方下载适合 PVE 的 `.img.gz` 镜像，在 PVE 主机解压得到 `.img`；
2. 在 PVE 创建虚拟机，将 `.img` 作为磁盘导入 VM（文章示例 VM ID 107），在硬件中确认磁盘并调整引导顺序；
3. 启动后通过控制台登录，先用 `passwd` 设置 root 密码；OpenWrt 默认接口地址通常是 `192.168.1.1`，SSH 默认开启；
4. 将电脑临时改到 `192.168.1.0` 网段，通过浏览器登录 OpenWrt；
5. 在 Network/Interfaces 中把 OpenWrt 接口改为与主路由 LAN 同网段（例如主路由 `192.168.100.254`，OpenWrt `192.168.100.1`），网关指向主路由，Save & Apply 后用新地址登录；
6. 更新软件包列表并安装中文语言包，在 System/Language and Style 切换语言。

作者提醒，单网卡旁路由配置最简单，但让客户端默认网关指向 OpenWrt 会导致 OpenWrt 故障时断网、正常流量也经过 OpenWrt；更科学的是给 OpenWrt 双虚拟网卡（LAN/WAN），客户端默认网关仍指向主路由，由主路由按源 IP/目标域名把需要代理的流量分流到 OpenWrt。该建议与 11859 的爱快+OpenWrt 方案一致，但文章本身只演示单网卡基础安装。当前输入未保留完整 PVE/OpenWrt 配置和命令，本页不补写具体命令。

## 关键认识

- “旁路由”是单臂/混杂模式转发和 NAT 的实现，配置简单但增加网络跳数、故障耦合和排错复杂度，不适合作为长期默认网关。
- Docker OpenWrt 更适合作为代理服务节点，而不是主路由/旁路由网关；普通上网保留原网络路径，只有需要代理的应用显式使用代理。
- 浏览器代理、Proxifier、proxychains 和 OpenWrt/OpenClash 代理可分别覆盖浏览器、桌面 App 和 CLI 场景。
- Docker 的隔离/可移植性不等于单容器稳定性和性能；需要频繁访问外部网络的网络组件更适合原生部署或专门评估。
- 文章中的“科学访问”和代理建议具有个人网络环境背景，不构成规避网络管理的操作指南。
- 爱快+OpenWrt 的分流架构把“默认网关/多拨/策略路由”交给爱快，把“代理”交给 OpenWrt；客户端默认网关应指向爱快，OpenWrt 故障不影响普通上网。
- OpenWrt 双网卡/虚拟交换机和防火墙区域需要按实际流量方向配置，不能照搬普通 LAN/WAN 模式；设备形态可以是物理或虚拟，关键是分流逻辑。
- 相比客户端网关指向 OpenWrt 的旁路由模式，爱快策略分流更集中、故障隔离更好，但依赖主路由的策略路由能力。
- OpenWrt 插件应围绕明确需求安装：OpenClash 可能涉及 dnsmasq/iptables 依赖，SFTP 需要 openssh-sftp-server，Tailscale 可手动装新版并配置 exit node，tcpdump 用于抓包排错。
- 软件包版本可能滞后，Tailscale 等可手动升级；路由器应保持稳定，非必要功能优先放在外部 Docker/专用设备，减少插件和硬件负担。
- PVE 安装 OpenWrt 需要导入官方 img 磁盘、调整引导顺序、设置 root 密码和与主路由同网段的接口；默认 192.168.1.1 只是初始地址。
- 单网卡旁路由简单但故障耦合/性能浪费明显；双网卡+主路由策略分流更适合长期运行，客户端默认网关应留在主路由。

## 来源与依据

- 个人原始文章：**《OpenWrt软路由系列 docker版openwrt最佳使用方式探讨》**，WordPress Post ID `11873`，原文 URL：`https://blog.tangwudi.com/technology/ikuai11873/`。本页依据原文对旁路由/单臂、Docker OpenWrt、浏览器/App/CLI 代理和原生部署稳定性的说明整理。
- 性质与范围：文章是作者在特定家庭网络、Docker、OpenWrt 和代理工具环境下的经验；当前输入未保留完整配置/截图，本页未补写或外部核实当前工具兼容性。
- 个人原始文章：**《软路由系列 爱快+openwrt最佳部署方案探讨(再见吧，旁路由)》**，WordPress Post ID `11859`，原文 URL：`https://blog.tangwudi.com/technology/ikuai11859/`。本页依据原文对多拨、爱快默认网关、OpenWrt 双网卡/代理节点、客户端网关选择和防火墙区域的说明整理。
- 性质与范围：文章是作者在特定爱快/OpenWrt/PVE、多拨和家庭网络环境下的实践；当前输入未保留完整拓扑/配置/截图，本页未补写或外部核实当前设备能力。
- 个人原始文章：**《OpenWrt软路由系列 必装软件3剑客：openclash+sftpserver+tailscale安装教程》**，WordPress Post ID `11855`，原文 URL：`https://blog.tangwudi.com/technology/ikuai11855/`。本页依据原文对 OpenClash/dnsmasq、openssh-sftp-server、Tailscale/exit node、tcpdump 和插件精简原则的说明整理。
- 性质与范围：文章是作者在特定 OpenWrt 23.05.2、PVE 和软件包版本下的实践；当前输入未保留完整命令/版本/截图，本页未补写或外部核实当前插件维护状态。
- 个人原始文章：**《OpenWrt软路由系列 PVE部署OpenWrt(23.05.2)详细教程》**，WordPress Post ID `11853`，原文 URL：`https://blog.tangwudi.com/technology/ikuai11853/`。本页依据原文对镜像下载/解压、PVE 磁盘导入、启动、root 密码、接口/网关配置、中文语言包和单/双网卡边界的说明整理。
- 性质与范围：文章是作者在特定 PVE、OpenWrt 23.05.2 和家庭网络环境下的安装记录；当前输入未保留完整命令/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机](./home-soft-router-hardware-and-firmware.md)：该页讨论软路由硬件/固件；本页讨论 OpenWrt 部署形态。
- [家庭宽带 IPv6 入向访问：双栈/过渡方案、路由器中心化与 Lucky 网关](./ipv6-inbound-access-and-lucky-gateway.md)：该页讨论 IPv6 入向和路由器方案；本页补充 OpenWrt 旁路由/Docker 的定位。
