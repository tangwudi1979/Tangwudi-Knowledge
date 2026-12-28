---
title: "Cloudflare Worker + KV 文章阅读统计：云端计数、前端展示与主题适配"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者用 Cloudflare Worker + KV 替代 WordPress 本地阅读统计插件的方案：WordPress PHP 生成文章 slug 并注入 HTML，浏览器 JavaScript 通过 POST 请求 Worker 增加 KV 计数，再通过 GET 请求读取并显示阅读次数。该方案把统计逻辑从 WordPress 数据库和服务器移到 Cloudflare，避开 APO/CDN 缓存对服务端统计的干扰，也减少插件和数据库负担。文章同时记录主题 HTML 选择器、slug 提取、首页批量查询、无刷新加载、重复统计和缓存清理等适配问题。本页是作者在 Argon 主题和特定 Cloudflare 环境下的实践，不是精确分析系统或防刷量方案。

## 详细内容

### 为什么不用 WordPress 本地统计

作者把常见阅读统计分为两类：

- **服务端统计：** PHP 在页面请求中直接记录访问量，如 WP-PostViews；在 Cloudflare APO 等 CDN 缓存下，大量请求不到达源站，统计会不准确。
- **前端统计：** 浏览器通过 JavaScript 调用 `admin-ajax.php` 记录，能绕过 CDN 缓存，但 `admin-ajax.php` 同步执行，流量大时会增加 WordPress 负担。

作者因此删除 WP-PostViews，希望把统计放到云端：不影响 WordPress 性能、不受 APO 缓存影响，也不依赖本地数据库。文章把需求拆成两步：存储阅读次数（KV 计数），读取并展示（Worker GET + 前端 JS）。

### 整体流程

作者把方案拆成三个步骤：

1. **WordPress 生成 slug 并通知 Worker：** 在文章详情页或文章列表中，由 PHP 使用 `get_permalink()`、`parse_url()`、`basename()` 或 `get_post_field('post_name', ...)` 生成/输出 slug，写入 HTML（如 `data-slug` 或由 JS 从链接读取）；页面加载后由 JavaScript 向 Worker 发送 POST 请求。
2. **Worker 更新 KV：** Worker 接收 slug，在 KV 中查找对应项；存在则加 1，不存在则创建初始值 1；最终把计数写回 KV。
3. **Worker 查询并返回，前端展示：** 页面 JavaScript 向 Worker 发送 GET 请求，Worker 读取 KV 并返回 JSON（如 `{ success: true, views: 123 }`），JavaScript 将数字插入文章标题下方、元信息区域或卡片中。

作者最终把“写 KV”和“查 KV”合并到同一个 Worker（文章示例为 `views-track`），通过 POST/GET 区分功能，减少 Worker 数量和维护成本。当前输入未保留完整 PHP/JS/Worker 代码和路由截图，本页不补写。

### 为什么在 PHP 端生成 slug

作者最初考虑让前端 JavaScript 从 `window.location.pathname` 解析 slug，但 WordPress 允许自定义永久链接，Permalink Manager Lite 等插件会改写 URL；Cloudflare APO 缓存页面时，前端看到的 URL/HTML 也不一定反映真实文章路径。因此改为在 PHP 端直接从 WordPress 获取文章链接或 `post_name`，再注入 HTML，让前端读取。

这样做的优点是 slug 来自 WordPress 本身，不受 URL 重写和 APO 缓存影响，也能兼容自定义永久链接插件。作者也提醒，不同主题的 HTML 结构不同：有的 `.post-title` 是链接 `<a>`，有的 `.post-title` 本身就是 `<a>`，需要先用浏览器开发者工具检查，选择 `.post-title a` 或 `.post-title`；详情页可能没有 `.post-meta`，需要回退到 `.entry-content` 或 body；主题若已自带阅读次数，应检测已有 HTML 标记避免重复显示。

### 首页、详情页与无刷新加载

作者把展示分为首页/列表页和文章详情页：

