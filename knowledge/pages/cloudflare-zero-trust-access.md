---
title: "Cloudflare Zero Trust：Tunnel、Connector、Routes 与 Access 访问控制"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍 Cloudflare Zero Trust 的 Network 和 Access 两部分。作者先比较零信任与传统 VPN 的信任模型，再说明 Cloudflare Tunnel、connector、Public Hostname、Routes 和 Access 的作用：Tunnel 让没有公网 IP 的内网服务通过 cloudflared 发布，多个 connector 可做冗余和负载分担，Public Hostname 决定域名到内网地址的映射，Access 则用邮箱 OTP 或 OAuth 对应用访问者做身份验证。文章也指出国内 Free 用户使用 WARP+、Routes 和海外回源的局限。

## 详细内容

### 零信任与传统 VPN

作者把零信任概括为“默认不信任、持续验证、最小权限和细粒度控制”：用户和设备无论位于内外网，都不能因为接入网络就被默认信任；每次访问资源都要按身份、设备和策略判断。传统 VPN 通常接入后信任整个内网，权限范围较大，监控和动态响应较弱；零信任则按具体资源授权，并强调持续监控。

作者同时说明，零信任不是单纯的技术产品，而是一套安全理念；Cloudflare Zero Trust 提供的是其中的 Network（Tunnel/Routes）和 Access（身份验证/策略）等实现。

### Tunnel、Connector 与 Public Hostname

**Cloudflare Tunnel** 通过 `cloudflared` 建立从内网到 Cloudflare 的出站加密连接，使内网服务无需暴露公网 IP 或开放入站端口即可通过 Cloudflare 边缘访问。作者认为它适合没有公网 IP、无法备案或不想暴露源站的家庭数据中心/云主机场景，但国内用户仍会受海外边缘节点和回源路径影响。

文章区分几个概念：

- **Tunnel：** 逻辑隧道，通常按物理位置或项目命名，以 tunnel ID 标识；
- **Connector：** 属于某个 Tunnel 的连接实例，不同位置/来源 IP 可运行多个 connector；同一 Tunnel 下多个 connector 时，Cloudflare 可在它们之间分配回源请求，并在某个 connector 故障时使用其他 connector；
- **Public Hostname：** 把公网域名映射到 Tunnel 后的内网服务。单 connector 且应用同机时常用 `localhost:端口`；connector 与应用不在同一设备时，应填写 connector 所在网络视角下可达的应用 IP/端口；同一 Tunnel 混合多种位置时，作者用 loopback 地址解决不同位置目标地址不一致的问题。

作者提醒，同一个 Tunnel 下多个 connector 若来源 IP 相同，可能导致回源选择异常或速度下降；这是其测试观察。文章中的完整安装命令和截图在当前摄入输入中没有保留，本页不补写具体命令。

### Routes 与 Access

**Routes** 用于定义通过 Cloudflare 网络访问内部网段的流量规则，配合 WARP/My Team 使用。作者认为它对有多个内网网段、需要让 WARP 客户端访问家庭数据中心或云主机内网的用户有价值；但在其当时环境下，Free 计划 WARP+ 在国内使用受限，因此 Routes 的实用性有限。文章没有把 Routes 等同于 Tunnel 的 Public Hostname：前者是网络路由，后者是具体应用发布。

**Access** 为发布的应用增加身份验证和访问策略。作者说明 Access 支持与 Google、GitHub、Facebook 等身份提供商集成，提供 SSO、MFA、按用户/位置/设备属性授权和日志审计；对个人用户而言，最简单的方案是邮箱一次性验证码（OTP）。Access Group 可提前创建，按邮箱、邮箱后缀或第三方身份提供商筛选访问者；创建自托管应用后，把应用域名与 Access 策略关联，访问者先完成验证，再进入真实应用。

文章还解释 OAuth 的基本角色和流程：资源所有者、客户端、授权服务器、资源服务器；用户授权后，客户端用授权码换取访问令牌，再访问资源。作者以 GitHub 为例说明如何在 Access 中添加第三方 OAuth，并提醒：仅启用 GitHub 登录会让所有 GitHub 用户通过身份验证，若要限制具体人员，还需要额外访问策略。当前输入没有保留完整 OAuth 配置和截图，本页不补写。

### 国内使用边界

