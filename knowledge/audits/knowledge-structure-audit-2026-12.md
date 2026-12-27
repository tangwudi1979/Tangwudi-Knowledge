# LLM Wiki 知识结构审计：标题与内容匹配性检查（2026-12）

## 1. 审计概况

- **审计范围：** `knowledge/pages/` 下的全部正式知识页面，以及 `knowledge/knowledge-map.md` 中的 12 个知识方向和页面组织关系。
- **实际扫描页面总数：** 160
- **完成审查页面数量：** 160
- **覆盖知识方向：** Web 应用性能；WordPress 运维与自动化；Cloudflare 边缘应用与架构；声乐与身体觉察；AI 检索与个人知识库；个人知识工程与语义组织；自托管与家庭基础设施；日常生活与个人实践；生命科学与医学；Web 页面生命周期与前端架构；认知、文化与社会理解；知识推断与认知方法。

### 1.1 审计方法

1. 先读取 `knowledge/knowledge-map.md` 的 6.1、6.2 和 6.3，建立 12 个知识方向与 160 个页面的对应关系；核对后确认 160 个页面全部被地图覆盖，无遗漏、无重复归属。
2. 对每个页面读取 frontmatter 标题、核心说明、全部 H2/H3 标题、各 H3 首段、关键认识、来源与依据、相关知识链接，并统计篇幅、H3 数量和来源文章数量。
3. 对疑似存在标题偏差、多主题聚合、伴随服务侵入或跨页重叠的页面，进一步读取相关章节全文，并与其他相关页面交叉验证。
4. 对全部页面给出“通过 / 低 / 中 / 高”结论；问题页面在正文中单独列出证据、涉及页面、调整方向和置信度。

### 1.2 审计限制

- 本次只审计知识页面和知识地图，**不修改任何现有知识页面、知识地图、规范、模板或来源数据**；仅创建本报告。
- 审计重点是标题、主题边界、内容归属和组织关系，不重新评估页面中全部事实、技术细节或外部产品时效性。
- 本次没有重新读取全部原始文章；涉及页面整理是否忠实于原文的判断，以页面现有来源说明和正文为依据。若需要确认作者原始写作意图或来源文章是否原本就是系列合集，应回查对应 Post ID，报告中已对这类情况标注“需人工确认”。
- 没有页面因内容过长、来源缺失或其他原因被跳过审查；160 个页面均有核心说明、H3 结构和来源与依据。另有 11 个页面没有 `## 相关知识` 段落，这不自动构成问题，但会降低页面网络关系和边界验证的可见性。

## 2. 总体审计结果

### 2.1 数量汇总

| 项目 | 数量 |
|---|---:|
| 实际扫描页面 | 160 |
| 完成审查页面 | 160 |
| 高等级问题页面 | 4 |
| 中等级问题页面 | 4 |
| 低等级问题页面 | 5 |
| 问题页面合计 | 13 |
| 通过审查页面 | 147 |

问题页面占比约 8.1%（13/160）。多数页面标题与内容匹配，问题主要集中在“多篇文章合并到同一页面”“后续文章追加新主题”“系列汇总页过大”和“总览页与专题页粒度不一致”四类情况。

### 2.2 各知识方向问题分布

| 知识方向 | 页面数 | 高 | 中 | 低 | 通过 |
|---|---:|---:|---:|---:|---:|
| Web 应用性能 | 3 | 0 | 0 | 0 | 3 |
| WordPress 运维与自动化 | 17 | 0 | 1 | 1 | 15 |
| Cloudflare 边缘应用与架构 | 28 | 1 | 1 | 0 | 26 |
| 声乐与身体觉察 | 7 | 0 | 0 | 0 | 7 |
| AI 检索与个人知识库 | 12 | 0 | 0 | 1 | 11 |
| 个人知识工程与语义组织 | 5 | 1 | 0 | 0 | 4 |
| 自托管与家庭基础设施 | 66 | 2 | 2 | 3 | 59 |
| 日常生活与个人实践 | 1 | 0 | 0 | 0 | 1 |
| 生命科学与医学 | 3 | 0 | 0 | 0 | 3 |
| Web 页面生命周期与前端架构 | 4 | 0 | 0 | 0 | 4 |
| 认知、文化与社会理解 | 11 | 0 | 0 | 0 | 11 |
| 知识推断与认知方法 | 3 | 0 | 0 | 0 | 3 |

### 2.3 总体判断

- 当前 Wiki 的知识页面整体组织质量较好：147/160 页的标题能够覆盖正文核心主题，主题边界清楚，来源与相关知识链接总体完整。
- 本次审计的触发案例 `wordpress-performance-optimization.md` 已经完成有效拆分：该页现在围绕性能开销、缓存复用、CDN/APO/SPC、静态交付和 Instant.page 展开；多节点、双活、读写分离和控制面/读节点分离的演进只作为外链指向 `wordpress-multinode-architecture-evolution.md`。这说明近期拆分方向正确，当前未发现第二个同等严重的“性能页承载整套架构演进”案例。
- 当前主要风险不是单个页面的标题写错，而是**内容积累方式**：把同一主题下的多篇系列文章、后续补充文章或伴随服务部署合并进一个页面时，标题和边界没有同步调整，页面逐渐变成“文章合集”或“总览 + 细节”的混合体。
- 需要优先人工评估的高等级页面为：`trinitycore-server-version-and-maintenance.md`、`cloudflare-tunnel-transport-quic-http2.md`、`personal-blog-setup-and-argon-theme.md`、`lightweight-blog-knowledge-index.md`。其中前两者是明确的标题与内容不匹配，后两者是页面聚合度过高。

## 3. 问题页面明细

### 3.1 `trinitycore-server-version-and-maintenance.md`

- **文件路径：** `knowledge/pages/trinitycore-server-version-and-maintenance.md`
- **当前页面标题：** TrinityCore 私服：版本选择与长期维护
- **问题等级：** 高
- **问题类型：** 标题过窄 / 多主题聚合
- **具体问题描述：** 页面实际是 6 篇私服相关文章的合集。除版本选择、WLK 评价和长期维护外，正文还包含 NPCBot 中文名修改、常用命令、添加 NPCBot 的补丁/重建/数据库更新、WoWSimpleRegistration 注册网站和 3.3.5(24011) 安装运行流程。标题只覆盖“版本选择与长期维护”，无法反映部署、注册站和 NPCBot 操作等内容。
- **证据：**
  - 9 个 H3；其中 5 个 H3 为：`NPCBot 中文名修改：数据库与客户端缓存边界`、`TrinityCore 3.3.5 NPCBot 常用命令`、`3.3.5 版本添加 NPCBot：补丁、重建与数据库更新`、`TrinityCore 3.3.5 注册网站：WoWSimpleRegistration`、`TrinityCore 3.3.5(24011) 安装与运行流程`。
  - 来源与依据列出 6 篇个人原始文章（Post ID `1`、`11968`、`5601`、`350`、`225`、`180`），核心说明却只强调“版本选择与长期维护”和“系列开篇”。
  - 页面没有 `## 相关知识` 段落；在当前知识网络中，页面定位和与其他家庭基础设施页面的关系不够直观。
