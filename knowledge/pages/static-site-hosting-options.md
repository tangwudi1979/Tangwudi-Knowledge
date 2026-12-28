---
title: "静态站点托管：Hexo、GitHub、Cloudflare Pages 与国内 COS/CDN 路线"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理个人静态站点的托管路线。Post ID 12145 记录用 Hexo + GitHub + Cloudflare Pages 搭建静态博客：Hexo 在本地生成静态页面，GitHub 保存源码，Cloudflare Pages 关联仓库自动构建部署，适合作为动态 WordPress 的镜像/备用站点；后续 Post ID 12054 将补充 GitHub + Cloudflare Pages 导航页实践，Post ID 12100 将补充备案域名下腾讯云 COS + CDN 的国内静态托管路线。静态站点免数据库、易缓存、可托管在免费平台，但需要自行处理发布流程、评论/搜索、主题/插件兼容和缓存清理。

## 详细内容

### 为什么用静态博客做镜像

作者使用 WordPress 一段时间后，认识到动态博客依赖数据库、页面动态生成、CDN 缓存和评论/搜索扩展复杂；静态博客则可以生成纯 HTML/CSS/JS，适合直接放到免费静态托管平台，理论上更抗攻击、更容易缓存和长期在线。作者不打算短期替换主力 WordPress，而是希望有一个“家庭主/备站点都断电断网时仍可访问”的静态镜像，重点保留博文内容，评论和搜索可以暂时另想办法。

作者选择 Hexo，主要因为其基于 Node.js、原生支持 Markdown、主题/插件生态丰富，并可通过插件导入 WordPress 文章；代价是本地环境需要 Node/npm，迁移环境时要重新配置，且静态站点功能扩展通常不如 WordPress 插件方便。

### 本地 Hexo + GitHub

流程是：安装 Node.js（npm 随 Node 安装）、确认 `node`/`npm` 版本、安装 Hexo、创建并初始化 Hexo 工作目录；然后用 GitHub Desktop 或 Git 将 Hexo 目录初始化为 GitHub 仓库并推送。作者使用 GitHub Desktop 是为了利用已有图形界面，文章也说明传统方式需要 Git、SSH 公钥和 `hexo-deployer-git` 插件。

本地可通过 Hexo 的预览服务查看站点。作者提醒，Hexo 主题若用 `git clone` 引入，可能被 Git 当成子模块导致推送/版本状态问题；他更倾向下载主题 ZIP 后解压到 `themes` 目录并手动管理。

### Cloudflare Pages 自动构建

在 Cloudflare Pages 中关联 GitHub 仓库，设置构建命令和输出目录，并在环境变量中指定与本地一致的 Node/npm 版本（作者指出平台默认版本可能过低）。每次向 GitHub 仓库推送，Cloudflare Pages 会自动构建和部署；之后再配置自定义域名。该流程把源码托管、构建和 CDN 发布分开：GitHub 负责版本，Cloudflare Pages 负责构建和边缘分发。

### 主题、搜索和首页全屏

作者以 Argon 的 Hexo 版为例：下载主题到 `themes/argon`，复制主题配置示例并修改 `_config.yml`/主题配置，安装搜索插件，在 Hexo 配置中启用主题；推送后 Cloudflare Pages 自动部署。Argon 的 Hexo 版功能少于 WordPress 版，作者通过修改 `index.ejs` 和 `style.css` 增加首页全屏背景（hero-banner），并使用随机图片 API 作为背景图。修改 CSS/JS 后要清理 Cloudflare 缓存，且不能只清首页缓存，否则浏览器可能继续使用旧样式；具体实现代码在当前输入中未保留，本页不补写。

### 腾讯云 COS + CDN 的国内静态托管路线

Post ID 12100 记录面向国内备案域名的静态页面托管方案：使用腾讯云 COS 存储网页文件，再用腾讯云 CDN 加速和绑定自定义域名。作者选择它，是因为 Cloudflare Pages/GitHub Pages 适合国外/未备案静态站点，但不适合作为国内备案域名 www 主页的长期方案；Gitee Pages 等国内免费方案又有实名、审核、更新失败和自定义域名收费等限制。

流程大致是：

1. **前置条件：** 域名已完成 ICP 备案；国内 CDN 加速域名通常要求备案，未备案域名会被拒绝。
2. **创建 COS 存储桶：** 选择地域和访问权限，上传网页目录；若要根路径直接访问，需要把网页文件放到桶根路径/配置静态网站索引。
3. **上传文件：** 控制台可直接上传单个文件，压缩包解压可能收费；也可用 COSBrowser 等工具。作者为少量静态页面手动上传，未引入持续集成。
4. **配置静态网站：** 若使用腾讯云 CDN，可通过 COS 默认域名/内网回源；若使用非腾讯 CDN，需要开启 COS 静态网站功能并配置索引/错误页等。
5. **配置 CDN：** 可在 COS 控制台为桶添加自定义 CDN 加速域名，或在腾讯云 CDN 中直接添加域名；取得 CNAME 后，在 DNS 中添加 CNAME 记录。
6. **安全与成本：** COS 外网流量和请求可能产生费用；通过腾讯 CDN 回源 COS 的内网请求通常不计外网流量费，但仍需关注 CDN 流量包、存储包、盗链和恶意流量。作者建议按静态页面特点设置访问控制/防盗链/缓存等。

作者总结优缺点：

- **优点：** COS 存储空间便宜，配合 CDN 可减少 COS 外网流量费用；对只放备案检查页或低频静态页的个人站点成本低；国内访问路径比 Cloudflare Pages 更符合备案域名要求。
- **缺点：** COS 控制台的文件管理、版本管理和批量更新不如 Git/CI 方便；内容经常修改时需要自己确认差异并上传；CDN 流量、存储和请求费用仍需监控，不能把“低价”理解为无成本。

