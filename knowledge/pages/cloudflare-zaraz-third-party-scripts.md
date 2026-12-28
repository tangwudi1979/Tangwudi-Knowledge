---
title: "Cloudflare Zaraz：第三方脚本的云端加载、迁移与性能边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者用 Cloudflare Zaraz 将博客中的第三方脚本从 WordPress 页面迁移到 Cloudflare 边缘管理的实践。作者先从 TBT（Total Blocking Time）解释脚本对页面交互性的影响，再把 Font Awesome、Umami、Google AdSense 和 Google Analytics 4 等插入型脚本迁移到 Zaraz，通过模板或 Custom HTML、触发器和操作在云端加载，移除主题中的原脚本并清理缓存。实践显示 TBT 从约 710ms 降至约 50ms、PageSpeed 评分提升，但作者强调这只是特定站点和测试条件下的结果，Zaraz 适合非核心渲染的第三方脚本，不是所有脚本都适合迁移。

## 详细内容

### TBT 与第三方脚本

文章用 TBT 说明浏览器在加载页面时因 JavaScript 执行而无法响应交互的时间。WordPress 插件常通过插入脚本实现统计、评论、预加载、图标、广告等功能；多个脚本并行加载会占用浏览器线程和内存，延迟渲染并降低低性能设备上的交互体验。作者用 PageSpeed Insights 示例说明 TBT 高时评分明显下降，TBT 降低后评分上升；同时提醒 CDN 缓存和测速节点会令 PageSpeed 分数波动，最好多次测试或看平均表现。

### Zaraz 的定位与配置

Cloudflare Zaraz 被作者描述为在云端加载和管理第三方脚本的工具：脚本不再全部由 WordPress 页面直接插入，而由 Cloudflare 边缘根据配置、触发器和操作加载，从而减少页面主线程阻塞、集中管理脚本更新，并可在多个子域名站点间共享配置（绑定访问域名的脚本除外）。文章介绍了 Zaraz 的配置模板、Custom HTML、触发器和操作等入口，以及设置/监视面板；当前输入未保留完整界面截图和配置步骤，本页不补写。

作者迁移的四类脚本包括：

- **Font Awesome：** 通过 Zaraz 加载图标资源，移除 WordPress 中的原引用；
- **Umami：** 将访问统计脚本从页面迁移到 Zaraz；
- **Google AdSense：** 使用 Custom HTML/模板配置发布者 ID，删除原 AdSense 代码；
- **Google Analytics 4：** 使用 Zaraz 的 GA4 模板，关闭 Rank Math SEO 中的 GA4 功能，清理缓存后验证衡量 ID。

每次迁移后都要删除原站点脚本、清除浏览器/CDN 缓存，并在开发者工具 Network 中确认脚本仍能加载、统计/广告/图标功能正常。作者建议每个第三方脚本单独建一个 Zaraz 工具，便于识别和管理；也可以把多个脚本放进一个 Custom HTML 工具，但通常没有必要。

### 性能结果与适用边界

作者迁移四个脚本后，报告 TBT 从约 710ms 降至约 50ms，PageSpeed 评分提升到80分以上，“移除阻塞渲染的资源”指标降到0ms；免费计划每月100万事件额度对个人站点足够。这些数字是作者特定站点、主题、脚本组合和测速时点的结果，不是所有站点的保证。

Zaraz 的适用边界是：它适合不直接影响页面核心内容渲染的第三方脚本；关键 CSS、核心渲染脚本、需要页面同步执行的逻辑不应盲目迁移，否则可能导致功能异常或反效果。Zaraz 只改变脚本加载/管理位置，不改变第三方脚本本身的隐私、Cookie、广告或数据收集行为；使用 GA4、AdSense 等仍需遵守隐私同意、地区法规和平台条款。文章中的免费额度、模板、界面和产品行为具有时间背景，本页未开展外部核实。

## 关键认识

- 第三方脚本会占用主线程、提高 TBT 并延迟交互；把非核心脚本移到云端是减少阻塞的一种思路。
- Zaraz 通过模板/Custom HTML、触发器和操作集中管理脚本，迁移后要删除原引用、清理 CDN/浏览器缓存并在 Network 中验证。
- 作者报告 TBT 约 710ms→50ms、阻塞资源0ms 等结果，但这是单站点、特定脚本组合和测速时点的观察，不能当作普遍性能承诺。
- Zaraz 适合非核心第三方脚本，不适合所有核心渲染/同步逻辑；脚本移到云端不等于消除隐私、Cookie、广告或合规责任。
- PageSpeed 分数受 CDN、节点和缓存影响，应多次测试并区分测量波动与真实改进。

## 来源与依据

- 个人原始文章：**《优化网站加载速度：通过 Cloudflare Zaraz 实现第三方脚本的云端加载及管理》**，WordPress Post ID `13092`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13092/`。本页依据原文对 TBT、Zaraz 模板/配置、Font Awesome/Umami/AdSense/GA4 迁移、缓存清理、性能结果和适用边界的说明整理。
- 性质与范围：文章是作者在特定 WordPress 主题、Cloudflare Zaraz 配置和测速条件下的个人实践，不是 Zaraz 官方文档或性能基准；当前输入未保留完整界面和配置，本页未补写或开展外部核实。

## 相关知识

- [WordPress 性能优化：缓存复用与内容交付](./wordpress-performance-optimization.md)：该页讨论插件治理、页面缓存和内容交付；本页补充第三方脚本的云端加载与 TBT 优化。
- [Cloudflare Free 与 Pro 的取舍：速度、APO、WAF、Bot 与可观测性](./cloudflare-free-vs-pro-tradeoffs.md)：该页比较 Cloudflare 套餐能力和性能功能；本页说明 Zaraz 作为第三方脚本管理的具体用法和额度边界。