作者认为 Cloudflare Tunnel 对国内建站的主要价值是：不需要公网 IP、无需备案即可回源、无需直接暴露源站 IP，并可与 Cloudflare CDN/WAF 配合；但 Free 用户通常解析到海外边缘节点，国内访问和回源可能较慢。若主要面向国内用户且要求稳定体验，作者认为备案 + 国内 CDN 仍是更直接的路径，但也要承担流量和防护成本。WARP+/Routes 的国内可用性具有时间背景，不能作为长期保证。

### WordPress 主备故障接管：Tunnel connector、Tailscale 探测和 loopback

Post ID 12188 补充了一个区别于“多 connector 负载均衡/多活”的故障接管方案：平时由家庭数据中心的主 WordPress 提供服务，只有当家庭数据中心断电或断网时，才启用部署在腾讯云灾备服务器上的 `wudihome` Tunnel connector，让 Cloudflare 边缘把博客请求转发到灾备 WordPress。

实现思路包括：

- **双 Tunnel 共存：** 腾讯云上原本运行 `tencentcloud` Tunnel，采用 systemd/service 方式；再以 Docker 方式运行 `wudihome` Tunnel connector。同一主机可以运行不同 Tunnel 的 connector，但同一 Tunnel 下同一位置只运行一个 connector，且部署方式要区分。
- **定时探测：** 用主站 Mac mini 的 Tailscale 固定私有 IP 作为探测目标，而不是直接 ping 动态公网 IPv4；作者认为 Tailscale 地址在公网 IP 变化时恢复更快，DNS 缓存影响更小。脚本按固定间隔（如每 3 分钟）检查可达性。
- **loopback 地址与反向代理：** 家庭数据中心的 `blog.tangwudi.com` Public Hostname 指向内网 WAF 地址（如 `192.168.1.1:50080`），腾讯云没有这个地址。作者在腾讯云上添加对应 loopback IP，并建立反向代理把 `blog.tangwudi.com:50080` 指向灾备 WordPress；家庭恢复后再移除 loopback/关闭灾备 connector。
- **进程数量判断：** 在灾备服务器已有其他 Tunnel 的情况下，脚本不能只判断 `cloudflared` 是否存在，还要判断进程数量：正常时只有原有 Tunnel，故障切换后有两个；进程异常时该判断会失效，需要额外监控。
- **切换逻辑：** 探测可达且灾备 connector 已启用时，关闭 `wudihome` connector 并移除 loopback；探测不可达时，启动 connector 并启用 loopback。作者使用 cron/面板定时执行，并实际通过断开/恢复主站 Tailscale 验证。

文章强调，这与“多 connector 同时提供负载均衡/多活”不同：本方案平时只有一个主站 connector，灾备 connector 只在故障时启用，属于主备接管；它依赖 Tailscale 探测、loopback 地址、反向代理和脚本状态判断，任一环节异常都可能影响切换。文章中的完整命令和脚本未保留，本页不补写。

### Cloudflare Tunnel 快速建站：无公网 IP、无 443 端口

Post ID 6719 介绍用 Cloudflare Tunnel 为无公网 IP/无 443 端口的家庭宽带或云主机建站。作者指出，Cloudflare 普通 DNS 代理通常需要 A 记录指向公网 IP（动态 IP 可用 API 更新），无 80/443 时可用 Origin Rules 改回源端口；Tunnel 则通过 cloudflared connector 把本地网络与 Cloudflare 逻辑连接，绕过公网 IP/端口限制。

部署流程：

1. 首次使用 Zero Trust 时初始化 Team、选择 Free 计划并填写付款方式（作者建议双币信用卡；文章称仅验证，不扣款）；
2. 在 Zero Trust 创建 Tunnel（作者以腾讯云轻量服务器为例命名 `tencentcloud`）；
3. 选择部署环境，作者用 Docker connector，并挂载必要目录；文章中的完整 Docker 命令未保留，本页不补写；
4. 在 Public Hostname 添加子域名/域名、Type 选择 HTTP（Cloudflare 对外自动提供 HTTPS）、URL 填写 connector 视角可达的内网 IP:端口。腾讯云服务器本身是私网地址，不能填公网 IP 或 127.0.0.1；家庭内网 connector 则填家庭内网站点地址；
5. 若后端 Nginx 配置了 `server_name`，需加入该公网域名，否则 Host 不匹配无法访问；
6. 配置后 DNS 会出现指向 Tunnel ID 的 CNAME，可通过域名访问内网应用。

