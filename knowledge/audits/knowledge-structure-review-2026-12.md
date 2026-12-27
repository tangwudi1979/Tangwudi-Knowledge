# LLM Wiki 第二轮知识结构复核：13 个候选页面深度审查（2026-12）

## 1. 复核概况

- **候选页面：** 第一轮审计报告识别出的全部 13 个页面。
- **完整正文阅读：** 13/13 页均已完整阅读正文，包括核心说明、详细内容、关键认识、来源与依据、相关知识；对较长页面采用分段阅读，没有仅依据标题、H3 或首段作出最终判断。
- **来源核查：** 对 13 页的来源文章标题、Post ID、来源分布和“性质与范围”说明进行了逐页核对；未重新读取全部原始文章。涉及作者原始写作意图、是否原本就是系列合集或主承载页选择的判断，已在各页“待核实/待人工确认”中标注。
- **全局交叉验证：** 结合 `knowledge/knowledge-map.md`、候选页面涉及的相关知识页、以及跨页重复检索进行验证；重点检查了 `cloudflare-tunnel` 与 `cloudflare-ddos-incident-admin-ajax`、`wordpress-multisite` 与 `wordpress-multinode-architecture-evolution`、`nextcloud` 与家庭数据中心地图、`local-llm` 与 Chatbox/OpenRouter/Embedding 页面等关系。
- **执行约束：** 本轮只复核并生成本报告，未修改任何现有知识页面、知识地图、规范、模板或来源数据，未执行任何 Git 历史或远程操作。

### 1.1 复核结果总览

| 页面 | 第一轮等级 | 第二轮等级 | 是否确认/调整 |
|---|---|---|---|
| `trinitycore-server-version-and-maintenance.md` | 高 | 高 | 确认成立，问题性质细化 |
| `cloudflare-tunnel-transport-quic-http2.md` | 高 | 高 | 确认成立 |
| `personal-blog-setup-and-argon-theme.md` | 高 | 中 | 部分成立，等级下调 |
| `lightweight-blog-knowledge-index.md` | 高 | 高 | 确认成立 |
| `wordpress-multisite-and-multinode.md` | 中 | 无问题 | 第一轮问题不成立，无需调整 |
| `cloudflare-cache-invalidation-cache-tag-prefix.md` | 中 | 中 | 确认成立 |
| `nextcloud-docker-personal-cloud.md` | 中 | 中 | 确认成立 |
| `iptables-packet-flow-and-docker-boundaries.md` | 中 | 中 | 确认成立 |
| `home-dns-split-routing-dnsmasq-smartdns.md` | 低 | 低 | 确认成立 |
| `emby-media-library-scraping-and-deduplication.md` | 低 | 低 | 确认成立 |
| `local-llm-ollama-and-clients.md` | 低 | 无问题 | 第一轮问题不成立，无需调整 |
| `home-datacenter-architecture-and-application-map.md` | 低 | 无问题 | 第一轮问题不成立，无需调整 |
| `wordpress-multinode-architecture-evolution.md` | 低 | 无问题 | 第一轮问题不成立，无需调整 |

## 2. 逐页复核结果

### 2.1 `trinitycore-server-version-and-maintenance.md`

- **文件路径：** `knowledge/pages/trinitycore-server-version-and-maintenance.md`
- **当前标题：** TrinityCore 私服：版本选择与长期维护
- **第一轮提出的问题：** 高；标题过窄 / 多主题聚合。
- **实际正文体现的核心知识主题：** 围绕 TrinityCore 3.3.5a/WLK 与 master 的选型、长期维护成本，以及 3.3.5 私服的具体操作展开。后 5 个 H3 覆盖 NPCBot 改名、常用命令、添加 NPCBot、注册网站和 24011 安装运行。
- **页面内部主题关系：** 各节共同服务于“TrinityCore 3.3.5 私服搭建与长期维护”这一系列主题：先讲为什么选 3.3.5，再讲维护预期，最后给出具体部署与 NPCBot/注册站操作。主题之间有内在联系，不是互不相关的知识拼接；但页面核心说明和“知识边界”仍把它写成“系列开篇、未展开操作”，与后半部分实际内容矛盾。
- **与其他知识页面的关联及可能重叠：** 没有其他 TrinityCore 专题页；可关联 `minecraft-bedrock-server-lxc.md`（游戏服务器部署）、`wow-mists-of-pandaria-class-mechanics.md`（WoW 玩法）和 `home-datacenter-architecture-and-application-map.md`（家庭基础设施地图）。本页目前没有 `## 相关知识` 段落，跨页关系缺失。
- **第一轮问题判断是否成立：** 部分成立并需要细化：标题与正文范围不匹配成立，但“主题混杂”不准确；页面是同一私服主题下的系列指南，问题在于标题、核心说明和“知识边界”未随后续文章更新。
- **最终问题等级：** 高
- **推荐处理方式：** 重命名；调整章节组织；若后续继续增加部署/运维细节，再评估拆分。
- **具体调整理由：** 标题“版本选择与长期维护”只覆盖前半部分，不能覆盖安装、注册站和 NPCBot 操作；页面自身“知识边界”又与后半部分矛盾。最经济的处理是改名为“TrinityCore 3.3.5 私服搭建与长期维护”，把“知识边界”改为“本页范围”，并补相关知识链接。
- **拆分/迁移边界及影响（如适用）：** 若拆分，建议边界为：①“TrinityCore 版本选择与长期维护”（选型、WLK 评价、维护范围、知识边界）；②“TrinityCore 3.3.5 部署、NPCBot 与注册站”（NPCBot 改名/命令/添加、WoWSimpleRegistration、24011 安装运行）。拆分后需在 `minecraft-bedrock-server-lxc.md`、`wow-mists-of-pandaria-class-mechanics.md`、`home-datacenter-architecture-and-application-map.md` 与 `knowledge-map.md` 中补链。当前更建议先重命名和整理章节，不急于拆分。
- **待核实/待人工确认：** 待人工确认：作者是否希望本页作为 TrinityCore 3.3.5 系列总览，还是只保留选型与维护主题。页面自身“知识边界”与后续内容冲突，需确认目标定位。

