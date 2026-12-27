# 知识地图（Knowledge Map）

## 1. 定位与目的

知识地图是 LLM Wiki 的知识全景图，用于呈现当前已经积累的知识领域、主要知识脉络及其内在联系，帮助人和 LLM 从整体上理解、观察和探索 Wiki 中的知识体系。

知识地图不仅是知识页面的导航目录，更重要的是对已有知识进行高层次的归纳和组织，揭示不同知识之间的联系，以及知识积累过程中逐渐形成的探索方向。

知识地图以 `knowledge/pages/` 中的正式知识页面为主要依据，不独立承载具体知识内容。地图中的描述应当能够通过相关知识页面得到理解和验证。

## 2. 组织原则

### 2.1 从实际知识积累中形成

知识领域、知识主题和知识脉络应当根据已经积累的知识内容逐步归纳，不预先设定固定的知识分类体系。

不要求每个知识页面都必须归属于某个明确的知识主题，也不因页面中出现某个概念或技术名词就自动创建新主题。

优先沿用已有的知识领域和主题。只有当新增知识形成了具有独立意义的知识方向，或者现有组织方式已经无法合理表达知识内容时，才考虑创建或调整相应结构。

### 2.2 体现知识脉络与内在联系

知识地图不应停留在知识页面的简单罗列，而应尽可能呈现知识之间的实际联系。

知识脉络可以体现某个领域内知识的连续积累、不同主题之间的依赖关系、从基础原理到实践应用的延伸，以及围绕某个问题形成的持续研究过程。

知识脉络主要呈现同一知识领域内部的组织关系和发展过程；跨领域关联则侧重呈现不同知识领域或相对独立主题之间的联系。

关联必须有知识内容作为依据，不能仅凭共享名词、表面相似或牵强的类比建立联系。

### 2.3 面向人和 LLM

知识地图应同时满足人的阅读和 LLM 的理解需求。

面向人，应当能够直观呈现 Wiki 的知识分布、积累脉络和潜在探索方向，使人能够从整体上认识已有知识，并发现值得进一步研究的内容。

面向 LLM，应当提供清晰的知识领域、主题、页面链接和关联描述，帮助其理解 Wiki 的整体结构，并在知识摄入、查询和维护过程中利用这些信息。

### 2.4 保持动态演化

知识地图不是一次性设计完成的固定分类结构，而是随着知识积累不断演化的文档。

允许知识领域、主题、知识脉络及其关联逐步形成、调整和扩展。已有结构不应成为限制新知识发展的边界。

调整知识地图时，应以实际知识内容和组织价值为依据，避免频繁改变已经稳定且有效的组织方式。

## 3. 内容结构

知识地图由以下四个部分组成。各部分根据实际知识积累逐步完善，不要求初期全部填充。

### 3.1 知识全景

对 Wiki 当前的整体知识分布和积累状态进行概括。

主要呈现：

- 当前已经涉及的主要知识领域。
- 哪些领域已经形成相对连续的知识积累。
- 哪些领域仍处于零散探索阶段。
- 当前知识积累呈现出的主要发展方向。

知识全景应当体现对整体知识内容的理解，而不是简单统计知识页面数量或罗列领域名称。

随着 Wiki 的发展，应根据实际变化更新整体描述。

### 3.2 知识领域

根据实际知识积累逐步形成若干知识领域，展示各领域的主要内容、知识主题和发展脉络。

每个知识领域原则上包含以下内容：

- **领域概述：** 说明该领域主要涉及的知识范围和关注方向。
- **知识脉络：** 描述领域内已经形成的主要知识方向，以及不同主题之间的联系和发展过程。
- **已有知识：** 列出该领域已经形成的主要知识主题，简要说明各主题的内容，并链接到能够支撑这些主题的代表性知识页面。
- **当前状态：** 简要描述该领域目前的知识积累情况。

知识领域不要求预先确定固定数量，也不要求所有领域采用完全相同的组织粒度。

知识主题应当具有相对独立的知识意义。一个主题可以由一个或多个知识页面支撑；同一个知识页面也可以涉及多个主题。

### 3.3 跨领域关联

记录不同知识领域或主题之间具有实际意义的联系，呈现单纯按照领域划分无法充分表达的知识结构。

跨领域关联可以包括：

- 不同领域之间的知识依赖或相互支撑。
- 不同领域中具有共同研究背景或机制的知识。
- 某个领域的实践经验对另一个领域的应用价值。
- 不同领域之间可以相互解释、补充或形成对照的知识。

每项关联应简要说明关联内容及其意义，并链接到相关知识页面。

不要求穷举所有可能的关联。只有当某种联系能够帮助理解知识体系，或者具有进一步探索的价值时，才值得记录。

### 3.4 值得继续探索的方向

根据现有知识积累，识别可能值得进一步研究的问题或方向，帮助人发现已有知识体系中的不足和潜在延伸空间。

每条探索线索原则上包含：

- **探索方向：** 简要说明值得继续研究的问题。
- **产生依据：** 说明该方向来自哪些已有知识、尚未解决的问题或跨领域关联。
- **可能价值：** 说明继续探索可能补充、完善或扩展哪些知识。

探索线索属于待研究建议，不代表已经形成的知识结论，也不自动构成 Wiki 的正式知识主题。

探索线索应当来源于实际知识积累中发现的问题、知识缺口或具有明确依据的延伸可能，不应为了扩展知识地图的内容而人为制造缺乏实际关联的研究方向。

用户可以根据实际兴趣和研究价值决定是否继续探索。

## 4. 维护原则

### 4.1 增量更新

知识摄入过程中，应根据新知识页面对现有知识结构的影响，判断是否需要更新知识地图。

主要考虑：

- 新知识是否扩展了已有领域或主题。
- 是否形成了具有独立意义的新知识方向。
- 是否补充或改变了已有知识脉络。
- 是否发现了值得记录的跨领域关联。
- 是否产生了有实际依据的新探索线索。

并非每次知识摄入都必须修改知识地图。

如果新页面只是补充已有主题中的细节，且没有明显改变整体知识结构，可以只更新相关知识页面的内部关联，暂不调整知识地图。

### 4.2 整体审视

知识地图可以在用户主动提出整体审视要求时，或者维护任务确实涉及较大范围的知识组织时，通过 maintenance 工作流进行整体审视和整理。

整体审视主要关注：

- 现有知识领域和主题是否仍然合理。
- 原本零散的知识是否已经形成新的知识脉络。
- 不同领域或主题之间是否出现值得记录的新关联。
- 现有知识地图是否存在重复、过时或缺乏依据的描述。
- 已有探索线索是否得到新知识的补充或解决。

对于已经得到充分研究和解决的探索线索，应根据研究结果更新相关知识脉络；对于已经失去研究价值或不再适用的线索，可以将其移除，避免探索方向长期堆积。

整体审视不等于每次都要调整知识地图。对于已经合理且稳定的结构，应尽量保持，避免为了体现维护成果而进行不必要的重组。

### 4.3 来源与依据

知识地图中的领域描述、知识脉络和跨领域关联，应当能够追溯到相关正式知识页面。

优先使用知识页面中的内容及其来源依据进行判断，不得脱离已有知识页面，仅凭模型自身知识生成缺乏依据的知识结构。

对于基于多个知识页面综合归纳的认识，应当通过相关页面链接体现其依据。

对于尚未得到充分验证的联系或推测，应明确表达其探索性质，不能作为已经确认的知识结论。

### 4.4 知识地图与知识页面的关系

知识地图负责呈现整体知识结构，知识页面负责承载具体知识内容。

两者之间应保持明确分工：

- 知识地图可以概括、归纳和关联知识，但不重复展开知识页面中的详细内容。
- 知识地图中的知识主题和关联，应尽可能链接到对应的正式知识页面。
- 知识页面的增加、更新或调整，不意味着必须同步改变知识地图；只有影响整体知识结构时才需要更新。
- 知识地图不能替代知识页面，也不能脱离正式知识页面的内容和依据，独立承担具体知识事实的证明与解释。

## 5. 当前阶段的实施边界

当前 MVP 阶段，知识地图采用 Markdown 文档进行维护，由 LLM 根据已有知识页面进行语义理解、归纳和组织。

不要求引入向量计算、自动聚类、独立主题注册表或实体关系数据库。

知识领域、主题、知识脉络和跨领域关联均由实际知识内容逐步形成，不依赖预先建立的固定分类体系。

知识地图的维护以实际知识变化为依据，允许部分章节暂时为空，也允许知识结构随着后续积累逐渐调整。

## 6. 当前知识积累

以下内容根据 `knowledge/pages/` 中已经建立的正式知识页面归纳，随实际积累增量调整。

### 6.1 知识全景

当前知识形成十二个方向：Web 应用性能、WordPress 运维与自动化、Cloudflare 边缘应用与架构、声乐与身体觉察、AI 检索与个人知识库、自托管与家庭基础设施、生命科学与医学、Web 页面生命周期与前端架构、知识推断与认知方法、个人知识工程与语义组织，认知、文化与社会理解，以及日常生活与个人实践。

前三个方向属于基础设施与应用技术，WordPress 性能与运维通过全站静态导出、缓存交付、多站点与多节点运维和邮件控制建立联系；WordPress 运维方向同时扩展 204 探活、Cloudflare 健康检查、评论 Worker 双写、社交分享与 Cookie 同意、Simply Static 静态化、FontAwesome 本地托管和 AI Engine 插件接入；WordPress 多站点与多节点页面保留早期迁移与同步边界，WordPress 多节点架构页面进一步把异地备份、Tunnel 双活、读写分离和控制面/读节点分离整理为独立演进脉络；Cloudflare 方向以随机图片 API 为例讨论边缘组件协作、安全缓存和访问主体评估，并扩展到 API Shield、Cache-Tag/前缀清除、Worker+KV 阅读统计、APO BYPASS、健康检查和 Free/Pro 取舍。

声乐方向围绕表达目的、身体模型、音程/和弦/和声结构、觉察学习和歌曲耐听性与创作制作差异形成个人艺术认识。

AI 检索方向以 Cloudflare AI Search 为实践对象，连接 RAG 技术、博客知识源、索引与成本治理、MCP 和 Agent 获取知识的方式，并进一步扩展到本地 RAG 最小闭环、embedding 服务、Chatbox/OpenRouter 客户端与 API 网关和搜索引擎站点识别。

自托管方向从长期运行服务的版本选择与维护，扩展到 Emby 公开展示与 TMM 媒体库整理、Umami 自建/托管取舍、Obsidian/PicGo-Core/Chevereto 图片上传、跨境访问、Passkey 认证、embedding 基础设施、VPS 多活与 rsync、软路由、家庭 DNS/加密中继、Stripe 账户边界和 Kali 实验环境。

生命科学与医学方向在细胞、免疫和 HIV 之外增加心脏电节律与急救设备科普。

Web 页面生命周期方向形成内容模型、页面生成权、浏览器生命周期和 Ajax/同源策略四条连续线索。

个人知识工程与语义组织方向从博客首次访问、内容结构和语义索引，继续连接系列导航、预计算推荐、AI 摘要、右侧菜单和个人博客可信知识锚点。

认知、文化与社会理解方向扩展了佛教缘起与觉醒之树、佛教—科学对话、AI 使用层次、拉马努金与时代错位、系统视角、韩国民主化、日本动漫和游戏职业机制。

日常生活与个人实践方向从骑行配件经验开始，知识推断与认知方法方向补充了概率思维案例。

现有积累来自二百六十五篇、一百六十个页面，仍处于早期阶段。

### 6.2 知识领域

#### Web 应用性能

**领域概述：** 关注 Web 应用处理请求与交付内容时的性能开销来源、可复用的处理结果，以及不同优化手段的适用条件。当前知识围绕 WordPress 请求处理、缓存复用、边缘 HTML 缓存和全站静态交付；多站点与多节点同步、部署及架构演进归入 WordPress 运维与自动化。

**知识脉络：** 从一次动态页面请求的处理链路出发，区分 PHP 编译、数据查询与计算、页面生成和内容交付等开销；在应用内部，通过 OPcache、对象缓存和页面缓存复用不同层次的结果，并治理插件带来的复杂度；在应用外部，通过静态资源外置、CDN、APO/Super Page Cache 改善内容交付；多站点与多节点同步、双活、读写分离和控制面/读节点分离等架构与运维内容分别由 WordPress 多站点与多节点、WordPress 多节点架构与演进页面承载，本领域只保留性能、缓存和交付相关结论。另一篇文章补充了全站静态导出的具体实现，以及导出完成判断对后续自动化流水线的影响；Instant.page 实践进一步补充悬停预加载、缓存/CDN/APO 协同、性能指标和敏感链接边界；Simply Static 实践进一步记录 URL 替换、本地目录/Docker 挂载、兼容性诊断、主题还原和 Font Awesome 边界，FontAwesome 本地托管进一步补充 CSS/webfonts、Code Snippets/wp_head、缓存清理和版本边界；Cloudflare 缓存线索进一步区分 APO、旧 Worker 方案和 Super Page Cache，说明本地页面缓存、边缘 HTML 缓存规则与内容更新清理之间的协作。