- **涉及的其他知识页面：** `minecraft-bedrock-server-lxc.md`、`wow-mists-of-pandaria-class-mechanics.md`、`home-datacenter-architecture-and-application-map.md`
- **建议调整方向：** 二选一：① 拆分为“TrinityCore 版本选择与长期维护”和“TrinityCore 3.3.5 部署、NPCBot 与注册站”；② 保留单页但改名为“TrinityCore 3.3.5 私服搭建与长期维护”，在开头明确这是系列总览，并补充相关知识链接。若拆分，需保留版本选型与维护成本的跨页结论。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（标题与 H3 的直接不一致）；具体拆分方式需人工确认。

### 3.2 `cloudflare-tunnel-transport-quic-http2.md`

- **文件路径：** `knowledge/pages/cloudflare-tunnel-transport-quic-http2.md`
- **当前页面标题：** Cloudflare Tunnel 传输协议：QUIC、HTTP/2 与长连接稳定性
- **问题等级：** 高
- **问题类型：** 标题与内容不匹配 / 多主题
- **具体问题描述：** 页面由 3 篇 Tunnel 文章合并而成：前 3 个 H3 讲 QUIC/HTTP2 差异、非正常网络下的选择、配置与日志验证；后 2 个 H3 讲 Cloudflare Tunnel 的非标准边缘端口/SEO 影响，以及按 URI 路径拆分 Public Hostname。后两者属于入口端口与路径路由治理，不是传输协议主题。
- **证据：**
  - 5 个 H3；后两个为 `Cloudflare Tunnel 的非标准边缘端口与 SEO 影响`、`按 URI 路径拆分 Public Hostname`。
  - 来源与依据列出 Post ID `12925`（QUIC/HTTP2）、`12829`（非标准端口/SEO）、`12771`（URI 路径分流）三篇文章；标题只覆盖第一篇。
  - 关键认识中同时出现协议选择、边缘端口 WAF 规则和 Public Hostname 路径分流三组结论。
- **涉及的其他知识页面：** `cloudflare-platform-and-access-paths.md`、`cloudflare-zero-trust-access.md`、`cloudflare-ddos-incident-admin-ajax.md`、`wordpress-multinode-architecture-evolution.md`
- **建议调整方向：** 将标题改为“Cloudflare Tunnel：传输协议、边缘端口与路径分流”，或拆分为“Tunnel 传输协议与长连接”和“Tunnel 边缘端口与 Public Hostname 路径路由”两页。保留 QUIC/HTTP2 与端口/路径治理之间的交叉链接。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（后两个 H3 与标题主题不一致）；拆分粒度需人工确认。

### 3.3 `personal-blog-setup-and-argon-theme.md`

- **文件路径：** `knowledge/pages/personal-blog-setup-and-argon-theme.md`
- **当前页面标题：** 个人博客搭建：路线选择、WordPress 基础与 Argon 主题
- **问题等级：** 高
- **问题类型：** 标题过窄 / 多主题聚合
- **具体问题描述：** 页面合并 5 篇文章，除建站路线、WordPress/Argon 基础外，还包含是否值得自建博客、上线后的运维、断网事件后的路线再评估、个人博客的意义，以及独立建站指南中的访问加速、DDoS 防护、成本收益和自建/托管取舍。标题只覆盖“搭建、路线、WordPress/Argon”，无法覆盖价值判断和运营反思。
- **证据：**
  - 8 个 H3；包括 `是否值得自建博客`、`上线后的运维`、`断网事件后的建站路线再评估`、`个人博客的意义：从建站折腾到长期记录`、`独立个人博客建站指南：方向、动静态与准备顺序`。
  - 来源与依据列出 5 篇个人原始文章（Post ID `12540`、`12490`、`12198`、`12030`、`12252`）。
  - 知识地图描述已列出“断网/备案、访问加速/DDoS、自建/托管取舍和个人博客意义”，说明页面实际范围明显大于标题。
- **涉及的其他知识页面：** `static-site-hosting-options.md`、`wordpress-performance-optimization.md`、`cloudflare-cdn-ip-selection.md`、`cloudflare-tunnel-transport-quic-http2.md`、`lightweight-blog-knowledge-index.md`
- **建议调整方向：** 若保留单页，建议改名为“个人博客搭建与长期运营：路线、WordPress/Argon 与价值判断”；若拆分，可分为“建站路线与 WordPress/Argon 基础”和“个人博客运营、价值与路线再评估”。拆分时应保留“技术选择服务于持续写作”的跨页结论。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（内容范围明显超出标题）；是否拆分需人工确认。

### 3.4 `lightweight-blog-knowledge-index.md`

- **文件路径：** `knowledge/pages/lightweight-blog-knowledge-index.md`
- **当前页面标题：** 个人博客的轻量级知识索引体系
- **问题等级：** 高
- **问题类型：** 页面粒度过大 / 多主题聚合
- **具体问题描述：** 页面是 10 篇文章的系列汇总，13 个 H3 覆盖首次访问提示、系列数据与首页导航、统一入口与文章层提示、轻量语义索引设计、语义索引脚本、预计算推荐、系列导航、Embedding 推荐、AI 摘要、右侧菜单等。标题能概括系统整体，但页面实际承载多个可独立成页的子系统，14.5k 字符，维护和导航成本高。
- **证据：**
  - 10 篇个人原始文章；13 个 H3；约 14.5k 字符。
  - H3 包括 `语义索引脚本：从文章数据到 semantic-index.json`、`预计算推荐系统：从 semantic-index 到 article-index`、`系列文章导航：结构关系与阅读路径`、`Embedding 语义推荐：从“猜你所想”到语义关联网络`、`AI 摘要与可编辑语义层`、`右侧菜单：语义空间与分类体系的统一入口`。
  - `在轻量级知识索引中的位置` 明确回顾了前面多类功能；`关键认识` 超过 30 条，包含多个子系统的独立结论。
- **涉及的其他知识页面：** `semantic-vectors-and-similarity.md`、`personal-knowledge-engineering.md`、`personal-digital-persona-and-ai-readable-blog.md`、`web-page-lifecycle-from-full-reload-to-spa.md`、`blog-ai-knowledge-base-practice.md`
- **建议调整方向：** 保留一个“轻量级知识索引体系总览/系列索引”页面，将语义索引、预计算推荐、系列导航、Embedding 推荐、AI 摘要、右侧菜单等实现细节拆为子页面；如果暂不拆分，至少增加顶部系列目录并压缩“关键认识”，避免继续吸收实现细节。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（页面规模和子系统数量）；具体拆分边界需人工确认。

### 3.5 `wordpress-multisite-and-multinode.md`

- **文件路径：** `knowledge/pages/wordpress-multisite-and-multinode.md`
- **当前页面标题：** WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界
- **问题等级：** 中
- **问题类型：** 双主题共页 / 内容归属需人工判断
- **具体问题描述：** 前 4 个 H3 讨论 WordPress Multisite（旧站点开启困难、新建网络与程序迁移、上传限制/XML 导入、适用边界），后 2 个 H3 讨论多节点半自动同步和从站点/WPvivid 备份。标题明确覆盖两者，核心说明也主动区分它们，因此不是标题错误；但两套主题各有独立知识价值，是否继续共页需人工决定。
- **证据：**
  - 6 个 H3；前 4 个围绕 Multisite，后 2 个为 `WordPress 多节点“半自动”同步：Syncthing + MariaDB 导出/导入`、`WordPress 从站点与 WPvivid 备份：FTP 到 Syncthing 的演进`。
  - 核心说明明确写道：“多站点是同一安装承载多个站点，多节点是多个安装之间同步内容和数据库，不能混为一谈。”
  - 来源与依据列出 Post ID `12211`（多站点）、`12174`（多节点同步）、`8423`（从站点备份）三篇文章。