### 2.2 `cloudflare-tunnel-transport-quic-http2.md`

- **文件路径：** `knowledge/pages/cloudflare-tunnel-transport-quic-http2.md`
- **当前标题：** Cloudflare Tunnel 传输协议：QUIC、HTTP/2 与长连接稳定性
- **第一轮提出的问题：** 高；标题与内容不匹配 / 多主题。
- **实际正文体现的核心知识主题：** 比较 Cloudflare Tunnel 的 QUIC 与 HTTP/2 传输、非正常网络下的选择和配置验证；后续又加入“非标准边缘端口与 SEO 影响”和“按 URI 路径拆分 Public Hostname”两个 Tunnel 入口行为主题。
- **页面内部主题关系：** 前 3 个 H3 属于传输协议与长连接；后 2 个 H3 属于 Tunnel 的入口端口和路径路由治理。它们都属于 Tunnel 使用边界，但不是“传输协议”主题。更关键的是，“按 URI 路径拆分 Public Hostname”与 `cloudflare-ddos-incident-admin-ajax.md` 中同一 Post ID `12771` 的详细案例高度重叠。
- **与其他知识页面的关联及可能重叠：** `cloudflare-ddos-incident-admin-ajax.md` 已有完整 H3“通过 URI 路径拆分 admin-ajax 与翻译请求”，来源同为 Post ID `12771`；`cloudflare-platform-and-access-paths.md` 讲的是公网 IP 回源的 Origin Rules 非标准源站端口，与 Tunnel 边缘端口不同；`cloudflare-zero-trust-access.md` 讲 Tunnel/Connector/Public Hostname 基础。
- **第一轮问题判断是否成立：** 成立，且比第一轮更明确：不仅是标题概括不足，还存在跨页内容重复和主承载页不清。
- **最终问题等级：** 高
- **推荐处理方式：** 迁移部分内容；重命名；可选拆分。
- **具体调整理由：** URI 路径分流应归入 `cloudflare-ddos-incident-admin-ajax.md` 的 admin-ajax 攻击防护案例，Tunnel 页保留一句交叉链接即可；非标准边缘端口/SEO 是 Tunnel 入口行为，可留在本页但必须在标题中体现。建议改名为“Cloudflare Tunnel：传输协议与边缘端口”，或拆成“传输协议”和“入口端口/路径治理”两页。
- **拆分/迁移边界及影响（如适用）：** 建议把“按 URI 路径拆分 Public Hostname”从本页迁移到 `cloudflare-ddos-incident-admin-ajax.md`，合并重复内容，保留一个指向该页的简短说明。若拆分，第二页可命名“Cloudflare Tunnel 边缘端口与 Public Hostname 路径路由”，承接非标准端口/SEO 与路径分流；需更新 `cloudflare-zero-trust-access.md`、`cloudflare-platform-and-access-paths.md`、`cloudflare-ddos-incident-admin-ajax.md` 和 `knowledge-map.md` 的链接。
- **待核实/待人工确认：** 待人工确认：作者是否希望 Tunnel 页承载全部入口行为，还是只保留传输协议。URI 路径分流的重复归属可由现有页面来源直接确认，无需回查原文。

### 2.3 `personal-blog-setup-and-argon-theme.md`

- **文件路径：** `knowledge/pages/personal-blog-setup-and-argon-theme.md`
- **当前标题：** 个人博客搭建：路线选择、WordPress 基础与 Argon 主题
- **第一轮提出的问题：** 高；标题过窄 / 多主题聚合。
- **实际正文体现的核心知识主题：** 面向新手的个人博客搭建与长期运营指南：是否值得自建、国内/国外路线、静态/动态、图床/反代/CDN、上线运维、WordPress/Argon 基础、断网后的路线再评估、个人博客意义，以及独立建站准备顺序。
- **页面内部主题关系：** 各节共同构成“为什么建博客 → 选什么路线 → 用什么技术栈 → 上线后怎么维护 → 长期为什么坚持”的连续决策链。页面是统一主题下的综合指南，不是无关主题拼接；但副标题只列“路线选择、WordPress 基础与 Argon 主题”，无法覆盖博客意义、断网反思、运营与价值判断。
- **与其他知识页面的关联及可能重叠：** `static-site-hosting-options.md` 展开静态托管；`wordpress-performance-optimization.md` 展开性能/缓存；`cloudflare-cdn-ip-selection.md` 与 `cloudflare-tunnel-transport-quic-http2.md` 展开 CDN/Tunnel；`lightweight-blog-knowledge-index.md` 展开内容组织。它们是专题页，本页是综合指南，当前没有不合理重复。
- **第一轮问题判断是否成立：** 部分成立：标题概括不足成立；但“多主题聚合”过重，页面核心主题仍统一。
- **最终问题等级：** 中
- **推荐处理方式：** 重命名；调整章节组织。
- **具体调整理由：** “个人博客搭建”本身可以覆盖建站决策和长期运营，但当前副标题过窄。建议改名为“个人博客搭建与长期运营：路线、WordPress/Argon 与价值判断”或“个人博客搭建与运营指南”，并把章节分成“建站决策与路线”“WordPress/Argon 基础”“上线运维与长期价值”三组。
- **拆分/迁移边界及影响（如适用）：** 不建议直接拆分：五篇文章都服务于同一建站/运营决策链。若未来继续加入独立运维专题，可再把“WordPress/Argon 基础”与“个人博客运营/价值”分开。当前只需重命名和章节分组，并同步更新 `knowledge-map.md` 描述与相关链接文本。
- **待核实/待人工确认：** 待人工确认：作者是否希望本页保持综合指南，还是把“个人博客意义/长期运营”独立成另一页。现有正文足以确认标题范围不足，无需回查原文。