**已有知识：**

- [WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)：说明 PHP 与 WordPress 动态请求的主要处理环节、开销来源，以及内部和外部优化的划分。
- [WordPress 性能优化：缓存复用与内容交付](./pages/wordpress-performance-optimization.md)：说明内部缓存和插件治理、外部内容交付手段、全站静态导出，以及根据瓶颈和内容特点进行取舍的原则。
- [WordPress 全站静态化：Simply Static 导出、部署与还原边界](./pages/wordpress-static-site-generation-simply-static.md)：说明预渲染原理、URL/目录设置、Docker 挂载、兼容性诊断、主题还原、Font Awesome 和自动化边界。

**当前状态：** 由 Post ID `14844` 建立请求处理和优化方法两个页面，Post ID `13517` 补充全站静态导出与自动化条件，Post ID `13602` 补充 Cloudflare APO 与 Super Page Cache 的边缘 HTML 缓存联动和刷新边界，Post ID `13421` 补充 Simply Static 全站静态化、URL/目录配置和还原边界，Post ID `13504` 提供 APO/边缘缓存的性能背景，形成三个页面；仍缺少来自更多来源的验证和不同场景的实践对照。

#### WordPress 运维与自动化

**领域概述：** 关注 WordPress 管理操作的命令行化、执行环境部署、自动化编排、多站点与多节点同步、多节点架构演进、可用性监控、前端资源故障、服务端出站请求安全、数据库连接稳定性、评论链接一致性和邮件发送控制。当前知识由 WP-CLI、多站点与多节点同步、多节点架构演进、一次前端资源故障、一次 SSRF/Fake-IP 冲突排查、数据库连接错误分析和多节点邮件隔离实践组成。

**知识脉络：** 一条线索从 WP-CLI 作为 WordPress 命令入口的定位出发，界定能力、限制、部署与长任务自动化；另一条线索从博客监控体系演进到真实用户体验，说明 204 探活、Cloudflare 多区域健康检查仍无法覆盖插件前端资源、浏览器权限和外部网络可达性；第三条线索从插件安装/更新失败出发，分析 WordPress 7.0.3 SSRF 防护如何解析目标 IP，以及家庭透明代理 Fake-IP 返回虚拟地址后，两个系统对同一 IP 的不同解释如何造成误判；数据库连接线索则从 WordPress 配置/插件/PHP 资源和 MariaDB 卡死、Docker I/O、入门级 VPS 资源波动出发，区分恢复操作与用双活架构降低单点风险；第四条线索从默认 wp_mail() 的事件耦合、同步副作用和多节点重复通知出发，说明节点角色与邮件发送职责不匹配时，可用本地常量和 mu-plugin 做部署级隔离；评论链接线索则从内网 IP 管理后台回复评论导致公网访客无法打开链接出发，讨论多域名、多节点环境下的 URL 一致性、wp-config Host 白名单和邮件域名遗留问题；健康检查线索进一步从自定义 200 页面转向 REST API 204 探活接口，并结合 Cloudflare 运行状况检查、Tunnel/WAF 事件和 Webhook/Bark 通知，区分机器探活、回源路径和真实用户体验；文件同步线索则从 SCP 跨境传输中断出发，说明 rsync 的断点续传、目录同步、校验重试和链路不可预测性；评论同步线索则比较跨域、反向代理和 Worker 中转，说明主节点写入、Worker 双写、评论 ID/审核状态和手动同步边界；社交分享线索则比较分享插件、GDPR/CCPA、Cookie 同意和动态分享计数对页面缓存的影响；SEO 线索则比较 Yoast/AIOSEO/Rank Math，说明 Sitemap、Schema、元信息、404/重定向、Instant Indexing 和 SiteLink/排名边界；AI Engine 线索则补充 WordPress 内接入商业模型的聊天机器人、内容/图像工具、站点级聊天和 API 成本边界；多站点/多节点线索则区分 Multisite 网络与多节点同步，记录旧站点迁移、程序目录/XML 导入、插件兼容、WPvivid/FTP 从站备份、Syncthing 同步和 MariaDB 导出/导入边界；WordPress 多节点架构演进线索则把单节点灾备、WPvivid/FTP 与 Syncthing、Cloudflare Tunnel 双活、读写分离、自动同步探索和第三次控制面/读节点分离串联起来，明确历史方案、废弃方案与当前架构的边界；上传限制线索则补充 php.ini/.htaccess/Nginx/functions.php/插件和直接上传的适用边界；多语言翻译线索则比较 GTranslate/TranslatePress、CSR/SSR、多语言 SEO 和短期统计观察；致命错误恢复线索则补充插件/主题隔离、debug 日志、恢复邮件和多节点自动更新边界；Tailscale 升级事件则说明固定 IP、灾备探测和 Tunnel 多 connector 的隐式依赖。

**已有知识：**

- [WP-CLI：WordPress 命令行管理与自动化](./pages/wp-cli-wordpress-command-line.md)：说明 WP-CLI 的能力与限制、宿主机或容器内直接部署与官方镜像部署、常见命令管理的资源，以及静态导出自动化的插件条件和任务等待策略。
- [WordPress 多节点架构与演进](./pages/wordpress-multinode-architecture-evolution.md)：串联单节点灾备、WPvivid/FTP 与 Syncthing、Cloudflare Tunnel 双活、读写分离、已废弃自动同步探索和控制面/读节点分离。
- [WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界](./pages/wordpress-multisite-and-multinode.md)：区分 Multisite 与多节点，说明旧站点迁移、WPvivid/FTP 从站备份、Syncthing、MariaDB 同步、inotify 和插件兼容边界。
- [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./pages/wordpress-availability-monitoring-and-frontend-incident.md)：说明监控体系、蜂窝网络故障、WP Editor.md 内网资源根因、CDN 恢复验证及真实用户体验测试边界。
- [WGCloud 运维监控：主机、进程、端口、Docker、数据源和告警功能](./pages/wgcloud-ops-monitoring.md)：梳理 Java/数据库、server/agent 部署、主机/进程/端口/日志/文件/Docker/数据/接口/PING/SNMP/FTP、巡检、指令下发、告警和免费额度边界。
- [WordPress SSRF 防护与 Fake-IP 冲突：一次联网请求失败排查](./pages/wordpress-ssrf-and-fake-ip.md)：说明 WordPress 7.0.3 SSRF 检查、Fake-IP 映射机制、冲突根因、修复方案和安全边界。
- [WordPress 邮件机制与多节点发送控制](./pages/wordpress-mail-control-multinode.md)：说明 wp_mail() 默认机制、事件耦合、同步副作用、多节点重复通知及 mu-plugin 节点级拦截边界。
- [WordPress 内网管理地址与评论回复链接：多域名环境的 URL 一致性](./pages/wordpress-internal-ip-comment-reply-links.md)：说明内网 IP 回复评论、URL 规范化、wp-config/functions.php 多域名配置、Host 白名单、Hook/主题兼容及邮件通知域名边界。
- [WordPress 数据库连接错误：入门级 VPS、Docker 与架构稳定性](./pages/wordpress-database-connection-errors-on-low-end-vps.md)：说明应用/数据库两类原因、Docker 存储层、VPS 资源波动、SQL 备份恢复和双活预防。
- [跨国 VPS 文件同步：rsync 断点续传、目录同步与自动重试](./pages/cross-border-rsync-and-vps-file-sync.md)：说明 SCP 中断、rsync 参数和版本、目录同步、SSH 传输、脚本重试、MD5 校验和跨境网络波动边界。
- [WordPress 多活评论同步：Cloudflare Worker 中转与双写边界](./pages/wordpress-multinode-comment-sync-worker.md)：说明跨域/反代/Worker 比较、主节点评论写入、Worker 双写、评论 ID/审核状态、手动同步和 Webhook/Bark 通知。
- [WordPress 社交分享按钮与 Cookie 同意：插件取舍、缓存和隐私边界](./pages/wordpress-social-sharing-and-cookie-consent.md)：说明分享插件比较、GDPR/CCPA、Cookie 同意、Sassy Social Share 设置、分享计数器和缓存边界。
- [WordPress Rank Math SEO：模块、站点地图与结构化数据边界](./pages/wordpress-rank-math-seo.md)：说明 SEO 插件比较、Rank Math 模块、Sitemap/Instant Indexing、Schema、元信息和 SiteLink/排名边界。
- [WordPress AI Engine 插件：聊天机器人、内容/图像工具与 API 成本边界](./pages/wordpress-ai-engine.md)：说明模型环境、Chatbots、站点级聊天、Content/Images/Playground 和标题/摘要生成的成本与资源边界。
- [WordPress 上传大小限制：php.ini、.htaccess、functions.php 与直接上传的边界](./pages/wordpress-file-upload-limits.md)：比较修改 PHP/Apache/Nginx、functions.php、插件和绕过 PHP 直接上传的适用环境与失败边界。
- [WordPress 多语言翻译与 SEO：GTranslate、TranslatePress 与索引边界](./pages/wordpress-multilingual-translation-seo.md)：比较静态/动态翻译、GTranslate/TranslatePress、CSR/SSR、多语言 SEO 和短期统计观察。
- [WordPress 致命错误恢复：插件/主题定位、debug 日志与多节点自动更新边界](./pages/wordpress-fatal-error-recovery.md)：说明后台不可用时的目录隔离/重启、debug 日志、恢复邮件和多节点自动更新风险。

**当前状态：** 初始积累阶段，由 Post ID `13517`、`14823`、`14641`、`14059`、`13700`、`13762`、`13534`、`13256`、`12799`、`13475`、`13434`、`13292`、`12865`、`12665`、`12466`、`12413`、`12311`、`12211`、`12174`、`13360`、`13504`、`13400`、`13789`、`11813`、`8423` 贡献十七个页面；尚未形成完整的 WordPress 监控、故障排查和运维体系，SSRF/Fake-IP、邮件隔离和数据库连接分析也受特定版本、节点架构、VPS 环境和家庭网络限制。

#### Cloudflare 边缘应用与架构

**领域概述：** 关注 Cloudflare 边缘计算、存储、状态服务如何协作构成应用，以及在此之上的资源组织、访问控制、缓存、配额降级和 Bot 访问信任。当前知识来自随机图片 API 的多版本实践和 Cloudflare Precursor 的 Bot 防护观察。

**知识脉络：** 一条线索从有 VPS 与无 VPS 的实现路径比较出发，说明 Worker 承担请求选择和响应，R2 保存按终端分类的图片对象，KV 保存短期访问计数；实践从 v1.0 的基础随机返回，演进到 v2.0 的爬虫过滤、按 IP 限流、静态路由、缓存与备用图降级，再到尝试以 CDN 缓存应对 Worker 配额耗尽的 v3.0。另一条线索从 JavaScript Detection 和浏览器环境信号出发，说明浏览器自动化和 AI Agent 使“具备浏览器能力”不再等于真实用户，Precursor 因而把单次挑战转为基于会话和访问过程的动态风险评估，并根据入口重要性选择安全策略；缓存清除线索则从全站清除的副作用出发，说明 Cache-Tag、URL 前缀、API Token 权限和 APO 对结构性修改的盲区；API 防护线索则从终结点登记、OpenAPI 架构验证和失败 WAF 规则出发，说明 API Shield 与速率限制、Bot 管理、mTLS/API Token 的组合边界；阅读统计线索则用 Worker + KV 绕开 APO 缓存、把计数移到云端，并暴露主题选择器、无刷新加载和计数准确性的边界；APO BYPASS 排查线索则从响应头、浏览器重载和 WP Editor.md Cookie 出发，说明非核心 Cookie 对缓存命中的影响；Free/Pro 体验线索则从 TTFB、规则配额、图片/脚本优化、APO、托管 WAF、Bot 防护和可观测性出发，说明国内访问和静态/动态站点的升级边界；Zaraz 线索则从 TBT 和第三方脚本阻塞出发，说明云端脚本加载、模板迁移和性能边界；Tunnel 传输线索则从 QUIC/HTTP2、UDP/TCP 443、长连接和日志验证出发，说明不同网络环境下的协议取舍；DDoS 事件线索则从 admin-ajax 攻击、Cloudflare/内网 WAF/源站分层和统计差异出发，说明公开交互端点的防护边界；另一条 Tunnel 路径分流线索把正常页面、admin-ajax 和 TranslatePress AJAX 分流到不同内网站点，以分别设置频率限制；Tunnel 端口线索则补充边缘非标准端口、SEO 重复 URL 和 WAF 端口限制边界；CDN 加速线索则从 DNS、Anycast、国内回源、缓存/Worker/Argo/Tunnel 优化出发，说明“自选/优选 IP”的非官方性质和不稳定性；边缘规则线索则从整体流量序列、页面规则、静态/动态重定向、批量列表、表达式构造、Cache Rules 的请求匹配/缓存资格/TTL、WordPress 分层策略和缓存验证出发，说明各节点的优先级和相互影响；Zero Trust 线索则从零信任模型、Tunnel/connector/Public Hostname、无公网 IP 建站、Routes、Access/OTP/OAuth 和 WordPress 主备故障接管出发，说明内网应用发布、访问控制和灾备切换；R2 图床线索则从对象存储、免费额度、手动/PicGo/Rclone、Chevereto 异地容灾、自定义域和访问控制出发，说明个人图床的成本与运维边界；Worker 边缘缓存线索则从 Worker/KV、流量序列、Edge Cache HTML、TTFB 验证和 Free 额度出发，说明 WordPress 动态缓存的自建方案与降级边界；DDoS 防护线索则从 DoS/DDoS 类型、CDN/清洗/源站限流、Cloudflare 配置和残余风险出发，说明边缘防护与源站承载的边界；WAF 线索则补充基础规则、自定义条件、托管/JS/交互式质询、跳过/阻止、IP/UA 和防盗链规则；接入与回源线索则从 Cloudflare 平台定位、边缘网络、橙云、Origin Rules 非标准回源端口、Workers/WARP、公网 IP/Tunnel 和 SSL 模式出发，说明请求如何进入边缘、回到源站以及个人站长的常见使用场景。两条线索共同涉及访问控制，但前者偏规则型请求治理，后者偏访问主体可信评估。

