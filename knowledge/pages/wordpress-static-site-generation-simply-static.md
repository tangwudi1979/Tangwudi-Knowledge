---
title: "WordPress 全站静态化：Simply Static 导出、部署与还原边界"
created: 2026-12-23
updated: 2026-12-27
---

## 核心说明

文章记录作者用 Simply Static 把动态 WordPress 博客导出为纯静态副本的实践。Simply Static 以爬虫方式访问 WordPress 页面，将渲染后的 HTML、CSS、JS 和静态资源保存到本地目录、ZIP 或远程目标，适合做全站缓存、源站故障时的只读兜底、静态平台部署或特定网络环境下的独立副本。作者强调静态化会失去评论、登录、搜索等动态功能，还原程度依赖主题和前端依赖；本页记录插件配置、Docker 路径、兼容性、Font Awesome 本地资源问题和自动化方向，不构成所有 WordPress 主题都能高保真静态化的保证。

## 详细内容

### 为什么选择 Simply Static

作者希望为动态 WordPress 博客建立一个同步更新的静态副本，用于全站缓存、源站宕机时的只读兜底，或部署到私有网络/特殊域名场景。此前尝试过把 WordPress 文章导出后交给 Hexo 重新生成静态站，但格式转换、样式定制以及 Argon 主题在 WordPress 和 Hexo 上的差异导致视觉和结构割裂，无法接近原博客。

Simply Static 的思路不同：它在 WordPress 内部模拟访客访问页面，抓取渲染后的 HTML 和静态资源，直接保留 WordPress 的前端表现。作者把它比作“脱离数据库和 PHP 的快照层”，而不是运行时缓存插件。文章列出其优势：

- 静态文件没有数据库查询和 PHP 执行开销，访问通常更快；
- 可部署到 Cloudflare Pages、GitHub Pages、Vercel 或任意静态服务器，源站故障时仍能阅读；
- 没有后台、数据库等动态攻击面，安全性更高；
- 可通过计划任务、Webhook 和 Git 接入自动化部署。

代价是静态站点没有 PHP 执行能力，搜索、评论、登录、点赞、打赏、个性化推荐等动态功能会失效；它更适合只读副本或缓存加速层，而不是替代完整动态站点。

### 导出模式与免费版边界

Simply Static 支持本地目录、ZIP 打包和远程部署（FTP、S3、GitHub 等）三种模式。作者最推荐本地目录导出，再配合 Git 和定时脚本部署：便于调试，也能把静态文件纳入版本控制。作者提到，远程部署和许多自动化功能属于 Pro 付费能力；他选择免费版本地导出 + 自己用 Git 推送，以避免依赖插件远程同步和权限/频率限制。当前摄入输入没有保留插件价格、界面截图和具体远程配置，本页不补写。

### URL 替换与导出路径设置

文章把插件设置归纳为两部分：

- **Replacing URLs：** 决定导出 HTML 中站内链接如何处理。Absolute URLs 使用指定的 Scheme + Host 生成完整绝对地址，适合部署到 Cloudflare Pages 或自建 OpenResty；Relative Path 改为相对路径，适合离线或便携 HTML；Offline Usage 使用文件相对路径，适合 ZIP/无服务器离线查看。
- **Force URL Replacements：** 即使链接已经是正确地址，也强制替换为指定 Scheme + Host，用于修复主题/插件漏网的旧域名、硬编码链接和跨域资源问题。作者建议公网/CDN 部署时启用。
- **Deployment Method：** 免费版主要提供 ZIP Archive 和 Local Directory；Local Directory 把导出结果写入服务器可写目录，适合自动部署。
- **Path 与 Clear Local Directory：** 路径必须是 WordPress 服务器可访问且可写的目录；Docker 部署的 WordPress 需要通过 `-v` 把宿主机 Web 目录挂载到容器内，再把插件 Path 指向容器内路径。`Clear Local Directory Before Deploy` 会在每次导出前清空目标目录，避免旧文件残留，但如果需要保留额外文件或做增量同步，就不能勾选，否则每次都会全量重写/重传。

作者提醒，目录权限不正确会导致导出失败；当前输入未保留具体挂载命令和目录示例，本页不补写。

### 诊断、导出与发布