### 2.4 `lightweight-blog-knowledge-index.md`

- **文件路径：** `knowledge/pages/lightweight-blog-knowledge-index.md`
- **当前标题：** 个人博客的轻量级知识索引体系
- **第一轮提出的问题：** 高；页面粒度过大 / 多主题聚合。
- **实际正文体现的核心知识主题：** 汇总“轻量级知识索引”系列 10 篇文章：首次访问提示卡、系列数据与首页导航、统一入口与文章层提示、轻量语义索引设计、语义索引脚本、预计算推荐、系列导航、Embedding 语义推荐、AI 摘要、右侧语义菜单。
- **页面内部主题关系：** 各子系统都服务于同一个“轻量级知识索引体系”，页面末尾“在轻量级知识索引中的位置”也明确把它们串成系统。因此不是主题混杂，而是页面粒度过大：13 个 H3、约 14.5k 字符、10 篇来源文章、31 条关键认识，包含多个可独立成页的实现子系统。
- **与其他知识页面的关联及可能重叠：** `personal-knowledge-engineering.md` 讲认知结构与知识工程 schema；`semantic-vectors-and-similarity.md` 讲向量数学；`personal-digital-persona-and-ai-readable-blog.md` 讲 AI 可理解博客；`web-page-lifecycle-from-full-reload-to-spa.md` 讲 PJAX 生命周期；`blog-ai-knowledge-base-practice.md` 讲 AI Search。它们与各子系统相关，但没有替代本页的具体系列实现，拆分后不会产生重复页。
- **第一轮问题判断是否成立：** 成立，但需要从“多主题聚合”改判为“页面粒度问题（D）”：主题本身统一，问题是单个页面承载了系列中多个独立实现。
- **最终问题等级：** 高
- **推荐处理方式：** 拆分页面；调整章节组织。
- **具体调整理由：** 这是全库最长页面，且每个子系统都有独立的知识价值、数据流和维护边界。继续留在单页会使阅读、引用、更新和来源追踪成本过高。建议保留一个“轻量级知识索引体系总览/系列索引”页，把实现细节拆为子页；至少应建立清晰的顶部目录并压缩“关键认识”。
- **拆分/迁移边界及影响（如适用）：** 建议拆分边界：①总览页保留问题背景、整体架构、演进和跨子系统结论；②“首次访问提示卡与知识地图入口”；③“轻量语义索引与预计算推荐”（semantic-index.json → article-index.json）；④“系列导航与首页系列入口”；⑤“Embedding 语义推荐与右侧菜单”；⑥“AI 摘要与可编辑语义层”。若 6 页过细，可合并为 3-4 页。需更新 `personal-knowledge-engineering.md`、`semantic-vectors-and-similarity.md`、`personal-digital-persona-and-ai-readable-blog.md`、`web-page-lifecycle-from-full-reload-to-spa.md`、`blog-ai-knowledge-base-practice.md` 和 `knowledge-map.md` 的链接，确保总览页保留跨页入口。
- **待核实/待人工确认：** 待人工确认：是否接受“总览 + 子页”的拆分方式；页面本身已有系列总览定位，拆分方向可由内容结构支持，但具体粒度需人工决定。

### 2.5 `wordpress-multisite-and-multinode.md`

- **文件路径：** `knowledge/pages/wordpress-multisite-and-multinode.md`
- **当前标题：** WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界
- **第一轮提出的问题：** 中；双主题共页 / 内容归属需人工判断。
- **实际正文体现的核心知识主题：** 比较 WordPress 的两条扩展路线：Multisite（同一安装承载多个站点）与多节点（多个安装之间通过 Syncthing/MariaDB 导出导入和 WPvivid 备份同步）。
- **页面内部主题关系：** 前 4 个 H3 讲 Multisite 迁移，后 2 个 H3 讲早期多节点同步和从站点备份。核心说明明确把两者作为“两种不同路线”比较，并强调不能混为一谈；比较本身就是页面的组织原则。
- **与其他知识页面的关联及可能重叠：** `wordpress-multinode-architecture-evolution.md` 是高层演进页，并明确把早期技术细节留给本页；`cross-border-rsync-and-vps-file-sync.md` 和 `wordpress-multinode-comment-sync-worker.md` 分别展开 rsync 与评论双写。当前没有不合理重叠。
- **第一轮问题判断是否成立：** 不成立。第一轮把“双主题共页”作为中等问题，但全文显示这是显式比较页，标题、核心说明和章节结构共同维持了边界。
- **最终问题等级：** 无问题
- **推荐处理方式：** 保留现状。
- **具体调整理由：** 页面规模适中（6 个 H3、3 篇来源），比较视角有助于区分 Multisite 与多节点，拆分反而会削弱“不能混为一谈”的知识边界。若未来任一主题继续增长，再评估拆分。
- **拆分/迁移边界及影响（如适用）：** 不拆分、不迁移。可保留现有标题；如要进一步提升清晰度，可在开头加一句“本页是两种扩展路线的比较页”，但非必须。
- **待核实/待人工确认：** 无必须回查的来源问题。是否加比较范围说明属编辑优化，不影响当前结论。

### 2.6 `cloudflare-cache-invalidation-cache-tag-prefix.md`

