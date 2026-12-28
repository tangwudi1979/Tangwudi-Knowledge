---
title: "Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍 Cloudflare R2 作为个人图床的对象存储方案：R2 兼容 S3 API、无数据出口费、与 Cloudflare 边缘网络集成，并提供一定免费额度。作者比较手动上传、PicGo/S3 插件自动上传、Chevereto + Rclone 平滑迁移三种方式，并提醒 R2 并非真正免费、需要绑定信用卡、关注额度/访问控制/滥用和备份。本页是作者在特定 R2 额度、PicGo 和 Chevereto 环境下的实践，具体额度、功能和价格应以 Cloudflare 当前文档为准。

## 详细内容

### 图床与对象存储

图床是独立于博客站点、用于存储和提供图片链接的服务。与 WordPress 内置媒体库相比，独立图床可以减少站点存储和带宽压力、便于图片策略与文字内容分离、方便迁移和多节点共享，但也引入额外服务、访问控制和运维成本。文章比较自建 VPS/NAS/Chevereto、免费图床、IPFS 和对象存储等路线，重点选择对象存储。

对象存储以“对象”为基本单位，每个对象包含数据、元数据和唯一标识符；它用桶（bucket）组织数据，底层不像文件系统那样有真实目录树，但许多服务在界面上模拟“文件夹”。对象存储适合海量非结构化静态数据，通过 API/URL 访问；文章把它与文件系统的路径、权限和低延迟读写场景作对比。

### R2 的能力与免费额度

作者把 R2 的特点概括为：无数据出口费、兼容 Amazon S3 API、与 Cloudflare 网络/Workers/CDN 集成、存储成本较低。文章记录的免费额度包括约 10 GB 存储、每月 100 万次 Class A 操作（PUT/POST/COPY/DELETE 等）、每月 1000 万次 Class B 操作（GET/HEAD/OPTIONS 等）和 10 GB 出站流量；超出后会产生费用。开通 R2 需要可用的国际信用卡，作者也提到可尝试 PayPal 绑定国内卡，但这是其当时经验，具体支付和额度应核实。

作者以自己博客图片体量说明，个人站点在正常使用下通常远低于免费额度；但他强调“基本免费”不等于“没有成本”，异常流量、盗刷、超额存储/操作或 CDN 流量都可能产生费用或风险。

### 三种使用方式

1. **手动上传（乞丐版）：** 在 R2 控制台创建桶，直接上传图片，复制对象的 HTTPS 链接并插入文章。文章中的路径/URL 规则表明，若把图片放在“文件夹”中，URL 会包含对应路径；这种方式简单但截图、上传、复制链接和格式转换都要手工完成。
2. **PicGo + S3 插件（常规版）：** 在 Obsidian/Typora 等编辑器中截图并粘贴，由 PicGo 的 S3 插件上传到 R2，再按 Markdown/HTML/URL 等格式自动插入链接。需要创建 R2 API 令牌/密钥，并在 PicGo 中配置 S3 兼容参数；当前输入未保留完整 API 配置和截图，本页不补写。
3. **Chevereto + Rclone（平滑迁移）：** 用 Rclone 把 Chevereto 本地图片目录复制/增量同步到 R2；平时仍可上传到 Chevereto，再由 Rclone 同步。若要让 R2 成为主图床，可把原 Chevereto 域名切到 R2 自定义域名。作者认为这既是迁移方案，也形成一种异地备份；具体 Rclone 配置和域名切换步骤未保留，本页不补写。

### 注意事项

作者列出 R2 使用边界：

- 监控存储、Class A/B 操作和出站流量，避免超额费用；
- 保护 API 密钥，不把密钥提交到公共仓库；
- 配置桶访问控制，谨慎开启 `R2.dev` 子域或 CORS，避免公开暴露和盗刷；
- 对公开内容考虑 Rate Limiting/WAF、日志审查和告警；
- 即使 R2 可靠，也应定期备份关键图片；
- 使用 Worker 加速图片时要注意 Free 计划的每日请求额度，图片多的文章可能快速消耗 Worker 请求；
- 无法绑定信用卡时可考虑 Backblaze B2 等替代，但需自行核实其与 Cloudflare 的流量/兼容条件。

### Rclone + R2 的 Chevereto 异地容灾图床

Post ID 12163 记录作者把自建 Chevereto 图床的图片目录同步到 Cloudflare R2，作为异地容灾节点。作者已有家庭数据中心主/备 Chevereto 和腾讯云同城灾备，希望再增加一个 R2 异地节点，形成“两地三中心”思路；选择 R2 的理由包括免费存储额度、无出口流量费和与 Cloudflare Pages/CDN 的配合，但具体额度/价格仍以当前官方为准。

关键实现点：