作者提醒，Tunnel 默认国内访问可能较慢；主要面向国内且要求体验时可备案 + 国内 CDN，另一个域名放 Cloudflare 供国外访问，两者互为备份。Tunnel 不需要公网 IP/入站端口，但仍需 Zero Trust 账号、connector 运行、正确内网可达地址和域名/Host 配置。

## 关键认识

- 零信任的核心是持续验证、最小权限和按资源授权，不是“接入内网就默认可信”。
- Cloudflare Tunnel 通过出站连接发布内网服务，connector 负责实际连接，Public Hostname 负责域名到内网地址的映射。
- 多 connector 可提供冗余和负载分担，但目标地址必须从 connector 所在网络视角可达；来源 IP 相同可能影响回源选择。
- Access 通过 OTP、OAuth、SSO 和策略控制应用访问；OAuth 只是身份验证入口，不等于已经完成授权范围控制。
- 国内 Free 用户使用 Tunnel/Routes/WARP+ 受海外节点和网络环境影响；文章中的可用性、速度和产品状态具有时间背景。
- Tunnel 也可以用于主备故障接管：灾备 connector 平时关闭，主站探测不可达时才启用，并通过 loopback/反向代理把原 Public Hostname 的目标地址映射到灾备 WordPress。
- Cloudflare Tunnel 可在无公网 IP、无 443 端口条件下发布内网 HTTP 服务：connector 填内网可达地址，Public Hostname 配子域/域名，后端 Nginx server_name 要匹配。
- 腾讯云主机应填其内网 IP，家庭内网 connector 填内网站点地址；Tunnel 对外自动 HTTPS，但国内访问速度/备案和 Host 配置仍是边界。
- Tailscale 固定私有 IP 可作为动态公网 IP 环境下的快速探测目标，但脚本仍要处理进程数量、loopback、反向代理和主站恢复后的清理。
- 主备接管与多 connector 负载均衡/多活是不同方案；前者要求平时不把流量分给灾备，后者允许多个 connector 同时承接请求。

## 来源与依据

- 个人原始文章：**《cloudflare教程(九) Zero Trust常用功能介绍及多场景使用教程》**，WordPress Post ID `12507`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12507/`。本页依据原文对零信任、Tunnel/connector/Public Hostname、Routes、Access、OTP/OAuth 和国内回源边界的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare Zero Trust、WARP 和家庭数据中心环境下的教程；当前输入未保留完整命令、配置和截图，本页未补写或外部核实当前产品状态。
- 个人原始文章：**《活用cloudflare tunnel实现wordpress主站点故障时灾备站点自动接管》**，WordPress Post ID `12188`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12188/`。本页依据原文对双 Tunnel、Docker connector、Tailscale 探测、loopback、反向代理、进程数量判断和主备切换逻辑的说明整理。
- 性质与范围：文章是作者在特定家庭数据中心、腾讯云、Cloudflare Tunnel 和 Tailscale 环境下的实践；当前输入未保留完整命令和脚本，本页未补写或外部核实当前产品状态。
- 个人原始文章：**《通过tunnel技术，让无公网IP的家庭宽带也能白嫖cloudflare实现快速建站(推荐)》**，WordPress Post ID `6719`，原文 URL：`https://blog.tangwudi.com/technology/skill6719/`。本页依据原文对 Zero Trust Free、Tunnel/connector、Public Hostname、内网 URL/Host 和国内访问边界的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare Zero Trust、腾讯云/家庭宽带和 Docker 环境下的实践；当前输入未保留完整命令/截图，本页未补写或外部核实当前产品状态。

## 相关知识

- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 传输协议与边缘入口端口；本页讨论 Tunnel/Connector/Access 的整体使用。
- [MASQUE 与 WARP：QUIC/HTTP/3 传输、平台配置和 UDP 443 边界](./masque-and-warp.md)：该页讨论 WARP 的传输协议；本页讨论 WARP/My Team 与 Zero Trust Routes 的关系。
- [Emby 公网影视展示站：Cloudflare Tunnel、Guest 账号与访问体验优化](./emby-public-display-with-cloudflare.md)：该页是 Tunnel 发布和访问体验的具体案例；本页提供 Zero Trust 的通用概念和边界。
- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./personal-blog-setup-and-argon-theme.md)：该页把 Tunnel 作为建站路线之一；本页补充 Zero Trust 的访问控制和路由能力。