- **文件路径：** `knowledge/pages/cloudflare-cache-invalidation-cache-tag-prefix.md`
- **当前标题：** Cloudflare 精准缓存清除：Cache-Tag、路径前缀与 API
- **第一轮提出的问题：** 中；主题边界漂移 / 标题过窄。
- **实际正文体现的核心知识主题：** 前半部分讲 Cache-Tag、URL 路径前缀、API 清除、权限和验证；后半部分加入 APO 结构性修改边界，以及一次 APO `Cf-Cache-Status: BYPASS` 排查（响应头、浏览器重载、Cookie、WP Editor.md）。
- **页面内部主题关系：** 两部分都属于 Cloudflare 缓存行为，但“如何精准清除缓存”与“为什么 APO 因 Cookie 持续绕过缓存”是不同操作问题。BYPASS 排查是独立故障案例，约占页面三分之一，不是 Cache-Tag/前缀的补充细节。
- **与其他知识页面的关联及可能重叠：** 没有其他页面详细讲 APO BYPASS Cookie 排查；`wordpress-performance-optimization.md` 讲 APO/SPC 总体，`cloudflare-traffic-rules-and-cache.md` 讲缓存状态基础，`wordpress-availability-monitoring-and-frontend-incident.md` 讲前端资源故障。该内容有独立价值，拆分不会造成重复。
- **第一轮问题判断是否成立：** 成立：第一轮中等级判断确认，属于主题边界漂移和标题概括不足。
- **最终问题等级：** 中
- **推荐处理方式：** 重命名；调整章节组织；可选拆分。
- **具体调整理由：** 当前标题只覆盖精准清除，不能覆盖 APO BYPASS 排查。最小改动是改名为“Cloudflare 缓存清除与 APO 缓存失效排查”，把页面分成“精准缓存清除”和“APO 缓存失效排查”两部分；若 BYPASS 案例继续增加，再拆为独立页。
- **拆分/迁移边界及影响（如适用）：** 若拆分，建议新页“Cloudflare APO 缓存绕过排查”，承接 APO 响应头、浏览器重载、Cookie、WP Editor.md 和 Code Snippets 排查；本页保留 Cache-Tag、路径前缀、API、验证和 APO 结构性修改边界。需更新 `wordpress-performance-optimization.md`、`cloudflare-free-vs-pro-tradeoffs.md`、`cloudflare-worker-wordpress-edge-cache.md`、`wordpress-availability-monitoring-and-frontend-incident.md` 与 `knowledge-map.md` 的链接。
- **待核实/待人工确认：** 待人工确认：APO BYPASS 是否独立成页；若保留在本页，标题和章节分组需要同步调整。

### 2.7 `nextcloud-docker-personal-cloud.md`

- **文件路径：** `knowledge/pages/nextcloud-docker-personal-cloud.md`
- **当前标题：** Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界
- **第一轮提出的问题：** 中；内容归属 / 伴随服务。
- **实际正文体现的核心知识主题：** Nextcloud Docker 个人网盘部署（MariaDB、public-net、config/app/data、可信域名/代理、HSTS、Redis、升级、客户端），以及 OnlyOffice 容器部署（端口、JWT secret、Redis/public-net、example、Nextcloud 插件、内网/公网 HTTPS、证书、反向代理）。
- **页面内部主题关系：** OnlyOffice 是 Nextcloud 的可选伴随服务，服务于在线文档编辑；但它有独立的容器、端口、JWT、证书和反向代理配置，构成相对完整的子主题。
- **与其他知识页面的关联及可能重叠：** 没有其他页面详细讲 OnlyOffice 部署；`home-datacenter-architecture-and-application-map.md` 只在应用地图中提到 Nextcloud+OnlyOffice；`reverse-proxy-principles-and-nginx-multisite.md` 讲通用反代。没有不合理重复。
- **第一轮问题判断是否成立：** 成立：第一轮中等级判断确认，属于伴随服务扩展导致的标题/范围不匹配。
- **最终问题等级：** 中
- **推荐处理方式：** 重命名；调整章节组织；可选拆分。
- **具体调整理由：** 页面作为“Nextcloud + OnlyOffice 个人云文档”整体是连贯的，但标题没有 OnlyOffice。建议改名为“Nextcloud Docker 个人网盘与 OnlyOffice 在线文档部署”，并把 OnlyOffice 部分明确为可选扩展；若 OnlyOffice 内容继续增长，再独立成页。
- **拆分/迁移边界及影响（如适用）：** 若拆分，建议新页“Nextcloud + OnlyOffice 在线文档部署”，承接 OnlyOffice 容器、JWT、Redis/public-net、证书、反向代理和 Nextcloud 插件；Nextcloud 页保留网盘部署、可信域名/代理、Redis、升级和客户端。需更新 `home-datacenter-architecture-and-application-map.md`、`reverse-proxy-principles-and-nginx-multisite.md` 与 `knowledge-map.md` 的链接。
- **待核实/待人工确认：** 待人工确认：OnlyOffice 是否作为 Nextcloud 页的伴随服务保留，还是独立成页。

### 2.8 `iptables-packet-flow-and-docker-boundaries.md`

- **文件路径：** `knowledge/pages/iptables-packet-flow-and-docker-boundaries.md`
- **当前标题：** 理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界
- **第一轮提出的问题：** 中；主题边界漂移 / 应用场景。
- **实际正文体现的核心知识主题：** 前半部分讲 netfilter 数据包路径、表链顺序、Docker/NAT 责任、性能和常用操作；后半部分讲透明代理旁路网关：iptables/nftables 截获流量、redsocks2/tun2socks、LXC、DNS/UDP 和协议兼容性。
- **页面内部主题关系：** 透明代理旁路网关是 iptables 的一个具体应用，但引入了独立的架构和组件栈，约占页面近一半。它与前半部分“理解 iptables 基础路径”相关，却不是同一层次的原理说明。
- **与其他知识页面的关联及可能重叠：** 没有其他页面详细讲 redsocks2/旁路网关；`proxifier-and-gost-proxy-routing.md`、`proxychains-cli-proxy.md`、`home-soft-router-hardware-and-firmware.md`、`openwrt-router-and-docker-deployment.md` 涉及其他代理/路由主题；`wordpress-ssrf-and-fake-ip.md` 从应用层讲透明代理/Fake-IP。没有重复，但归属需要判断。
- **第一轮问题判断是否成立：** 成立：第一轮中等级判断确认，属于主题边界漂移；后半部分有独立成页价值。
- **最终问题等级：** 中
- **推荐处理方式：** 迁移部分内容；重命名；可选拆分。
- **具体调整理由：** 如果目标是“iptables 基础与 Docker/NAT 责任边界”，透明代理旁路网关更适合独立成页或放到代理/家庭网络主题中；如果保留在本页，标题必须扩展到“透明代理旁路网关”。考虑到后半部分还涉及 redsocks2、tun2socks 和代理协议，迁移比单纯重命名更清晰。
- **拆分/迁移边界及影响（如适用）：** 若迁移，建议新页“透明代理旁路网关：iptables 与 redsocks2”，承接网关定义、单臂旁路由对比、iptables/nftables 重定向、redsocks2/tun2socks、LXC、DNS/UDP 与协议边界；本页保留数据包路径、表链、Docker/NAT、性能和常用操作。需更新 `proxifier-and-gost-proxy-routing.md`、`proxychains-cli-proxy.md`、`home-soft-router-hardware-and-firmware.md`、`openwrt-router-and-docker-deployment.md`、`wordpress-ssrf-and-fake-ip.md` 与 `knowledge-map.md` 的链接。
- **待核实/待人工确认：** 待人工确认：透明代理旁路网关是否作为 iptables 页的应用案例保留，还是独立成页。