- **首页/列表页：** 每篇文章都要显示阅读数，如果逐个请求 Worker 会产生大量并发请求。作者采用批量请求（一次请求多个 slug），并提到也可以用 wp-cron 定期取数存数据库、localStorage 缓存已访问文章等优化；不同主题的懒加载/AJAX 分页还会让新文章在初始加载后才出现，需要延迟或监听 DOM 变化。
- **文章详情页：** 请求量小、实时性要求高，可在 `DOMContentLoaded` 后直接向 Worker 查询当前 slug，插入 `.post-meta` 或备用位置。

作者遇到一个典型问题：站内点击文章链接使用 AJAX、Instant.page 等无刷新加载时，`wp_footer` 的 JavaScript 不会重新执行，导致阅读次数不更新；刷新页面才正常。作者用 `setTimeout` 延迟 500ms 作为折中，改善了部分场景，但也承认仍有问题；更完整的方案需要 MutationObserver、PJAX 事件钩子或在无刷新切换后手动触发统计逻辑。这个现象说明缓存/无刷新优化与统计脚本执行之间存在兼容性边界。

### 安全、准确性与缓存边界

作者最初考虑只统计有效文章 slug、同步 WordPress 文章列表到 KV、验证请求签名等，但觉得阅读统计不敏感，最终采用简单方案：任何请求只要带 slug 就计数，安全上依赖 Cloudflare WAF 托管规则、速率限制和自动程序识别。这个设计简洁，但本页应明确其边界：

- 文章没有解决任意 slug 刷量、重复访问去重、并发写丢计数、KV 最终一致性等问题，不能把结果当作精确 analytics；
- Worker 的 POST/GET API 暴露在公网，虽然数据不敏感，仍需关注滥用、成本和接口保护；
- 页面代码变更后需要清除 APO/CDN/页面缓存；作者提到全站清除会连带清除图片缓存，造成访客体验波动，后续才研究精准清除 HTML 的方法；
- 文章建议用 Code Snippets 管理 PHP 片段，不要直接改 `functions.php`，便于维护和移除；
- 作者用 PageSpeed Insights 测到 90 分，但这是单次、特定环境和主题下的结果，不能作为通用性能保证。

## 关键认识

- Worker + KV 把阅读统计从 WordPress 数据库/服务器移到 Cloudflare，避免 APO 缓存导致服务端统计失真，也减少插件负担。
- 统计流程是“PHP 生成 slug → 前端 POST 计数 → Worker 更新 KV → 前端 GET 读取并展示”；写和查可合并到同一个 Worker。
- slug 最好由 WordPress PHP 端生成/输出，而不是从浏览器 URL 解析，以兼容自定义永久链接和 APO 缓存。
- 不同主题的 HTML 结构、文章标题选择器、详情页插入位置、已有阅读数功能和懒加载/无刷新加载方式都会影响实现；需要按主题适配。
- 该方案是轻量统计示例，不是防刷量、精确去重或强一致计数系统；文章未处理任意 slug 刷量、并发写和 KV 一致性等问题。
- 代码/配置变更后要清理 APO/CDN 缓存；全站清除会误伤图片等静态资源，精准清除是后续优化方向。

## 来源与依据

- 个人原始文章：**《Cloudflare Worker + KV：打造 WordPress 云端文章阅读统计》**，WordPress Post ID `13181`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13181/`。本页依据原文对本地统计问题、Worker+KV 流程、PHP slug、首页/详情页展示、主题适配、无刷新加载、缓存清理和总结的说明整理。
- 性质与范围：文章是作者在 Argon 主题、WordPress、Cloudflare Worker/KV 和 APO 环境下的个人实践，不是分析平台或安全规范；当前输入未保留完整 PHP/JS/Worker 代码、路由和截图，本页未补写或开展外部核实。

## 相关知识

- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./cloudflare-edge-random-image-api.md)：该页同样使用 Worker + KV 处理边缘 API 和计数；本页把相同组件用于 WordPress 文章阅读统计。
- [Cloudflare API Shield：终结点登记、架构验证与失败规则](./cloudflare-api-shield.md)：该页讨论 API 终结点和请求防护；本页的 `/views-track` 是可用 API Shield 登记的自建 API 示例。
- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论 APO、页面缓存和插件负担；本页说明为什么服务端统计与 APO 缓存冲突，以及云端统计如何减少 WordPress 负担。
