---
title: "Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章从 DNS、全局服务器负载均衡和 Anycast IP 讲起，解释 Cloudflare CDN 如何把用户请求分配到边缘节点，以及为什么国内 Free 计划用户可能被分配到较远的 San Jose 节点。作者的核心观点是：与其反复寻找“自选 IP”“优选 IP”“优选域名”等非官方做法，不如先做好缓存规则、分层缓存、Worker 缓存优化和减少回源；这些应用层优化对 TTFB 的影响更直接。文章也说明 Argo Smart Routing 和 Tunnel 回源在网络路径上的作用，并保留作者对非官方 IP 做法的保留意见。

## 详细内容

### DNS、CDN 与 Anycast

作者先回顾传统建站和多运营商网络：用户访问域名时，浏览器通过 DNS 查询解析到服务器 IP，CDN 通过全局服务器负载均衡把请求分配到较近的节点。传统基于 DNS 的调度受 Local DNS、EDNS、缓存和记录更新时间影响，难以精确反映用户位置和实时网络状态。

Anycast IP 把同一 IP 地址分配给多个位置的节点，网络根据路由把请求送到较近或较优的节点。作者认为 Anycast 能改善全球流量分配、故障切换、DDoS 分散和扩展性，但需要骨干网和大量节点支持，不是普通自建 CDN 容易复制的。Cloudflare 的全球 CDN 正是建立在 Anycast 和私有骨干网之上。

### Cloudflare 国内访问与回源

作者指出 Cloudflare 在中国大陆没有自建骨干网，而是与京东云合作提供“中国网络访问”等企业级服务；Free 计划用户通常无法使用这些国内节点。国内 Free 用户访问时可能被分配到 San Jose 等海外数据中心，若边缘没有缓存，还需要从该数据中心回源，往返路径会放大延迟。

文章把一次请求拆成用户到边缘、边缘处理、边缘到源站、源站返回等步骤，说明 TTFB 不仅取决于用户到 Cloudflare 的距离，也取决于缓存是否命中以及回源路径。作者强调，回源请求由接收用户请求的那个数据中心发起；分层缓存开启后，边缘可向更靠近源站的顶层数据中心请求内容，再由顶层数据中心回源，这是 Free 计划中间接改善回源路径的机制。

### 优化优先级：缓存、Worker、Argo 与 Tunnel

作者按对个人站点的实际价值排序：

1. **静态站点：** 尽量让 HTML、JS、CSS、图片等内容被缓存，减少后续回源；
2. **动态站点：** 排除后台、登录、评论和特定 Cookie 请求，再尽量缓存可缓存内容；作者以 WordPress 为例，给出 TTFB 从 2.74 秒降到 1.14 秒的测试观察；
3. **Worker 优化：** 对动态站点按 URL、用户状态和请求类型做更细粒度缓存、分片缓存和自定义 Cache Key；作者记录其测试站点 TTFB 从 1.14 秒进一步降到约 332.52 毫秒；
4. **分层缓存：** 作者认为应开启，因为它能在需要回源时利用 Cloudflare 内部网络，间接减少远距离回源的影响；
5. **Argo Smart Routing：** 通过 Cloudflare 私有网络和实时网络状况选择更快路径，降低延迟和丢包；作者指出这是付费网络层优化，个人站长不一定使用；
6. **Tunnel 回源：** 作者认为 Tunnel 的加密专线回源在一定程度上类似“公网回源 + 部分 Argo 效果”，可减少公网路径不确定性，但仍受边缘节点位置影响。

这些 TTFB 数字来自作者当时的测试站点和配置，不是对所有站点的性能承诺；具体收益取决于缓存命中率、内容动态性、源站位置和网络环境。

### “自选 IP”“优选 IP”“优选域名”

作者解释，这些说法并非 Cloudflare 官方概念：一些 Free 用户通过查询企业客户域名或 Cloudflare 公布的 IP 段，测试延迟/丢包后，把自己的域名手动解析到某个 Anycast IP。文章认为这种做法存在明显边界：

- Anycast IP 会随路由和网络状况变化，手动固定的 IP 不保证长期对应同一节点；
- 绕过 Cloudflare 的 DNS/路由调度可能失去智能优化，甚至带来证书、性能或服务条款问题；
- 企业客户 IP 段的资源调度和 SNI 策略可能不同，Free 用户未必获得相同体验；
- 作者认为真正影响体验的是缓存命中率和回源次数，优先优化这些比反复换 IP 更有价值。

文章最后承认自己此前对 Argo 和回源数据中心关系有过误解，并强调把原理讲清楚后，才能判断哪些优化是网络层、哪些是应用层，避免把“民间偏方”当成主要方案。

## 关键认识

- Anycast 让同一 IP 在不同位置由网络路由到较近节点，是 Cloudflare 全球 CDN 的基础；普通 DNS 调度难以达到同样效果。
- Cloudflare Free 用户在中国大陆可能被分配到海外边缘节点，回源路径和缓存命中率共同决定 TTFB。
- 对个人站点，优先做好缓存规则、分层缓存和 Worker 缓存优化，通常比手动寻找“优选 IP”更可控。
- Argo Smart Routing 是付费网络层优化；Tunnel 回源可减少公网回源不确定性，但不会改变边缘节点位置。
- “自选 IP/优选 IP/优选域名”不是官方概念，存在 IP 变化、调度绕过、服务条款和稳定性边界。

## 来源与依据

- 个人原始文章：**《从Cloudflare CDN实现网站加速访问的”核心理念与实践”谈大家耳熟能详的”自选IP”、”优选IP”、”优选域名”》**，WordPress Post ID `12554`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12554/`。本页依据原文对 DNS、CDN、Anycast、Cloudflare 国内现状、回源、缓存/Worker/分层缓存/Argo/Tunnel 和自选 IP 的说明整理。
- 性质与范围：文章是作者对 Cloudflare 加速原理的个人解释和测试记录，不是 Cloudflare 官方文档；TTFB 数字、国内节点和企业服务情况具有时间背景，本页未开展外部核实。

## 相关知识

- [Cloudflare Free 与 Pro 的取舍：速度、APO、WAF、Bot 与可观测性](./cloudflare-free-vs-pro-tradeoffs.md)：该页比较套餐和优化能力；本页从 Anycast、回源和缓存优先级解释国内访问速度。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 传输协议与边缘入口端口；本页补充 Tunnel 回源在整体 CDN 路径中的位置。
- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./cloudflare-edge-random-image-api.md)：该页是 Worker 的具体应用；本页讨论 Worker 在 WordPress 动态缓存中的优化思路。
- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论 WordPress 缓存和内容交付；本页补充 Cloudflare 边缘缓存和回源的关系。
