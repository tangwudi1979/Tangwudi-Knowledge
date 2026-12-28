---
title: "Cloudflare 精准缓存清除：Cache-Tag、路径前缀与 API"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章讨论 Cloudflare CDN 下如何避免“清除所有内容”造成的全站缓存失效，转而使用 Cache-Tag、URL 路径前缀和 API 做精准清除。Cache-Tag 由源站通过 HTTP 响应头设置，Cloudflare 将其关联到缓存对象，之后可按标签清除；路径前缀则依赖提前规划的 URL 结构，无需修改源站响应。作者还说明 Cloudflare 仪表盘/API 的清除方式、API Token 权限、Cache-Tag 验证方法，以及 APO 对内容事件与模板/PHP 代码修改的不同处理。本页是作者在特定 Cloudflare 套餐和 WordPress 环境下的实践，具体功能、套餐和 API 以当前官方文档为准。

## 详细内容

### 为什么需要精准缓存清除

作者指出，修改主题模板、`functions.php`、`header.php` 或 `footer.php` 后，页面 HTML 可能仍由 Cloudflare 边缘缓存返回旧内容。直接“清除所有内容”虽然立刻生效，但会同时删除 HTML、CSS、JS、图片等缓存，访客需要重新从源站加载，增加延迟、流量和 SEO 影响。

Cloudflare 提供按 URL、主机名、Cache-Tag 和路径前缀等自定义清除方式。作者认为 URL 方式需要逐条列出、维护繁琐；主机名方式范围太粗；Cache-Tag 和路径前缀更适合长期运维和自动化，前提是提前规划资源标签或 URL 结构。

### Cache-Tag：给缓存对象打标签

Cache-Tag 是源站通过 HTTP 响应头设置的自定义标签，Cloudflare 在缓存响应时读取并关联这些标签；之后可以通过仪表盘或 API 按标签清除。它可以用于 HTML、CSS、JS、图片等不同资源，标签只供 Cloudflare 缓存系统使用，和浏览器缓存无关。

文章介绍了多种设置方式：

- **WordPress PHP：** 在 `functions.php` 或 Code Snippets 中使用 `header()` 设置 `Cache-Tag`，并通过 `is_admin()` 排除后台，通过 `is_page()`、`is_single()`、`is_home()`、`is_archive()` 等限定 HTML 页面；作者建议在 `send_headers` Hook 中添加。CSS、JS、图片通常由 Nginx/Apache 直接提供，不经过 WordPress PHP，因此需要服务器层规则。
- **Nginx 反向代理：** 可按 URL 路径、请求头（如 User-Agent）或查询参数为响应添加不同 Cache-Tag。
- **Apache/.htaccess：** 可按路径、请求头或查询参数设置标签。
- **其他 CDN/反代：** Fastly、AWS CloudFront 等也有类似的缓存标签或分组机制，但语法和语义不同。

当前摄入输入未保留完整代码和配置示例，本页不补写。作者提醒，Cache-Tag 的标签设计应在建站或部署阶段就规划好，例如 HTML、文章、产品、分类、语言等标签，否则后期难以精确清除。

### 路径前缀：用 URL 结构做隐式分组

如果不想修改源站响应，也可以通过 URL 路径前缀实现分组清除：例如文章统一放在 `/posts/`，产品放在 `/products/`，多语言站点使用 `/en/`、`/zh/`，大型站点按 `/news/`、`/events/`、`/videos/` 划分。Cloudflare 仪表盘和 API 可以按前缀清除匹配资源。

这种方式的优点是无需修改源站、配置简单；代价是依赖前期 URL 设计，路径混乱时只能逐条按 URL 清除。作者认为，良好的路径规划相当于“隐式 Cache-Tag”，适合静态博客、文档站、电商、多语言站点和大型门户。

### API 清除与权限

Cloudflare API 可以按 Cache-Tag 或路径前缀清除缓存，适合 WordPress 发布后自动清除、CI/CD 部署后清理特定路径、定期清理某类标签等自动化场景。调用前需要：