### 2.9 `home-dns-split-routing-dnsmasq-smartdns.md`

- **文件路径：** `knowledge/pages/home-dns-split-routing-dnsmasq-smartdns.md`
- **当前标题：** 家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy
- **第一轮提出的问题：** 低；标题概括不足。
- **实际正文体现的核心知识主题：** 家庭 DNS 国内外分流与加密中继架构：dnsmasq、SmartDNS、dnscrypt-proxy、AdGuard Home 的职责、协议、分组、上游测速、兜底和发布边界。AdGuard Home 是最终下游选择，并有完整 H3。
- **页面内部主题关系：** 四种工具都属于同一家庭 DNS 架构的不同层次：dnsmasq/SmartDNS 负责分流/缓存，dnscrypt-proxy 提供加密中继，AdGuard Home 作为本地 DNS/过滤/DoH/DoT 下游。主题边界清晰。
- **与其他知识页面的关联及可能重叠：** `bind9-dns-server-webmin.md` 和 `home-datacenter-architecture-and-application-map.md` 只把 AdGuard Home 作为更简单的替代提及；没有其他页面详细讲 AdGuard Home 部署。
- **第一轮问题判断是否成立：** 成立：第一轮低等级判断确认，仅标题未列出 AdGuard Home。
- **最终问题等级：** 低
- **推荐处理方式：** 重命名。
- **具体调整理由：** 正文组织和主题边界合理，不需要拆分或迁移；只需让标题覆盖 AdGuard Home，例如“家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS、dnscrypt-proxy 与 AdGuard Home”。
- **拆分/迁移边界及影响（如适用）：** 不拆分。重命名后同步更新 `knowledge-map.md` 描述和相关链接文本；无需改动正文结构。
- **待核实/待人工确认：** 无需回查原文；是否把 AdGuard Home 写入标题属编辑决策。

### 2.10 `emby-media-library-scraping-and-deduplication.md`

- **文件路径：** `knowledge/pages/emby-media-library-scraping-and-deduplication.md`
- **当前标题：** Emby 媒体库的预处理、刮削与去重：TinyMediaManager 实践
- **第一轮提出的问题：** 低；标题范围略窄。
- **实际正文体现的核心知识主题：** 大规模 Emby 媒体库管理：Emby/TMM 分工、NFO 与图片预处理、免费/Pro、客户端刮削、TMM 设置、重复统计，以及 Emby 进阶功能（海报加载、TMDB DNS、Reports、CoverArt、多版本、花絮）。
- **页面内部主题关系：** TMM 预处理/刮削/去重与 Emby 进阶功能是媒体库生命周期的两个阶段：前者是入库前整理，后者是入库后展示与运维。两者都服务于 Emby 媒体库管理，但标题的“TinyMediaManager 实践”只覆盖前者。
- **与其他知识页面的关联及可能重叠：** `emby-public-display-with-cloudflare.md` 讲整理后的公网展示；`emby-playback-selection-and-library-migration.md` 讲客户端播放与迁移；都没有详细覆盖 TMM 或 Emby 进阶库管理。没有不合理重复。
- **第一轮问题判断是否成立：** 成立：第一轮低等级判断确认，属于标题范围略窄。
- **最终问题等级：** 低
- **推荐处理方式：** 重命名；可选迁移部分内容。
- **具体调整理由：** 页面整体是“Emby 媒体库管理”，不是纯 TMM 教程。建议改名为“Emby 媒体库管理与 TinyMediaManager 实践”，把最后一部分明确为“Emby 进阶运维”；若希望保持 TMM 主题纯粹，可把 Emby 进阶部分迁移到 `emby-playback-selection-and-library-migration.md`。
- **拆分/迁移边界及影响（如适用）：** 若迁移，建议把“海报加载、TMDB 刮削、Reports、CoverArt、多版本/花絮”移到 `emby-playback-selection-and-library-migration.md`，并在本页保留一句交叉链接；需更新 `emby-public-display-with-cloudflare.md` 和 `nas-selection-and-virtualization-models.md` 的相关链接。若仅重命名，则无需拆分。
- **待核实/待人工确认：** 待人工确认：Emby 进阶功能是否由本页承载，还是迁移到播放/媒体库迁移页。

### 2.11 `local-llm-ollama-and-clients.md`

