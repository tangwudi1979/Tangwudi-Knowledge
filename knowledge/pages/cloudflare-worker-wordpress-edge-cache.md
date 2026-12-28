---
title: "Cloudflare Worker + KV 的 WordPress 边缘 HTML 缓存：Edge Cache HTML 实践"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍用 Cloudflare Worker、KV 和 `edge-cache-html.js` 为 Free 计划 WordPress 实现类似 APO 的边缘 HTML 缓存：Worker 在边缘执行 JavaScript 并控制缓存，KV 保存缓存版本/键值状态，WordPress 端通过 Cloudflare Page Cache 插件发送缓存相关头，页面规则负责让请求绕过前面的缓存规则，使请求能到达 Worker。作者记录了 TTFB 对比：直接回源约 2.74 秒、Cache Rules 约 1.14 秒、Worker 方案约 332.52 毫秒，并提醒 Free 计划 Worker 每日 10 万次请求额度在 DDoS 下可能很快耗尽。本页是作者当时的实践，不把该方案写成当前仍受官方支持的 WordPress 缓存产品。

## 详细内容

### Worker、KV 与流量序列前提

作者把 Cloudflare Worker 描述为在 Cloudflare 边缘服务器上运行 JavaScript 的无服务器能力，除了执行代码，还能控制边缘缓存。相比 Free 计划中 Cache Rules/页面规则只能做较粗的缓存/绕过和 TTL 设置，Worker 可以按请求类型、URL、Cookie、用户状态等做更细粒度的缓存决策。

要让请求到达 Worker，必须确保它没有被流量序列中位于 Worker 之前的模块拦截或直接返回：例如 WAF 的阻止规则会中断请求，Cache Rules 命中并返回缓存时请求也不会到达 Worker。因此作者先用页面规则让目标 WordPress URL 绕过缓存，确保请求能进入 Worker，再由 Worker 自行判断是否缓存和返回。

KV 是 Cloudflare 的键值存储，适合保存 Worker 需要的轻量状态；文章记录 Free 计划的 KV 有容量、读写和列表操作额度，且全球同步/延迟和 API 速率与付费计划不同。作者强调这些额度对个人小站通常够用，但并非无限，也不适合复杂数据库查询。

### 部署步骤

文章给出的部署流程是：

1. 在 Workers & Pages 中创建 KV 命名空间；
2. 创建 Worker，将 `edge-cache-html.js` 的 WordPress 版本粘贴到 Worker 编辑器并部署；
3. 在 Worker 的 Variables/KV namespace binding 中把 KV 绑定到脚本使用的变量（文章提到 `EDGE_CACHE`）；
4. 添加 Worker 路由，把目标域名的请求交给该 Worker；Worker 路由与“自定义域”不同，前者按路径/条件触发 Worker，后者把域名直接绑定到 Worker；
5. 用页面规则让目标 URL 绕过缓存，确保请求不会被前面的 Cache Rules 直接返回；
6. 在 WordPress 安装 Cloudflare Page Cache 插件，用于发送/管理 `x-HTML-Edge-Cache` 相关头和缓存版本。

当前输入没有保留完整 Worker 脚本、页面规则表达式、插件配置和截图，本页不补写代码或具体规则。作者还提醒，Cloudflare Page Cache 插件当时长期未更新，随着 WordPress 版本变化可能失效；一旦缓存版本管理失效，文章/页面更新后可能需要手动刷新缓存，或者自行在 Worker 中实现版本控制。

### 验证与性能观察

验证时应在未登录 WordPress 的浏览器中打开开发者工具、禁用浏览器缓存，访问目标页面，并在 KV 中查看缓存版本号；作者用 TTFB 对比三种配置，得到约 332.52 毫秒（Worker）、1.14 秒（Cache Rules）、2.74 秒（直接回源）的结果。作者同时说明，这些数字来自其源站位置、回源方式、宽带和测试页面，不能外推为所有站点的固定收益。

### 静态站点模板与限制

文章还提供面向普通静态站点和带登录/个性化内容静态站点的 Worker 缓存模板思路：静态资源路径应稳定、服务端可设置 Cache-Control，资源更新时需要清缓存；不需要 WordPress 插件时，Worker 仍需处理缓存失效和版本管理。作者提醒，静态站点直接用 Cache Rules 配置得当已经足够，Worker 更适合动态 WordPress 或需要细粒度缓存的场景。

该方案的主要限制是 Free 计划 Worker 每日请求额度：正常个人站点通常够用，但遭遇 DDoS 时可能在短时间内耗尽，之后请求只能回源。作者提出可保留 Cache Rules 作为兜底：平时用页面规则绕过缓存让 Worker 处理，额度耗尽时关闭页面规则，让请求回落到 Cache Rules；但这仍需要手动操作，且页面规则/缓存规则的优先级需按实际配置验证。文章还注明，从 WordPress 缓存加速角度，Cloudflare 官方后来不再提供该 Worker 方案的技术支持，作者转而使用 Super Page Cache 等方案；这是文章当时的时间背景，本页不将其作为当前官方推荐。

## 关键认识

- Worker + KV 可在边缘实现比 Cache Rules 更细的 HTML 缓存控制，但请求必须先绕过 WAF/Cache Rules 等前置模块才能到达 Worker。
- WordPress 插件负责缓存头和版本通知，Worker/KV 负责边缘缓存逻辑；插件失效时可能出现内容更新后缓存不刷新。
- 作者的 TTFB 对比仅代表其测试环境；Worker 方案的收益依赖源站、回源、网络和页面动态性。
- Free 计划 Worker/KV 有请求和读写额度，DDoS 可能快速耗尽 Worker 请求；保留 Cache Rules 可作为降级路径，但需要人工切换。
- 该方案不是官方 APO，也不是当前仍受官方支持的 WordPress 缓存产品；文章中的脚本和产品状态具有时间背景。

## 来源与依据

- 个人原始文章：**《cloudflare教程(七) CF worker功能介绍及基于worker实现”乞丐版APO for WordPress”功能加速网站访问的实操、验证及相关技术原理研究》**，WordPress Post ID `12422`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12422/`。本页依据原文对 Worker/KV、流量序列、Edge Cache HTML、部署步骤、TTFB 验证、静态站点模板和额度限制的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare Free、Worker/KV、WordPress 和插件版本下的实践；当前输入未保留完整脚本、规则和截图，本页未补写或外部核实当前产品支持状态。

## 相关知识

- [Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级](./cloudflare-cdn-ip-selection.md)：该页从 CDN/回源角度比较 Cache Rules 与 Worker；本页展开 Worker 边缘缓存实现。
- [Cloudflare 流量规则：请求处理顺序、缓存规则与重定向](./cloudflare-traffic-rules-and-cache.md)：该页讨论规则优先级；本页说明请求如何绕过前置缓存到达 Worker。
- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论 WordPress 页面缓存；本页是 Cloudflare 边缘 HTML 缓存的具体实践。
- [Cloudflare Worker + KV 文章阅读统计：云端计数、前端展示与主题适配](./cloudflare-worker-kv-reading-stats.md)：该页是 Worker + KV 的另一用途；本页用 KV 保存缓存状态。