导出前应先运行兼容性诊断，检查 URL、服务器、WordPress、插件、文件系统和数据库。作者遇到 Simply Static 与 Redis 插件不兼容，禁用 Redis 插件后诊断正常。导出时间取决于宿主机性能、页面数量和主题复杂度；作者建议如果有条件，可在高性能家用电脑上搭建 WordPress 导出，再用 Git 推送到 VPS，避免在低配 VPS 上长时间占用资源。

作者把导出目录直接指向 OpenResty 的网站目录，再通过 Cloudflare Tunnel 发布静态站点；如果 WordPress/OpenResty 和 cloudflared 不在同一网络命名空间，Tunnel 需要指向实际静态服务地址，而不能简单写 `localhost:80`。文章没有保留具体 Tunnel 配置和截图，本页不补写。

### 主题还原度与 Font Awesome 问题

作者对 Argon 主题的静态化还原度评价较高，因为 Argon 前端结构清晰、原生 HTML/CSS/少量 JS 为主，动态短代码和登录态功能较少，Simply Static 可以较完整地保留页面结构。作者据此提醒：高度动态、强依赖数据库/登录态或复杂 Ajax 的主题，静态化还原会更困难，可能需要二次开发或定制导出流程。

作者还遇到 Font Awesome 图标不显示的问题：动态 WordPress 中使用本地托管 Font Awesome，但静态化导出只保存 HTML，并不会自动验证 JS、字体文件和 CSS 路径是否完整；如果 `.woff2`/`.ttf` 等字体文件遗漏、路径变化或 MIME 类型不正确，图标就会失效。作者认为静态化版本中，稳定的 CDN 字体方案可能更省心，或者必须确认本地资源完整、路径正确、服务器 MIME 配置齐全。这个案例说明“动态站点可用的本地资源优化”不一定能无缝迁移到静态副本。

### 后续自动化与适用边界

作者计划把 Simply Static 导出、Git 推送和 Cloudflare Pages 部署串成每周自动同步流程；文章还提出根据访客国家/ASN 动态跳转：海外访客访问动态 WordPress，国内访客访问国内备案域名上的静态只读副本。后者是作者的个人架构设想，涉及备案、合规、跨境访问和平台条款，不能脱离当地法规和运营要求直接采用；本页只记录其思路，不将其写成合规方案。

静态副本可以提升阅读可用性和缓存能力，但不能替代动态 WordPress 的评论、登录和后台功能。是否采用取决于主题、插件、更新频率、部署目标和对动态交互的依赖。

### 本地托管 FontAwesome 的做法与静态化边界

后续文章专门记录作者从 FontAwesome 官方 CDN 切换到本地托管的过程。作者称官方 CDN 的免费方案有每月约 10,000 次请求限制；该限制按浏览器请求 FontAwesome 资源（CSS/字体）的次数计算，而不是按页面上的图标数量计算。对于日均数百访问的博客，月底可能触发限制，图标会显示为空白或占位符；作者认为为二十多个图标升级付费方案不划算，因此选择本地托管。

文章比较了替代方案：Bootstrap Icons、Remix Icon 等免费图标库需要改 CSS 和图标 class；SVG 方式加载轻、可精细控制、分辨率无关，但需要改现有 HTML/菜单结构，可能影响布局；本地托管字体文件则保留现有 HTML 和 FontAwesome class，只需要正确提供 CSS 与字体文件，因此作者选择后者。

具体流程是：

1. 从 FontAwesome 官网下载完整 Free 包；不能只下载 CSS，因为图标形状在 `webfonts` 字体文件中。保留 `css/all.min.css` 和 `webfonts` 目录（包含 `.woff2`、`.woff` 等字体），其他分类 CSS 不需要单独加载。
2. 在 WordPress 目录下建立例如 `fontawesome` 的目录，上传 `css` 和 `webfonts`，并验证字体文件可以通过 Web 访问。
3. 在主题 `header.php` 中加载本地 CSS，或用 Code Snippets 在前台 PHP 片段中通过 `wp_head` 输出 `<link>`；作者更推荐 Code Snippets，便于修改和移除，不直接改主题文件。
4. 移除此前加载 FontAwesome 官方 CDN 的代码，避免重复请求。
5. 清除 Cloudflare、其他 CDN 和页面缓存插件中的旧缓存，确保访客获取本地 CSS/字体。