- **涉及的其他知识页面：** `wordpress-multinode-architecture-evolution.md`、`cross-border-rsync-and-vps-file-sync.md`、`wordpress-multinode-comment-sync-worker.md`、`wp-cli-wordpress-command-line.md`
- **建议调整方向：** 如果保留比较视角，可在开头增加“本页比较两种扩展路线”的范围说明；如果两主题继续增长，建议拆分为“WordPress Multisite 迁移”和“WordPress 多节点同步与从站备份”，并把架构演进结论继续留在 `wordpress-multinode-architecture-evolution.md`。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中高（双主题事实清楚）；是否拆分属于组织决策。

### 3.6 `cloudflare-cache-invalidation-cache-tag-prefix.md`

- **文件路径：** `knowledge/pages/cloudflare-cache-invalidation-cache-tag-prefix.md`
- **当前页面标题：** Cloudflare 精准缓存清除：Cache-Tag、路径前缀与 API
- **问题等级：** 中
- **问题类型：** 主题边界漂移 / 标题过窄
- **具体问题描述：** 主体讲 Cache-Tag、路径前缀、API 清除、验证和 APO 结构性修改边界；最后一个 H3 `APO 缓存失效：Cf-Cache-Status: BYPASS 的排查` 是独立的故障排查主题，涉及响应头、浏览器重载、Cookie 和 WP Editor.md，不属于精准缓存清除。标题未覆盖这一部分。
- **证据：**
  - 7 个 H3；最后两个为 `APO 与结构性修改的边界` 和 `APO 缓存失效：Cf-Cache-Status: BYPASS 的排查`。
  - BYPASS 排查段落包含 `Cache-Control`、`Cf-Apo-Via`、`Cf-Cache-Status`、硬性重载、`PHPSESSID`、`argon_user_token`、`wp-editormd-lang` 等独立诊断证据。
  - 来源与依据为 2 篇个人原始文章：精准清除主题和后续 APO BYPASS 排查主题。
- **涉及的其他知识页面：** `wordpress-performance-optimization.md`、`cloudflare-free-vs-pro-tradeoffs.md`、`cloudflare-worker-wordpress-edge-cache.md`、`wordpress-availability-monitoring-and-frontend-incident.md`
- **建议调整方向：** 将 APO BYPASS 排查迁移到独立页面（例如“Cloudflare APO 缓存绕过排查”），或将标题扩展为“Cloudflare 缓存清除与 APO 缓存失效排查”。`APO 与结构性修改的边界` 与缓存清除直接相关，可保留在本页。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（边界漂移明显）；是否拆分为独立页需人工确认。

### 3.7 `nextcloud-docker-personal-cloud.md`

- **文件路径：** `knowledge/pages/nextcloud-docker-personal-cloud.md`
- **当前页面标题：** Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界
- **问题等级：** 中
- **问题类型：** 内容归属 / 伴随服务
- **具体问题描述：** 前 4 个 H3 讲 Nextcloud 的数据库/网络/预部署、初始化/可信域名/反代、Redis/安全、升级/客户端；最后 H3 `为 Nextcloud 部署 OnlyOffice 容器` 是独立应用部署，涉及 Redis/public-net、JWT secret、端口、证书和反向代理。标题未提及 OnlyOffice，页面由 2 篇来源文章合并。
- **证据：**
  - 5 个 H3；最后一个为 `为 Nextcloud 部署 OnlyOffice 容器`。
  - 来源与依据列出 Post ID `11827`（Nextcloud）和 `289`（OnlyOffice）两篇文章。
  - OnlyOffice 段落包含独立的容器网络、JWT、端口、证书和 Nextcloud 插件配置要求。
- **涉及的其他知识页面：** `self-hosted-file-sharing-tools.md`、`reverse-proxy-principles-and-nginx-multisite.md`、`home-datacenter-architecture-and-application-map.md`
- **建议调整方向：** 将 OnlyOffice 部署迁移到独立页面（例如“Nextcloud + OnlyOffice 在线文档部署”），或在标题和核心说明中明确包含 OnlyOffice。Nextcloud 主页面继续聚焦网盘部署、可信域名/反代、Redis、升级和客户端。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中（OnlyOffice 是伴随服务，是否共页有组织取舍）。

### 3.8 `iptables-packet-flow-and-docker-boundaries.md`

- **文件路径：** `knowledge/pages/iptables-packet-flow-and-docker-boundaries.md`
- **当前页面标题：** 理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界
- **问题等级：** 中
- **问题类型：** 主题边界漂移 / 应用场景
- **具体问题描述：** 前 5 个 H3 讲 iptables 数据包路径、表链顺序、Docker/NAT 责任、性能和常用操作；最后 H3 `透明代理旁路网关：iptables 与 redsocks2 的职责分工` 是一个独立的旁路网关架构/应用场景，涉及 redsocks2、LXC、DNS 和流量分流。标题未覆盖。
- **证据：**
  - 6 个 H3；最后一个为 `透明代理旁路网关：iptables 与 redsocks2 的职责分工`。
  - 该段详细区分“单臂旁路由”和“旁路网关”，并讨论 redsocks2、tun2socks、LXC、上游 HTTP/SOCKS5 代理和 DNS。
  - 来源与依据为 2 篇个人原始文章：iptables 数据包路径/性能与透明代理旁路网关。
- **涉及的其他知识页面：** `proxifier-and-gost-proxy-routing.md`、`proxychains-cli-proxy.md`、`home-soft-router-hardware-and-firmware.md`、`openwrt-router-and-docker-deployment.md`
- **建议调整方向：** 将透明代理旁路网关拆为独立页面，或把标题扩展为“iptables：数据包路径、Docker/NAT 与透明代理旁路网关”。基础数据包路径页继续保留表链、Docker/NAT 和性能边界。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中高（应用场景独立）；拆分粒度需人工确认。

### 3.9 `home-dns-split-routing-dnsmasq-smartdns.md`

- **文件路径：** `knowledge/pages/home-dns-split-routing-dnsmasq-smartdns.md`
- **当前页面标题：** 家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy
- **问题等级：** 低
- **问题类型：** 标题概括不足
- **具体问题描述：** 页面还包含 `AdGuard Home：本地 DNS、DoH/DoT 与广告过滤` H3，标题未列出 AdGuard Home；知识地图描述已包含 AdGuard Home，说明它是页面重要组成部分。
- **证据：**
  - 7 个 H3；最后一个为 `AdGuard Home：本地 DNS、DoH/DoT 与广告过滤`。
  - 来源与依据列出 3 篇个人原始文章；核心说明提到 dnsmasq、SmartDNS、dnscrypt-proxy，但未提 AdGuard Home。