**已有知识：**

- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./pages/cloudflare-edge-random-image-api.md)：说明方案选择、三类组件的职责、文件夹式资源管理、v1.0—v3.0 的演进及部署与验证状态。
- [Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移](./pages/cloudflare-r2-image-hosting.md)：说明图床/对象存储、R2 免费额度、手动/PicGo/Rclone、Chevereto 异地容灾、自定义域和访问控制边界。
- [Chevereto 图床多节点同步：Syncthing、MariaDB 导出/导入与灾备边界](./pages/chevereto-multinode-sync.md)：说明图片/程序目录同步、数据库定时导出/导入、导入前清表和灾备数据新鲜度。
- [Chevereto 自建图床：Docker、MariaDB、反向代理 HTTPS 与相册/API](./pages/chevereto-self-hosted-image-hosting.md)：说明数据库/容器部署、Web 安装、HTTPS/反向代理、相册/上传、公网发布和 API 后续。
- [Syncthing 多节点文件同步：Docker 部署、发现/中继与虚拟组网](./pages/syncthing-multinode-file-sync.md)：说明同步方案比较、Docker 目录/权限、设备/文件夹配置、发现/中继服务器和 Tailscale。
- [跨设备文本与文件传输：微信输入法、LocalSend、Tailscale 与平台边界](./pages/cross-device-text-and-file-transfer.md)：比较短文本/图片复制、局域网 LocalSend、跨地域 Tailscale 文件分享和 App Store/平台限制。
- [自建文件分享工具：go-file、Pingvin Share 与轻量级分发边界](./pages/self-hosted-file-sharing-tools.md)：说明 go-file 的认证/权限/图床，以及 Pingvin Share 的 SQLite、过期/密码/访问次数、文件夹分享和 Reverse Share。
- [V免签支付监控：宝塔源码部署、网站/监控端、回调与合规边界](./pages/v-mianqian-payment-monitor.md)：说明网站/监控端原理、宝塔 MySQL/PHP、数据库/源码、通信密钥、PC/Android 监控、测试和支付合规风险。
- [Cryptgeon 阅后即焚：Redis、阅读次数/有效期与 PrivateBin 对照](./pages/cryptgeon-self-destructing-notes.md)：比较 PasteMe/NaiveBoom/PrivateBin/Cryptgeon，说明 Redis/public-net、Docker、短时存储和安全边界。
- [Vaultwarden/Bitwarden 密码管理：Docker 部署、客户端接入、导入与高可用边界](./pages/vaultwarden-password-manager.md)：说明 Docker 部署、域名发布、账号/主密码、密码导入、Chrome/iOS 客户端、Send 和高可用同步边界。
- [IT-Tools 自建在线工具箱：Docker 部署、工具分类与公网发布](./pages/it-tools-self-hosted-toolbox.md)：说明 Docker 启动、分类/搜索、反向代理/备案/Cloudflare Tunnel 发布和敏感输入边界。
- [Coturn STUN/TURN 服务器：Docker 部署、IPv4/IPv6 与穿透边界](./pages/coturn-stun-turn-server.md)：说明 STUN/TURN 原理、Coturn Docker host/端口映射、IPv4/IPv6、测试、动态 IP/端口和 Tailscale 替代。
- [Cloudflare Worker + KV 的 WordPress 边缘 HTML 缓存：Edge Cache HTML 实践](./pages/cloudflare-worker-wordpress-edge-cache.md)：说明 Worker/KV、流量序列、Edge Cache HTML 部署、TTFB 验证、静态模板和 Free 额度限制。
- [Cloudflare WAF 与 DDoS 防护：攻击类型、配置和残余风险](./pages/cloudflare-waf-and-ddos-protection.md)：区分 DoS/DDoS 类型，说明 DDoS 配置、WAF 基础/自定义规则、质询/跳过/阻止、IP/UA 和残余风险。
- [家庭数据中心 DDoS 攻击与内部防护演进：Cloudflare、WAF、负载均衡与限流](./pages/home-datacenter-ddos-defense-evolution.md)：记录首次/二次攻击、Anycast/APO/Worker、主备切换、健康检查、Nginx 并发限制、Zevenet 和可观测性边界。
- [Cloudflare 平台与接入路径：边缘网络、橙云、回源方式与 SSL 模式](./pages/cloudflare-platform-and-access-paths.md)：说明 Cloudflare 平台能力、边缘网络、橙云、Origin Rules 非标准回源端口、Workers/WARP、公网 IP/Tunnel 回源、端口和 SSL 模式。
- [边缘图片 API 的访问控制与缓存策略](./pages/edge-image-api-access-control-and-caching.md)：说明爬虫过滤、KV 限流、静态路径、备用图与配额降级、缓存控制和 DDoS 防护边界。
- [Cloudflare Precursor 与 AI Agent 时代的 Bot 防护](./pages/cloudflare-precursor-bot-protection.md)：说明 JavaScript Detection、浏览器自动化与 AI Agent、Precursor 持续风险评估和两种安全策略模式。
- [Cloudflare 精准缓存清除：Cache-Tag、路径前缀与 API](./pages/cloudflare-cache-invalidation-cache-tag-prefix.md)：说明 Cache-Tag 源站设置、URL 前缀、仪表盘/API 清除、验证方法和 APO 结构性修改边界。
- [Cloudflare API Shield：终结点登记、架构验证与失败规则](./pages/cloudflare-api-shield.md)：说明 API 终结点、手动/架构上传/Discover、OpenAPI 验证、失败 WAF 规则、WordPress API 和其他安全措施。
- [Cloudflare Worker + KV 文章阅读统计：云端计数、前端展示与主题适配](./pages/cloudflare-worker-kv-reading-stats.md)：说明 Worker/KV 计数、PHP slug、首页/详情页展示、无刷新加载、主题适配和统计准确性边界。
- [Cloudflare Free 与 Pro 的取舍：速度、APO、WAF、Bot 与可观测性](./pages/cloudflare-free-vs-pro-tradeoffs.md)：说明 TTFB、规则配额、Polish/Mirage、Rocket Loader、APO、WAF、Bot、日志和站点类型升级建议。
- [Cloudflare Zaraz：第三方脚本的云端加载、迁移与性能边界](./pages/cloudflare-zaraz-third-party-scripts.md)：说明 TBT、Zaraz 模板/触发器、Font Awesome/Umami/AdSense/GA4 迁移、缓存清理和性能边界。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./pages/cloudflare-tunnel-transport-and-edge-ports.md)：说明 QUIC/HTTP2 差异、UDP/TCP 443、长连接、配置验证、非标准边缘端口及 SEO/WAF 边界。
- [Cloudflare Zero Trust：Tunnel、Connector、Routes 与 Access 访问控制](./pages/cloudflare-zero-trust-access.md)：说明零信任与 VPN、Tunnel/connector/Public Hostname 无公网 IP 建站、Routes、Access、OTP/OAuth、主备故障接管和国内使用边界。
- [Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级](./pages/cloudflare-cdn-ip-selection.md)：说明 DNS/CDN/Anycast、国内访问与回源、缓存/Worker/Argo/Tunnel 优化和自选 IP 边界。
- [Cloudflare 流量规则：请求处理顺序、缓存规则与重定向](./pages/cloudflare-traffic-rules-and-cache.md)：说明整体流量序列、重定向规则、Cache Rules 的请求匹配/缓存资格/TTL、WordPress 分层策略和缓存验证。
- [WordPress admin-ajax.php 遭受大规模 DDoS：Cloudflare、内网 WAF 与源站分层](./pages/cloudflare-ddos-incident-admin-ajax.md)：说明 admin-ajax DDoS、Cloudflare/内网 WAF/源站分层、统计差异、速率限制反思和 Tunnel 路径分流。

**当前状态：** 初始积累阶段，由 Post ID `13070`、`14651`、`13224`、`13215`、`13181`、`13164`、`13116`、`13092`、`12925`、`12840`、`12829`、`12771`、`12554`、`12522`、`12507`、`12452`、`12422`、`12361`、`12344`、`12336`、`12329`、`12320`、`12303`、`12188`、`12163`、`12126`、`12120`、`12037`、`7416`、`6719` 形成十八个页面；随机图片 API 的 v3.0 配额保护效果尚未验证，Precursor 的功能、配置和建议属于作者当时的产品背景，未查阅官方文档核实现行状态。

#### 声乐与身体觉察

**领域概述：** 关注唱歌的目的与技巧位置、人体发声系统、声部与音区判断、音程/和弦/和声的听觉结构、歌曲耐听性与创作制作差异，以及普通人通过身体觉察进行自我修正和学习的方法。当前知识来自作者声乐与音乐基础系列，以个人认知、实践反思和基础解释为主，尚不是完整的声乐、音乐理论或嗓音科学体系。

**知识脉络：** 作者从追求高音和外部技巧，转向把情感表达作为唱歌目的；继而用“身体里的乐器”解释呼吸、发声、共鸣、咬字的协作，并以身体感受而非单一听觉评价作为修正线索，进一步区分声带发声、共鸣位置和声音指向，指出“高位置”是教学隐喻而非高音原理；好听的三维结构进一步区分听觉物理、音乐表现、情绪与人格，强调三者自洽而非单维堆叠；声部与音区线索区分美声分工和流行负荷，强调以长期可工作音区而非极限音高判断声音，指出高音亮度/制作和低音空间会制造听感错觉，并通过原 key、版本选择和降八度探索让歌曲适配声音；音乐基础线索从泛音、八度和五度的听觉融合出发，经过十二平均律、五声音阶与大小调，再进入钢琴白键的全音/半音结构、三和弦、和声路径、张力和转调；学习方法线索则比较科班声乐与流行演唱的目标差异，指出术语脱离身体语境后的断层，并提出普通人以喉位自由、共鸣优化、自然咬字和练歌中的身体觉察为主要路径；歌曲耐听性线索则从创作目标、旋律歌词、演唱和制作角度分析老歌与部分新歌的差异。七个页面分别承载目的与价值判断、身体解释模型、音区判断、音乐结构基础、简谱分析、学习方法和歌曲创作评论。

**已有知识：**

- [唱歌的本质：情感表达与技巧的作用](./pages/singing-as-emotional-expression.md)：记录作者对情感、技巧、高音与普通学习者定位的个人认识，并说明其属于审美和价值判断。
- [身体作为乐器：歌唱发声系统的协作模型](./pages/body-as-instrument-vocal-system-model.md)：记录四系统协作的解释模型，并标明原文未提供科学文献，解剖与声学描述不能视为已核实结论。
- [身体觉察与声乐学习路径](./pages/body-awareness-and-singing-learning-paths.md)：记录作者的学习经历、常见问题、身体觉察与修正方法、觉察型和学院派理想类型及融合建议。
- [音程、和弦与和声：从键盘结构到听觉路径](./pages/intervals-chords-and-harmony.md)：说明全音/半音、自然大调/小调、三和弦、和声进行、张力与转调的基础听觉结构。
- [低音、中音与高音：声部体系与流行演唱的舒适区](./pages/voice-types-and-comfortable-range.md)：说明美声声部、流行音区、舒适区与高音负荷区，以及以可持续音区判断声音倾向的方法。
- [简谱与演唱前的旋律结构分析：从相对音级到实际 Key](./pages/jianpu-and-vocal-score-reading.md)：说明音名/唱名、简谱结构视图、调式与 Key 推算、旋律重心和结构风险分析。
- [歌曲的耐听性：创作目标、旋律歌词与演唱制作的时代差异](./pages/song-durability-and-creation-context.md)：说明作者对老歌与部分新歌在创作目标、旋律歌词、演唱制作和耐听性上的观察，以及怀旧之外的解释边界。

**当前状态：** 初始积累阶段，由 Post ID `13710`、`13751`、`13767`、`13800`、`14092`、`14017`、`14048`、`14026`、`13781`、`13773`、`13659` 形成七个页面。文章没有参考文献、对照研究或长期教学数据，主要内容是个人认识、自述经验、基础音乐解释和教学主张；尚需可靠专业资料验证，也不能据此提供嗓音疾病诊断或替代专业指导。