作者还提到，Argon 主题本身内置 FontAwesome v4.7；如果只需要 v4 图标，可以直接使用主题内置版本；需要更新版本时再采用本地托管完整包。文章发表时 FontAwesome 最新版本、主题内置版本和 CDN 限制均具有时间背景，本页未外部核实。

对静态化页面来说，本地 FontAwesome 既是优化也是风险：动态 WordPress 中只要 CSS/字体路径可访问即可，但 Simply Static 等导出工具不会自动验证字体文件是否完整导出、路径是否变化、MIME 是否正确。如果静态副本只导出 HTML 而遗漏 `webfonts`，或路径仍指向 WordPress 动态目录，图标就会失效。因此静态化时必须确认 `all.min.css`、`webfonts` 和相对/绝对路径一起可用，或改用稳定 CDN。当前输入未保留完整下载链接、代码和目录截图，本页不补写。

## 关键认识

- Simply Static 是预渲染/爬虫式全站静态化，不是运行时页面缓存；导出后可脱离 PHP/数据库运行，但会失去评论、登录、搜索等动态功能。
- 本地目录导出 + 自建 Git 流程比依赖插件远程部署更可控，尤其适合免费版用户；ZIP 适合离线备份，Absolute/Relative/Offline URL 模式应按部署目标选择。
- Force URL Replacements 可清理旧域名和硬编码链接；Docker 部署需要正确挂载宿主机 Web 目录，Clear Local Directory 会影响旧文件清理和增量同步。
- 导出前应运行兼容性诊断；Redis 等插件可能与静态化冲突，低配 VPS 不适合长时间高负载导出。
- 静态化还原度高度依赖主题：Argon 这类结构简洁、动态依赖少的主题更容易高保真；复杂主题、登录态和 Ajax 功能会带来更多问题。
- 本地 Font Awesome 在动态站点中可用，不代表静态副本一定完整；字体文件、路径、CSS/JS 和 MIME 必须一并检查，CDN 或完整本地资源各有取舍。
- FontAwesome 本地托管需要同时保留 CSS 和 webfonts，不能只复制 CSS；Code Snippets/wp_head 比直接改主题文件更易维护，切换后要移除旧 CDN 引用并清理 CDN/页面缓存。
- Argon 主题内置 FontAwesome v4.7 可满足旧图标需求；需要新版本时才引入本地完整包，版本和 CDN 限制具有时间背景。
- 静态副本是阅读兜底和静态交付方案，不是动态 WordPress 的完全替代；自动化同步和按地区跳转还需考虑合规、备案和平台条款。

## 来源与依据

- 个人原始文章：**《WordPress网站通过Simply Static插件实现站点静态化》**，WordPress Post ID `13421`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13421/`。本页依据原文对 Simply Static 原理、导出模式、URL 替换、部署路径、Docker 挂载、兼容性诊断、主题还原、Font Awesome 问题和自动化设想的说明整理。
- 个人原始文章：**《WordPress 图标字体优化：本地托管 FontAwesome，告别 API 限制》**，WordPress Post ID `13204`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13204/`。本页依据原文对 FontAwesome CDN 请求限制、本地 CSS/webfonts 托管、Code Snippets/wp_head、清除缓存和静态化字体风险说明整理。
- 性质与范围：文章是作者在特定 WordPress、Argon 主题、Docker/OpenResty 和 Cloudflare Tunnel 环境下的实践，不是 Simply Static 官方文档或通用静态化规范；插件功能、主题依赖、配置路径和截图在当前输入中未完整保留，本页未补写实现或开展外部核实。

## 相关知识

- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页把全站静态导出放在动态生成、缓存和内容交付的整体取舍中；本页展开 Simply Static 的配置、导出和还原边界。
- [WP-CLI：WordPress 命令行管理与自动化](./wp-cli-wordpress-command-line.md)：该页讨论用 WP-CLI 触发 Simply Static Pro 导出、等待任务完成和后续部署；本页侧重插件界面、URL/路径设置和静态站点还原问题。
- [WordPress 多节点架构与演进](./wordpress-multinode-architecture-evolution.md)：该页把静态站点兜底放在多节点架构边界中；本页展开 Simply Static 导出和还原。