- **涉及的其他知识页面：** `bind9-dns-server-webmin.md`、`home-soft-router-hardware-and-firmware.md`、`ipv6-inbound-access-and-lucky-gateway.md`
- **建议调整方向：** 在标题中加入 AdGuard Home，或将 AdGuard Home 拆为独立本地 DNS/过滤页面；如果保留在本页，建议在核心说明中说明它承担的是本地 DNS/广告过滤层。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；高（标题遗漏）；影响较低。

### 3.10 `emby-media-library-scraping-and-deduplication.md`

- **文件路径：** `knowledge/pages/emby-media-library-scraping-and-deduplication.md`
- **当前页面标题：** Emby 媒体库的预处理、刮削与去重：TinyMediaManager 实践
- **问题等级：** 低
- **问题类型：** 标题范围略窄
- **具体问题描述：** 主体围绕 Emby/TMM 分工、NFO/图片预处理、免费/Pro、网络、TMM 设置、重复统计；最后一个 H3 `Emby 进阶：海报加载、TMDB 刮削与多版本/花絮管理` 更偏 Emby 服务器运维/进阶功能，而非 TMM 预处理。
- **证据：**
  - 8 个 H3；最后一个为 `Emby 进阶：海报加载、TMDB 刮削与多版本/花絮管理`。
  - 该段涉及 Emby 海报缓存、TMDB DNS、Reports 插件、CoverArt、多版本命名和花絮目录。
  - 来源与依据为 2 篇个人原始文章：TMM 预处理/去重和 Emby 进阶功能。
- **涉及的其他知识页面：** `emby-public-display-with-cloudflare.md`、`emby-playback-selection-and-library-migration.md`、`nas-selection-and-virtualization-models.md`
- **建议调整方向：** 如果保留，可将标题改为“Emby 媒体库管理与 TinyMediaManager 实践”；或将 Emby 进阶运维段落迁移到 `emby-playback-selection-and-library-migration.md`，本页专注 TMM 预处理、刮削和去重。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中（Emby 进阶与媒体库管理相关，是否拆分需人工判断）。

### 3.11 `local-llm-ollama-and-clients.md`

- **文件路径：** `knowledge/pages/local-llm-ollama-and-clients.md`
- **当前页面标题：** 本地大语言模型：Ollama、LobeChat 与 API 供应商接入
- **问题等级：** 低
- **问题类型：** 聚合度偏高 / 标题可更精确
- **具体问题描述：** 页面合并 5 篇文章，覆盖 Mac 硬件/Ollama 部署、CORS/macOS 启动、Llama Vision、Ollama 管理、LobeChat 设置、本地 UI/API 供应商、LobeChat 服务端数据库版。标题基本覆盖，但内容横跨本地模型运行时、客户端选型、API 供应商和服务器部署，页面约 8.8k 字符。
- **证据：**
  - 5 篇个人原始文章；8 个 H3；约 8.8k 字符。
  - H3 包括 `Llama 3.2 Vision 与本地图文测试`、`本地 UI 选型与 API 供应商概览`、`LobeChat 服务端数据库版部署`。
  - 知识地图描述列出 Ollama、LobeChat、ChatGPT Next Web/Chatbot UI、Llama 3.2 Vision、API 供应商和 Token/知识截止边界。
- **涉及的其他知识页面：** `chatbox-ai-client.md`、`chatbox-ollama-knowledge-base.md`、`embedding-service-pve-lxc.md`、`openrouter-api-gateway-and-payment.md`
- **建议调整方向：** 如果继续作为“本地大语言模型与客户端”指南，可在开头明确范围；若页面继续增长，建议拆分为“Ollama 部署与模型管理”和“LobeChat/客户端与 API 供应商”。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中（聚合度高但主题仍围绕本地 LLM 与客户端）。

### 3.12 `home-datacenter-architecture-and-application-map.md`

- **文件路径：** `knowledge/pages/home-datacenter-architecture-and-application-map.md`
- **当前页面标题：** 家庭数据中心架构与应用地图：入口、存储、媒体和运维
- **问题等级：** 低
- **问题类型：** 总览页偏大 / 可能与专题页重复
- **具体问题描述：** 作为应用地图，页面覆盖应用分层、拓扑演进、外部访问链、运维终端、软件环境、硬件选择、建设动因/域名/容灾等，7 篇来源文章、11 个 H3、约 8.3k 字符。标题与内容匹配，但部分操作细节与专题页重叠，需保持总览定位。
- **证据：**
  - 7 篇个人原始文章；11 个 H3；约 8.3k 字符。
  - H3 包括 `家庭拓扑的时间演进`、`外部访问家庭应用的实际链路`、`运维终端、客户端与集中/分散管理`、`软件环境：LNMP、Docker、LXC 与 PVE`、`硬件选择：利旧优先与四项基础条件`。
  - 页面通过相关知识链接指向 Nextcloud、Chevereto、Portainer、Tailscale 和 DDoS 演进等专题页，说明总览定位已经存在。
- **涉及的其他知识页面：** `nextcloud-docker-personal-cloud.md`、`chevereto-self-hosted-image-hosting.md`、`portainer-docker-management.md`、`tailscale-virtual-networking-and-derp.md`、`home-datacenter-ddos-defense-evolution.md`
- **建议调整方向：** 保留为家庭数据中心总览/应用地图，减少具体操作细节，把部署参数和排错步骤留给专题页；后续新增应用时优先更新地图中的职责与链接，不继续扩展为完整教程。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中（总览页合理，主要是粒度与重复风险）。

### 3.13 `wordpress-multinode-architecture-evolution.md`

- **文件路径：** `knowledge/pages/wordpress-multinode-architecture-evolution.md`
- **当前页面标题：** WordPress 多节点架构与演进
- **问题等级：** 低
- **问题类型：** 演进总览合理但篇幅大 / 与专题页重叠风险
- **具体问题描述：** 页面约 11.7k 字符、6 篇个人文章加 1 份官方来源，覆盖 5 个架构阶段和架构边界，标题与内容匹配。它承担演进总览，合理；但包含 Tunnel replicas、APO、Worker 双写、MariaDB 版本、rsync 等细节，与专题页有重叠风险，后续容易继续膨胀。
- **证据：**
  - 6 个 H3：从单节点到多节点、第二次架构重构、读写分离、自动化同步探索、控制面与读服务节点分离、架构边界与可靠性设计。
  - 相关知识链接指向 `wordpress-multisite-and-multinode.md`、`wordpress-performance-optimization.md`、`wordpress-multinode-comment-sync-worker.md`、`cross-border-rsync-and-vps-file-sync.md`、`wordpress-mail-control-multinode.md` 等专题页。
  - 页面包含 Cloudflare Replica 官方规格、APO 回源、Worker 双写、MariaDB 次版本和 rsync 等专题细节。
- **涉及的其他知识页面：** `wordpress-multisite-and-multinode.md`、`wordpress-performance-optimization.md`、`wordpress-multinode-comment-sync-worker.md`、`cross-border-rsync-and-vps-file-sync.md`、`wordpress-mail-control-multinode.md`
- **建议调整方向：** 保持“架构演进总览”定位，后续新增细节优先写入专题页，本页只保留阶段结论、取舍和跨页链接；可在开头增加“本页为演进总览，专题细节见相关知识”的范围说明。
- **判断依据与置信度：** 依据页面现有正文、H3 结构、来源与依据及相关知识链接判断；中（总览定位合理，风险在后续膨胀）。

## 4. 各知识方向审查情况

