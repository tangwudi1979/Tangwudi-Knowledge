---
title: "WordPress admin-ajax.php 遭受大规模 DDoS：Cloudflare、内网 WAF 与源站分层"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章是作者对一次针对博客 `/wp-admin/admin-ajax.php` 路径的大规模 DDoS 攻击的简报。攻击发生在凌晨，Cloudflare 拦截了绝大部分请求，但部分未达到全局速率限制的请求仍进入内网 WAF，少量最终到达 WordPress 源站；作者因此重启 WordPress Docker，并认为现有 admin-ajax 容忍度太高、内网 WAF 和负载均衡仍有必要保留。文章同时观察到 Cloudflare 统计的“未缓存请求”约18.29k，而内网 WAF 记录接近200万，作者推测与 Cloudflare 排除被拦截请求、攻击工具重试或统计口径差异有关。本页是作者在特定 Cloudflare Free/内网 WAF/WordPress 环境下的攻击记录，不构成通用 DDoS 防护方案。

## 详细内容

Post ID 12771 进一步记录了一个围绕同一类 admin-ajax 入口的持续攻击案例：攻击者通过低频、多 IP、慢速请求绕过 Cloudflare 全局速率限制，并利用 TranslatePress 的 AJAX 路径间接放大请求。作者最终把正常页面、`/wp-admin/admin-ajax.php` 和 TranslatePress 的 `/wp-content/plugins/translatepress-multilingual/includes/trp-ajax.php` 按 URI 路径分流到内网不同站点，再分别设置频率限制；这说明同一公开入口的防护需要同时考虑正常功能、攻击路径和可用的分流层。

### 攻击规模与目标

作者记录的攻击时间为凌晨3点到6点，是当时遇到的最高记录。文章展示攻击请求数、攻击带宽、攻击者数量、来源和请求最多的 IP，但当前摄入输入未保留截图和具体数值，只保留作者对攻击规模和统计差异的文字描述。

攻击直接针对 WordPress 的 `/wp-admin/admin-ajax.php`。作者解释，WordPress 评论功能依赖 AJAX 调用，因此不能简单对该路径启用托管质询，否则正常评论也会被影响；此前攻击主要通过 TranslatePress 的 AJAX 调用间接发生，作者已经堵住那条路径，这次则是直接攻击 admin-ajax。这个场景说明，WordPress 中承担正常交互的公开端点也可能成为 DDoS 入口，防护策略必须在安全与功能可用性之间权衡。

### Cloudflare、内网 WAF 和源站的分层

作者观察到攻击流量经过多层：

- **Cloudflare：** 拦截了大部分攻击，但仍有未达到全局速率限制的请求继续向后；
- **内网 WAF：** 过滤了部分进入内网的请求，但仍有少量到达源站；
- **WordPress 源站：** 作者因攻击影响重启 WordPress Docker，说明源站仍承受了部分压力。

作者认为自己对 admin-ajax 的容忍度太高，后续不能留下这些口子；同时提到 Cloudflare Free 账户可看的统计信息太少，内网免费 WAF 功能也有限，之前因资源考虑去掉 WAF 后的负载均衡，现在认为仍有恢复必要。这些都是作者基于本次攻击的个人判断，具体规则和产品能力需要按当前环境核实。

### 统计差异与可能原因

作者注意到 Cloudflare 统计中“未缓存请求”约18.29k，而内网 WAF 记录接近200万，数量级差异很大。作者提出三种可能：

- Cloudflare 可能把被 WAF、速率限制或 DDoS 防护拦截的请求排除在“未缓存请求”统计之外；
- 攻击工具可能在收到429或其他限制响应后自动重试，源站/内网看到多次，而 Cloudflare 只统计初始请求；
- 其他统计口径或处理阶段差异。

作者表示这些细节“不重要”，但该现象提醒我们：不同层级的日志和统计不能直接横向比较，判断攻击规模时需要理解各层统计定义。当前输入未提供原始图表，无法进一步验证作者推测。

### 事件后的防护反思

作者认为这次攻击暴露了 admin-ajax 路径容忍度过高的问题，计划收紧速率限制/规则，并考虑恢复 WAF 后的负载均衡；同时指出 Cloudflare Free 统计和内网免费 WAF 的可见性/功能有限。文章没有给出完整的攻击者画像、攻击类型细节或最终防护配置，不能据此推断 Cloudflare 或内网 WAF 已完全解决问题。任何 DDoS 防护都应结合实际业务、正常评论流量、Cloudflare/内网设备能力和服务条款进行分层设计，不能为了拦截攻击而直接阻断正常用户交互。

### 通过 URI 路径拆分 admin-ajax 与翻译请求

