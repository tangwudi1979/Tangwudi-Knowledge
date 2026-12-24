---
title: "Cloudflare Tunnel 传输协议：QUIC、HTTP/2 与长连接稳定性"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章比较 Cloudflare Tunnel 的两种传输协议：默认的 QUIC 和可选的 HTTP/2。QUIC 基于 UDP，具备更快握手、TLS 1.3、流级多路复用、丢包恢复和连接迁移，适合正常网络和高性能场景；HTTP/2 基于 TCP/443，流量形态更接近普通 HTTPS，在 UDP 受限或长连接易受干扰的网络中可能更稳定，但仍有 TCP 队头阻塞、握手较慢和连接迁移性差等限制。文章说明可通过 `cloudflared` 的 `--protocol http2`/`auto`、Docker 参数或配置文件启用 HTTP/2，并查看日志确认连接协议。本页是作者在特定网络环境下的传输选择分析，不把所有网络都归结为 HTTP/2 更优。

## 详细内容

### QUIC 与 HTTP/2 的差异

文章把 QUIC 描述为 Google 开发、后来成为 IETF 标准的 UDP 传输协议，具有：

- 0-RTT/1-RTT 握手，连接建立快；
- 原生 TLS 1.3 加密；
- 多路复用和流级丢包恢复，避免 TCP 队头阻塞；
- 网络切换时的连接迁移能力；
- 在高延迟、高丢包或动态网络环境下性能较好。

HTTP/2 基于 TCP，支持多请求/响应共享一个连接、头部压缩和优先级控制；但 TCP 丢包会阻塞整条连接，TCP+TLS 握手较慢，IP/网络切换时连接迁移性差。作者认为 Cloudflare Tunnel 默认选择 QUIC 是因为其连接建立、抗丢包、动态适应、集成安全和性能优势；HTTP/2 仍可在特定网络环境下提供更好的可用性。

### 非正常网络与 HTTP/2 的优势

作者指出，QUIC 基于 UDP/443，流量形态与常见 TCP HTTPS 不同，可能被 DPI 识别、限速或封锁；部分网络对 UDP 支持差，QUIC 可能直接不可用。HTTP/2 使用 TCP/443，更接近标准 HTTPS 流量，兼容性更好；TCP 的重传机制在丢包/抖动时能维持数据完整性，适合需要长连接的应用（如 gRPC、WebSocket、实时通信）。

作者还讨论了长连接：QUIC 在部分网络切换、UDP 限制或高丢包环境下可能中断；HTTP/2 通过 TCP 可靠性、多路复用、TLS/ALPN 协商和 `http2 connection` 选项，可能更适合稳定长连接。但作者没有把 HTTP/2 写成绝对更优：TCP 仍有队头阻塞，实际表现取决于网络、应用和部署方式，应实测选择。

### 配置与验证

文章记录的配置方式包括：

- **Debian/Red Hat systemd：** 在 cloudflared 的 `ExecStart` 后添加协议参数，重新加载 systemd 并重启服务；
- **Docker：** 在运行命令中添加 `--protocol http2`；`--protocol auto` 会先尝试 QUIC，失败后回退 HTTP/2；
- **Windows/macOS：** 在 `config.yml` 中设置 `http2: true`，再运行 cloudflared；
- **日志验证：** 重启后查看日志，确认出现 `Connected to Cloudflare edge using HTTP/2`；
- **长连接优化：** 在 Public Hostname 中选择 HTTPS 服务类型，并启用 HTTP/2 connection 相关选项。

当前摄入输入未保留完整命令、配置文件和截图，本页不补写。作者还提到，国内使用 Cloudflare Tunnel 发布站点时，他个人更倾向 HTTP/2，但这是基于其网络环境的经验，不是对所有地区/运营商的保证；Cloudflare Tunnel 的使用仍需遵守服务条款和当地法律。

### Cloudflare Tunnel 的非标准边缘端口与 SEO 影响

后续文章记录作者发现的一个 Cloudflare Tunnel 隐蔽行为：Cloudflare 边缘节点除了标准 80/443，还会在 8443、2053、2083、2087、2096 等 HTTPS 端口接收请求。对于传统公网 IP 回源，源站若没有监听这些端口，访问通常会超时；但 Cloudflare Tunnel 会把边缘端口的请求通过隧道转发到配置的本地服务，因此同一站点可能在这些非标准端口也能返回相同页面。

作者先比较 Tunnel 与传统公网回源：Tunnel 通过加密隧道连接 Cloudflare 和源站，不暴露源站 IP/公网端口，简化防火墙，并支持多 connector/故障切换；传统回源需要源站暴露公网 IP 和端口，安全暴露面更大。但非标准端口行为会带来副作用：

- 同一内容可通过多个端口访问，可能形成重复 URL，影响 SEO 权重和站点形象；
- 搜索引擎爬虫或扫描器可能访问这些端口，带来额外流量和日志噪声；
- 不能把“只有 443 能访问”当作 Tunnel 的默认安全边界。