### 4.1 Web 应用性能

- **页面数：** 3；**通过：** 3；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 3 页全部通过。触发本次审计的 `wordpress-performance-optimization.md` 已完成边界收缩：核心与章节集中在 OPcache、Redis、页面缓存、插件治理、CDN、APO/SPC、静态交付和 Instant.page；多节点架构演进只作为外链。`wordpress-request-processing-and-performance.md` 与 `wordpress-static-site-generation-simply-static.md` 的标题与内容一致。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.2 WordPress 运维与自动化

- **页面数：** 17；**通过：** 15；**高：** 0；**中：** 1；**低：** 1。
- **问题页面：** `wordpress-multisite-and-multinode.md`（中）、`wordpress-multinode-architecture-evolution.md`（低）。
- **审查结论：** 17 页中 15 页通过，1 个中等问题、1 个低等问题。`wordpress-multisite-and-multinode.md` 同时承载 Multisite 迁移和多节点同步两个主题；`wordpress-multinode-architecture-evolution.md` 作为演进总览合理，但篇幅大、与专题页重叠风险需监控。其余页面（WP-CLI、可用性监控、WGCloud、SSRF/Fake-IP、邮件控制、评论链接、数据库连接、rsync、Worker 评论、社交分享、Rank Math、AI Engine、上传限制、多语言、致命错误恢复）标题与内容匹配。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.3 Cloudflare 边缘应用与架构

- **页面数：** 28；**通过：** 26；**高：** 1；**中：** 1；**低：** 0。
- **问题页面：** `cloudflare-tunnel-transport-quic-http2.md`（高）、`cloudflare-cache-invalidation-cache-tag-prefix.md`（中）。
- **审查结论：** 28 页中 26 页通过，1 个高等级问题、1 个中等级问题。`cloudflare-tunnel-transport-quic-http2.md` 标题只覆盖传输协议，却包含非标准端口/SEO 与 URI 路径分流；`cloudflare-cache-invalidation-cache-tag-prefix.md` 在精准缓存清除之外加入 APO BYPASS 排查。其余页面主题边界总体清晰；`cloudflare-zero-trust-access.md`、`cloudflare-worker-wordpress-edge-cache.md`、`cloudflare-api-shield.md` 的扩展内容均服务于核心主题，判为通过。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.4 声乐与身体觉察

- **页面数：** 7；**通过：** 7；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 7 页全部通过。各页分别围绕情感表达、身体乐器模型、身体觉察与学习路径、音程/和弦/和声、声部与舒适区、简谱读谱、歌曲耐听性展开，标题与正文核心一致；跨页引用均服务于同一领域。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.5 AI 检索与个人知识库

- **页面数：** 12；**通过：** 11；**高：** 0；**中：** 0；**低：** 1。
- **问题页面：** `local-llm-ollama-and-clients.md`（低）。
- **审查结论：** 12 页中 11 页通过，1 个低等问题。`local-llm-ollama-and-clients.md` 聚合度偏高，但标题已覆盖 Ollama、LobeChat 与 API 供应商，问题主要是页面较大、可考虑后续拆分。Chatbox、本地 RAG、RAG 原理、MCP、Cloudflare AI Search、博客知识库实践、公开端点治理、OpenRouter、多模态生成和 Bing favicon 页面均通过。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.6 个人知识工程与语义组织

- **页面数：** 5；**通过：** 4；**高：** 1；**中：** 0；**低：** 0。
- **问题页面：** `lightweight-blog-knowledge-index.md`（高）。
- **审查结论：** 5 页中 4 页通过，1 个高等级问题。`lightweight-blog-knowledge-index.md` 是 10 篇文章的系列汇总，13 个 H3 覆盖多个可独立成页的子系统；`personal-knowledge-engineering.md`、`semantic-vectors-and-similarity.md`、`personal-digital-persona-and-ai-readable-blog.md`、`personal-blog-trusted-knowledge-anchor.md` 标题与内容匹配。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.7 自托管与家庭基础设施

- **页面数：** 66；**通过：** 59；**高：** 2；**中：** 2；**低：** 3。
- **问题页面：** `trinitycore-server-version-and-maintenance.md`（高）、`personal-blog-setup-and-argon-theme.md`（高）、`nextcloud-docker-personal-cloud.md`（中）、`iptables-packet-flow-and-docker-boundaries.md`（中）、`home-dns-split-routing-dnsmasq-smartdns.md`（低）、`emby-media-library-scraping-and-deduplication.md`（低）、`home-datacenter-architecture-and-application-map.md`（低）。
- **审查结论：** 66 页中 59 页通过，2 个高等级、2 个中等级、3 个低等级问题。问题集中在：TrinityCore 页面把选型/维护与部署/NPCBot/注册站合并；个人博客搭建页面把建站路线与博客意义/断网反思/运营合并；Nextcloud 页面加入 OnlyOffice 部署；iptables 页面加入透明代理旁路网关；Home DNS 页面加入 AdGuard Home；Emby 媒体库页面加入 Emby 进阶运维；家庭数据中心地图作为总览页偏大。其余 59 页均通过，涵盖 NAS、Emby 播放、Komga、群晖/威联通、邮件、路由器、OpenWrt、IPv6、Bind9、Kali、Roxy-WI、Traefik、Nginx/NPM/宝塔、Portainer、PeerTube、AI 图像、移动通信、Emby 公开展示、Embedding 服务、PVE 升级、Home Assistant、跨境访问、MASQUE/WARP、Telegram、ICP 备案、静态托管、导航页、怀旧游戏、Minecraft、IPTV、磁盘清理、Docker 代理、Proxifier/gost、acme.sh、自部署/托管、Umami、Tailscale、Next-terminal、Debian 运维、MinIO、NAS 选型、反向代理、Uptime Kuma/Bark、宝塔面板、多拨、Proxychains、MySQL 初始化、Shlink。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.8 日常生活与个人实践

- **页面数：** 1；**通过：** 1；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 1 页通过。骑行配件页面标题与内容一致，个人经验边界清晰。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.9 生命科学与医学

- **页面数：** 3；**通过：** 3；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 3 页全部通过。细胞/免疫、HIV、除颤器/起搏器三页标题与内容一致，科普边界明确。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.10 Web 页面生命周期与前端架构

- **页面数：** 4；**通过：** 4；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 4 页全部通过。内容模型、页面生成权、Ajax/同源策略、页面生命周期四页主题边界清晰，互相引用服务于同一概念链。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.11 认知、文化与社会理解

- **页面数：** 11；**通过：** 11；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 11 页全部通过。缘起性空、佛教理论树、佛教与科学、他人认知模型、通才学习、AI 使用层次、魔兽职业模型、韩国民主化、拉马努金、系统视角、日本动漫等页面标题与正文核心一致，均保留个人观察/文化分析边界。
- **页面清单：** 完整清单及逐页结论见附录 A。

### 4.12 知识推断与认知方法

- **页面数：** 3；**通过：** 3；**高：** 0；**中：** 0；**低：** 0。
- **问题页面：** 无。
- **审查结论：** 3 页全部通过。经验到模型、LLM 语言生成、概率思维三页标题与内容一致。
- **页面清单：** 完整清单及逐页结论见附录 A。

## 5. 全局性问题

### 5.1 多篇文章合并导致标题跟不上内容