- **文件路径：** `knowledge/pages/local-llm-ollama-and-clients.md`
- **当前标题：** 本地大语言模型：Ollama、LobeChat 与 API 供应商接入
- **第一轮提出的问题：** 低；聚合度偏高 / 标题可更精确。
- **实际正文体现的核心知识主题：** 本地大语言模型与客户端接入：Mac/Ollama 部署、CORS/macOS 启动、Llama Vision、Ollama 模型管理、LobeChat 接入与设置、本地 UI/API 供应商概览、LobeChat 服务端数据库版部署。
- **页面内部主题关系：** 各节构成“运行本地模型 → 接入客户端 → 配置供应商 → 部署多用户客户端”的连续链路。页面较长（约 8.8k 字符、8 个 H3、5 篇来源），但主题统一，标题覆盖 Ollama、LobeChat 与 API 供应商。
- **与其他知识页面的关联及可能重叠：** `chatbox-ai-client.md` 讲 Chatbox 客户端；`chatbox-ollama-knowledge-base.md` 讲 Chatbox 知识库；`embedding-service-pve-lxc.md` 讲 Ollama 作为长期 embedding 基础设施；`openrouter-api-gateway-and-payment.md` 讲 OpenRouter。它们与本页是不同客户端/不同层次，当前没有不合理重复。
- **第一轮问题判断是否成立：** 不成立。第一轮低等级“聚合度偏高”在全文复核后不足以构成问题；页面是连贯的本地 LLM 与客户端指南。
- **最终问题等级：** 无问题
- **推荐处理方式：** 保留现状。
- **具体调整理由：** 标题已覆盖主要范围，内容服务于同一本地 LLM 使用链路。页面虽长，但比 `lightweight-blog-knowledge-index.md` 更聚焦，也没有多个可独立成页的完整子系统。若未来继续加入更多客户端、模型评测或服务器部署方案，再考虑拆分。
- **拆分/迁移边界及影响（如适用）：** 不拆分、不迁移。可在开头保留现有范围说明；若未来扩展，优先拆“Ollama 部署与模型管理”和“LobeChat/客户端与 API 供应商”。
- **待核实/待人工确认：** 无必须回查的来源问题；是否拆分属未来增长后的编辑决策。

### 2.12 `home-datacenter-architecture-and-application-map.md`

- **文件路径：** `knowledge/pages/home-datacenter-architecture-and-application-map.md`
- **当前标题：** 家庭数据中心架构与应用地图：入口、存储、媒体和运维
- **第一轮提出的问题：** 低；总览页偏大 / 可能与专题页重复。
- **实际正文体现的核心知识主题：** 家庭数据中心应用地图：架构层次与低成本原则、Web/应用/数据层、媒体/文件/发布、网络/认证/运维、拓扑演进、外部访问链、运维终端、软件环境、硬件选择、建设动因/域名/容灾。
- **页面内部主题关系：** 所有章节都是同一张应用地图的组成部分：先给分层和组件清单，再补充拓扑、访问链、工具链、软硬件选择和建设动因。它们是概览和决策背景，不是完整部署教程。
- **与其他知识页面的关联及可能重叠：** `nextcloud-docker-personal-cloud.md`、`chevereto-self-hosted-image-hosting.md`、`portainer-docker-management.md`、`tailscale-virtual-networking-and-derp.md`、`home-datacenter-ddos-defense-evolution.md` 等专题页承载详细实现；本页只做高层定位和链接。没有不合理重复。
- **第一轮问题判断是否成立：** 不成立。第一轮低等级“总览页偏大”在全文复核后不足以构成问题；页面明确是应用地图，结构连贯。
- **最终问题等级：** 无问题
- **推荐处理方式：** 保留现状。
- **具体调整理由：** 标题与内容匹配，页面通过相关知识链接把细节交给专题页，符合总览/地图定位。只需在后续维护中避免继续加入完整部署命令和排错步骤。
- **拆分/迁移边界及影响（如适用）：** 不拆分、不迁移。继续保持“应用地图/总览”定位；新增应用时优先更新职责和链接，不扩展为完整教程。
- **待核实/待人工确认：** 无必须回查的来源问题；保持总览定位属维护原则。

### 2.13 `wordpress-multinode-architecture-evolution.md`

- **文件路径：** `knowledge/pages/wordpress-multinode-architecture-evolution.md`
- **当前标题：** WordPress 多节点架构与演进
- **第一轮提出的问题：** 低；演进总览合理但篇幅大 / 与专题页重叠风险。
- **实际正文体现的核心知识主题：** 作者 WordPress 多节点架构的五阶段演进：单节点容灾、异地备份到双活、读写分离、自动化同步探索、控制面/读服务节点分离，以及架构边界与可靠性设计。
- **页面内部主题关系：** 章节按时间顺序展开，每一阶段的问题和取舍推动下一阶段；最后的架构边界把历史经验归纳为可靠性原则。Tunnel replicas、APO、Worker 双写、MariaDB 版本等细节都服务于阶段结论，不是无关主题。
- **与其他知识页面的关联及可能重叠：** `wordpress-multisite-and-multinode.md` 保留早期同步细节；`wordpress-performance-optimization.md` 保留性能/缓存；`wordpress-multinode-comment-sync-worker.md` 展开评论双写；`cross-border-rsync-and-vps-file-sync.md` 展开 rsync；`wordpress-mail-control-multinode.md` 等展开专题。本页是演进总览，链接关系清楚，没有不合理重复。
- **第一轮问题判断是否成立：** 不成立。第一轮低等级“篇幅大/重叠风险”在全文复核后不足以构成问题；页面是连贯的架构演进叙事。
- **最终问题等级：** 无问题
- **推荐处理方式：** 保留现状。
- **具体调整理由：** 页面较长，但由五个阶段和可靠性边界构成，细节用于解释架构取舍；专题细节已通过相关知识链接指向其他页面。拆分反而会破坏演进脉络。后续应保持总览定位，避免继续吸收完整操作步骤。
- **拆分/迁移边界及影响（如适用）：** 不拆分、不迁移。可在开头保留“本页为演进总览，专题细节见相关知识”的范围说明；若未来新增阶段，继续按阶段组织，不把专题页全文复制进来。
- **待核实/待人工确认：** 无必须回查的来源问题；保持总览定位属维护原则。

