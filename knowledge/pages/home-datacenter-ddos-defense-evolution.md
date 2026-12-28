---
title: "家庭数据中心 DDoS 攻击与内部防护演进：Cloudflare、WAF、负载均衡与限流"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理作者家庭数据中心博客在多次 DDoS/HTTP Flood 攻击中的防护演进。当前先记录 Post ID 12126 的压力测试：攻击持续期间，家庭主站 M1 Mac mini 的 CPU 利用率最高约 623%（8 核总量约 800%），但 WordPress 访问和评论在多数时候仍可用；长亭 WAF 未拦截是因为 Cloudflare Tunnel 主机 IP 被加入白名单，去掉白名单后 WAF 恢复工作；作者最终在负载均衡上限制 WordPress 端口最大连接数，而不是在宝塔面板额外加一层并发限制。后续 Post ID 12120 和 12037 将补充二次攻击和首次攻击的复盘，形成连续的内部防护演进记录。

## 详细内容

### 压力测试现象

作者称攻击从凌晨开始持续到次日上午，Cloudflare 收到持续告警；主站 WordPress 所在 M1 Mac mini 的 CPU 利用率最高达到 623%，说明即使 Cloudflare 拦截了大部分外部流量，进入内网的请求仍可能给源站带来明显压力。负载均衡接口的进出流量和 CPU 统计显示了攻击期间的负载变化；Uptime 健康检查也受到影响，但作者本人访问和回复评论多数正常，只是偶尔需要刷新页面。

作者指出，长亭 WAF 在攻击期间没有拦截任何包，后来发现原因是把 Cloudflare Tunnel 所在主机 IP 设置成了白名单；去掉白名单后 WAF 才恢复正常工作。这说明“WAF 没告警”不一定是 WAF 无效，也可能是白名单/规则把流量提前放行；防护链路的配置顺序和可信 IP 范围需要核对。

### 负载均衡限流

作者最终没有采用在宝塔面板上额外限制并发的方式，而是直接在负载均衡设备上对 WordPress 端口设置最大连接数限制，减少一个部署点。其思路是把限流放在更靠近入口、能统一管理连接数的一层，而不是在 WordPress 主机内部再加一层。该做法依赖作者当时的负载均衡设备（Zevenet）和网络拓扑；文章中的完整配置未保留，本页不补写具体连接数或命令。

作者对 Zevenet 社区版的评价是：能提供比 Nginx 更多的统计/管理能力，但免费版图表仍有限，可观察性不足。这个评价是作者当时的使用体验，不代表对所有负载均衡产品的比较。

### 二次攻击复盘：APO、主备切换和并发连接限制

Post ID 12120 记录第二次 HTTP/2 GET Flood：攻击持续约5分钟、请求总数约649万、带宽约23.7G，约为首次攻击的三分之二效果但只用了三分之一时间。作者认为响应能力提升与从自建 Worker-KV 缓存改为 Cloudflare APO 有关：自建方案受 Worker 每日请求额度限制，DDoS 时额度会迅速耗尽；APO 与边缘缓存结合，作者当时认为没有同样的 Worker 请求次数限制，但这属于其当时对产品的理解，具体套餐能力应以当前 Cloudflare 文档为准。

这次攻击暴露了新的问题：站点虽然能打开，但内容变成了旧/不完整版本。原因是主 WordPress 在攻击中被打死，负载均衡把流量切到备用 WordPress，而备用站点尚未同步最新内容；Uptime 监控又指向主站上新加的一个页面，备用站点没有该页面，于是监控显示 down。长亭雷池统计中出现约 61.1% 的 404，作者认为与主站失效、nginxWebUI 切换等待超时和备用站点内容缺失有关。邮件还显示备用 WordPress 在收到流量后触发了自动更新，说明 WordPress/PHP 的计划任务依赖访问触发，备用站点平时无请求时可能长期不更新。

作者总结当时架构：

- **优点：** APO 提升正常访问和攻击响应；Cloudflare Anycast/缓存把大部分攻击挡在边缘，进入家庭数据中心的请求/带宽只占很小比例；Nginx 负载均衡和主备 WordPress 能实现基本故障转移。
- **缺点：** 攻击时瓶颈在主 WordPress 本身，而非 WAF/负载均衡；nginxWebUI 的负载均衡功能简单，健康检查近似 TCP 端口可连接，缺少统计图表；主备站点数据同步频率不足，故障切换后可能提供旧内容。

流程优化有两点：

1. 在长亭雷池 WAF 之前增加宝塔 Nginx，对 WordPress 入口限制总体并发连接数，解决“单 IP 限速拦不住分布式并发”的问题；长亭社区版缺少该能力，直接改其底层 Nginx 又不方便。
2. 用 Zevenet 社区版替代 nginxWebUI 负载均衡，获得更完整的 GUI、扩展性和统计，并将长亭 WAF 的上游从 nginxWebUI 改为 Zevenet VIP/端口。

优化后的内部访问链路为：**Cloudflare Tunnel → 宝塔 Nginx（总并发限制）→ 长亭雷池 WAF → Zevenet 负载均衡 → WordPress 主/备站点**。作者强调这是其家庭数据中心的特定拓扑，不是通用 DDoS 方案；主备数据同步、健康检查页面一致性和负载均衡健康检查能力仍是需要持续验证的边界。

### 首次攻击复盘：分布式 POST、Worker 额度和 Anycast 分流

Post ID 12037 记录作者第一次遭遇 DDoS：Cloudflare 在凌晨连续发出5封攻击通知，攻击从约 2:16 开始，主要持续约15分钟；WAF 日志显示大量来自全球各地的 POST 请求访问博客首页，单个请求的 User-Agent 和内容看起来接近正常浏览器，只是请求在短时间内高度集中。Cloudflare 将流量归入“known bad sources”“HTTP requests trying to impersonate browsers”等5类规则，但作者从日志内容看认为它们本质相似，分类来自 Cloudflare 特征库/分析算法。