`trinitycore-server-version-and-maintenance.md`、`personal-blog-setup-and-argon-theme.md`、`cloudflare-tunnel-transport-quic-http2.md`、`cloudflare-cache-invalidation-cache-tag-prefix.md`、`nextcloud-docker-personal-cloud.md`、`iptables-packet-flow-and-docker-boundaries.md`、`home-dns-split-routing-dnsmasq-smartdns.md` 都存在类似模式：页面最初围绕一个主题建立，后续相关文章被继续合并进来，但标题没有随内容扩展。结果是页面标题只覆盖最初主题，正文却包含部署、排错、伴随服务或另一篇文章的核心知识。

### 5.2 系列文章被压缩进单个大页面

`lightweight-blog-knowledge-index.md` 是最明显的案例：10 篇系列文章被压缩成一个 13 个 H3、约 14.5k 字符的页面。`local-llm-ollama-and-clients.md`、`home-datacenter-architecture-and-application-map.md`、`wordpress-multinode-architecture-evolution.md` 也有类似趋势，只是它们仍保持了较清楚的统一主题。共同问题是“总览/系列索引”和“实现细节”没有分层，页面越来越大，后续维护和导航成本上升。

### 5.3 总览页与专题页的粒度不一致

`home-datacenter-architecture-and-application-map.md` 和 `wordpress-multinode-architecture-evolution.md` 都承担总览/演进叙事，但正文中包含不少可以放在专题页的操作细节。总览页本身是合理的，问题在于没有明确“只做地图/演进结论，细节外链”的边界，后续容易继续膨胀，并与 `nextcloud-docker-personal-cloud.md`、`wordpress-performance-optimization.md`、`wordpress-multinode-comment-sync-worker.md` 等专题页重复。

### 5.4 比较型双主题页面需要明确范围

`wordpress-multisite-and-multinode.md` 明确区分了 Multisite 和多节点，并指出两者不能混为一谈；这种比较有组织价值，但两套主题都有独立知识价值。页面目前通过标题和核心说明维持了边界，后续若任一主题继续增长，应重新评估是否拆分。

### 5.5 相关知识链接覆盖不完整

全量扫描发现 11 个页面没有 `## 相关知识` 段落。多数是单一主题的短页面，不一定需要强制补链；但 `trinitycore-server-version-and-maintenance.md` 这种多主题聚合页没有相关知识链接，会进一步削弱页面定位和跨页关系。维护时可将“新增或大幅扩展页面后检查相关知识”作为常规步骤。

## 6. 后续维护建议

### 6.1 在 Maintenance 中增加“标题—内容匹配”检查

- 将页面标题与全部 H3、核心说明、来源文章标题逐项对照；若存在 H3 主题不在标题覆盖范围内，标记为“待判断”。
- 若一个新 H3 可以独立回答一个完整问题，且已有或适合建立独立页面，应优先评估迁移，而不是继续堆叠。
- 若页面主题确实扩大，应同步修改标题、核心说明和知识地图描述；不能只改正文不改标题。

### 6.2 增加结构性预警指标

建议在 Maintenance 中把以下情况作为“需要人工复核”的软触发条件，而不是自动拆分规则：

- 页面约超过 8k 字符，或 H3 超过 8 个；
- 页面合并 5 篇及以上来源文章；
- 页面包含 2 个及以上可独立成页的 H3，且各自有独立结论或操作步骤；
- 同一页面出现“主应用 + 伴随服务部署”（如 Nextcloud + OnlyOffice）或“基础原理 + 特定应用架构”（如 iptables + redsocks2）；
- 页面出现与标题无关的故障排查、端口/SEO、注册站、安装流程等后续文章主题。

### 6.3 区分“总览/系列索引页”和“专题页”

- 总览页只保留主题地图、阶段结论、取舍和链接，不继续吸收操作步骤、命令和排错细节。
- 系列文章建议采用“1 个总览页 + N 个专题页”：总览页负责说明系列结构，专题页负责可复用的独立知识。`lightweight-blog-knowledge-index.md` 是优先评估对象。
- 总览页开头可增加“本页范围”说明，明确哪些内容留在本页、哪些内容由专题页承载。

### 6.4 建立跨页“主承载页”判断

- 更新页面前，先检查相关知识页面和知识地图：同一主题是否已有主承载页；若已有，优先补充链接和简短结论，不复制完整操作细节。
- 对比较型页面，明确“比较视角”与“单主题页”的分工：比较页保留差异和取舍，单主题页保留完整实现。
- 对伴随服务（如 OnlyOffice、redsocks2、AdGuard Home），先判断它是否已有独立页面或是否值得独立成页；不要默认塞入主应用页面。

### 6.5 将全量结构审计纳入周期性维护

- 按 12 个知识方向分批审查，每批同时检查标题、H3、来源数量、相关链接和跨页重叠；避免一次性读取全部页面造成上下文负担。
- 审计结果继续保存在 `knowledge/audits/`，只记录证据和建议，不自动修改知识页面。
- 对“通过”页面也保留简短结论，便于下次审计对比；对高/中问题页面记录人工确认结果和后续处理状态。

## 附录 A：全量页面审查清单

说明：下表覆盖 `knowledge/pages/` 下全部 160 个页面；“通过”表示标题与正文核心主题匹配、未发现需要单列的主题边界问题；“高/中/低”对应正文第 3 节的问题页面。