#### AI 检索与个人知识库

**领域概述：** 关注如何把个人博客或文档集合转化为可检索、可生成回答、可供 AI 应用调用的知识来源，以及搜索引擎如何识别站点与决定展示形式、数据摄取、索引维护、检索保真、访问安全和成本之间的取舍。当前知识以 Cloudflare AI Search 的一次真实博客实验为对象，并补充 MCP 作为 AI 应用连接外部能力的通用协议，以及 Bing 对站点和 favicon 的识别观察；它不是完整的 RAG 教材、搜索引擎规则手册或产品手册，也不等同于 Wiki 自身以知识页面为载体的知识组织方法。

**知识脉络：** 一条线索说明托管式 RAG 如何把解析、分块、Embedding、混合检索、重排序和生成组合起来，并区分 Search、Chat 与底层 Vectorize；再把多节点博客作为知识源，分析 Sitemap/Discover、爬虫安全规则、协议识别、同步状态和摄入成本；最后讨论 Public Endpoint、UI Snippets、MCP 和 Search for Agents 如何把知识库供给访客与 AI Agent。另一条线索从 AI 应用的能力扩展出发，区分 RAG、Agent 和 MCP，说明 MCP 通过 Client/Server、Tool/Resource/Prompt 统一外部能力接入。两者在“AI 应用如何连接外部知识与能力”处汇合，但各自关注知识库供给和通用能力协议的不同层面；本地 RAG 实践进一步记录 Ollama 嵌入模型、Chatbox 知识库和 LobeChat 对比，并保留长中文解析兼容性边界；本地大语言模型线索则记录 Ollama 的 Docker/源码部署、CPU/GPU、模型管理、GGUF/Modelfile、Mac mini/Llama 3.2 3B 与 Vision、跨域访问，以及 LobeChat/ChatGPT Next Web/Chatbot UI 的部署模式、服务端数据库版组件、API 供应商、PWA、系统助手、会话、文件和插件边界；多模态生成线索则梳理图像、视频、语音和音乐模型，并记录 chatgpt-web-midjourney-proxy 的聚合入口和作者实测边界；RAG 原理页则从切分、向量化、存储、检索、生成、维护和领域优化给出完整流程框架；Chatbox 客户端页进一步记录 AI 前端选型、模型提供方、MCP、知识库和跨设备同步的使用边界；OpenRouter 页面补充多模型 API 网关、支付、Presets、API Key、BYOK、隐私和地区风控。

**已有知识：**

- [Cloudflare AI Search 与托管式 RAG：能力与边界](./pages/cloudflare-ai-search-managed-rag.md)：说明 RAG 流程、AI Search 与 Vectorize 的差异、数据源与配置层次，以及 Search/Chat 测试和检索/生成边界。
- [博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./pages/blog-ai-knowledge-base-practice.md)：说明多节点博客需求、内容发现和索引故障、同步与摄入成本、保留为个人知识库的决策及尚未实施的 R2 方向。
- [AI 知识库的对外供给：接口、Agent 接入与访问治理](./pages/ai-knowledge-access-mcp-public-endpoints.md)：说明 Search、Chat、MCP、Search for Agents 的接入差异，以及 Public Endpoint 的访问控制、内容暴露和查询成本。
- [Model Context Protocol（MCP）：AI 应用与外部能力的标准化连接](./pages/model-context-protocol.md)：说明 RAG、Agent 与 MCP 的分工，MCP 的 Client/Server、Tool/Resource/Prompt 结构及 Chatbox/GitHub 示例。
- [Bing favicon 展示：站点识别、展示判断与内容区分度](./pages/bing-favicon-site-recognition-and-display.md)：说明搜索引擎从页面还原站点、Bing 的展示选择假设、标题重复案例和 Support 刷新的边界。
- [本地 RAG 最小闭环：Mac mini 上的 Transformers + FAISS 实践](./pages/local-rag-demo-transformers-faiss.md)：说明文本块、向量库、大模型三角色和五步流水线，以及本地模型、检索和跨文章聚合边界。
- [Ollama 自建嵌入模型与 Chatbox 知识库：本地 RAG 的最小可用闭环](./pages/chatbox-ollama-knowledge-base.md)：说明 Ollama 嵌入模型选择、Chatbox 知识库配置、LobeChat 对比、token 测试和长中文文档兼容性边界。
- [RAG 的原理与完整流程：从外部知识到增强生成](./pages/rag-principles-and-pipeline.md)：说明 RAG 的动机、五步流程、知识库定位、向量数据库与检索机制、应用场景、维护挑战和优化策略。
- [Chatbox AI 客户端：前端选型、模型接入、MCP 与知识库](./pages/chatbox-ai-client.md)：比较 LobeChat、BetterChatGPT 与 Chatbox，说明模型提供方、默认模型、联网搜索、MCP、知识库、助手、订阅和跨设备同步边界。
- [OpenRouter 多模型 API 网关：账户、支付、预设与安全边界](./pages/openrouter-api-gateway-and-payment.md)：说明多模型路由、国内支付渠道、Presets、API Key、Provisioning Key、BYOK、隐私、Activity 和地区风控边界。
- [本地大语言模型：Ollama、LobeChat 与 API 供应商接入](./pages/local-llm-ollama-and-clients.md)：整理 Ollama 部署、模型管理、Mac 硬件与跨域访问、LobeChat 本地/服务端部署、ChatGPT Next Web/Chatbot UI、Llama 3.2 Vision、API 供应商和 Token/知识截止边界。
- [多模态 AI 生成与聚合前端：图像、视频、语音、音乐及 chatgpt-web-midjourney-proxy](./pages/multimodal-ai-generation-and-proxy.md)：梳理图像/视频/TTS/音乐模型，说明聚合前端的部署方式、第三方 API 依赖和作者实测边界。

**当前状态：** 初始积累阶段，由 Post ID `14860`、`14729`、`14154`、`14111`、`13590`、`13578`、`13567`、`13555`、`12726`、`12718`、`12702`、`12697`、`12677`、`12586` 形成十二个页面。产品能力、额度、价格、搜索展示行为和接口行为具有文章当时的时间背景，未查阅官方文档核实现行状态；测试和观察只覆盖少量问题、站点、文档和具体客户端配置，R2 数据源与 rclone 同步未实际实施，本地 RAG Demo 也未达到生产部署条件，MCP 的通用协议细节和 Bing 的展示规则也需结合官方规范进一步核实。

#### 个人知识工程与语义组织

**领域概述：** 关注个人博客和长期内容积累如何从文章集合转化为可发现、可关联、可计算的语义结构，包括首次访问认知入口、内容关系、长期积累、作者实体、AI 摘要、Embedding 语义关联和知识工程方法。当前由“轻量级知识索引”系列、AI 时代个人博客和“个人知识工程”文章开始积累，强调把复杂计算前置到构建阶段、保持运行轻量，并让内容关系与作者身份可被机器理解。

**知识脉络：** 一条线索围绕访客发现：搜索引擎访客常直接进入单篇文章，却不知道站点覆盖哪些主题；作者区分“知道自己要找什么”的搜索与“帮助首次访问者认识内容边界”的导览，再以首次访问提示卡作为轻量入口。系列第一篇先提出结构是“让读者知道在哪里、还能去哪里”的可使用关系，以统一博客知识地图和文章末尾的标签提示表达结构；系列第二篇比较标签/手工结构与向量方案的取舍，确定以 JSON、稳定 ID、摘要、关键词和 `related` 关系表达轻量语义索引；系列第三篇以离线脚本抓取文章、整理语义字段并生成 `semantic-index.json`；系列第四篇把语义索引转为预计算的 `article-index.json`，由 WordPress 运行时展开 `related` 关系；系列第五篇先区分带顺序的“系列关系”与内容相关性的语义关系，复用 `article-index.json` 和标题规则识别系列标识与序号，在文章页生成连续阅读卡片；系列第九篇进一步把系列结构从文章内卡片扩展到首页入口，以 `series-meta.json` 和 `series-map.json` 分离配置与内容，并让菜单、系列页和卡片共享数据；系列第六篇引入 `semantic-source.json`、`semantic-vector.json` 和 `semantic-path.json`，把 Embedding 计算前置到构建阶段并尝试发现结构之外的语义关联，但“猜你所想”后来因与右侧菜单重叠而移除；系列第七篇建立 `summary-source.json` 和 `summary-index.json` 的离线摘要语义层；系列第八篇把文章页右侧闲置区域改造成“分类 × 语义相似度”的持续导航入口，以 `embedding-index.json`、`roadmap-source.json` 和 `category-space.json` 支撑离线语义组织与运行时轻量推荐。另一条线索面向 AI 理解：平台内容碎片化，个人博客可提供开放、稳定、长期积累的载体；网站需要从页面中心转向内容关系、从单篇转向长期积累、从内容集合转向作者实体，并通过 JSON-LD、作者信息文件和 `llms.txt` 增强可理解性。第三条线索从认知结构出发，解释分类、抽象、关系、外部化方法以及知识工程中的实体、属性和关系，指出大语言模型降低表达成本后，人更需要成为知识组织者。

**已有知识：**

- [个人博客的轻量级知识索引体系](./pages/lightweight-blog-knowledge-index.md)：说明首次访问提示卡、系列导航、知识地图入口和轻量级知识索引的整体目标。
- [个人数字人格与 AI 可理解的个人博客](./pages/personal-digital-persona-and-ai-readable-blog.md)：说明平台碎片化、个人博客载体、SEO/GEO 转变、作者实体、AI 画像观察和数字孪生边界。
- [个人知识工程：从认知结构到可维护的知识网络](./pages/personal-knowledge-engineering.md)：说明认知结构、外部化方法、实体/属性/关系、知识图谱及 AI 时代的知识组织者角色。
- [语义向量与相似度：AI 如何比较文本内容](./pages/semantic-vectors-and-similarity.md)：说明向量位置、长度、方向、归一化、余弦相似度及向量相似作为语义投影的边界。
- [AI 时代个人博客的价值重构：成为可信知识锚点](./pages/personal-blog-trusted-knowledge-anchor.md)：说明 AI 的五类局限、个人博客的五项核心特质、可信知识锚点的构成及其对人类读者和 AI 的价值边界。

**当前状态：** 初始积累阶段，当前由 Post ID `14773`、`14616`、`14464`、`14445`、`14419`、`14334`、`14257`、`14244`、`14228`、`14191`、`14690`、`13618`、`14664`、`14627`、`14601`、`14554`、`13630` 贡献五个页面；轻量级知识索引页面已补充文章层结构提示、结构设计、语义索引脚本、预计算推荐、系列关系与文章导航基础、Embedding 语义推荐、AI 摘要、系列导航、右侧语义菜单和相关 JSON 数据，个人知识工程页面已补充人/AI 分工、概念与关系筛选、Evidence 和 `knowledge-schema.md` 五层结构，语义向量页面已补充从词/文章到主题的生成与相似度基础，并扩展到向量在语义搜索、推荐、多模态和 RAG 知识库中的通用表示作用；个人博客可信知识锚点页面补充 AI 局限、博客五项特质和长期可信积累的价值框架。

#### 自托管与家庭基础设施

**领域概述：** 关注个人在家庭环境中部署和长期维护游戏、媒体、存储、Linux 网络与防火墙、跨境访问、账号认证、跨境服务账户及 embedding 基础服务的选型、运行与维护边界。当前积累来自作者的实际自托管、网络使用和身份认证实践。