## 3. 复核统计

### 3.1 问题确认与等级分布

| 项目 | 数量 |
|---|---:|
| 候选页面总数 | 13 |
| 确认存在问题的页面 | 9 |
| 第一轮误判或无需调整的页面 | 4 |
| 高等级问题 | 3 |
| 中等级问题 | 4 |
| 低等级问题 | 2 |
| 无问题 | 4 |

### 3.2 第一轮判断的变化

- **确认并保持同等级：** 8 页（`trinitycore`、`cloudflare-tunnel`、`lightweight`、`cloudflare-cache`、`nextcloud`、`iptables`、`home-dns`、`emby-media-library`）。其中 `trinitycore` 的高等级成立，但问题性质从“多主题聚合”细化为“标题/范围说明与系列内容不一致”；`lightweight` 的高等级成立，但问题性质从“多主题聚合”细化为“页面粒度问题（D）”。
- **等级下调：** 1 页（`personal-blog-setup-and-argon-theme.md`，高 → 中）。全文显示它是同一“个人博客搭建与长期运营”主题下的综合指南，主要问题是标题/副标题概括不足，而非多个无关主题混杂。
- **第一轮问题不成立、建议保留：** 4 页（`wordpress-multisite-and-multinode.md`、`local-llm-ollama-and-clients.md`、`home-datacenter-architecture-and-application-map.md`、`wordpress-multinode-architecture-evolution.md`）。它们分别属于显式比较页、连贯的本地 LLM 指南、有明确总览定位的应用地图、连贯的架构演进总览。

### 3.3 问题类型分布（多标签）

| 问题类型 | 页面数 | 说明 |
|---|---:|---|
| A. 主题混杂型 | 0 | 全文复核后没有确认“互不相关的主题拼接”页面。第一轮所谓“多主题聚合”多可归入 B/C/D。 |
| B. 主题边界漂移型 | 6 | `trinitycore`、`cloudflare-tunnel`、`personal-blog-setup`、`cloudflare-cache`、`nextcloud`、`iptables`。 |
| C. 标题概括不足型 | 7 | 上述 B 类中的前 5 页，以及 `home-dns`、`emby-media-library`。 |
| D. 页面粒度问题型 | 4 | `lightweight`（主要问题）、`trinitycore`、`personal-blog-setup`、`iptables`（次要问题）。 |
| 跨页内容重复/主承载页不清 | 1 | `cloudflare-tunnel` 与 `cloudflare-ddos-incident-admin-ajax` 共用 Post ID `12771` 的 URI 路径分流内容。 |
| 相关知识链接缺失 | 1 | `trinitycore` 没有 `## 相关知识` 段落。 |

### 3.4 建议处理方式分布

按“主要建议”统计：

| 主要建议 | 页面数 | 页面 |
|---|---:|---|
| 保留现状 | 4 | `wordpress-multisite`、`local-llm`、`home-datacenter`、`wordpress-multinode-architecture` |
| 重命名 | 6 | `trinitycore`、`personal-blog-setup`、`cloudflare-cache`、`nextcloud`、`home-dns`、`emby-media-library` |
| 拆分页面 | 1 | `lightweight` |
| 迁移部分内容 | 2 | `cloudflare-tunnel`、`iptables` |
| 调整章节组织 | 0 | 多数重命名页面同时建议调整章节分组，但不单列为主要建议 |
| 合并页面 | 0 | 未发现需要合并的页面 |

按多标签统计（含次要/可选建议）：重命名或扩展标题 8 页；调整章节组织 5 页；明确拆分 1 页、可选拆分 5 页；迁移部分内容 3 页（其中 2 页为主要建议）；合并页面 0 页；保留现状 4 页。

## 4. 优先处理建议

### 4.1 优先处理（高）

1. **`lightweight-blog-knowledge-index.md`（高，D）**：全库最长页面，13 个 H3、10 篇来源、31 条关键认识。建议保留总览/系列索引页，拆分语义索引、预计算推荐、系列导航、Embedding 推荐、AI 摘要、右侧菜单等实现子系统；这是最值得后续结构调整的页面。
2. **`cloudflare-tunnel-transport-quic-http2.md`（高，B/C + 跨页重复）**：标题只覆盖传输协议，正文含边缘端口/SEO 和 URI 路径分流；URI 路径分流已由 `cloudflare-ddos-incident-admin-ajax.md` 详细承载。建议先迁移/去重 URI 路径分流，再把本页改名为“传输协议与边缘端口”或拆分为两页。
3. **`trinitycore-server-version-and-maintenance.md`（高，B/C）**：标题和“知识边界”只覆盖选型/维护，后半部分却是 NPCBot、注册站和安装流程。建议改名为“TrinityCore 3.3.5 私服搭建与长期维护”，调整“知识边界”为“本页范围”，并补相关知识链接；暂不必拆分。

### 4.2 次级处理（中）

4. **`personal-blog-setup-and-argon-theme.md`（中，C/D）**：标题/副标题不能覆盖博客意义、断网反思、上线运维和价值判断。建议改名为“个人博客搭建与长期运营”，按“建站决策与路线 / WordPress-Argon 基础 / 上线运维与长期价值”重排章节；不建议拆分。
5. **`iptables-packet-flow-and-docker-boundaries.md`（中，B/D）**：后半部分透明代理旁路网关有独立架构价值。建议迁移为独立页“透明代理旁路网关：iptables 与 redsocks2”，或至少重命名为“iptables：数据包路径、Docker/NAT 与透明代理旁路网关”。
6. **`cloudflare-cache-invalidation-cache-tag-prefix.md`（中，B/C）**：APO BYPASS 排查是独立故障案例。建议改名为“Cloudflare 缓存清除与 APO 缓存失效排查”并分组；若案例继续增长，再拆出独立页。
7. **`nextcloud-docker-personal-cloud.md`（中，B/C）**：OnlyOffice 部署是完整伴随服务。建议改名为“Nextcloud Docker 个人网盘与 OnlyOffice 在线文档部署”，把 OnlyOffice 标为可选扩展；若继续增长再拆分。