作者遇到的攻击不是传统 HTTP Flood，而是以每秒几个到十几个请求的低频、多 IP 请求持续冲击 WordPress 的 AJAX 入口。Cloudflare Free 的全局速率限制阈值需要兼顾正常站点访问，无法同时针对 admin-ajax 单独设得足够低；直接阻止或使用托管质询又会影响评论、点赞和翻译等正常功能。作者还观察到，攻击可能伪装成搜索引擎蜘蛛，部分请求会穿透到内网 WAF；这只是其当时环境下的观察，文章明确表示没有专门验证。

作者把问题拆成直接和间接两类：直接攻击以 `/wp-admin/admin-ajax.php` 为目标；间接攻击则高频调用 TranslatePress 的 `/wp-content/plugins/translatepress-multilingual/includes/trp-ajax.php`，而该插件调用最终也会经过 WordPress 的 AJAX 入口。内层 Wordfence 免费版可以限制单 IP 请求频率、封锁 IP 和扫描恶意文件，但作者不赞成在 WordPress 内层承担主要攻防，因为即使拦截成功也会消耗 WP 性能，且未必能全部拦住。

最终方案利用 Cloudflare Tunnel 的 Public Hostname 路径匹配：同一个子域名下，具体 URI 路径的 Public Hostname 可以和不带路径的默认规则共存，且序列号越小优先级越高。作者把正常博客页面、admin-ajax 和 TranslatePress AJAX 分别指向内网长亭雷池 WAF 上的三个站点，并为三个站点设置不同的 CC/高频请求阈值。文章给出的 `50080`、`50081`、`50082` 是作者当时的端口示例，具体阈值和规则需要按实际环境设置；作者还明确说明长亭雷池并非必需，Nginx 或其他支持站点级速率限制的反向代理也可以实现同类分流。

在作者的实践中，先及时封禁 TranslatePress 的高频调用后，admin-ajax 的调用和博客访问统计恢复相对正常；但文章写作时攻击仍在继续，因此这应理解为特定环境下的缓解效果，而不是对所有攻击的彻底解决。

## 关键认识

- WordPress 的公开 AJAX 端点可能成为 DDoS 入口，但评论等功能依赖它，不能简单用托管质询或全量阻断处理。
- 分层防护中 Cloudflare、内网 WAF 和源站看到的请求数量可能因拦截、重试和统计口径而差异巨大，不能直接对比。
- 攻击可以迫使作者重启 WordPress，说明即使边缘拦截大部分流量，源站仍可能因少量穿透请求或资源压力受到影响。
- 作者认为 admin-ajax 容忍度过高，需要收紧规则并考虑恢复 WAF 后的负载均衡；这属于个人事件反思，不是通用配置结论。
- Cloudflare Free 统计和内网免费 WAF 的可见性有限；事件记录本身不构成完整攻击分析或防护验证。
- Cloudflare Tunnel 可以用 URI 路径把正常页面、admin-ajax 和第三方 AJAX 路径分流到不同内网站点，从而分别设置频率限制；具体端口、阈值和规则应结合环境验证。
- 对 admin-ajax 的防护不能只依赖全量阻断或托管质询，评论等功能依赖该入口；作者的分流方案仍以正常功能可用为前提。
- 作者明确说明长亭雷池不是必需，Nginx 等支持站点级限速的反向代理也可承担分流后的限流职责。

## 来源与依据

- 个人原始文章：**《2024.12.25攻击简报：目前最大规模DDoS攻击记录》**，WordPress Post ID `12840`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12840/`。本页依据原文对攻击时间、admin-ajax 目标、Cloudflare/内网 WAF/源站分层、统计差异和事件反思的说明整理。
- 个人原始文章：**《破解WordPress AJAX的防护难题：利用Cloudflare Tunnel实现网站正常访问与攻击流量的”分流”防护》**，WordPress Post ID `12771`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12771/`。本页依据原文对低频多 IP 攻击、admin-ajax/TranslatePress 间接攻击、Tunnel URI 路径分流、内网 WAF 阈值和 Nginx 替代方案的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare Free、内网 WAF、WordPress 和家庭网络环境下的攻击简报，不是完整 DDoS 分析报告或防护规范；当前输入未保留攻击图表和具体统计值，本页未补写或开展外部核实。文章中的端口、阈值、攻击效果和穿透观察均带有当时环境与未验证边界。

## 相关知识

- [Cloudflare Free 与 Pro 的取舍：速度、APO、WAF、Bot 与可观测性](./cloudflare-free-vs-pro-tradeoffs.md)：该页比较 Free/Pro 的 WAF、Bot 和日志可见性；本页记录 Free 统计有限背景下的一次 admin-ajax DDoS 事件。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页记录 Tunnel 的传输选择与边缘入口端口边界；本页承载 Public Hostname URI 路径分流和 admin-ajax/TranslatePress 限流案例。