**知识脉络：** 当前记录五十类个人数字基础设施实践：TurnKey GameServer 实践则把 PVE CT 模板、Minecraft Bedrock、mcb/gameuser、依赖/start/monitor 和 UDP 19132 纳入游戏服务器边界；浏览器怀旧游戏实践则把 DOS 游戏镜像、EmulatorJS 管理控制台/ROM/系统/端口、Profile/retroarch.cfg 按键同步和版权边界纳入个人娱乐服务边界；V免签实践则把网站/监控端、宝塔源码、MySQL/PHP、通信密钥、PC/Android 通知和支付合规风险纳入支付监控边界；IPTVnator 实践则把前后端 Docker、M3U/EPG、播放器兼容和 udpxy 播放边界纳入家庭媒体播放边界；爱快 IPTV 实践则把组播鉴权、多 WAN、DHCP option、udpxy 和 M3U 纳入家庭电视播放边界；自建导航页实践则把宝塔 Nginx/PHP、NAS-Nav 模板、备案标题/备案号、图标/链接和 Heimdall 个人应用/认证/公网边界纳入导航页边界；Chevereto 单节点实践则把 MariaDB、Docker、Web 安装、HTTPS/反向代理、相册/API 和公网发布纳入自建图床边界；Vaultwarden 实践则把 Docker 部署、主密码/二次验证、密码导入、浏览器/iOS 客户端、Send 和高可用同步纳入密码管理边界；NPM 实践则把 Docker 反代、SSL、Forward Hostname/IP 网络模式、Advanced 头和 GUI 反代纳入反向代理边界；Cryptgeon 实践则把阅后即焚、Redis、阅读次数/有效期、PrivateBin 对照和安全边界纳入短时分享边界；IT-Tools 实践则把自建在线工具箱、Docker、分类/搜索和公网发布/敏感输入边界纳入个人工具边界；自建文件分享实践则把 go-file/Pingvin Share、SQLite、用户认证、上传下载权限、文本/视频/图床、链接过期/密码和 Reverse Share 边界纳入文件分发边界；跨设备传输实践则把微信输入法剪贴板、LocalSend 局域网互传、Tailscale 文件分享/虚拟组网和平台限制纳入设备协作边界；Proxifier/gost 实践则把桌面局部代理、Proxies/Rules/DNS、HTTP 代理技巧、gost 代理服务器/转发服务和多级代理链纳入代理工具边界；STUN/TURN 实践则把 Coturn、NAT 打洞、中继、IPv4/IPv6、端口范围和动态地址边界纳入网络穿透边界；Nextcloud 实践则把 MariaDB/public-net、config/app/data 挂载、可信域名/代理、HSTS、Redis、升级和客户端同步纳入个人网盘边界；OpenWrt 部署实践则把 PVE 镜像导入/网络配置、旁路由/单臂、爱快+OpenWrt 多拨/策略分流、OpenClash/SFTP/Tailscale/tcpdump 插件、Docker 代理节点和原生部署稳定性纳入家庭网络边界；IPv6 入向访问实践则把家庭 v4/v6 双栈架构、多线路分流、爱快 IPv6/DHCPv6-PD/动态域名、公网 IP 建站备案/HTTPS/Tunnel、网关、双栈/6to4/DNS64+NAT64、路由器中心化/边缘化、Lucky、IPv6 防火墙和虚拟组网替代纳入家庭网络边界；Home Assistant OS 实践则把 PVE/HA OS、小米设备接入、Samba share、configuration.yaml、HomeKit Bridge 和自动化纳入智能家居边界；NginxWebUI 实践则把 Docker 预配置、反向代理、Stream、upstream、静态网页、证书、替换文件和远程服务器纳入 Nginx 图形化管理边界；Syncthing 实践则把去中心化文件同步、Docker 权限、发现/中继、Tailscale 和端口规划纳入多节点同步边界；WGCloud 实践则把 Java/数据库、server/agent 部署、主机/进程/端口/Docker/数据库/接口/PING/SNMP 监控、巡检、指令和告警纳入内部运维边界；PVE 升级实践则把跨大版本 pve-apt-hook、Ceph 依赖链、备份和全新安装替代方案纳入虚拟化主机维护边界；ICP 备案实践则把三级备案系统、授权码、页面标题/备案号/解析巡检、服务器到期、域名处置和备案域名接入 Cloudflare/NS 分工边界纳入国内建站合规边界；家庭数据中心 DDoS 防护实践则把首次/二次攻击、Cloudflare Anycast/APO、Worker 额度、内网 WAF、Nginx 总并发、负载均衡连接数、主备切换、健康检查和可观测性纳入源站防护边界；静态站点托管实践则把 Hexo/GitHub、Cloudflare Pages 构建、导航页私有仓库、主题/搜索/缓存和腾讯云 COS+CDN 国内备案静态托管纳入博客发布边界；Chevereto 多节点同步实践则把图片/程序目录、Syncthing、MariaDB 导出/导入、导入前清表和灾备数据新鲜度纳入自建图床边界；Docker 代理实践则把 daemon/systemd 代理、镜像拉取、环境检查和 proxychains 差异纳入容器运维边界；Umami 实践则把源码/Docker 部署、数据库兼容、追踪脚本外置、域名过滤、仪表板暴露和升级备份纳入网站统计边界；个人域名邮件实践则把 Cloudflare 邮件路由收件别名、SES/Resend 发信、DKIM/SPF/DMARC、MAIL FROM、Gmail 客户端和国内代发边界纳入通信服务边界；Safari 欺骗性网站警告实践则把浏览器安全浏览、地区提供商、URL 哈希查询和隐私取舍纳入个人网络环境边界；QNAP NAS 扩展实践则把盘位规划、硬盘分阶段采购、USB 扩展柜、TR-004/TL-D800C 初始化和兼容性纳入家庭存储边界；Emby 进阶实践则把海报图缓存、TMDB DNS、Reports 导出、CoverArt、多版本命名和花絮目录纳入媒体库运维边界；个人博客搭建实践则把建站方向、断网/备案、国内/国外路线、静态/动态、图床、反向代理、CDN、访问加速/DDOS、WordPress/Argon 基础结构、个人博客意义和上线运维纳入建站决策边界；MASQUE/WARP 实践则把 WireGuard 与 QUIC/HTTP3、UDP 443、桌面 WARP/Zero Trust Teams、Linux CLI 的 warp/proxy 模式、IPv6 和各平台客户端差异纳入网络传输边界；Telegram 群验证实践则把 BotFather、Policr Mini、PostgreSQL、Webhook/长轮询和 Cloudflare Tunnel/反向代理发布纳入自建服务边界；Debian 磁盘清理实践则把 df/du 排查、日志截断、Docker 镜像/overlay2、APT 缓存和临时文件纳入 Linux 主机维护边界；acme.sh/OHTTPS 实践则把 ACME 域名验证、CA 账户、证书 install 部署、Docker 传递、OHTTPS 多节点自动部署和自动续期纳入 TLS 运维边界；TrinityCore 私服记录从 3.3.5a 与 master 选型、Debian 12/PVE 服务端搭建、WoWSimpleRegistration 注册入口，到 NPCBot 补丁扩展、命令管理、名称定制及长期维护的完整项目脉络；Komga 漫画库关注个人资源格式、阅读端、权限和存储需求如何决定工具选型，并涉及 Docker 与 NAS/SMB 的组合；群晖 HDD 休眠进入存储主机层，记录 RAID 隔离、硬盘休眠与定时回同步；macOS SMB 自动挂载补充客户端如何把网络共享接入 Docker Desktop 和自托管服务；Chevereto 水印配置记录自托管图片服务的具体内容处理选项，Obsidian/PicGo-Core 与 PicGo App 实践则补充图片从写作工具进入 Chevereto 的上传链路；个人移动通信方案则从终端、SIM/eSIM、VoLTE 和短信转发角度整理个人通信资源；Emby 公开展示站则把家庭媒体服务发布、认证入口、边缘缓存和访问体验放在同一条实践链路中，TMM 媒体库实践则补充 Emby 之前的刮削、NFO、命名整理和去重统计；Embedding 服务实践则把 PVE/LXC、Debian、Ollama systemd 和长期向量化能力纳入基础设施运行边界；跨境访问趋势分析则把协议、路径和主体层博弈纳入个人网络能力的可持续性边界；Passkey 登录实践则把账号身份锚点从短信验证码转向设备或密码库信任根；iptables 实践则把 netfilter 数据包路径、Docker 转发、端口绑定和 conntrack 性能纳入 Linux 网络与安全边界；Stripe 实践则把跨境服务账户的注册、激活、提现条件与 KYC/税务/合规风险纳入个人数字服务边界；NanoPi 软路由实践则把低功耗硬件选型、FriendlyWrt/SD/eMMC 刷机、依赖冲突和双重 NAT 纳入家庭网络边界；X-WRT 实践则把退役 x86 小主机利旧、镜像/引导、本地盘克隆、网络 NAT 和 Docker/服务纳入主路由探索；dnsmasq/SmartDNS 实践则把按域名分流、DoH/DoT、上游测速、多通路兜底和 DNS 冗余纳入家庭网络边界；Bind9/Webmin 实践则把转发器、递归范围、DNSSEC、区域和授权 DNS 边界纳入独立 DNS 服务器实践；dnscrypt-proxy 实践则补充加密 DNS 中继、stamp、DoH/Cloudflare Tunnel 和 AdGuard Home 下游集成；AdGuard Home 实践则补充本地 DNS 转发、广告过滤、DoH/DoT、国内外白名单、WAF/证书和客户端校验边界；Kali 安全评估实验则补充 PVE 预装 VM、远程访问、工具类别和授权测试边界；旁路网关实践则补充网关职责、iptables/nftables 与 redsocks2/tun2socks 分工、IP 转发、DNS/UDP 和协议兼容边界；Roxy-WI/HAProxy 实践则补充负载均衡图形化管理、Docker/APT 部署、SSH 目标、HAProxy 日志和 GUI/CLI 取舍；HAProxy 实战则进一步补充 L4/L7、VIP、backend、健康检查、会话保持、SNAT、SSL offload、配置结构和常用工具；Traefik 文件配置实践则补充静态/动态配置、file provider、优先级热备、serversTransports 和与 HAProxy 的路线差异；Draw Things 本地图像生成实践则补充 Diffusion Bee 对比、脚本/PEFT、gRPC 服务器协助和本地/远程算力边界；Diffusion Bee 上篇进一步补充零配置本地运行、SD/SDXL/ControlNet/LoRA、Text2Image/Image2Image/Inpainting/Upscaler/AI Canvas 和参数边界；Telegram 群验证实践则补充 Policr Mini 的机器人部署、后台地址、Webhook/长轮询和本地 Bot API 边界。

**已有知识：**