| 知识方向 | 页面 | 结论 |
|---|---|---|
| Web 应用性能 | `wordpress-request-processing-and-performance.md` | 通过 |
| Web 应用性能 | `wordpress-performance-optimization.md` | 通过 |
| Web 应用性能 | `wordpress-static-site-generation-simply-static.md` | 通过 |
| WordPress 运维与自动化 | `wp-cli-wordpress-command-line.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-multinode-architecture-evolution.md` | 低 |
| WordPress 运维与自动化 | `wordpress-multisite-and-multinode.md` | 中 |
| WordPress 运维与自动化 | `wordpress-availability-monitoring-and-frontend-incident.md` | 通过 |
| WordPress 运维与自动化 | `wgcloud-ops-monitoring.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-ssrf-and-fake-ip.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-mail-control-multinode.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-internal-ip-comment-reply-links.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-database-connection-errors-on-low-end-vps.md` | 通过 |
| WordPress 运维与自动化 | `cross-border-rsync-and-vps-file-sync.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-multinode-comment-sync-worker.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-social-sharing-and-cookie-consent.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-rank-math-seo.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-ai-engine.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-file-upload-limits.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-multilingual-translation-seo.md` | 通过 |
| WordPress 运维与自动化 | `wordpress-fatal-error-recovery.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-edge-random-image-api.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-r2-image-hosting.md` | 通过 |
| Cloudflare 边缘应用与架构 | `chevereto-multinode-sync.md` | 通过 |
| Cloudflare 边缘应用与架构 | `chevereto-self-hosted-image-hosting.md` | 通过 |
| Cloudflare 边缘应用与架构 | `syncthing-multinode-file-sync.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cross-device-text-and-file-transfer.md` | 通过 |
| Cloudflare 边缘应用与架构 | `self-hosted-file-sharing-tools.md` | 通过 |
| Cloudflare 边缘应用与架构 | `v-mianqian-payment-monitor.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cryptgeon-self-destructing-notes.md` | 通过 |
| Cloudflare 边缘应用与架构 | `vaultwarden-password-manager.md` | 通过 |
| Cloudflare 边缘应用与架构 | `it-tools-self-hosted-toolbox.md` | 通过 |
| Cloudflare 边缘应用与架构 | `coturn-stun-turn-server.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-worker-wordpress-edge-cache.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-waf-and-ddos-protection.md` | 通过 |
| Cloudflare 边缘应用与架构 | `home-datacenter-ddos-defense-evolution.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-platform-and-access-paths.md` | 通过 |
| Cloudflare 边缘应用与架构 | `edge-image-api-access-control-and-caching.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-precursor-bot-protection.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-cache-invalidation-cache-tag-prefix.md` | 中 |
| Cloudflare 边缘应用与架构 | `cloudflare-api-shield.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-worker-kv-reading-stats.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-free-vs-pro-tradeoffs.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-zaraz-third-party-scripts.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-tunnel-transport-quic-http2.md` | 高 |
| Cloudflare 边缘应用与架构 | `cloudflare-zero-trust-access.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-cdn-ip-selection.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-traffic-rules-and-cache.md` | 通过 |
| Cloudflare 边缘应用与架构 | `cloudflare-ddos-incident-admin-ajax.md` | 通过 |
| 声乐与身体觉察 | `singing-as-emotional-expression.md` | 通过 |
| 声乐与身体觉察 | `body-as-instrument-vocal-system-model.md` | 通过 |
| 声乐与身体觉察 | `body-awareness-and-singing-learning-paths.md` | 通过 |
| 声乐与身体觉察 | `intervals-chords-and-harmony.md` | 通过 |
| 声乐与身体觉察 | `voice-types-and-comfortable-range.md` | 通过 |
| 声乐与身体觉察 | `jianpu-and-vocal-score-reading.md` | 通过 |
| 声乐与身体觉察 | `song-durability-and-creation-context.md` | 通过 |
| AI 检索与个人知识库 | `cloudflare-ai-search-managed-rag.md` | 通过 |
| AI 检索与个人知识库 | `blog-ai-knowledge-base-practice.md` | 通过 |
| AI 检索与个人知识库 | `ai-knowledge-access-mcp-public-endpoints.md` | 通过 |
| AI 检索与个人知识库 | `model-context-protocol.md` | 通过 |
| AI 检索与个人知识库 | `bing-favicon-site-recognition-and-display.md` | 通过 |
| AI 检索与个人知识库 | `local-rag-demo-transformers-faiss.md` | 通过 |
| AI 检索与个人知识库 | `chatbox-ollama-knowledge-base.md` | 通过 |
| AI 检索与个人知识库 | `rag-principles-and-pipeline.md` | 通过 |
| AI 检索与个人知识库 | `chatbox-ai-client.md` | 通过 |
| AI 检索与个人知识库 | `openrouter-api-gateway-and-payment.md` | 通过 |
| AI 检索与个人知识库 | `local-llm-ollama-and-clients.md` | 低 |
| AI 检索与个人知识库 | `multimodal-ai-generation-and-proxy.md` | 通过 |
| 个人知识工程与语义组织 | `lightweight-blog-knowledge-index.md` | 高 |
| 个人知识工程与语义组织 | `personal-digital-persona-and-ai-readable-blog.md` | 通过 |
| 个人知识工程与语义组织 | `personal-knowledge-engineering.md` | 通过 |
| 个人知识工程与语义组织 | `semantic-vectors-and-similarity.md` | 通过 |
| 个人知识工程与语义组织 | `personal-blog-trusted-knowledge-anchor.md` | 通过 |
| 自托管与家庭基础设施 | `trinitycore-server-version-and-maintenance.md` | 高 |
| 自托管与家庭基础设施 | `komga-comic-library-selection-and-deployment.md` | 通过 |
| 自托管与家庭基础设施 | `synology-hdd-spin-down-and-raid-maintenance.md` | 通过 |
| 自托管与家庭基础设施 | `qnap-nas-storage-expansion.md` | 通过 |
| 自托管与家庭基础设施 | `safari-deceptive-website-warning.md` | 通过 |
| 自托管与家庭基础设施 | `personal-domain-email-ses-resend.md` | 通过 |
| 自托管与家庭基础设施 | `poste-io-mail-server.md` | 通过 |
| 自托管与家庭基础设施 | `macos-automount-smb-network-drive.md` | 通过 |
| 自托管与家庭基础设施 | `chevereto-watermark-configuration.md` | 通过 |
| 自托管与家庭基础设施 | `obsidian-picgo-core-chevereto-image-upload.md` | 通过 |
| 自托管与家庭基础设施 | `nextcloud-docker-personal-cloud.md` | 中 |
| 自托管与家庭基础设施 | `stripe-account-activation-and-payout-boundaries.md` | 通过 |
| 自托管与家庭基础设施 | `home-soft-router-hardware-and-firmware.md` | 通过 |
| 自托管与家庭基础设施 | `openwrt-router-and-docker-deployment.md` | 通过 |
| 自托管与家庭基础设施 | `ipv6-inbound-access-and-lucky-gateway.md` | 通过 |
| 自托管与家庭基础设施 | `home-dns-split-routing-dnsmasq-smartdns.md` | 低 |
| 自托管与家庭基础设施 | `bind9-dns-server-webmin.md` | 通过 |
| 自托管与家庭基础设施 | `kali-linux-security-assessment-lab.md` | 通过 |
| 自托管与家庭基础设施 | `roxy-wi-haproxy-management.md` | 通过 |
| 自托管与家庭基础设施 | `traefik-file-provider-load-balancing.md` | 通过 |
| 自托管与家庭基础设施 | `nginxwebui-graphical-nginx.md` | 通过 |
| 自托管与家庭基础设施 | `nginx-proxy-manager-reverse-proxy.md` | 通过 |
| 自托管与家庭基础设施 | `baota-nginx-nonstandard-port-reverse-proxy.md` | 通过 |
| 自托管与家庭基础设施 | `portainer-docker-management.md` | 通过 |
| 自托管与家庭基础设施 | `nginx-hls-reverse-proxy.md` | 通过 |
| 自托管与家庭基础设施 | `peertube-private-video-platform.md` | 通过 |
| 自托管与家庭基础设施 | `local-ai-image-generation-mac.md` | 通过 |
| 自托管与家庭基础设施 | `personal-mobile-communication-resource-plan.md` | 通过 |
| 自托管与家庭基础设施 | `emby-public-display-with-cloudflare.md` | 通过 |
| 自托管与家庭基础设施 | `emby-media-library-scraping-and-deduplication.md` | 低 |
| 自托管与家庭基础设施 | `embedding-service-pve-lxc.md` | 通过 |
| 自托管与家庭基础设施 | `proxmox-ve-upgrade-issues.md` | 通过 |
| 自托管与家庭基础设施 | `home-assistant-pve-smart-home.md` | 通过 |
| 自托管与家庭基础设施 | `cross-border-access-whitelist-trends.md` | 通过 |
| 自托管与家庭基础设施 | `masque-and-warp.md` | 通过 |
| 自托管与家庭基础设施 | `telegram-passkey-login.md` | 通过 |
| 自托管与家庭基础设施 | `telegram-group-verification-policr-mini.md` | 通过 |
| 自托管与家庭基础设施 | `personal-blog-setup-and-argon-theme.md` | 高 |
| 自托管与家庭基础设施 | `miit-icp-filing-system.md` | 通过 |
| 自托管与家庭基础设施 | `static-site-hosting-options.md` | 通过 |
| 自托管与家庭基础设施 | `self-hosted-navigation-pages.md` | 通过 |
| 自托管与家庭基础设施 | `browser-retro-games-emulatorjs.md` | 通过 |
| 自托管与家庭基础设施 | `minecraft-bedrock-server-lxc.md` | 通过 |
| 自托管与家庭基础设施 | `iptvnator-web-iptv-player.md` | 通过 |
| 自托管与家庭基础设施 | `ikuai-iptv-multiscreen.md` | 通过 |
| 自托管与家庭基础设施 | `debian-disk-space-cleanup.md` | 通过 |
| 自托管与家庭基础设施 | `docker-proxy-image-pull.md` | 通过 |
| 自托管与家庭基础设施 | `proxifier-and-gost-proxy-routing.md` | 通过 |
| 自托管与家庭基础设施 | `acme-sh-certificate-automation.md` | 通过 |
| 自托管与家庭基础设施 | `iptables-packet-flow-and-docker-boundaries.md` | 中 |
| 自托管与家庭基础设施 | `self-hosted-vs-managed-service-tradeoffs.md` | 通过 |
| 自托管与家庭基础设施 | `umami-deployment-and-upgrade.md` | 通过 |
| 自托管与家庭基础设施 | `tailscale-virtual-networking-and-derp.md` | 通过 |
| 自托管与家庭基础设施 | `next-terminal-bastion-host.md` | 通过 |
| 自托管与家庭基础设施 | `home-datacenter-architecture-and-application-map.md` | 低 |
| 自托管与家庭基础设施 | `debian-system-operations-and-autostart.md` | 通过 |
| 自托管与家庭基础设施 | `minio-and-wordpress-video-gallery.md` | 通过 |
| 自托管与家庭基础设施 | `nas-selection-and-virtualization-models.md` | 通过 |
| 自托管与家庭基础设施 | `emby-playback-selection-and-library-migration.md` | 通过 |
| 自托管与家庭基础设施 | `reverse-proxy-principles-and-nginx-multisite.md` | 通过 |
| 自托管与家庭基础设施 | `uptime-kuma-and-bark-monitoring.md` | 通过 |
| 自托管与家庭基础设施 | `baota-linux-panel.md` | 通过 |
| 自托管与家庭基础设施 | `home-broadband-multidial-and-egress.md` | 通过 |
| 自托管与家庭基础设施 | `proxychains-cli-proxy.md` | 通过 |
| 自托管与家庭基础设施 | `mysql-database-initialization.md` | 通过 |
| 自托管与家庭基础设施 | `shlink-url-shortener.md` | 通过 |
| 日常生活与个人实践 | `cycling-accessories-and-safety-priorities.md` | 通过 |
| 生命科学与医学 | `human-cells-and-immune-defense.md` | 通过 |
| 生命科学与医学 | `hiv-aids-infection-treatment-prevention.md` | 通过 |
| 生命科学与医学 | `cardiac-rhythm-defibrillation-and-pacemaker.md` | 通过 |
| Web 页面生命周期与前端架构 | `web-content-model-and-page-separation.md` | 通过 |
| Web 页面生命周期与前端架构 | `web-page-generation-allocation.md` | 通过 |
| Web 页面生命周期与前端架构 | `ajax-cross-origin-web-basics.md` | 通过 |
| Web 页面生命周期与前端架构 | `web-page-lifecycle-from-full-reload-to-spa.md` | 通过 |
| 认知、文化与社会理解 | `dependent-origination-and-emptiness.md` | 通过 |
| 认知、文化与社会理解 | `buddhist-theory-awakening-tree.md` | 通过 |
| 认知、文化与社会理解 | `buddhism-and-science-dialogue.md` | 通过 |
| 认知、文化与社会理解 | `understanding-others-cognitive-models.md` | 通过 |
| 认知、文化与社会理解 | `generalist-learning-in-ai-era.md` | 通过 |
| 认知、文化与社会理解 | `ai-usage-levels-and-creative-collaboration.md` | 通过 |
| 认知、文化与社会理解 | `wow-mists-of-pandaria-class-mechanics.md` | 通过 |
| 认知、文化与社会理解 | `korean-democratization-interruptions-and-1987-breakthrough.md` | 通过 |
| 认知、文化与社会理解 | `ramanujan-intuition-and-era-mismatch.md` | 通过 |
| 认知、文化与社会理解 | `systems-thinking-from-parts-to-whole.md` | 通过 |
| 认知、文化与社会理解 | `japanese-anime-evolution-and-social-change.md` | 通过 |
| 知识推断与认知方法 | `from-experience-to-models-human-machine-inference.md` | 通过 |
| 知识推断与认知方法 | `llm-language-generation.md` | 通过 |
| 知识推断与认知方法 | `probability-thinking-monty-hall-and-card-counting.md` | 通过 |