- 具有 `Zone.Cache Purge` 权限的 API Token（作者推荐专用 Token，而不是全局 API Key）；
- Zone ID；
- Cloudflare 缓存清除 API Endpoint；
- 按 tag 或 prefixes 数组提交请求体。

作者建议只授予缓存清除权限，避免 Token 泄露后影响其他账户资源；API Token、Zone ID 和请求体示例在当前输入中未完整保留，本页不补写。文章还建议把清除逻辑接入 `publish_post`、部署脚本或 CI/CD，并先在小范围测试。

### 验证 Cache-Tag 与缓存状态

Cloudflare 在把响应返回给访客前会删除 Cache-Tag 响应头，因此浏览器开发者工具通常看不到该标签；要确认源站是否设置成功，应直接访问源站或查看源站响应头。

作者用未启用 APO、使用常规页面规则缓存 HTML 的测试站点验证：设置 Cache Everything 和边缘 TTL（文章示例为 2 小时），不设置浏览器 TTL；先确认 `cf-cache-status: HIT`，再按 Cache-Tag 清除，正常刷新后应看到 `MISS`。如果浏览器本地缓存了页面，需使用新窗口、无痕模式或正常重新加载，避免浏览器缓存干扰判断。

### APO 与结构性修改的边界

作者指出，Cloudflare APO 会监听 WordPress 的内容事件（发布文章、更新页面、切换主题、保存菜单等）并自动刷新对应页面；但 APO 依赖 WordPress 钩子，不会感知 `functions.php`、主题模板、插件 PHP 等文件级修改，因为这些修改不触发 WordPress 内容事件。此时 APO 不会自动刷新，等待再久也可能继续返回旧缓存；需要手动清除、按 Cache-Tag/前缀清除，或通过一次内容层面的修改触发 APO。

因此，APO 适合内容更新，但不能覆盖所有结构性/代码级变更；Cache-Tag 和路径前缀是补充手段。具体 APO 行为、套餐、清除方式和 API 结构具有时间背景，本页未开展外部核实。

### APO 缓存失效：Cf-Cache-Status: BYPASS 的排查

后续文章记录了一个 APO 缓存异常：访问首页时 `Cf-Cache-Status` 持续为 `BYPASS`。作者先解释 APO 常见响应头：

- `Cache-Control`：`max-age`、`must-revalidate`、`no-cache`、`no-store` 等缓存策略；
- `Cf-Apo-Via`：`tcache` 表示 APO 从边缘缓存返回，`origin,cookie` 表示因非常规 Cookie 回源，`origin,no-cache` 表示因 `no-cache` 请求头回源；
- `Cf-Cache-Status`：`HIT`、`MISS`、`BYPASS`、`EXPIRED` 等状态；
- `Cf-Edge-Cache`：通常显示 `cache,platform=wordpress`，表示 APO 的 WordPress 缓存策略。

作者用 Chrome 的正常重新加载、硬性重新加载和清空缓存后硬性重新加载做对比。硬性重新加载会主动携带 `Cache-Control: no-cache`/`pragma: no-cache`，所以当时出现 `BYPASS` 和 `Cf-Apo-Via: origin,no-cache` 是预期行为；但问题在于，硬性重新加载后浏览器多出了几个 Cookie，之后即使正常重新加载，`Cf-Cache-Status` 也一直为 `BYPASS`，`Cf-Apo-Via` 变成 `origin,cookie`。

作者逐个检查 Cookie：`PHPSESSID` 和 `argon_user_token` 属于 WordPress/Argon 主题的正常 Cookie，另一个 `wp-editormd-lang` 由 WP Editor.md 插件设置，名称像编辑器语言偏好。删除该 Cookie 后，正常重新加载恢复 `HIT`，因此作者判断它触发了 APO 的缓存绕过。作者推测 APO 会把非 WordPress 核心 Cookie 视为用户特定内容而回源；这是作者的推断，文章没有提供 Cloudflare 官方规则确认。

