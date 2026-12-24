# LLM Wiki 正式摄入计划（Post ID 降序）

- 生成时间：2026-12-23T08:45:56+08:00
- 模式：只读核对与计划生成；未执行文章摄入
- 排序规则：按 WordPress Post ID 数值从大到小排列
- 同步检查：`scripts/sync-blog-data.sh --check` 退出码 0

## 1. 核对摘要

| 指标 | 数量 |
|---|---:|
| 全部博客文章 | 271 |
| 此前已完成（保留） | 5 |
| 第一阶段已完成（保留） | 5 |
| 已完成合计 | 10 |
| 地图/导航排除 | 7 |
| 原正式清单 | 259 |
| 从原清单移除的第一阶段完成文章 | 5 |
| **剩余待摄入文章** | 254 |

集合关系：`271 全部 − 7 排除 − 10 已完成 = 254 待摄入`。原正式清单 259 篇为“全部 − 7 排除 − 此前已完成 5 篇”；本次再移除第一阶段完成 5 篇，得到 254 篇。

## 2. 已完成文章（10，均不重复摄入）

| Post ID | 正式标题 | 来源阶段 | 任务记录 | 状态 |
|---|---|---|---|---|
| 1 | 从 TrinityCore 开始：为什么我会选择搭建一个属于自己的魔兽世界服务器 | stage1 | `task-20261223-003` | completed |
| 124 | 为什么我选择komga来搭建我的漫画库？ | stage1 | `task-20261223-004` | completed |
| 139 | 群晖NAS HDD数据硬盘自动休眠 | stage1 | `task-20261223-005` | completed |
| 165 | macos开机自动加载SMB分享的网络磁盘 | stage1 | `task-20261223-006` | completed |
| 167 | 使用chevereto给图片增加水印 | stage1 | `task-20261223-007` | completed |
| 13070 | 构建高效且安全的随机图片API：Cloudflare Worker + R2 + KV 实战指南 | legacy | `task-20261222-003` | completed |
| 13517 | WordPress 也能玩命令行：wp-cli 入门与实战 | legacy | `task-20261222-002` | completed |
| 13710 | 声音的觉醒（一）：身体里的乐器——重新认识唱歌的本质 | legacy | `task-20261222-004` | completed |
| 14844 | WordPress 性能优化：从请求处理到内容交付 | legacy | `task-20261222-001` | completed |
| 14860 | Cloudflare AI Search 实战：从博客知识库搭建到实际应用 | legacy | `task-20261222-005` | completed |

此前五篇 `14844`、`13517`、`13070`、`13710`、`14860` 不在原 259 篇正式清单中；第一阶段五篇 `1`、`124`、`139`、`165`、`167` 已从原 259 篇中移除。第一阶段五篇页面与修正任务 `task-20261223-008` 的修正后哈希均匹配。

## 3. 排除文章（7，不进入摄入）

| Post ID | 正式标题 | URI slug | URL |
|---|---|---|---|
| 12021 | 网站地图 | `map` | `/map/` |
| 12097 | 关于我 | `me` | `/me/` |
| 12529 | cloudflare学习地图 | `cloudflaremap` | `/cloudflaremap/` |
| 12713 | AI学习地图 | `aimap` | `/aimap/` |
| 13541 | 博客知识地图 | `roadmap` | `/roadmap/` |
| 13797 | 音乐与声音认知专题地图 | `singingmap` | `/singingmap/` |
| 14764 | WordPress 学习地图 | `wordpressmap` | `/wordpressmap/` |

## 4. 核对与排序检查

- 原始数据 Post ID 唯一：271/271。
- 原正式清单 259 篇与原始盘点集合完全一致。
- 第一阶段完成 5 篇全部从剩余计划中排除。
- 此前完成 5 篇与地图排除 7 篇均未进入剩余计划。
- 剩余 254 篇 ID 唯一，标题和 URL 均逐项匹配 `summary-source.json`。
- 254 篇均有对应 AI 摘要；摘要仅作辅助。
- 降序检查通过：首项 Post ID `14853`，末项 `169`，相邻项严格递减。
- `ingest-state.json` 当前 10 条记录均为 completed；第一阶段任务 003–007 和修正任务 008 均为 completed。

## 5. 254 篇降序执行清单