- [TrinityCore 私服：搭建、扩展与长期维护](./pages/trinitycore-server-version-and-maintenance.md)：说明版本选型、服务端搭建与运行、注册网站部署、NPCBot 补丁扩展/命令管理/中文名定制，以及数据库、脚本、寻路和版本兼容的长期维护边界。
- [Komga 漫画库：需求、选型与部署边界](./pages/komga-comic-library-selection-and-deployment.md)：说明格式、阅读同步、文件夹组织和权限需求，以及与 Kavita、Docker、NAS/SMB 相关的选型边界。
- [群晖 NAS 数据盘自动休眠：RAID 隔离与定时维护](./pages/synology-hdd-spin-down-and-raid-maintenance.md)：说明 RAID1 唤醒问题、SSD/HDD 分离、故障标记、hdparm 休眠、重启差异和每日回同步边界。
- [家庭 NAS 存储扩展：QNAP 多盘位方案、硬盘柜与硬盘采购边界](./pages/qnap-nas-storage-expansion.md)：说明 NAS 采购、硬盘分阶段购买、威联通 USB 扩展柜、TR-004/TL-D800C 初始化和兼容性边界。
- [Safari“欺骗性网站警告”：安全浏览、地区提供商与隐私边界](./pages/safari-deceptive-website-warning.md)：说明 Safari 警告、地区安全浏览提供商、Lookup/Update API、隐私取舍和是否关闭的边界。
- [个人域名邮箱的发送链路：Amazon SES、Resend、Cloudflare 路由与 Gmail](./pages/personal-domain-email-ses-resend.md)：说明 Cloudflare 邮件路由收件别名、SES/Resend 发信、DKIM/SPF/DMARC、MAIL FROM、Gmail 客户端、免费额度和国内代发边界。
- [poste.io 自建邮件服务器：端口、DNS 认证、Docker 与投递边界](./pages/poste-io-mail-server.md)：说明 SMTP 25、A/MX/SPF/DKIM/DMARC/PTR、Docker/反代、Webmail 和 rDNS 投递边界。
- [macOS 自动挂载 SMB 网络磁盘](./pages/macos-automount-smb-network-drive.md)：说明 autofs 路径约束、Docker Desktop 共享、SMB 专用账号和系统升级后的配置维护。
- [Chevereto 图片水印配置](./pages/chevereto-watermark-configuration.md)：说明水印启用、适用用户和位置、面积、边距、透明度的配置经验。
- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./pages/obsidian-picgo-core-chevereto-image-upload.md)：说明 PicGo App/PicGo-Core 上传链路、Chevereto route.api/API Key、上传器配置、Node.js 版本和分层验证边界。
- [Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界](./pages/nextcloud-docker-personal-cloud.md)：说明 MariaDB/public-net、目录挂载、可信域名/代理、HSTS、Redis、升级、多平台客户端和 Obsidian 同步。
- [Stripe 账户激活与跨境收款边界：国内个人用户的实践记录](./pages/stripe-account-activation-and-payout-boundaries.md)：区分注册/激活、沙盒/正式模式和真实提现条件，并标注地区、KYC、税务和合规风险边界。
- [家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机](./pages/home-soft-router-hardware-and-firmware.md)：说明 NanoPi 选型、FriendlyWrt、SD/eMMC/USB 刷机、X-WRT 小主机、镜像/本地盘、网络 NAT 和常用服务。
- [OpenWrt 路由与容器部署：旁路由、Docker、PVE 和插件边界](./pages/openwrt-router-and-docker-deployment.md)：讨论 PVE 镜像/网络配置、旁路由/单臂、爱快+OpenWrt 多拨/策略分流、OpenClash/SFTP/Tailscale/tcpdump、Docker 代理节点和原生部署稳定性。
- [家庭宽带 IPv6 入向访问：双栈/过渡方案、路由器中心化与 Lucky 网关](./pages/ipv6-inbound-access-and-lucky-gateway.md)：说明家庭 v4/v6 双栈、爱快 IPv6/DHCPv6-PD/动态域名、公网 IP 建站备案/HTTPS/Tunnel、网关/ACL/WAF、Lucky 和虚拟组网替代。
- [家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy](./pages/home-dns-split-routing-dnsmasq-smartdns.md)：说明 dnsmasq/SmartDNS/AdGuard Home 的规则、DoH/DoT、过滤、测速、兜底，以及 dnscrypt-proxy、stamp、Cloudflare Tunnel 和客户端校验边界。
- [Bind9 DNS 服务器：Docker/Webmin 部署、转发、递归与区域边界](./pages/bind9-dns-server-webmin.md)：说明 eafxx/bind、Webmin、转发器、递归范围、DNSSEC、区域和公网发布边界。
- [Kali Linux 安全评估实验环境：PVE 部署、远程访问与授权边界](./pages/kali-linux-security-assessment-lab.md)：说明 Kali 定位、安装方式、PVE 预装 VM、SSH/VNC 和仅限授权测试的安全边界。
- [Roxy-WI 与 HAProxy：图形化负载均衡管理的部署和取舍](./pages/roxy-wi-haproxy-management.md)：说明 Roxy-WI 功能、Docker/APT 部署、SSH 目标、HAProxy Stats/Logs、rsyslog 和 GUI/CLI 取舍。
- [Traefik 文件动态配置：家庭内网负载均衡与优先级热备](./pages/traefik-file-provider-load-balancing.md)：说明 Traefik/Nginx/HAProxy 比较、静态/动态配置、file provider、优先级热备和配置边界。
- [NginxWebUI：图形化 Nginx 反向代理、负载均衡、Stream 与证书管理](./pages/nginxwebui-graphical-nginx.md)：说明 Docker 预配置、反向代理/Stream/upstream、静态网页、证书、替换文件和远程服务器边界。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./pages/nginx-proxy-manager-reverse-proxy.md)：说明 NPM 初始化、SSL、Forward Hostname/IP 在不同 Docker/主机网络的填法、Advanced 和 GUI 反代边界。
- [宝塔 Nginx 非 443 端口反向代理：站点、SSL 与转发边界](./pages/baota-nginx-nonstandard-port-reverse-proxy.md)：说明宝塔站点端口、证书、SSL 监听修改、目标 URL 和发送域名边界。
- [Portainer：Docker 浏览器管理、容器重部署与公网访问边界](./pages/portainer-docker-management.md)：说明本地 Docker 图形管理、`docker.sock`、Stacks/Containers、Duplicate/Edit 和公网发布边界。
- [Nginx HLS 反向代理：proxy_buffering、proxy_cache 与 PeerTube 播放排障](./pages/nginx-hls-reverse-proxy.md)：记录 PeerTube 经宝塔 Nginx 反代后 HLS 播放异常，以及单独关闭缓冲无效、同时显式关闭缓存的验证边界。
- [PeerTube 私人视频平台：部署、HLS/WebTorrent、发布与分享边界](./pages/peertube-private-video-platform.md)：说明 PostgreSQL/Redis/Docker run、反向代理/登录、WebTorrent/HLS/转码、账号频道、隐私/嵌入和反向代理边界。
- [Mac 本地 AI 图像生成：Draw Things 与 Diffusion Bee 的工具路线](./pages/local-ai-image-generation-mac.md)：说明 Draw Things/Diffusion Bee 对比、模型、脚本、PEFT、gRPC 服务器协助和本地算力边界。
- [个人移动通信方案：实体 SIM、eSIM 与号码分流](./pages/personal-mobile-communication-resource-plan.md)：说明号码分配、iPhone 组合限制、Pixel VoLTE/IMS 调整、短信盒子转发与隐私稳定性边界。
- [Emby 公网影视展示站：Cloudflare Tunnel、Guest 账号与访问体验优化](./pages/emby-public-display-with-cloudflare.md)：说明从媒体服务器到展示站的目标变化、Cloudflare Tunnel 发布、独立实例、Guest 只读入口、缓存规则、Worker 启动页和尚未实施的静态化方向。
- [Emby 媒体库的预处理、刮削与去重：TinyMediaManager 实践](./pages/emby-media-library-scraping-and-deduplication.md)：说明 Emby/TMM 分工、NFO 与图片预处理、免费/Pro 差异、客户端刮削、海报图缓存、TMDB DNS、CoverArt、多版本/花絮和人工去重统计。
- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./pages/embedding-service-pve-lxc.md)：说明 embedding 从实验到基础设施的定位、LXC/Debian/资源配置、Ollama systemd 部署、监听与模型加载，以及商业 API 的边界。
- [Proxmox VE 跨版本升级：pve-apt-hook 报错、依赖链与备份边界](./pages/proxmox-ve-upgrade-issues.md)：记录 PVE 7.4→8.1 的 hook 报错、Ceph 依赖补齐、重装 proxmox-ve、备份和全新安装替代方案。
- [Home Assistant OS on PVE：小米设备接入、HomeKit Bridge 与智能家居边界](./pages/home-assistant-pve-smart-home.md)：说明 HA OS/PVE 部署、Xiaomi Miot Auto、Samba share、configuration.yaml、HomeKit Bridge 和自动化。
- [跨境访问治理与“白名单”趋势：从协议、路径到主体](./pages/cross-border-access-whitelist-trends.md)：说明稳定窗口、协议/路径/主体三层博弈、白名单规则反转和个人跨境能力的可持续性边界。
- [MASQUE 与 WARP：QUIC/HTTP/3 传输、平台配置和 UDP 443 边界](./pages/masque-and-warp.md)：说明 WireGuard/MASQUE、QUIC/HTTP3、桌面 WARP/Zero Trust Teams、Linux CLI 的 warp/proxy 模式、IPv6 和 UDP 443 可用性边界。
- [Telegram Passkey 登录：从短信验证码到设备信任根](./pages/telegram-passkey-login.md)：说明 SMS Fee、Passkey 密钥模型、iCloud/密码库同步、Telegram 绑定步骤、网络链路和备用通道边界。
- [Telegram 群验证：Policr Mini 自建机器人与 Webhook 部署边界](./pages/telegram-group-verification-policr-mini.md)：说明现成机器人与自建方案取舍、BotFather、Docker/PostgreSQL、后台令牌、Webhook/长轮询、本地 Bot API 和网络边界。
- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./pages/personal-blog-setup-and-argon-theme.md)：比较建站方向、断网/备案、国内/国外、静态/动态、图床/反代/CDN、访问加速/DDOS、WordPress/Argon、自建/托管取舍和个人博客意义。
- [工信部 ICP 备案系统：个人备案流程、巡检要求和处置链路](./pages/miit-icp-filing-system.md)：说明三级备案架构、授权码、页面标题/备案号/解析巡检、服务器到期、域名处置和备案域名接入 Cloudflare/NS 分工边界。
- [静态站点托管：Hexo、GitHub、Cloudflare Pages 与国内 COS/CDN 路线](./pages/static-site-hosting-options.md)：说明 Hexo/GitHub/Cloudflare Pages 构建、导航页私有仓库、主题/搜索/缓存，以及腾讯云 COS+CDN 备案静态托管和成本边界。
- [自建导航页：宝塔静态公共导航、备案检查与 Heimdall 私有入口](./pages/self-hosted-navigation-pages.md)：说明宝塔 NAS-Nav 公共导航、备案标题/备案号，以及 Heimdall 个人应用/认证/公网边界。
- [浏览器怀旧游戏：DOS 游戏库与 EmulatorJS 模拟器部署/按键同步](./pages/browser-retro-games-emulatorjs.md)：说明 DOS 游戏库、EmulatorJS 管理控制台/ROM/系统/端口、Profile/retroarch.cfg 按键同步、访问操作和公网发布。
- [TurnKey GameServer LXC：Minecraft 基岩版服务器部署与运行边界](./pages/minecraft-bedrock-server-lxc.md)：说明 PVE CT 模板、初始化、mcb 命令行安装、gameuser、start/monitor 和 UDP 19132 边界。
- [IPTVnator Web 版：前后端 Docker、M3U/EPG 与 udpxy 播放兼容边界](./pages/iptvnator-web-iptv-player.md)：说明前后端 Docker、播放列表/EPG、HTML5/Video.js/MPV/VLC 和 udpxy HTTP 播放测试边界。
- [爱快 IPTV 全媒体播放：鉴权、组播地址与 udpxy 协议转换](./pages/ikuai-iptv-multiscreen.md)：说明电信 IPTV 组播/鉴权、多 WAN、udpxy、M3U 与 APTV/Emby 客户端边界。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./pages/debian-disk-space-cleanup.md)：说明 df/du 排查、日志截断、Docker 镜像/overlay2、APT 缓存和临时文件清理边界。
- [Docker 镜像拉取代理：systemd 代理配置与 proxychains 边界](./pages/docker-proxy-image-pull.md)：说明 Docker daemon 的 proxy.conf、重启与环境检查，以及 proxychains 未定位的差异。
- [Proxifier 与 gost：桌面应用局部代理、转发服务与代理链](./pages/proxifier-and-gost-proxy-routing.md)：说明 Proxifier 的 Proxies/Rules/DNS/HTTP 技巧，以及 gost 的代理服务器、转发服务和多级代理链。
- [acme.sh 与 ACME 协议：SSL 证书自动申请、验证、部署和续期](./pages/acme-sh-certificate-automation.md)：说明 HTTP-01/DNS-01/TLS-ALPN-01、CA 与账户、证书文件、install 部署、OHTTPS 多节点自动部署和运维边界。
- [理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界](./pages/iptables-packet-flow-and-docker-boundaries.md)：说明 PREROUTING/INPUT/FORWARD/OUTPUT/POSTROUTING、表链顺序、Docker 端口暴露、DOCKER-USER 和 conntrack 性能。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./pages/self-hosted-vs-managed-service-tradeoffs.md)：说明自建 Umami 的升级迁移和资源负担，以及自建与托管在控制、维护、成本、隐私和灵活性上的取舍。
- [Umami 流量分析系统：源码/Docker 部署、配置优化与升级边界](./pages/umami-deployment-and-upgrade.md)：说明早期 SQL 初始化/Docker Compose、追踪代码、后续源码/Docker 升级、脚本外置、域名过滤和备份。
- [虚拟组网与 Tailscale DERP：内网穿透、源站与安全访问](./pages/tailscale-virtual-networking-and-derp.md)：说明家庭宽带 IPv4/IPv6 限制、虚拟组网、Tailscale、远程运维、家庭源站、代理和 NAS SMB 边界。


- [Next-terminal 开源堡垒机：Guacamole、数据库与浏览器远程接入](./pages/next-terminal-bastion-host.md)：说明 guacd、MariaDB 利旧、`public-net`、Next-terminal 环境变量、默认账号和资产接入边界。


- [家庭数据中心架构与应用地图：入口、存储、媒体和运维](./pages/home-datacenter-architecture-and-application-map.md)：梳理家庭数据中心的应用分层、低成本原则、数据/媒体/网络/运维组件与适用边界。


- [Debian 系统运维：开机启动、SSH 公钥、初始化与 SMB 挂载](./pages/debian-system-operations-and-autostart.md)：说明 systemd/rc.local/面板守护、SSH 公钥、系统初始化、SMB 与 PVE LXC 挂载边界。




- [WordPress + MinIO 视频画廊：All-in-One Video Gallery 与对象存储发布](./pages/minio-and-wordpress-video-gallery.md)：说明视频分类、URL 引用、短代码页面、免费版体验和 MinIO 对象存储分工。



- [NAS 选型与 VM/LXC/Docker：家庭基础设施的资源与隔离取舍](./pages/nas-selection-and-virtualization-models.md)：说明 NAS 用户分类、品牌/黑群晖、扩展存储、mini 主机、网口/盘位/硬解和虚拟化边界。




- [Emby 播放链路、客户端选择与媒体库迁移](./pages/emby-playback-selection-and-library-migration.md)：说明家庭影院链路、高清播放机/Apple TV、Emby/Plex 选择、源码输出和 programdata 迁移边界。



- [反向代理原理与 Nginx 多站点发布：Host、转发头、部署模式与 PHP 容器](./pages/reverse-proxy-principles-and-nginx-multisite.md)：说明 Host/动态 DNS、真实 IP 转发头、正反向代理、公网部署模式与 PHP 容器边界。



- [Uptime Kuma 与 Bark：应用健康监测、Webhook 推送和通知链路](./pages/uptime-kuma-and-bark-monitoring.md)：说明 Uptime Kuma 监控、通知渠道比较、Bark Server、客户端 token 和公网访问边界。


- [宝塔 Linux 面板：LNMP/LAMP、软件市场、堡垒云控与反向代理入口](./pages/baota-linux-panel.md)：说明 LNMP/LAMP、软件市场、1Panel 对比、堡垒云控、虚拟组网和反向代理定位。






- [家庭宽带多拨与出口设备选择：链路、分流、上行与公网地址](./pages/home-broadband-multidial-and-egress.md)：说明多出口/多拨、公网地址、上下行、分流策略、建站收益、爱快和出口设备边界。