作者用四层连通性和七层访问结果定位问题：Tunnel 下多个边缘端口都能到达同一服务，而传统公网回源因源站未开放端口而超时。文章认为可通过 Cloudflare WAF 自定义规则，用 `cf.edge.server_port` 等字段阻止非 80/443 端口，并把规则放在搜索引擎爬虫放行规则之前，避免爬虫绕过限制；规则顺序和当前字段行为需在 Cloudflare 仪表盘验证。作者还列出其他 `cf.*` 参数（如边缘服务器端口、Worker、缓存、源站延迟、速率限制等），但明确表示除 `cf.edge.server_port` 外多数只是收集资料，未逐一验证。

该行为可能随 Cloudflare 产品变化；文章中“访问 8443/2053/2083/2087/2096 可判断 Tunnel 或传统回源”的方法只是作者的初步观察，不是可靠的安全检测或长期保证。具体 WAF 规则、端口列表和产品行为需以当前官方文档为准。

### 按 URI 路径拆分 Public Hostname

Post ID 12771 补充了 Tunnel 的一个路径分流用法：在同一个子域名下，带具体 URI 路径的 Public Hostname 可以与不带路径的默认规则共存，序列号更小的规则优先。作者据此把正常博客页面、`/wp-admin/admin-ajax.php` 和 TranslatePress 的 AJAX 路径分别路由到内网的不同站点，再按站点设置不同的频率限制。这个用法依赖 Cloudflare Tunnel 的 Public Hostname 路径匹配和规则顺序，文章中的端口、阈值和“攻击已被限制”的描述都属于作者当时的配置与观察，不能当作通用保证；如果不使用长亭雷池，Nginx 等支持站点级限速的反向代理也可承担分流后的限流职责。

## 关键认识

- QUIC 基于 UDP，优势是快握手、TLS 1.3、流级多路复用、抗丢包和连接迁移；HTTP/2 基于 TCP/443，流量更接近普通 HTTPS，兼容性更好。
- Cloudflare Tunnel 默认 QUIC 适合正常网络；UDP/443 受限、DPI 干扰或长连接不稳定时，HTTP/2 可能是更可用的替代，但不是普遍更快。
- 可通过 systemd/Docker/config.yml 切换 HTTP/2 或 auto，重启后查看日志确认实际协议；Public Hostname 的 HTTPS 和 HTTP/2 connection 选项可影响长连接体验。
- HTTP/2 仍有 TCP 队头阻塞、握手较慢和迁移性差的问题；QUIC/HTTP2 选择应结合网络、应用类型和实测结果。
- 网络传输选择不改变 Cloudflare Tunnel 的服务条款和合规边界，不能把技术配置当作绕过限制的保证。
- Cloudflare Tunnel 可能把边缘 8443/2053/2083/2087/2096 等端口的请求也转发到本地服务，造成多端口重复 URL、SEO 和额外流量问题；传统公网回源通常因源站未监听而超时。
- 可用 WAF 的 `cf.edge.server_port` 等字段限制非 80/443 端口，并注意规则顺序；该行为和其他 cf.* 参数可能随产品变化，需以当前文档验证。
- Public Hostname 可以用 URI 路径把同一域名下的不同请求分流到内网不同服务；具体路径、序列号和限速阈值需要结合实际环境验证。

## 来源与依据

- 个人原始文章：**《从 QUIC 到 HTTP2：打造更隐秘与稳定的Cloudflare Tunnel方案》**，WordPress Post ID `12925`，原文 URL：`/technology/homedatacenter12925/`。本页依据原文对 QUIC/HTTP2 特性、默认协议、非正常网络、长连接、配置方式和日志验证的说明整理。
- 个人原始文章：**《Cloudflare Tunnel建站的潜在隐患:非标准端口及对SEO的影响》**，WordPress Post ID `12829`，原文 URL：`/technology/homedatacenter12829/`。本页依据原文对 Tunnel/公网回源比较、边缘非标准端口、SEO 影响、WAF 端口规则和其他 cf.* 参数的说明整理。
- 个人原始文章：**《破解WordPress AJAX的防护难题：利用Cloudflare Tunnel实现网站正常访问与攻击流量的”分流”防护》**，WordPress Post ID `12771`，原文 URL：`/technology/homedatacenter12771/`。本页依据原文对 Public Hostname URI 路径、规则优先级和按路径分流到内网限速站点的说明整理。
- 性质与范围：文章是作者在特定网络环境和 Cloudflare Tunnel 版本下的实践与判断，不是 Cloudflare 官方协议文档；当前输入未保留完整配置和截图，本页未补写或开展外部核实。

## 相关知识

- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页记录作者多活架构和 Cloudflare Tunnel 回源背景；本页说明 Tunnel 的 QUIC/HTTP2 传输选择。
- [跨境访问治理与“白名单”趋势：从协议、路径到主体](./cross-border-access-whitelist-trends.md)：该页讨论跨境网络协议和路径层限制；本页从 Tunnel 传输协议角度补充 UDP/TCP 与长连接稳定性边界。
- [WordPress admin-ajax.php 遭受大规模 DDoS：Cloudflare、内网 WAF 与源站分层](./cloudflare-ddos-incident-admin-ajax.md)：该页记录 admin-ajax 攻击和分层防护；本页补充 Tunnel 按 URI 路径分流的具体用法。