| 顺序 | Post ID | 正式标题 | 原文 URL |
|---:|---|---|---|
| 1 | 14853 | 六张 SIM 卡、两台手机：一次个人通信方案的重新整理 | `/technology/lifeway14853/` |
| 2 | 14837 | 生命与医学（二）：HIV 与艾滋病——从感染机制到现代医学的攻防战 | `/technology/cognition14837/` |
| 3 | 14831 | Web的形态演化（三）： 页面生命周期的重新定义 | `/technology/cognition14831/` |
| 4 | 14823 | 服务正常，页面却未必正常：一次 WordPress 前端故障排查 | `/technology/homedatacenter14823/` |
| 5 | 14816 | AI时代观察（二）：从算命到人工智能，人类如何从已知推断未知？ | `/technology/cognition14816/` |
| 6 | 14797 | 生命与医学（一）：从细胞到免疫系统——认识人体的防御机制 | `/technology/cognition14797/` |
| 7 | 14773 | 为博客构建“轻量级知识索引”（十）：从知识地图到首次访问提示卡 | `/technology/homedatacenter14773/` |
| 8 | 14755 | 佛教理论系统梳理（三）：如果一切皆由因缘而生，那么“存在”究竟是什么？ | `/technology/cognition14755/` |
| 9 | 14747 | 人类如何理解他人：从行为信号到人性模型 | `/technology/cognition14747/` |
| 10 | 14729 | 从知识获取到能力调用：MCP 如何改变 AI 应用架构 | `/technology/homedatacenter14729/` |
| 11 | 14722 | AI时代观察（一）：通才，不再只是天才的特权 | `/technology/cognition14722/` |
| 12 | 14713 | 文化视角看世界（三）：从日本动漫的演化看社会与文化的变迁 | `/technology/cognition14713/` |
| 13 | 14702 | AI与认知（二）：AI语言能力——从表象到机制 | `/technology/cognition14702/` |
| 14 | 14690 | AI时代个人博客的价值重构（二）：从内容记录到数字人格——如何让 AI 理解“我是谁” | `/technology/cognition14690/` |
| 15 | 14664 | 个人知识工程（二）：从认知结构到知识工程——为什么知识需要被结构化？ | `/technology/homedatacenter14664/` |
| 16 | 14651 | AI Agent 时代，Cloudflare Precursor 正在重新定义 Bot 防护 | `/technology/homedatacenter14651/` |
| 17 | 14641 | WordPress 7.0.3 升级后联网请求失败：一次 SSRF 防护与 Fake-IP 冲突的排查 | `/technology/homedatacenter14641/` |
| 18 | 14627 | 个人知识工程（一）：从文章索引到知识结构——一次 AI 协作探索个人知识体系的实践 | `/technology/homedatacenter14627/` |
| 19 | 14616 | 为博客构建“轻量级知识索引”（九）：基于系列数据的全站内容导航 | `/technology/homedatacenter14616/` |
| 20 | 14601 | AI 语义空间探索（三）：AI 如何判断两个向量是否相似？ | `/technology/homedatacenter14601/` |
| 21 | 14585 | Web的形态演化（二）：页面生成的迁移与分配 | `/technology/cognition14585/` |
| 22 | 14554 | AI 语义空间探索（二）：从一个词到一篇文章——语义向量是如何生成的 | `/technology/homedatacenter14554/` |
| 23 | 14464 | 为博客构建“轻量级知识索引”（八）：右侧菜单——语义空间与分类体系的统一组织机制 | `/technology/homedatacenter14464/` |
| 24 | 14445 | 为博客构建“轻量级知识索引”（七）：AI摘要与可编辑语义层设计 | `/technology/homedatacenter14445/` |
| 25 | 14419 | 为博客构建“轻量级知识索引”（六）：猜你所想——embedding的真正引入 | `/technology/homedatacenter14419/` |
| 26 | 14334 | 为博客构建“轻量级知识索引”（五）：系列文章导航与阅读路径设计 | `/technology/homedatacenter14334/` |
| 27 | 14310 | 基于 Cloudflare 的 Emby 影视展示站改造：从公网发布到访问体验优化 | `/technology/homedatacenter14310/` |
| 28 | 14289 | AI与认知（一）：AI时代的创作重构——从信息处理到认知协作 | `/technology/cognition14289/` |
| 29 | 14257 | 为博客构建“轻量级知识索引”（四）：基于预计算语义索引的 WordPress 轻量推荐系统设计与实现 | `/technology/homedatacenter14257/` |
| 30 | 14244 | 为博客构建“轻量级知识索引”（三）：JSON 结构与生成脚本的实现 | `/technology/homedatacenter14244/` |
| 31 | 14228 | 为博客构建“轻量级知识索引”（二）：结构设计与构建流程 | `/technology/homedatacenter14228/` |
| 32 | 14204 | 魔兽世界-熊猫人之谜：从体验到理解的一段阶段性旅程 | `/technology/entertainment14204/` |
| 33 | 14191 | 为博客构建“轻量级知识索引”（一）：从内容到结构——低成本的博客脉络演化思路 | `/technology/cognition14191/` |
| 34 | 14183 | 文化视角看世界（二）：从“首尔之春”看韩国民主化——两次中断与一次突破 | `/technology/cognition14183/` |
| 35 | 14164 | Web的形态演化（一）：从页面到内容——WordPress改变了什么？ | `/technology/cognition14164/` |
| 36 | 14154 | 为什么 Bing 的 favicon 看起来像“玄学”？一次从现象到机制的拆解 | `/technology/skill14154/` |
| 37 | 14147 | 文化视角看世界（一）：拉马努金与一个错位的时代——直觉型天才与现代文明的失配 | `/technology/cognition14147/` |
| 38 | 14136 | 从局部到整体：站在”系统”视角看世界 | `/technology/cognition14136/` |
| 39 | 14126 | 让 Embedding 成为基础设施：在 PVE + LXC 中部署独立嵌入服务 | `/technology/homedatacenter14126/` |
| 40 | 14111 | 从零理解 RAG(二)：在 Mac mini 上跑本地 RAG demo——最小架构实战指南 | `/technology/homedatacenter14111/` |
| 41 | 14105 | 电击不是为了“重启心脏”：关于除颤器与起搏器的真相 | `/technology/skill14105/` |
| 42 | 14092 | 声音的觉醒 · 基础篇（三）：音程结构的可视化与历史约定 | `/technology/innerlight14092/` |
| 43 | 14083 | 当白名单成为常态：个人跨境访问的趋势与可持续性分析 | `/technology/homedatacenter14083/` |
| 44 | 14070 | Telegram 新设备登录提示 SMS fee？一次不依赖短信验证码的 Passkey 登录实践 | `/technology/skill14070/` |
| 45 | 14059 | WordPress 邮件机制探索：一次自嗨实验 | `/technology/skill14059/` |
| 46 | 14048 | 声音的觉醒（六）：如何判断自己属于低音、中音还是高音？ | `/technology/innerlight14048/` |
| 47 | 14037 | 理解 iptables：你真正需要掌握的不是规则，而是数据包的流向 | `/technology/skill14037/` |
| 48 | 14026 | 声音的觉醒 · 基础篇（二）：从音名到简谱 | `/technology/innerlight14026/` |
| 49 | 14017 | 声音的觉醒 · 基础篇（一）：音高结构与听觉稳定性 | `/technology/innerlight14017/` |
| 50 | 13800 | 一首歌为什么好听：三维理论解析唱歌的秘密 | `/technology/innerlight13800/` |
| 51 | 13789 | 博客架构的第三次优化：WordPress双活节点调整与数据库导入注意事项 | `/technology/homedatacenter13789/` |
| 52 | 13781 | 声音的觉醒（五）：原 key 迷思——为什么有时候“不按原 key 唱”，反而更能唱出你自己的声音 | `/technology/innerlight13781/` |
| 53 | 13773 | 声音的觉醒（四）：科班声乐体系与普通人自学唱歌的天然断层——语言、方式与结构的差异 | `/technology/innerlight13773/` |
| 54 | 13767 | 声音的觉醒（三）：”高位置”的误区与科学解读 | `/technology/innerlight13767/` |
| 55 | 13762 | 为什么 WordPress 在入门级 VPS 上更容易出现”建立数据库连接时出错”？从数据库到架构的系统性分析 | `/technology/homedatacenter13762/` |
| 56 | 13751 | 声音的觉醒（二）：被误解的声音——高音的错觉与低音的幻觉 | `/technology/innerlight13751/` |
| 57 | 13746 | 为什么我从自建 Umami 迁移到 Umami Cloud？ ——兼谈自部署和托管服务的取舍 | `/technology/homedatacenter13746/` |
| 58 | 13725 | 佛教理论系统梳理（二）：觉醒之树——佛教理论的生长脉络：缘起、五蕴与因果 | `/technology/innerlight13725/` |
| 59 | 13704 | 佛教理论系统梳理（一）：从兴趣到理性理解佛教 | `/technology/innerlight13704/` |
| 60 | 13700 | WordPress 内网 IP 回复评论导致访客无法回复：一场“半成品”的修复折腾记 | `/technology/skill13700/` |
| 61 | 13693 | 算牌之外：电影《决胜 21 点》里的概率思维 | `/technology/skill13693/` |
| 62 | 13677 | emby系列 TinyMediaManager 实战指南：从媒体刮削到多版本检测的完整体验 | `/technology/emby13677/` |
| 63 | 13669 | 行于日常系列 骑行配件经验谈：从折腾到稳定的过程 | `/technology/lifeway13669/` |
| 64 | 13659 | 耳熟能详的老歌，为何比流行新歌更耐听？ | `/technology/innerlight13659/` |
| 65 | 13652 | Obsidian 图片自动上传：PicGo-Core 对接 Chevereto 图床实战 | `/technology/skill13652/` |
| 66 | 13630 | AI 语义空间探索（一）：向量——AI 世界里的通用语言 | `/technology/homedatacenter13630/` |
| 67 | 13618 | AI时代个人博客的价值重构（一）：成为可信知识锚点 | `/technology/homedatacenter13618/` |
| 68 | 13602 | 让 Cloudflare 与 WordPress 缓存联动：Super Page Cache 插件实战指南 | `/technology/homedatacenter13602/` |
| 69 | 13590 | 使用Ollama自建嵌入模型 + Chatbox 知识库实战 | `/technology/homedatacenter13590/` |
| 70 | 13578 | 从零理解 RAG(一)：原理与完整流程解析 | `/technology/homedatacenter13578/` |
| 71 | 13567 | 最便捷的 AI App 前端：Chatbox 全面介绍 + 使用指南 | `/technology/homedatacenter13567/` |
| 72 | 13555 | 国际认可度极高的 ChatGPT API 中转方案：OpenRouter 全面解析 + 国内支付指南 | `/technology/homedatacenter13555/` |
| 73 | 13549 | Stripe 收款指南：国内用户如何注册、激活并绑定有效提现账户 | `/technology/skill13549/` |
| 74 | 13534 | WordPress 健康检查接口优化：使用 204 响应打造探活插件 | `/technology/homedatacenter13534/` |
| 75 | 13504 | WordPress多活架构(简版)在个人博客中的落地方案 | `/technology/homedatacenter13504/` |
| 76 | 13475 | 用 rsync 优雅解决跨国 VPS 文件同步的顽疾 | `/technology/homedatacenter13475/` |
| 77 | 13463 | 友善 NanoPi 系列软路由选型与刷机：R2S Plus + FriendlyWrt 实战 | `/technology/homedatacenter13463/` |
| 78 | 13447 | 用 X-WRT 改造退役小主机：主路由的另类选择 | `/technology/homedatacenter13447/` |
| 79 | 13434 | 用 Cloudflare Worker 解决 WordPress 多活架构中的评论同步难题 | `/technology/homedatacenter13434/` |
| 80 | 13421 | WordPress网站通过Simply Static插件实现站点静态化 | `/technology/homedatacenter13421/` |
| 81 | 13412 | 从 dnsmasq 到 smartdns：打造一个靠谱的家庭 DNS 国内外查询分流系统 | `/technology/homedatacenter13412/` |
| 82 | 13400 | 数据变更感知到自动导出：构建 WordPress 双活同步自动化运维的最后一跳(已废弃) | `/technology/homedatacenter13400/` |
| 83 | 13384 | 自建”非直连”科学节点的架构与原理：sing-box 与 Cloudflare 的组合实践 | `/technology/homedatacenter13384/` |
| 84 | 13376 | dnscrypt-proxy(v2.1.8) 多场景配置指南：从上游部署到下游集成 | `/technology/homedatacenter13376/` |
| 85 | 13360 | 博客架构的第二次重构：VPS搬家引发的服务迁移与双活容灾实践 | `/technology/homedatacenter13360/` |
| 86 | 13334 | 我的博客安全性评估(上)：测试工具准备篇之Kali Linux安装及初始化 | `/technology/homedatacenter13334/` |
| 87 | 13305 | 基于 HTTP 代理的轻量旁路网关搭建：redsocks2 + iptables 实战指南 | `/technology/homedatacenter13305/` |
| 88 | 13292 | 使用Sassy Social Share插件为WordPress添加社交分享按钮 | `/technology/homedatacenter13292/` |
| 89 | 13256 | Cloudflare 监控告警组合实战：运行状况检查 + 事件警报带来的轻量化运维体验 | `/technology/homedatacenter13256/` |
| 90 | 13224 | 通过 Cloudflare 实现精准缓存清除：Cache-Tag 与前缀方式实战 | `/technology/homedatacenter13224/` |
| 91 | 13215 | “API Shield” 深度解析：构建更安全的 Cloudflare API 防护体系 | `/technology/homedatacenter13215/` |
| 92 | 13204 | WordPress 图标字体优化：本地托管 FontAwesome，告别 API 限制 | `/technology/homedatacenter13204/` |
| 93 | 13181 | Cloudflare Worker + KV：打造 WordPress 云端文章阅读统计 | `/technology/homedatacenter13181/` |
| 94 | 13164 | Cloudflare APO 缓存失效解析：Cf-Cache-Status BYPASS 的原因与解决方案 | `/technology/homedatacenter13164/` |
| 95 | 13116 | Cloudflare Pro 深度体验：从 Free 到 Pro，到底值不值得升级？ | `/technology/homedatacenter13116/` |
| 96 | 13092 | 优化网站加载速度：通过 Cloudflare Zaraz 实现第三方脚本的云端加载及管理 | `/technology/homedatacenter13092/` |
| 97 | 13054 | Roxy-WI部署与 HAProxy 实战：图形化管理的全新体验 | `/technology/homedatacenter13054/` |
| 98 | 12964 | HAProxy 实战教程：多场景部署与常用功能配置解析 | `/technology/homedatacenter12964/` |
| 99 | 12925 | 从 QUIC 到 HTTP2：打造更隐秘与稳定的Cloudflare Tunnel方案 | `/technology/homedatacenter12925/` |
| 100 | 12902 | 揭秘WordPress加速的”障眼法”：Instant.page 的极简优化之道 | `/technology/homedatacenter12902/` |
| 101 | 12880 | Traefik文件动态配置实战：本地网络负载均衡的高效实现 | `/technology/docker12880/` |
| 102 | 12865 | Rank Math SEO 设置与优化：从安装到常用功能模块介绍 | `/technology/homedatacenter12865/` |
| 103 | 12840 | 2024.12.25攻击简报：目前最大规模DDoS攻击记录 | `/technology/homedatacenter12840/` |
| 104 | 12829 | Cloudflare Tunnel建站的潜在隐患:非标准端口及对SEO的影响 | `/technology/homedatacenter12829/` |
| 105 | 12805 | Mac上免费的入门级本地AI图像生成工具(下篇)：Draw Things安装及使用教程 | `/technology/homedatacenter12805/` |
| 106 | 12799 | 一个”馒头”引发的血案:记因为升级tailscale而引发的这几天博客访问异常的现象 | `/technology/homedatacenter12799/` |
| 107 | 12788 | Mac上免费的入门级本地AI图像生成工具(上篇)：Diffusion Bee设置参数详解与实操演示 | `/technology/homedatacenter12788/` |
| 108 | 12771 | 破解WordPress AJAX的防护难题：利用Cloudflare Tunnel实现网站正常访问与攻击流量的”分流”防护 | `/technology/homedatacenter12771/` |
| 109 | 12759 | Policr Mini实战：构建安全高效的Telegram群验证系统 | `/technology/homedatacenter12759/` |
| 110 | 12726 | 在 Mac mini(M4 Pro)上部署 Llama 3.2：通过 Ollama 实现高效运行与跨域访问优化全攻略 | `/technology/homedatacenter12726/` |
| 111 | 12718 | AI多模态的模型梳理：从文字生成图像、视频等到chatgpt-web-midjourney-proxy实操 | `/technology/homedatacenter12718/` |
| 112 | 12702 | 打造私有AI：基于Ollama在本地搭建开源大语言模型的详细教程 | `/technology/homedatacenter12702/` |
| 113 | 12697 | 解锁Lobechat的全部潜能：从设置到实战的完整攻略 | `/technology/homedatacenter12697/` |
| 114 | 12690 | debian系列 释放你的磁盘空间：Linux存储空间清理与优化指南 | `/technology/debian12690/` |
| 115 | 12677 | 开启AI之旅：本地大语言模型UI与大语言模型API供应商的入门详解 | `/technology/homedatacenter12677/` |
| 116 | 12665 | WordPress聊天机器人插件”AI Engine”的功能探索及内置工具的研究 | `/technology/homedatacenter12665/` |
| 117 | 12627 | 告别”SSL证书即将过期”的烦恼：acme.sh原理介绍及详细使用教程 | `/technology/homedatacenter12627/` |
| 118 | 12613 | 新协议”MASQUE”震撼来袭，WARP”暂时”满血复活！ | `/technology/homedatacenter12613/` |
| 119 | 12586 | 基于开源大语言模型UI框架:Lobechat的详细部署教程 | `/technology/docker12586/` |
| 120 | 12554 | 从Cloudflare CDN实现网站加速访问的”核心理念与实践”谈大家耳熟能详的”自选IP”、”优选IP”、”优选域名” | `/technology/homedatacenter12554/` |
| 121 | 12540 | 从零开始搭建个人博客之完整攻略(最低成本) | `/technology/homedatacenter12540/` |
| 122 | 12522 | cloudflare教程(十)最终章 重定向功能介绍及多场景配置教程 | `/technology/homedatacenter12522/` |
| 123 | 12507 | cloudflare教程(九) Zero Trust常用功能介绍及多场景使用教程 | `/technology/homedatacenter12507/` |
| 124 | 12490 | WordPress极速搭建个人博客之零基础新人直升大礼包 | `/technology/homedatacenter12490/` |
| 125 | 12466 | WordPress 上传文件大小超过php.ini限制问题的解决方案汇总 | `/technology/skill12466/` |
| 126 | 12452 | cloudflare教程(八) CF R2功能介绍及基于R2搭建图床的详细教程 | `/technology/homedatacenter12452/` |
| 127 | 12422 | cloudflare教程(七) CF worker功能介绍及基于worker实现”乞丐版APO for WordPress”功能加速网站访问的实操、验证及相关技术原理研究 | `/technology/homedatacenter12422/` |
| 128 | 12413 | WordPress站点实现多语言自动翻译及多语言SEO最佳实践(GTranslate及TranslatePress) | `/technology/homedatacenter12413/` |
| 129 | 12361 | cloudflare教程(六) CF Cache Rules(缓存规则)功能介绍及详细配置教程 | `/technology/homedatacenter12361/` |
| 130 | 12344 | cloudflare教程(五) DDoS攻击介绍及CF DDoS防护配置教程 | `/technology/homedatacenter12344/` |
| 131 | 12336 | cloudflare教程(四) CF WAF功能介绍及详细配置教程 | `/technology/homedatacenter12336/` |
| 132 | 12329 | cloudflare教程(三) 如何进入CF的边缘网络及如何选择适合的回源方式 | `/technology/homedatacenter12329/` |
| 133 | 12320 | cloudflare教程(二) CF整体方案流量序列中各技术节点功能简介 | `/technology/homedatacenter12320/` |
| 134 | 12311 | wordpress遭遇”此站点遇到了致命错误”问题的处理方式 | `/technology/skill12311/` |
| 135 | 12303 | cloudflare教程(一) CF相关介绍及其对个人站长的助益 | `/technology/homedatacenter12303/` |
| 136 | 12297 | emby系列 emby进阶功能不完全指南 | `/movie/emby12297/` |
| 137 | 12289 | 适用于家庭环境的威联通(QNAP)可扩展且兼顾高性价比存储方案 | `/technology/homedatacenter12289/` |
| 138 | 12280 | 由Ajax跨域问题开始的对当下Web开发核心基础概念的梳理(非程序员视角) | `/technology/homedatacenter12280/` |
| 139 | 12266 | 谈谈Safari浏览器中的”欺骗性网站警告”功能 | `/technology/skill12266/` |
| 140 | 12258 | 使用Amazon SES代发邮件之详细教程 | `/technology/homedatacenter12258/` |
| 141 | 12252 | 独立个人博客搭建及避坑指南 | `/technology/homedatacenter12252/` |
| 142 | 12243 | 使用cloudflare+resend+gmail打造免费的个人级企业邮箱 | `/technology/homedatacenter12243/` |
| 143 | 12230 | umami(2.11.3)详细搭建教程 | `/technology/homedatacenter12230/` |
| 144 | 12219 | 配置代理解决docker pull命令无法拉取镜像的问题 | `/technology/skill12219/` |
| 145 | 12211 | wordpress启用多站点模式并进行老站点到新站点的数据迁移 | `/technology/homedatacenter12211/` |
| 146 | 12198 | 从这次家里被断网谈当下个人博客建站的可选方式 | `/technology/homedatacenter12198/` |
| 147 | 12188 | 活用cloudflare tunnel实现wordpress主站点故障时灾备站点自动接管 | `/technology/homedatacenter12188/` |
| 148 | 12174 | wordpress多节点”半自动”、”近乎”实时同步方案 | `/technology/homedatacenter12174/` |
| 149 | 12163 | 使用rclone和cloudflare R2打造chevereto的异地容灾图床 | `/technology/homedatacenter12163/` |
| 150 | 12153 | chevereto图床多节点定时自动同步教程 | `/technology/homedatacenter12153/` |
| 151 | 12145 | 使用hexo搭建静态博客并部署到到cloudflare pages | `/technology/homedatacenter12145/` |
| 152 | 12126 | 压力测试成功完成！感谢兄弟的帮忙，已经可以了！ | `/technology/homedatacenter12126/` |
| 153 | 12120 | 二次攻击！新形势下内部博客访问流程的优化 | `/technology/homedatacenter12120/` |
| 154 | 12110 | 从技术的角度分析工信部备案系统的实现原理 | `/technology/skill12110/` |
| 155 | 12100 | 采用腾讯云COS+CDN实现高性价比的静态页面托管(需备案域名) | `/technology/homedatacenter12100/` |
| 156 | 12054 | 使用github+cloudflare pages为www导航页搭建新家 | `/technology/homedatacenter12054/` |
| 157 | 12037 | 惨遭破处！记博客第一次被DDOS攻击 | `/technology/homedatacenter12037/` |
| 158 | 12030 | 从我的博客诞生始末观当下个人博客存在的意义 | `/technology/homedatacenter12030/` |
| 159 | 11968 | Trinitycore系列 修改npcbot机器人的名字为中文名的图文教程 | `/technology/entertainment11968/` |
| 160 | 11955 | PVE 7.4升级8.1的时候”pve-apt-hook”报错导致升级失败问题的解决 | `/technology/skill11955/` |
| 161 | 11952 | 通过wgcloud部署自己的运维监控系统(下)：功能篇 | `/technology/homedatacenter11952/` |
| 162 | 11939 | 使用docker基于syncthing实现多点文件夹同步之详细教程 | `/technology/docker11939/` |
| 163 | 11916 | 云主机上部署cloudflare warp来提高网络访问速度(Linux cli版) | `/technology/homedatacenter11916/` |
| 164 | 11910 | 通过wgcloud部署自己的运维监控系统(上)：搭建篇 | `/technology/homedatacenter11910/` |
| 165 | 11904 | 使用docker基于nginxWebUI搭建图形化的nginx | `/technology/docker11904/` |
| 166 | 11900 | 使用PVE基于Home Assistant OS打造自己的智能设备管理平台 | `/technology/skill11900/` |
| 167 | 11890 | 家庭宽带IPv6公网地址入向访问解决方案探讨 | `/technology/homedatacenter11890/` |
| 168 | 11882 | 使用docker基于lucky搭建简版公网IPv6访问入向网关 | `/technology/docker11882/` |
| 169 | 11873 | OpenWrt软路由系列 docker版openwrt最佳使用方式探讨 | `/technology/ikuai11873/` |
| 170 | 11859 | 软路由系列 爱快+openwrt最佳部署方案探讨(再见吧，旁路由) | `/technology/ikuai11859/` |
| 171 | 11855 | OpenWrt软路由系列 必装软件3剑客：openclash+sftpserver+tailscale安装教程 | `/technology/ikuai11855/` |
| 172 | 11853 | OpenWrt软路由系列 PVE部署OpenWrt(23.05.2)详细教程 | `/technology/ikuai11853/` |
| 173 | 11827 | 使用docker基于nextcloud搭建自己的个人网盘 | `/technology/docker11827/` |
| 174 | 11822 | 使用docker基于coturn搭建自己的stun/turn服务器 | `/technology/docker11822/` |
| 175 | 11813 | wordpress支持多域名访问功能简易设置教程 | `/technology/skill11813/` |
| 176 | 11807 | 使用proxifier让不支持而又需要使用代理的应用走代理(桌面版) | `/technology/homedatacenter11807/` |
| 177 | 11796 | 使用gost搭建自己的代理服务器及转发代理链 | `/technology/homedatacenter11796/` |
| 178 | 11772 | 家庭数据中心IPv4/IPv6双栈网络架构及应用访问流程优化 | `/technology/homedatacenter11772/` |
| 179 | 11617 | 合理利用cloudflare WARP来提高自己访问网站的速度(桌面版) | `/technology/homedatacenter11617/` |
| 180 | 11562 | 使用cloudflare打造使用你自己域名后缀的邮箱小号 | `/technology/homedatacenter11562/` |
| 181 | 11503 | 有公网IP的家庭宽带建站注意事项 | `/technology/homedatacenter11503/` |
| 182 | 11472 | SSL证书一站式管理工具OHTTPS使用教程 | `/technology/homedatacenter11472/` |
| 183 | 11365 | 爱快软路由系列 爱快IPv6功能配置教程 | `/technology/ikuai11365/` |
| 184 | 11257 | 跨设备文本和文件传输方案推荐 | `/technology/skill11257/` |
| 185 | 11092 | 使用docker基于go-file搭建支持用户认证的轻量级文件分享系统 | `/technology/docker11092/` |
| 186 | 10142 | 使用docker基于IT-Tools搭建自己的在线工具箱 | `/technology/docker10142/` |
| 187 | 9943 | docker系列 使用docker基于ADguard home搭建自己的无广告、无污染且支持DOH(DOT)的DNS服务器 | `/technology/docker9943/` |
| 188 | 9156 | 使用docker基于cryptgeon搭建自己的阅后即焚应用 | `/technology/docker9156/` |
| 189 | 8875 | 使用docker基于NPM搭建自己的反向代理 | `/technology/docker8875/` |
| 190 | 8569 | chevereto+PicGo+Obsidian实现高效的图床图片上传及图片url获取 | `/technology/skill8569/` |
| 191 | 8423 | 使用docker基于wordpress架设博客从站点并实现主从站点配置定期备份 | `/technology/docker8423/` |
| 192 | 7812 | 使用docker基于bitwarden搭建自己的密码管理系统 | `/technology/docker7812/` |
| 193 | 7628 | 使用docker基于chevereto搭建属于自己的图床 | `/technology/docker7628/` |
| 194 | 7416 | 通过cloudflare的Origin Rules解决建站有公网IP却没有合法的80、443端口的问题 | `/technology/skill7416/` |
| 195 | 7137 | linux面板系列 使用宝塔linux面板搭建供公众访问的导航页 | `/technology/linuxpanel7137/` |
| 196 | 6719 | 通过tunnel技术，让无公网IP的家庭宽带也能白嫖cloudflare实现快速建站(推荐) | `/technology/skill6719/` |
| 197 | 6526 | 使用docker基于Heimdall搭建自己的专属导航页 | `/technology/docker6526/` |
| 198 | 6071 | 使用IPTVnator搭建基于web的IPTV在线播放平台 | `/technology/docker6071/` |
| 199 | 5849 | 使用docker基于pingvin-share部署轻量级文件共享平台 | `/technology/docker5849/` |
| 200 | 5601 | Trinitycore系列 3.3.5版本npcbot常用命令 | `/technology/entertainment5601/` |
| 201 | 5518 | linux面板系列 基于宝塔面板以源码方式部署V免签 | `/technology/linuxpanel5518/` |
| 202 | 3911 | 通过国内备案云主机白嫖cloudflare实现国外快速访问国内站点 | `/technology/skill3911/` |
| 203 | 3408 | 使用docker搭建基于浏览器的DOS怀旧游戏库 | `/technology/docker3408/` |
| 204 | 2775 | emulatorjs模拟器实现按键配置同步 | `/technology/entertainment2775/` |
| 205 | 2650 | 使用docker基于emulatorjs部署web端怀旧游戏模拟器 | `/technology/docker2650/` |
| 206 | 2133 | 使用LXC基于Turnkey-gameserver架设我的世界(Minecraft)基岩版服务器 | `/technology/docker2133/` |
| 207 | 1972 | linux面板系列 使用宝塔面板(nginx)配置peertube(HLS)反向代理 | `/technology/linuxpanel1972/` |
| 208 | 1732 | 搭建基于peertube的私人视频分享平台(下) | `/technology/docker1732/` |
| 209 | 1328 | 搭建基于peertube的私人视频分享平台(上) | `/technology/docker1328/` |
| 210 | 1288 | 爱快软路由系列 实现电信IPTV全媒体播放 | `/technology/ikuai1288/` |
| 211 | 1282 | 搭建基于portainer的图形化docker管理界面 | `/technology/docker1282/` |
| 212 | 1086 | linux面板系列 配置反向代理并使用非443端口进行发布 | `/technology/linuxpanel1086/` |
| 213 | 1071 | 搭建基于umami的网站流量监测系统 | `/technology/docker1071/` |
| 214 | 1050 | 搭建基于bind9的DNS服务器 | `/technology/docker1050/` |
| 215 | 970 | 搭建基于poste.io的邮件服务器 | `/technology/docker970/` |
| 216 | 936 | 虚拟组网技术的运用 | `/technology/homedatacenter936/` |
| 217 | 841 | 搭建基于next-terminal的开源堡垒机 | `/technology/docker841/` |
| 218 | 792 | 搭建家庭数据中心所涉及到的关键应用介绍 | `/technology/homedatacenter792/` |
| 219 | 774 | debian系列 设置命令或脚本开机启动的3种常见方式 | `/technology/debian774/` |
| 220 | 743 | 搭建tailscale DERP server(中继服务器)之傻瓜书 | `/technology/skill743/` |
| 221 | 708 | 使用”All-in-One Video Gallery”插件搭建基于wordpress+minio的简易视频画廊 | `/technology/docker708/` |
| 222 | 632 | 搭建基于minio的私人COS平台 | `/technology/docker632/` |
| 223 | 602 | 浅谈如何选择最适合你的NAS | `/technology/nas602/` |
| 224 | 577 | 浅谈三种虚拟技术：Virtual Machine、LXC、docker | `/technology/homedatacenter577/` |
| 225 | 571 | 我的家庭拓扑结构之变迁 | `/technology/homedatacenter571/` |
| 226 | 546 | emby系列 搭建高清播放机+emby的完美播放解决方案 | `/movie/emby546/` |
| 227 | 499 | 家庭数据中心-内部应用访问流程及知识点梳理 | `/technology/homedatacenter499/` |
| 228 | 488 | 家庭数据中心-应用发布之反向代理篇（下） | `/technology/homedatacenter488/` |
| 229 | 464 | 家庭数据中心-应用发布之反向代理篇（上） | `/technology/homedatacenter464/` |
| 230 | 452 | 搭建基于uptime和bark的应用实时健康监测及报警系统 | `/technology/docker452/` |
| 231 | 445 | linux面板系列 宝塔面板介绍 | `/technology/linuxpanel445/` |
| 232 | 436 | 家庭数据中心-运维工具篇 | `/technology/homedatacenter436/` |
| 233 | 429 | 家庭数据中心-软件环境选择篇 | `/technology/homedatacenter429/` |
| 234 | 417 | 家庭数据中心-硬件选择篇 | `/technology/homedatacenter417/` |
| 235 | 410 | debian系列 PVE中的无特权Linux容器挂载SMB共享目录 | `/technology/debian410/` |
| 236 | 400 | 多拨到底能做什么以及如何最大化多拨的收益 | `/technology/homedatacenter400/` |
| 237 | 388 | 爱快软路由系列 最强多拨软路由：爱快 | `/technology/ikuai388/` |
| 238 | 378 | 家庭数据中心-出口设备如何选择？ | `/technology/homedatacenter378/` |
| 239 | 370 | 为什么需要以及如何搭建家庭数据中心？ | `/technology/homedatacenter370/` |
| 240 | 359 | debian系列 自动开机挂载SMB | `/technology/debian359/` |
| 241 | 350 | Trinitycore系列 3.3.5(24011)版本添加npcbots机器人 | `/game/trinitycore350/` |
| 242 | 347 | debian系列 配置ssh公钥登录 | `/technology/debian347/` |
| 243 | 331 | 强大的局部代理工具：proxychains(cli) | `/technology/skill331/` |
| 244 | 325 | emby系列 为什么我最终选择了emby，而非plex | `/movie/emby325/` |
| 245 | 315 | 手动初始化数据库：新建空库以及给对应用户赋予权限 | `/technology/skill315/` |
| 246 | 310 | emby系列 高端：快速迁移新旧emby服务器的媒体库数据 | `/movie/emby310/` |
| 247 | 299 | debian系列 系统常规初始化步骤整理 | `/technology/debian299/` |
| 248 | 289 | 为nextcloud部署onlyoffice容器 | `/technology/docker289/` |
| 249 | 282 | 解决chevereto部署在反向代理后工作异常的问题 | `/technology/docker282/` |
| 250 | 225 | Trinitycore系列 部署魔兽世界Trinitycore 3.3.5注册网站 | `/game/trinitycore225/` |
| 251 | 222 | 搭建基于shlink的长链转短链工具 | `/technology/docker222/` |
| 252 | 192 | 单容器nginx、单容器php(一个版本)之多站点共用 | `/technology/docker192/` |
| 253 | 180 | Trinitycore系列 魔兽世界Trinitycore 3.3.5(24011)版本搭建傻瓜书 | `/game/trinitycore180/` |
| 254 | 169 | 搭建基于bark server的消息推送服务器 | `/technology/docker169/` |

## 6. 知识整合顺序说明

- 先处理较新文章，以较成熟的知识基础开展后续整合；再向早期文章延伸，补充实践历史、技术细节和认知演化。
- 新旧文章存在差异时，应结合来源、发布时间、环境与具体语境判断，不得简单认定新文章必然正确，也不得因旧文章先发布而自动以其覆盖新认识。
- 新顺序不授权删除或覆盖旧知识；后续摄入仍须遵循来源追溯、适用条件和冲突处理规范。