- [Proxychains：命令行局部代理、虚拟组网入口与代理链](./pages/proxychains-cli-proxy.md)：说明 TCP 局部代理、虚拟组网/家庭代理、Docker 拉取和 strict/dynamic/random 代理链边界。



- [MariaDB/MySQL 数据库初始化：新建库、用户、权限与 DBeaver/CLI 边界](./pages/mysql-database-initialization.md)：说明复用数据库、DBeaver/CLI 建库建用户、主机范围、赋权和工具边界。







- [Shlink 长链转短链：前后端分离、GeoIP、数据库与访问统计](./pages/shlink-url-shortener.md)：说明工具比较、GeoIP、前后端分离、数据库、API key 和重定向性能边界。






**当前状态：** 初始积累阶段，当前由 Post ID `1`、`124`、`139`、`165`、`167`、`14853`、`14310`、`14126`、`14083`、`13384`、`14070`、`14037`、`13305`、`13746`、`13677`、`13652`、`13549`、`13463`、`13447`、`13412`、`13376`、`13334`、`13054`、`12964`、`12880`、`12805`、`12788`、`12759`、`12690`、`12627`、`12613`、`12540`、`12490`、`12297`、`12289`、`12266`、`12258`、`12243`、`12230`、`12219`、`12198`、`12153`、`12145`、`12110`、`12100`、`12054`、`12030`、`11968`、`11955`、`11952`、`11939`、`11916`、`11910`、`11904`、`11900`、`12252`、`11890`、`11882`、`11873`、`11859`、`11855`、`11853`、`11827`、`11822`、`11807`、`11796`、`11772`、`11617`、`11562`、`11503`、`11472`、`11365`、`11257`、`11092`、`10142`、`9943`、`9156`、`8875`、`8569`、`7812`、`7628`、`7137`、`6526`、`6071`、`5849`、`5601`、`5518`、`3911`、`3408`、`2775`、`2650`、`2133`、`1972`、`1732`、`1328`、`1288`、`1282`、`1086`、`1071`、`1050`、`970` 贡献六十四个页面；Komga 与 macOS SMB 页面建立了存储服务与客户端挂载的关联，Emby 页面补充了家庭媒体服务的公开展示边界和 Cloudflare 边缘交付实践，Embedding 服务页面补充了长期运行基础能力的部署边界，跨境访问页面补充了个人网络能力的系统性限制，Passkey 页面补充了账号登录与通信依赖的边界，iptables 页面补充了数据包路径与 Docker/NAT 责任边界，自部署与托管服务页面补充了自建 Umami 的维护负担及服务取舍框架。

#### 日常生活与个人实践

**领域概述：** 关注个人在日常生活中的经验性选择、装备配置、风险判断和长期习惯。当前仅从骑行配件实践开始积累，重点不是产品推荐，而是把个人使用场景、取舍过程和安全边界记录下来。

**知识脉络：** 骑行配件实践从作者三辆自行车和多次更换经历出发，把车上配件分为舒适、安全、扩展三类，记录坐垫、脚踏、把套、喇叭、后视镜、照明、定位、手机/码表支架、蓝牙音响、遥控器、水壶架、车载包、挡泥板、把立增高器和延伸架的取舍，并归纳出车把空间、个人适配、审美和安全优先原则。

**已有知识：**

- [日常骑行配件的选择与安全优先：从折腾到稳定](./pages/cycling-accessories-and-safety-priorities.md)：说明三辆车经历、三类配件、具体使用体验、车把空间与审美、摔车后的安全反思，以及个人经验不能外推的边界。

**当前状态：** 初始积累阶段，当前由 Post ID `13669` 贡献一个页面；内容属于作者个人骑行经验和产品使用感受，未开展产品参数、运动医学或交通安全资料的外部核实，不能替代专业骑行配置或安全规范。

#### 生命科学与医学

**领域概述：** 关注人体生理、细胞与免疫机制、疾病发生过程、心脏电节律和医学干预的科普性理解。当前积累来自细胞与免疫防御基础、HIV 感染机制与治疗文章，以及除颤器与起搏器科普，重点保留细胞结构、免疫协作层次、病毒生命周期、免疫损伤、心脏节律和急救设备边界，尚不是完整医学知识体系。

**知识脉络：** 当前形成从基础到疾病的入口：先以细胞结构、分裂分化和常见细胞类型说明生命活动的基本单位，再展开细胞自身防御、先天免疫和特异性免疫的三层协作，并以 HIV 和癌症说明免疫失衡与逃逸的细胞基础；随后由 HIV 与艾滋病文章具体说明病毒进入、逆转录、整合、CD4⁺ T 细胞损耗、cART、U=U、机会性感染和 PEP/PrEP 的条件；心脏节律线索则从窦房结、传导和收缩/舒张说明有效泵血依赖电信号秩序，并区分颤动、心脏骤停、心静止、除颤和起搏的不同处理对象。

**已有知识：**

- [人体细胞与免疫防御：从细胞结构到三层协作网络](./pages/human-cells-and-immune-defense.md)：说明细胞结构、细胞类型、分裂分化，以及细胞自身防御、先天免疫和特异性免疫的协作框架。
- [HIV 与艾滋病：感染机制、联合治疗与预防边界](./pages/hiv-aids-infection-treatment-prevention.md)：说明 HIV 生命周期、CD4⁺ T 细胞损耗、cART 与潜伏储存库、综合治疗及 PEP/PrEP 的医疗边界。
- [除颤器与起搏器：心脏节律、除颤与起搏的区别](./pages/cardiac-rhythm-defibrillation-and-pacemaker.md)：说明心脏电节律、心脏骤停语义、颤动、AED/除颤、心静止、心肺复苏和起搏器的不同作用。

**当前状态：** 初始积累阶段，当前由 Post ID `14797`、`14837`、`14105` 贡献三个页面；原文为个人科普整理，未附医学文献，本 Wiki 未开展外部核实，页面不构成医疗建议或急救指导。

#### Web 页面生命周期与前端架构

**领域概述：** 关注网站如何从页面集合转向内容系统，HTML 在何时、由谁生成，以及 HTML 到达浏览器后如何创建、保留和复用页面运行环境；同时讨论 Ajax/同源策略、内容更新、缓存、导航历史、应用状态、组件和前端资源生命周期之间的关系。当前知识由“内容模型与前后端分离”“页面生成权”“Ajax/跨域”与“页面生命周期”四篇概念性文章构成。

**知识脉络：** 一条线索从页面集合模型转向内容实体：WordPress 让内容从最终页面中脱身，成为可长期保存和复用的资产；缓存解决稳定内容的重复生成，却与评论和用户状态等实时交互形成张力，进而推动前后端职责分离。另一条线索从内容与页面解耦出发，说明静态网页、SSR、SSG、CSR 如何分别把页面生成安排在访问前、请求时和浏览器运行时，现代框架再把不同生成方式分配到页面的不同部分。第三条线索从 MPA/Full Reload 的“导航即新生命周期”出发，说明 AJAX 如何把局部内容更新与整页加载解耦，PJAX 如何用 History API 同步 URL/历史却不重启 JavaScript 环境，再进入 SPA 的持续运行应用模型，最后归纳浏览器、应用、框架/组件三层生命周期管理。三条线索在“内容如何被表示和生成、HTML 如何进入浏览器生命周期”处衔接。

**已有知识：**

- [从页面集合到内容系统：WordPress 与前后端分离的演进](./pages/web-content-model-and-page-separation.md)：说明页面中心模型、内容实体、缓存与实时交互张力，以及前后端分离作为职责拆分的历史意义。
- [Web 页面生成权的迁移与分配：静态页、SSR、SSG 与 CSR](./pages/web-page-generation-allocation.md)：说明静态网页、SSR、SSG、CSR、生成权迁移和现代框架的组合分配。
- [Ajax、同源策略与跨域：非程序员视角的 Web 基础概念](./pages/ajax-cross-origin-web-basics.md)：说明 Ajax 历史、前后端分工、同源策略、JSONP/CORS/反向代理和现代 SPA/SSR 数据请求。
- [Web 页面生命周期：从完整加载到持续运行的应用](./pages/web-page-lifecycle-from-full-reload-to-spa.md)：说明 Full Reload、AJAX、PJAX、SPA、组件和资源生命周期，以及作者博客菜单问题的原因与处理取舍。

**当前状态：** 初始积累阶段，当前由 Post ID `14164`、`14585`、`14831`、`12280` 贡献四个页面；文章以概念解释为主，未展开具体框架实现、完整代码或性能测试。

#### 认知、文化与社会理解

**领域概述：** 关注人如何理解存在、他人、社会与自身能力，以及系统视角如何贯穿技术、自然、生命、社会、文化和游戏经验。当前从佛教缘起性空、觉醒之树与佛教—科学对话、社会认知模型、AI 时代的通才学习和认知协作、系统思维、日本动漫的社会文化变迁、韩国民主化观察以及游戏职业机制开始积累；目前尚不是完整的哲学或社会科学体系。

**知识脉络：** 一条线索从“存在”的日常预设出发，经由属性、部分与核心的追问进入佛教的“自性”，再以“缘起”解释事物依条件成立，澄清“空”并非虚无，并把缘起扩展到五蕴、业与轮回、四圣谛、八正道及智慧与涅槃的整体框架；另一条线索把“从有限信息推断未知”具体放到社会认知，区分行为信号、模式经验、心理机制和人性结构；第三条线索把跨领域学习拆成知识获取、理解和连接，讨论注意力与工作记忆的限制，以及 AI 作为认知外骨骼的可能作用；AI 使用四层次进一步区分答案获取、生产提效、结构协同和认知增强，说明创作从线性流程转向人机并行迭代，并强调人的判断权；Post ID `14875` 的写作观察进一步把写作拆分为认知、组织方式和文字表达三个维度，讨论 AI 对三者的增强、不同写作目的下的能力差异及其不能替代长期积累的边界；系统视角则从技术、声乐、医学、自然、社会与艺术中的共通问题出发，把系统理解为相互依存的部分、关系、反馈与动态平衡，并回溯老子、缘起、柏拉图和亚里士多德的思想线索；佛教觉醒之树页面进一步把缘起、无我、业力反馈和四圣谛组织为理论—实践的整体框架；佛教—科学对话页面则补充观察、实践、验证的方法论比较及宗教与科学的边界；第四条线索以日本动漫从 80 年代到 21 世纪的变化，观察社会预期、受众结构、传播渠道和产业模式如何影响文化表达；韩国民主化线索则从李承晚时期的制度外壳、军方主导、双十二政变和光州事件，走向 1987 年六月民主运动及从控制到反馈的系统转变；游戏体验线索则通过《熊猫人之谜》的升级路径和五种职业机制，观察资源循环、节奏窗口、触发与时间价值如何构成不同输出模型。

**已有知识：**

- [缘起性空：佛教如何理解“存在”](./pages/dependent-origination-and-emptiness.md)：说明自性、缘起、空、色空关系以及“缘起性空”如何把存在理解为依条件展开的过程。
- [佛教理论的觉醒之树：从缘起、五蕴到苦与解脱](./pages/buddhist-theory-awakening-tree.md)：说明缘起、无我、五蕴、业与轮回、四圣谛、八正道、智慧与涅槃的整体脉络，以及作者的跨学科类比边界。
- [佛教与科学的对话：方法论、因果、心智和伦理边界](./pages/buddhism-and-science-dialogue.md)：说明作者如何比较佛教与科学的观察、实践和验证，如何把缘起/业力与系统论、禅修/正念与心理学对照，并保留二者的方法论边界。
- [理解他人的四层认知模型：从行为信号到人性结构](./pages/understanding-others-cognitive-models.md)：说明读心限制、四层认知模型、各层依据与偏差边界。
- [AI 时代的通才：跨领域学习、认知负荷与认知协作](./pages/generalist-learning-in-ai-era.md)：说明通才的核心、跨领域学习的三个障碍、认知负荷和 AI 认知协作的作用与边界。
- [AI 使用的四个层次与创作协作：从答案获取到认知增强](./pages/ai-usage-levels-and-creative-collaboration.md)：说明 AI 使用的四层方式、效率崇拜与验证风险、内容架构师角色，以及创作流程的动态迭代。
- [魔兽世界：熊猫人之谜——从升级体验到职业输出模型](./pages/wow-mists-of-pandaria-class-mechanics.md)：说明版本任务与升级取舍、五种职业的资源和节奏模型，以及“理解机制”而非只记技能顺序的经验。
- [韩国民主化：两次中断与1987年制度突破](./pages/korean-democratization-interruptions-and-1987-breakthrough.md)：说明李承晚时期、军方接管、双十二政变、光州事件、1987年改革和民主化后的制度遗产。
- [拉马努金与错位的时代：直觉型天才、证明体系与 AI 辅助](./pages/ramanujan-intuition-and-era-mismatch.md)：说明身份与教育错位、直觉与证明体系的冲突、不可复制的认知样本及 AI 外部稳定器设想。
- [系统视角：从局部到整体的认知方式](./pages/systems-thinking-from-parts-to-whole.md)：说明工程与自然系统的差异、古人思想中的系统线索、系统的动态平衡定义及日常应用。
- [从日本动漫的演化看社会与文化变迁](./pages/japanese-anime-evolution-and-social-change.md)：说明 80 年代黄金时代、90 年代主题转变、21 世纪多元生态及其社会与产业背景。