作者的解决思路是让 WP Editor.md 不在前台页面设置该 Cookie，而不是卸载插件。具体做法是在 PHP 的 `send_headers` 阶段拦截并移除 `wp-editormd-lang` 的 `Set-Cookie` 响应头，仅在前台执行，保留后台编辑器功能；作者建议用 Code Snippets 管理这段 PHP，而不是直接修改 `functions.php`。当前输入未保留完整代码，本页不补写。

文章还提醒，Chrome 的“继续浏览上次打开的网页”等会话恢复功能可能让 session Cookie 在关闭浏览器后仍被恢复，排查时应使用新窗口/无痕模式或清理 Cookie，避免被“伪会话保持”干扰。该案例说明，APO 缓存排查不仅要看 CDN 配置和源站响应头，还要检查主题/插件设置的 Cookie、浏览器重载方式和本地缓存；具体 Cookie 规则和插件行为具有版本背景，不能把所有 BYPASS 都归因于同一种原因。

## 关键认识

- 全站清除会让 HTML、CSS、JS、图片同时失效，精准清除应优先按 Cache-Tag 或 URL 前缀分组。
- Cache-Tag 由源站响应头设置、供 Cloudflare 缓存系统使用，返回访客前会被移除；PHP 只能覆盖经过 WordPress 的 HTML，CSS/JS/图片需要 Nginx/Apache 等服务器层设置。
- 路径前缀不要求修改源站，但依赖良好的 URL 结构；规划 `/posts/`、`/products/`、语言前缀等路径，可以形成隐式缓存分组。
- API 清除适合发布钩子和 CI/CD 自动化；应使用仅含 `Zone.Cache Purge` 权限的专用 Token，避免全局 API Key。
- 验证 Cache-Tag 应直接看源站响应，验证清除效果应观察 `cf-cache-status` 的 HIT/MISS，并排除浏览器缓存干扰。
- APO 能自动处理内容事件，但不会感知 PHP/模板/插件文件修改；结构性变更仍需手动或标签/前缀清除。
- `Cf-Cache-Status: BYPASS` 需要结合 `Cf-Apo-Via`、Cache-Control、Cookie 和浏览器重载方式判断；硬性重载本身会带 no-cache，不能把这一次 BYPASS 当作异常。
- 非核心插件 Cookie（如 WP Editor.md 的 `wp-editormd-lang`）可能让 APO 持续绕过缓存；通过前台移除 Set-Cookie 可恢复 HIT，但 Cookie 规则是作者推断，需按实际插件/Cloudflare 行为验证。

## 来源与依据

- 个人原始文章：**《通过 Cloudflare 实现精准缓存清除：Cache-Tag 与前缀方式实战》**，WordPress Post ID `13224`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13224/`。本页依据原文对缓存清除方式、Cache-Tag 设置、路径前缀、API、验证方法和 APO 边界的说明整理。
- 个人原始文章：**《Cloudflare APO 缓存失效解析：Cf-Cache-Status BYPASS 的原因与解决方案》**，WordPress Post ID `13164`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13164/`。本页依据原文对 APO 响应头、正常/硬性重载、WP Editor.md Cookie、Cookie 拦截和 Code Snippets 的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare 套餐、WordPress 主题、APO/页面规则和测试站点下的实践，不是 Cloudflare 官方文档；套餐能力、缓存行为、API 结构和 APO 事件覆盖范围具有时间背景，当前输入未保留完整代码和请求示例，本页未补写或开展外部核实。

## 相关知识

- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论 WordPress 页面缓存、CDN、APO 和静态交付；本页展开 Cloudflare 按标签/前缀精准清除和 APO 结构性修改边界。
- [边缘图片 API 的访问控制与缓存策略](./edge-image-api-access-control-and-caching.md)：该页讨论 Cloudflare 边缘图片 API 的缓存、配额和访问控制；本页则讨论通用 CDN 缓存标签、路径前缀和清除 API。