- **路径兼容：** Chevereto 的图片按 `images/...` 目录保存，原图片 URL 的路径也与该目录对应。迁移时把 Chevereto 的 `images` 目录复制到 R2 桶下的 `images` 前缀，保持对象键路径一致；再把原图床域名的 DNS/自定义域切到 R2，就能让旧图片 URL 继续访问。
- **创建 R2 桶与凭证：** 在 R2 创建用于图床的桶，取得 Access Key/Secret Key；R2 需要绑定信用卡，是否产生费用取决于实际用量。
- **安装/初始化 Rclone：** macOS 可用 Homebrew 或下载二进制；通过 `rclone config` 生成配置，或在配置文件中写入 R2 的 S3 兼容 endpoint、Access Key、Secret Key、region 等。文章示例把桶 ACL 设为 `public-read`，并强调不要把凭证提交到公共仓库。
- **批量上传与增量同步：** 用 `rclone sync`/`copy` 把本地 Chevereto 的 `images` 目录同步到 R2 桶的 `images` 前缀；`sync` 会删除目标端多余对象，迁移/备份前应确认方向和删除语义。文章展示了传输进度、上传完成和再次校验。
- **自定义域：** 上传后 R2 桶默认不公开访问，需要为桶配置自定义域；把原图床域名指向 R2 自定义域后，可保持图片 URL 兼容。若要完全替代 Chevereto，还需切换 DNS 并确认旧图床不再写入。
- **自动化边界：** Rclone 本身是一次性命令，文章当时的同步是“新增图片后手动执行”；作者提到可用 launchctl/crontab 做定时任务，或用 fsnotify 监听文件变化，但未在文中完成自动触发实现。

文章中的桶名、路径、rclone 配置和域名均为作者示例，当前输入未保留完整配置值，本页不补写凭证或可直接复制的命令。R2 的免费额度、ACL/公开访问和自定义域行为需以当前 Cloudflare 文档为准。

## 关键认识

- 独立图床把图片存储与博客站点解耦，对象存储 R2 以 S3 兼容、无出口费和 Cloudflare 集成为主要卖点。
- R2 的免费额度对个人图床通常较充足，但不是无限免费；信用卡、超额费用、盗刷和公开访问配置都需要管理。
- 手动上传适合少量图片；PicGo + S3 插件适合写作时自动上传；Chevereto + Rclone 适合已有图床的平滑迁移和备份。
- R2 的“文件夹”是逻辑组织，实际对象通过桶、键和 URL 访问；迁移时应保留原图片路径/URL 规律。
- 文章中的额度、支付方式和产品能力具有时间背景，应以 Cloudflare 当前文档为准。
- Chevereto 图片迁移到 R2 的关键是保持 `images/...` 对象键和原 URL 路径一致，再通过自定义域切换域名。
- Rclone 适合把本地目录同步到 R2；`sync` 具有删除目标端多余对象的语义，执行前应确认方向和备份。
- R2 自定义域和公开访问需要单独配置；Rclone 本身不提供自动触发，定时任务或文件监听需要外部工具配合。

## 来源与依据

- 个人原始文章：**《cloudflare教程(八) CF R2功能介绍及基于R2搭建图床的详细教程》**，WordPress Post ID `12452`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12452/`。本页依据原文对图床/对象存储、R2 特点与免费额度、手动/PicGo/Rclone 方案和使用注意事项的说明整理。
- 性质与范围：文章是作者在特定 R2 额度、PicGo/Chevereto 和 Cloudflare 环境下的教程；当前输入未保留完整 API 配置、截图和迁移命令，本页未补写或外部核实当前额度/价格。
- 个人原始文章：**《使用rclone和cloudflare R2打造chevereto的异地容灾图床》**，WordPress Post ID `12163`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12163/`。本页依据原文对 R2 桶/凭证、Rclone 初始化、Chevereto images 路径、同步、自定义域和自动化边界的说明整理。
- 性质与范围：文章是作者在特定 Chevereto、R2、Rclone 和域名环境下的实践；当前输入未保留完整配置/命令，本页未补写或外部核实当前产品行为。

## 相关知识

- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./cloudflare-edge-random-image-api.md)：该页讨论 Worker 动态随机图片 API；本页讨论 R2 作为普通图床和对象存储。
- [边缘图片 API 的访问控制与缓存策略](./edge-image-api-access-control-and-caching.md)：该页讨论图片 API 的限流和缓存；本页补充 R2 存储层和访问控制。
- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./obsidian-picgo-core-chevereto-image-upload.md)：该页讨论 Chevereto 上传链路；本页讨论切换到 R2/S3 的方式。
- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./personal-blog-setup-and-argon-theme.md)：该页把图床作为建站前置；本页展开 R2 图床实现。