## 附录 B：审计中未作为问题、但值得持续观察的页面

- `wordpress-performance-optimization.md`：本次触发案例，当前已通过。页面仍保留多活部署的一般性性能讨论，但明确外链到多节点架构页，属于合理交叉引用。
- `cloudflare-zero-trust-access.md`、`cloudflare-worker-wordpress-edge-cache.md`、`cloudflare-api-shield.md`：包含国内使用、静态模板、F5 对照等扩展内容，但均服务于核心主题，暂不构成主题混杂。
- `chatbox-ai-client.md` 与 `chatbox-ollama-knowledge-base.md`：两页都涉及 Chatbox 知识库，但前者是客户端总览，后者是 Ollama 嵌入模型 + Chatbox 知识库的具体闭环；当前边界可接受。
- `home-soft-router-hardware-and-firmware.md`：OpenClash 依赖冲突和双重 NAT 属于实践排错，仍在“软路由硬件与固件实践”范围内。
- 11 个没有 `## 相关知识` 的页面：`cardiac-rhythm-defibrillation-and-pacemaker.md`、`chevereto-watermark-configuration.md`、`cycling-accessories-and-safety-priorities.md`、`dependent-origination-and-emptiness.md`、`japanese-anime-evolution-and-social-change.md`、`korean-democratization-interruptions-and-1987-breakthrough.md`、`personal-mobile-communication-resource-plan.md`、`roxy-wi-haproxy-management.md`、`synology-hdd-spin-down-and-raid-maintenance.md`、`trinitycore-server-version-and-maintenance.md`、`wow-mists-of-pandaria-class-mechanics.md`。其中 `trinitycore-server-version-and-maintenance.md` 已在问题页中说明；其余页面可在后续维护中按实际关系补链，不必为补链而强行建立弱关联。

## 附录 C：本次审计未执行的操作

- 未修改、重命名、拆分、合并或删除任何现有知识页面。
- 未修改 `knowledge/knowledge-map.md`、`AGENTS.md`、工作流规则、模板或 Schema。
- 未修改来源文章或其他数据文件。
- 未执行 Git commit、push、pull、merge、rebase、reset 等操作。
- 未执行报告中提出的任何调整建议。