文章中的价格、免费额度、存储包和 CDN 流量包具有时间背景，当前输入未保留完整控制台截图和配置参数，本页不补写具体价格或操作值。COS 适合作为最终静态文件存储，若需频繁更新，建议配合 CI/版本管理，而不是完全依赖手工控制台。

### GitHub + Cloudflare Pages 导航页迁移

Post ID 12054 记录作者把静态导航页从家庭数据中心迁到 GitHub + Cloudflare Pages 的实践。动机是博客被攻击后，希望把不需要访问内网数据库的静态页面移出家庭数据中心，减少源站暴露；最终选择 GitHub 作为私有仓库和版本管理，Cloudflare Pages 关联仓库自动构建部署。

作者比较 GitHub Pages 与 Cloudflare Pages：GitHub Pages 通常要求仓库 public，且最终仍要通过自定义域接入 Cloudflare；Cloudflare Pages 可直接关联 GitHub 仓库（支持 private），本地修改后 commit/push，Cloudflare 几秒后触发构建，几分钟内完成部署。作者使用 GitHub Desktop 管理仓库，把网站文件复制到仓库目录后提交/发布；在 Cloudflare Pages 中创建应用、关联 GitHub 账号和仓库、配置构建/输出，再用自定义域绑定 `www` 域名。文章中的完整界面和构建参数未保留，本页不补写。

作者认为 GitHub Pages/Cloudflare Pages 适合个人简单静态站点；需要更完整开发配套时可考虑 Netlify/Vercel。Cloudflare Pages 免费计划每月有构建次数限制（文章称约500次），对低频导航页通常足够；如果仓库频繁提交或构建失败重试，需要关注额度。该方案与 Hexo 静态博客路线的区别是：导航页直接上传静态 HTML，不需要 Hexo 生成；两者都可用 GitHub 版本管理 + Cloudflare Pages 自动部署。

## 关键认识

- 静态博客由本地/CI 生成 HTML，适合免费托管、CDN 缓存和作为动态 WordPress 的镜像；它不依赖数据库，但发布流程、评论/搜索和主题功能需要另行解决。
- Hexo 的本地 Node/npm 环境与 Cloudflare Pages 构建环境应保持一致，否则可能出现构建失败；GitHub 负责版本，Cloudflare Pages 负责自动构建和分发。
- 主题通过 ZIP 手动放入 `themes` 可避免 Git 子模块问题；主题配置、搜索插件和自定义 CSS/JS 需要同步到仓库。
- 修改静态资源后要清理 Cloudflare 缓存，并注意首页缓存之外的 CSS/JS 缓存。
- 本页是 Hexo + GitHub + Cloudflare Pages 路线的作者实践，具体命令、主题代码和构建配置未完整保留，应以当前平台文档为准。
- 国内备案域名的静态托管可使用腾讯云 COS + CDN：COS 存文件、CDN 提供国内加速和自定义域名，但备案、流量/存储费用和防盗链需要管理。
- COS 控制台适合少量静态页，频繁更新需要 COSBrowser/CI/版本管理；CDN 回源 COS 的内网计费与公网直接访问不同，不能混淆。
- GitHub 负责版本管理、Cloudflare Pages 负责自动构建/分发，可把导航页等静态页面移出家庭源站；private 仓库是相对 GitHub Pages 的一个优势。
- Cloudflare Pages 免费计划有构建次数限制，低频静态站点通常够用；GitHub Pages/Cloudflare Pages 适合简单个人站点，复杂站点再考虑 Netlify/Vercel。

## 来源与依据

- 个人原始文章：**《使用hexo搭建静态博客并部署到到cloudflare pages》**，WordPress Post ID `12145`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12145/`。本页依据原文对动态/静态博客取舍、Node/Hexo/GitHub、Cloudflare Pages 构建、Argon 主题、搜索和首页全屏的说明整理。
- 性质与范围：文章是作者在特定 Mac mini、Hexo/Argon 主题和 Cloudflare Pages 环境下的实践；当前输入未保留完整命令、主题代码和构建配置，本页未补写或外部核实当前平台行为。
- 个人原始文章：**《采用腾讯云COS+CDN实现高性价比的静态页面托管(需备案域名)》**，WordPress Post ID `12100`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12100/`。本页依据原文对备案前提、COS 存储桶/上传/静态网站、CDN/CNAME、成本和文件管理边界的说明整理。
- 性质与范围：文章是作者在特定腾讯云 COS/CDN、备案域名和价格环境下的实践；当前输入未保留完整控制台截图和配置，本页未补写或外部核实当前价格/产品能力。
- 个人原始文章：**《使用github+cloudflare pages为www导航页搭建新家》**，WordPress Post ID `12054`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12054/`。本页依据原文对 GitHub 私有仓库、Cloudflare Pages 关联构建、自定义域、构建次数和静态页面迁移的说明整理。
- 性质与范围：文章是作者在特定 GitHub/Cloudflare Pages 和导航页环境下的实践；当前输入未保留完整界面和构建参数，本页未补写或外部核实当前额度/产品能力。

## 相关知识

- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./personal-blog-setup-and-argon-theme.md)：该页讨论动态 WordPress/Argon 路线；本页讨论静态 Hexo 镜像路线。
- [Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级](./cloudflare-cdn-ip-selection.md)：该页讨论 CDN/缓存；本页补充静态托管和 Pages 构建。
- [WordPress 全站静态化：Simply Static 导出、部署与还原边界](./wordpress-static-site-generation-simply-static.md)：该页讨论 WordPress 静态导出；本页讨论原生静态博客方案。