攻击期间：

- Cloudflare 的 Anycast 全球边缘把流量分散，最终只有很小一部分进入家庭数据中心；作者认为如果仍使用国内腾讯云 CDN，按其流量上限策略可能在5分钟内触发停服并返回404，造成约1小时不可用，而 Cloudflare 的分散能力避免了同样中断。这个比较是作者基于其腾讯云配置的推算，不是对所有 CDN 的评测。
- 全站速率限制只对同一 IP 的高频请求和指定 URI 有效；攻击中有大量 IP 只发少量请求，因此限速无法覆盖。
- 自建 Worker-KV 的每日10万次请求免费额度在攻击中被耗尽，作者据此认为用 Worker 免费额度做访问优化较脆弱，后来转向 APO。
- 长亭 WAF 没有拦截，最初看似异常；后来确认是 Cloudflare Tunnel 主机 IP 被加入白名单，去掉后 WAF 可正常工作。
- 作者的家庭数据中心缺乏本地流量追溯/分析能力，攻击后只能依赖 Cloudflare 日志，提出需要更完整的本地观测方案。
- 作者猜测手动开启 “I'm Under Attack” 可能减少 Worker 额度消耗，但当时没有验证；这是待核实想法。

## 关键认识

- Cloudflare 边缘防护不能消除所有源站压力；分散/低频的 HTTP Flood 仍可能让家庭主站 CPU 达到很高负载。
- WAF 未拦截不一定是规则无效，Cloudflare Tunnel 主机 IP 白名单等配置可能让流量绕过 WAF；应检查白名单范围和规则顺序。
- 在负载均衡层限制 WordPress 端口最大连接数，比在应用主机内再叠加并发限制更集中，但需要设备能力和正确阈值。
- 压力测试中的 CPU、流量和可用性数据是作者特定硬件/拓扑下的观察，不能外推为所有家庭数据中心的容量。
- Zevenet 等工具的统计能力有限，会影响攻击期间的观察和调优；防护效果需要结合监控、WAF、负载均衡和源站日志判断。
- 第二次攻击中 APO 与边缘缓存提升了响应，但主 WordPress 仍可能被打死；故障切换后若备用站点未同步最新内容，会出现“服务可用但内容错误”。
- 健康检查 URL 必须在主备站点都存在，否则负载均衡切换后监控会误判；WordPress/PHP 计划任务依赖访问触发，备用节点长期无流量时可能滞后。
- 单 IP 限速无法解决分布式并发；在 WAF 前增加 Nginx 总并发限制，并用 Zevenet 替代简单负载均衡，是作者针对其拓扑的优化。
- 首次攻击是分布式 POST 请求访问首页，单个请求看似正常；全站速率限制对大量单请求 IP 无效，Cloudflare Anycast 分流和 WAF 日志成为主要观察手段。
- 自建 Worker-KV 每日10万请求额度在攻击中被耗尽，说明免费额度不适合作为抗攻击的核心缓存方案；长亭 WAF 未拦截也可能是白名单配置所致。
- 家庭数据中心缺少本地流量追溯能力；Anycast 分流能避免 CDN 流量阈值停服，但不能替代源站内部限流和可观测性。

## 来源与依据

- 个人原始文章：**《压力测试成功完成！感谢兄弟的帮忙，已经可以了！》**，WordPress Post ID `12126`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12126/`。本页依据原文对持续攻击、CPU/流量/健康检查、长亭 WAF 白名单、负载均衡端口连接数限制和 Zevenet 统计的说明整理。
- 性质与范围：文章是作者在特定家庭数据中心、Cloudflare、长亭 WAF、Zevenet 和 M1 Mac mini 环境下的攻击记录；当前输入未保留完整配置和图表，本页未补写或外部核实设备能力。
- 个人原始文章：**《二次攻击！新形势下内部博客访问流程的优化》**，WordPress Post ID `12120`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12120/`。本页依据原文对第二次攻击规模、APO/Worker、主备切换、404/监控、Nginx 并发限制和 Zevenet 割接的说明整理。
- 性质与范围：文章是作者在特定家庭数据中心、Cloudflare APO、长亭 WAF、nginxWebUI/Zevenet 和 WordPress 多节点环境下的攻击复盘；当前输入未保留完整配置和图表，本页未补写或外部核实当前产品能力。
- 个人原始文章：**《惨遭破处！记博客第一次被DDOS攻击》**，WordPress Post ID `12037`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12037/`。本页依据原文对首次攻击时间、WAF 分类、分布式 POST、速率限制、Worker 额度、长亭白名单、Anycast 分流和本地追溯的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare Free、Worker-KV、长亭 WAF、家庭数据中心和国内 CDN 经验下的攻击记录；当前输入未保留完整日志和截图，本页未补写或外部核实当前产品能力。

## 相关知识

- [Cloudflare WAF 与 DDoS 防护：攻击类型、配置和残余风险](./cloudflare-waf-and-ddos-protection.md)：该页提供 DDoS/WAF 的理论框架；本页记录家庭数据中心的实际压力测试。
- [WordPress admin-ajax.php 遭受大规模 DDoS：Cloudflare、内网 WAF 与源站分层](./cloudflare-ddos-incident-admin-ajax.md)：该页记录 admin-ajax 攻击；本页补充家庭内部负载均衡限流。
- [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./wordpress-availability-monitoring-and-frontend-incident.md)：该页讨论监控与用户体验；本页补充攻击期间健康检查和可用性观察。