**当前状态：** 初始积累阶段，当前由 Post ID `14755`、`13725`、`13704`、`14747`、`14722`、`14289`、`14875`、`14713`、`14204`、`14183`、`14147`、`14136` 贡献十一个页面；内容属于作者的概念性分析、文化历史观察或游戏体验记录，未开展哲学、心理学、认知科学、产业统计、史学或文化研究文献的外部核实。

#### 知识推断与认知方法

**领域概述：** 关注人类和机器如何从有限信息、经验、模型和数据推断未知，以及象征解释、经验归纳、科学验证、机器学习和大语言模型之间的能力与可靠性差异。当前知识由两篇概念性文章和一篇概率思维案例构成，尚不是完整认知科学或机器学习教材。

**知识脉络：** 一条线索从传统占卜、命理和塔罗的象征解释出发，区分心理参照与可靠预测；再讨论经验归纳如何受选择性记忆影响，以及统计、对照和重复验证如何把经验模式提升为可检验规律；随后进入数学模型、概率预测和现实校准，说明机器学习、深度学习、通用大模型如何改变模式发现与特征表示；最后把动态数字孪生和未来路径模拟保留为未实现设想。另一条线索从“AI 像听懂了人话”出发，解释大语言模型如何通过预测、比较和参数调整训练，如何在上下文中逐步生成，以及 Attention 如何关联不同位置的信息，并强调语言表现不等于事实正确或人类式思考；概率思维案例则从蒙提霍尔问题和 21 点算牌出发，说明新信息如何改变概率判断、期望值与风险边界。

**已有知识：**

- [从经验到模型：人类与机器如何推断未知](./pages/from-experience-to-models-human-machine-inference.md)：说明传统象征体系、经验偏差、科学模型与概率验证、机器学习与深度学习、通用模型及未来推演边界。
- [大语言模型如何生成语言：预测、训练、上下文与注意力](./pages/llm-language-generation.md)：说明语言学习类比、逐步预测、参数训练、上下文利用、注意力机制及“听起来理解”的边界。
- [概率思维与信息更新：蒙提霍尔问题和 21 点算牌](./pages/probability-thinking-monty-hall-and-card-counting.md)：说明蒙提霍尔问题的换门概率、Hi-Lo 计数与真计数、期望值和风险，以及赌场反制对概率优势的压缩。

**当前状态：** 初始积累阶段，当前由 Post ID `14816`、`14702`、`13693` 贡献三个页面；原文均为个人概念性分析，没有实验数据或技术文献，未开展外部核实。

### 6.3 跨领域关联

- **WordPress 运维自动化与 Web 应用静态交付。** [WP-CLI：WordPress 命令行管理与自动化](./pages/wp-cli-wordpress-command-line.md)记录通过 WP-CLI 调用 Simply Static Pro 导出静态站，并在任务完成后继续 Git 同步或部署的思路；[WordPress 性能优化：缓存复用与内容交付](./pages/wordpress-performance-optimization.md)把全站静态导出放在动态生成、缓存复用和静态交付的取舍中，并说明其依赖插件和站点条件。两者的实际联系是：WP-CLI 提供触发与编排长任务的运维入口，静态导出把内容转换为可直接交付的文件；该实践目前仍是作者研究中的自动化路径，不能据此认定所有 WordPress 站点都适合全站静态化。
- **WordPress 多节点架构与 AI 知识索引。** [WordPress 多节点架构与演进](./pages/wordpress-multinode-architecture-evolution.md)记录作者博客采用一写两读的多节点部署，以及数据库导出、rsync、评论 Worker 双写和节点间一致性问题；[博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./pages/blog-ai-knowledge-base-practice.md)说明若自建向量索引会增加跨节点同步负担，托管式共享 AI Search 因此成为备选，而后续索引仍受 WordPress 站点地图、反向代理协议和安全规则影响。两者的联系是同一博客架构同时影响多节点运维设计与知识库选型；它是架构层面的实际关联，不代表 AI Search 属于该多节点架构本身。
- **边缘图片 API 与 AI 知识库的公开接口治理。** [边缘图片 API 的访问控制与缓存策略](./pages/edge-image-api-access-control-and-caching.md)记录随机图片 API 面对爬虫、滥用、KV 限流、WAF 和 DDoS 的措施；[AI 知识库的对外供给：接口、Agent 接入与访问治理](./pages/ai-knowledge-access-mcp-public-endpoints.md)记录 Public Endpoint、CORS 授权主机、MCP、文本块暴露和查询成本。两者都是公开 API 的访问治理案例，可对照保护对象与消耗资源：前者保护图片服务和配额，后者保护检索内容、生成资源和知识库额度；技术手段相似，但风险与成本边界不同。

- **Web 服务端请求链路与浏览器页面生命周期。** [WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)说明服务器接收请求、执行 PHP、加载 WordPress、生成 HTML 并交付；[Web 页面生命周期：从完整加载到持续运行的应用](./pages/web-page-lifecycle-from-full-reload-to-spa.md)说明 HTML 到达浏览器后，完整加载、AJAX/PJAX 局部更新和 SPA 如何管理运行环境与资源。两者的实际联系是同一 Web 访问在服务端交付与客户端运行两个阶段的衔接；它们处理不同生命周期，不能互相替代。

- **WordPress 服务端可用性与浏览器页面生命周期。** [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./pages/wordpress-availability-monitoring-and-frontend-incident.md)记录服务端健康检查正常但插件前端资源无法在外部浏览器加载；[Web 页面生命周期：从完整加载到持续运行的应用](./pages/web-page-lifecycle-from-full-reload-to-spa.md)说明页面加载和前端运行环境。两者联系在于可用性不仅取决于服务端响应，还取决于页面生命周期中引用的外部资源能否在真实网络和浏览器安全策略下完成加载。

- **Web 页面生成权、WordPress 请求处理与浏览器页面生命周期。** [Web 页面生成权的迁移与分配：静态页、SSR、SSG 与 CSR](./pages/web-page-generation-allocation.md)说明 HTML 可以在访问前、请求时或浏览器运行时生成；[WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)是请求时生成的一个具体实例；[Web 页面生命周期：从完整加载到持续运行的应用](./pages/web-page-lifecycle-from-full-reload-to-spa.md)则说明 HTML 到达浏览器后的运行环境与资源管理。三者构成从生成时机、服务端请求链路到客户端生命周期的分层解释，不能互相替代。
- **个人知识工程、轻量级知识索引与 AI 检索/个人知识库。** [个人知识工程：从认知结构到可维护的知识网络](./pages/personal-knowledge-engineering.md)和[个人博客的轻量级知识索引体系](./pages/lightweight-blog-knowledge-index.md)关注把个人长期积累组织为可发现、可追溯的知识结构；[博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./pages/blog-ai-knowledge-base-practice.md)和[Cloudflare AI Search 与托管式 RAG：能力与边界](./pages/cloudflare-ai-search-managed-rag.md)关注把这些内容接入 RAG、检索和生成服务。前者侧重内容关系、语义导航、作者实体和证据，后者侧重检索链路、索引维护、访问治理与成本，两者有共同的个人知识目标但服务边界不同。
- **Cloudflare Precursor、边缘图片 API 与公开 AI 知识接口的访问治理。** [Cloudflare Precursor 与 AI Agent 时代的 Bot 防护](./pages/cloudflare-precursor-bot-protection.md)从访问主体可信度动态评估访问风险；[边缘图片 API 的访问控制与缓存策略](./pages/edge-image-api-access-control-and-caching.md)使用 UA、KV、静态路径和 WAF 等规则治理图片接口；[AI 知识库的对外供给：接口、Agent 接入与访问治理](./pages/ai-knowledge-access-mcp-public-endpoints.md)关注公开检索接口的内容暴露、调用额度和成本。三者都是安全、开放性与可用性的权衡案例，但保护对象和判断机制不同。
- **WordPress 出站安全、可用性监控与请求链路。** [WordPress SSRF 防护与 Fake-IP 冲突：一次联网请求失败排查](./pages/wordpress-ssrf-and-fake-ip.md)记录服务器主动发起外部请求时，网络中间层与安全规则对 IP 的不同解释；[WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./pages/wordpress-availability-monitoring-and-frontend-incident.md)记录浏览器加载前端资源时的可达性问题；[WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)说明服务器端请求处理链路。三者说明 WordPress 的可用性和安全不能只看单一环节，而要区分服务器请求、网络中间层和浏览器资源加载。

### 6.4 值得继续探索的方向

- **数据库层面的 WordPress 性能诊断与优化。** 产生依据：现有页面把数据库查询视为性能开销来源，但原文明确没有将数据库优化作为独立项目展开，并指出它需要结合具体 SQL、数据结构和运行情况分析。可能价值：补充应用内部优化的数据库环节，并帮助判断数据库瓶颈与其他优化手段之间的关系。该方向目前仅作为待研究线索，尚不构成正式知识主题。
- **边缘图片 API 在配额耗尽与攻击流量下的可靠降级。** 产生依据：文章记录 v2.0 在 Worker 不可用时由 R2 返回备用图，但 DDoS 导致的额度耗尽会把后续流量直接转向 R2；v3.0 尝试用 CDN 缓存备用图保护 R2，却尚未验证，并可能增加 KV 额度消耗。可能价值：进一步比较 Worker 配额、代码限流、CDN 缓存、WAF 与 DDoS 防护之间的责任边界，形成有条件的降级设计认识。该方向目前只有原文的问题分析和未验证设想，尚不构成正式知识结论。
- **歌唱发声模型与身体觉察方法的科学依据。** 产生依据：现有页面记录的呼吸、声带、会厌、共鸣腔及其与音区对应的说明，均来自作者概括，原文没有提供医学、解剖学或声学文献；身体轻松、日常说话状态、松弛感等判断也主要是个人经验。可能价值：用可靠的嗓音医学、声学和声乐教育资料区分已证实的机制、仍属比喻的简化说明以及需要谨慎对待的健康主张。
- **觉察型与学院派学习路径的适用条件和效果边界。** 产生依据：作者把两类学习者及觉察三阶段作为自己的经验性框架，但没有样本、对照、长期跟踪或教学实验；文章也承认觉察状态可能波动，并认为两条路径可以互补。可能价值：进一步研究不同学习者、目标与训练环境下，身体觉察、系统训练及二者结合各自适合什么条件，以及如何评估效果。该方向目前是待研究问题，不构成已被证实的教学规律。
- **个人知识库的增量同步、来源关联与检索保真。** 产生依据：文章记录了多节点博客共享索引的需求，以及 Sitemap、Discover、协议识别、安全规则和重复索引对维护与成本的影响；Chat 可能混入模型自身知识，同一文章多块或多语言版本可能重复出现，R2 方案则涉及 Markdown 同步并可能改变原文 URL 的关联方式。可能价值：研究如何让 AI 检索稳定追踪知识源更新，保留原文出处和语境，并区分检索片段、生成回答与持续维护的个人知识体系。该方向目前只有一次实践中的问题和未实施方案。
- **公开 AI 知识检索服务的访问治理与成本收益边界。** 产生依据：Public Endpoint 是公开 API，CORS 授权主机不能限制非浏览器调用，Search 会返回知识块，Chat 还消耗生成资源；Search for Agents 的调用成本由网站所有者承担，文章认为缺乏成本分担时开放模式能否持续仍有疑问。可能价值：比较身份认证、接口最小开放、速率限制、WAF、内容授权和成本分担在不同公开程度下的适用条件，并评估个人与公共知识服务的边界。该方向尚无可推广的治理或收费结论。
- **个人知识工程的关系验证与长期维护。** 产生依据：Post ID `14664`、`14627` 把个人知识结构收敛到 Entity、Relation、Evidence，并强调关系必须能回到原文依据；但完整 schema、跨文章实体消歧、关系强度和维护流程尚未展开。可能价值：研究如何在内容持续增长时验证 AI 提出的概念与关系，区分稳定知识、个人判断和待验证假设，并保留来源与语境。
- **语义向量与推荐系统的模型依赖和评价。** 产生依据：Post ID `14601`、`14554`、`14419` 说明向量相似只是语义投影，效果受 Embedding 模型、文本清洗、分段、向量维度和相似度选择影响；博客中的“猜你所想”也因效果和功能重叠而调整。可能价值：比较不同模型与分段策略的语义保真，建立与人工判断、用户行为或任务效果相关的评价方法，并明确语义近邻不等于知识关系成立。
- **AI 可理解个人身份的标准与对照验证。** 产生依据：Post ID `14690` 记录了 JSON-LD、Person 实体、作者信息文件和 `llms.txt` 的尝试，但 `llms.txt` 尚无统一标准，现有 AI 画像测试也受账号、地区、语言和产品能力影响。可能价值：设计无关第三方账号的对照测试，比较结构化数据对实体识别、来源归属和作者画像的影响，并判断哪些信息适合公开、哪些需要保留来源边界。