### 4.3 低优先级（低）

8. **`home-dns-split-routing-dnsmasq-smartdns.md`（低，C）**：标题补入 AdGuard Home 即可，无需拆分。
9. **`emby-media-library-scraping-and-deduplication.md`（低，C）**：标题改为“Emby 媒体库管理与 TinyMediaManager 实践”，或把 Emby 进阶功能迁移到播放/媒体库迁移页。

### 4.4 建议保留现状

- `wordpress-multisite-and-multinode.md`：显式比较页，标题和结构合理，保留。
- `local-llm-ollama-and-clients.md`：连贯的本地 LLM 与客户端指南，保留；未来增长后再评估拆分。
- `home-datacenter-architecture-and-application-map.md`：有明确总览定位的应用地图，保留；避免继续加入部署命令。
- `wordpress-multinode-architecture-evolution.md`：连贯的架构演进总览，保留；专题细节继续留在相关页面。

## 5. 对 Maintenance 工作流的启示

### 5.1 第一轮初筛与第二轮全文复核的差异

- **初筛有效的地方：** 第一轮对 `cloudflare-tunnel`、`lightweight`、`cloudflare-cache`、`nextcloud`、`iptables`、`home-dns`、`emby-media-library` 的怀疑都得到了正文确认；尤其 `cloudflare-tunnel` 还发现了与 `cloudflare-ddos-incident-admin-ajax.md` 的跨页重复。
- **初筛过重的地方：** 第一轮把 `personal-blog-setup` 判为高等级“多主题聚合”，全文显示它是同一建站/运营主题下的综合指南，应降为中等级标题概括问题；把 `trinitycore` 的“多主题聚合”改为“标题/范围说明与系列内容不一致”更准确。
- **初筛误判的地方：** `wordpress-multisite-and-multinode` 是显式比较页；`local-llm-ollama-and-clients`、`home-datacenter-architecture-and-application-map`、`wordpress-multinode-architecture-evolution` 都有清晰统一主题和总览/指南定位。仅凭页面较长或 H3 较多，不能判定为主题混杂。

### 5.2 后续全局巡检应如何识别

1. **标题—H3—来源标题三方对照。** 若 H3 中有主题不在标题覆盖范围内，或来源文章标题明显超出页面标题，标记为“标题概括不足/边界漂移”候选。
2. **主承载页检查。** 对每个 H3 搜索相关页面和来源 Post ID；若同一来源或同一主题已在其他页面详细展开，优先判断是否应迁移/去重，而不是继续扩展。
3. **页面粒度软指标。** 页面超过约 8k 字符、H3 超过 8 个、来源文章超过 5 篇、关键认识超过 20 条时，进入人工复核；这些只是触发条件，不是自动拆分规则。
4. **总览页与专题页区分。** 对明确标注“应用地图/演进总览/系列索引”的页面，检查其是否保持概览定位；长但连贯的总览页不应仅因篇幅被拆分。
5. **伴随服务与故障排查归属。** 新文章如果是伴随服务部署（如 OnlyOffice、redsocks2、AdGuard Home）或独立故障排查（如 APO BYPASS），先判断是补充现有页、扩展标题，还是独立成页。
6. **比较型页面单独处理。** 像 `wordpress-multisite-and-multinode` 这样明确比较两条路线、帮助避免概念混淆的页面，应允许保留双主题，不应机械拆分。
7. **区分“标题可修”与“结构需拆”。** 如果改名或增加范围说明即可解决，优先建议重命名/调整章节；只有多个子系统具有独立价值、页面规模已影响维护时，才建议拆分。
8. **保留复核决策记录。** 对每个候选页面记录“第一轮等级 → 第二轮等级 → 是否确认 → 推荐动作 → 人工确认结果”，避免下一轮重复判断或误拆。

## 附录：13 个候选页面复核结论一览

| 页面 | 第一轮 | 第二轮 | 主要建议 |
|---|---|---|---|
| `trinitycore-server-version-and-maintenance.md` | 高 | 高 | 重命名；调整章节组织；若后续继续增加部署/运维细节，再评估拆分。 |
| `cloudflare-tunnel-transport-quic-http2.md` | 高 | 高 | 迁移部分内容；重命名；可选拆分。 |
| `personal-blog-setup-and-argon-theme.md` | 高 | 中 | 重命名；调整章节组织。 |
| `lightweight-blog-knowledge-index.md` | 高 | 高 | 拆分页面；调整章节组织。 |
| `wordpress-multisite-and-multinode.md` | 中 | 无问题 | 保留现状。 |
| `cloudflare-cache-invalidation-cache-tag-prefix.md` | 中 | 中 | 重命名；调整章节组织；可选拆分。 |
| `nextcloud-docker-personal-cloud.md` | 中 | 中 | 重命名；调整章节组织；可选拆分。 |
| `iptables-packet-flow-and-docker-boundaries.md` | 中 | 中 | 迁移部分内容；重命名；可选拆分。 |
| `home-dns-split-routing-dnsmasq-smartdns.md` | 低 | 低 | 重命名。 |
| `emby-media-library-scraping-and-deduplication.md` | 低 | 低 | 重命名；可选迁移部分内容。 |
| `local-llm-ollama-and-clients.md` | 低 | 无问题 | 保留现状。 |
| `home-datacenter-architecture-and-application-map.md` | 低 | 无问题 | 保留现状。 |
| `wordpress-multinode-architecture-evolution.md` | 低 | 无问题 | 保留现状。 |

---

本报告只记录复核结论和建议，不执行任何知识页面修改、重命名、拆分、迁移或合并。