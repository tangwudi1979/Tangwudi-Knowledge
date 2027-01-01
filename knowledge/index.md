# LLM Wiki

## 关于本 Wiki

LLM Wiki 是一个以个人已有知识为锚点、持续积累和扩展的知识系统。它以 Markdown 知识页面为主要载体，整合个人文章、实践经验、研究成果及相关外部知识，并通过知识关联逐步形成可供人和 LLM 理解、查询与维护的知识体系。

本 Wiki 是个人知识工程的基础层，为后续知识结构化、知识关联和知识体系演化提供内容基础。

## 目录导航

| 目录或文件 | 用途 |
|---|---|
| [AGENTS.md](../AGENTS.md) | Wiki 的全局规范，定义系统定位、核心原则、知识组织要求及文件安全边界。 |
| [workflows/](../workflows/) | 工作流程规范，分别定义知识摄入、知识查询和知识维护的具体流程。 |
| [templates/](../templates/) | 知识页面模板，规定正式知识页面的基本结构。 |
| [knowledge/](./) | 知识内容区域，存放知识导航、知识地图及正式知识页面。 |
| [sources/](../sources/) | 原始资料区域，存放博客文章数据及外部参考资料。 |
| [runtime/](../runtime/) | 运行管理区域，存放执行状态、日志和任务记录等非正式知识数据。 |

## 知识导航

- [知识地图](./knowledge-map.md)：查看 Wiki 已积累的知识领域、主题及其关联。
- [知识页面](./pages/)：浏览 Wiki 中已经建立的正式知识页面。

### 已建立的知识页面

- [WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)：WordPress 动态请求的处理链路、性能开销来源，以及内部优化与外部优化的划分。
- [WordPress 性能优化：缓存复用与内容交付](./pages/wordpress-performance-optimization.md)：OPcache、对象缓存、页面缓存、插件治理，以及 CDN、APO、Super Page Cache 和全站静态导出等性能优化与内容交付方式的作用、适用条件和实践边界。
- [WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界](./pages/wordpress-multisite-and-multinode.md)：区分 Multisite 与多节点，说明旧站点迁移、程序目录/XML 导入、插件兼容、DNS/反代和后续同步方案。
- [WordPress 多节点架构与演进](./pages/wordpress-multinode-architecture-evolution.md)：记录从单节点灾备、WPvivid/FTP 与 Syncthing、多节点半自动同步，到 Cloudflare Tunnel 双活、读写分离、自动同步探索和控制面/读节点分离的架构演进。
- [WP-CLI：WordPress 命令行管理与自动化](./pages/wp-cli-wordpress-command-line.md)：WP-CLI 的能力边界、部署方式、常见管理命令，以及用命令行调度静态导出和处理长任务等待的实践研究。
- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./pages/cloudflare-edge-random-image-api.md)：Worker、R2、KV 的职责与协作、基于文件夹的资源管理、随机图片 API 从 v1.0 到 v3.0 的设计演进及实践状态。
- [Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移](./pages/cloudflare-r2-image-hosting.md)：说明图床/对象存储、R2 免费额度、手动/PicGo/Rclone 方案、访问控制和备份边界。
- [Chevereto 图床多节点同步：Syncthing、MariaDB 导出/导入与灾备边界](./pages/chevereto-multinode-sync.md)：说明图片/程序目录同步、数据库定时导出/导入、导入前清表和灾备数据新鲜度。
- [Chevereto 自建图床：Docker、MariaDB、反向代理 HTTPS 与相册/API](./pages/chevereto-self-hosted-image-hosting.md)：说明数据库/容器部署、Web 安装、HTTPS/反向代理、相册/上传、公网发布和 API 后续。
- [Syncthing 多节点文件同步：Docker 部署、发现/中继与虚拟组网](./pages/syncthing-multinode-file-sync.md)：说明同步方案比较、Docker 目录/权限、设备/文件夹配置、发现/中继服务器和 Tailscale。
- [跨设备文本与文件传输：微信输入法、LocalSend、Tailscale 与平台边界](./pages/cross-device-text-and-file-transfer.md)：比较短文本/图片复制、局域网 LocalSend、跨地域 Tailscale 文件分享和 App Store/平台限制。
- [自建文件分享工具：go-file、Pingvin Share 与轻量级分发边界](./pages/self-hosted-file-sharing-tools.md)：说明 go-file 的用户认证、上传/下载权限、文本/视频/图床、目录可见性和功能缺口，后续并入 Pingvin Share。
- [V免签支付监控：宝塔源码部署、网站/监控端、回调与合规边界](./pages/v-mianqian-payment-monitor.md)：说明网站/监控端原理、宝塔 MySQL/PHP、数据库/源码、通信密钥、PC/Android 监控、测试和支付合规风险。
- [Cryptgeon 阅后即焚：Redis、阅读次数/有效期与 PrivateBin 对照](./pages/cryptgeon-self-destructing-notes.md)：比较 PasteMe/NaiveBoom/PrivateBin/Cryptgeon，说明 Redis/public-net、Docker、短时存储和安全边界。
- [Vaultwarden/Bitwarden 密码管理：Docker 部署、客户端接入、导入与高可用边界](./pages/vaultwarden-password-manager.md)：说明 Docker 部署、域名发布、账号/主密码、密码导入、Chrome/iOS 客户端、Send 和高可用同步边界。
- [IT-Tools 自建在线工具箱：Docker 部署、工具分类与公网发布](./pages/it-tools-self-hosted-toolbox.md)：说明 Docker 启动、分类/搜索、反向代理/备案/Cloudflare Tunnel 发布和敏感输入边界。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./pages/nginx-proxy-manager-reverse-proxy.md)：说明 NPM 初始化、SSL、Forward Hostname/IP 在不同 Docker/主机网络的填法、Advanced 和 GUI 反代边界。
- [宝塔 Nginx 非 443 端口反向代理：站点、SSL 与转发边界](./pages/baota-nginx-nonstandard-port-reverse-proxy.md)：说明宝塔站点端口、手动/自动证书、SSL 监听修改、目标 URL、发送域名和内容替换。
- [Portainer：Docker 浏览器管理、容器重部署与公网访问边界](./pages/portainer-docker-management.md)：说明 Portainer 的本地 Docker 管理、`docker.sock`、Stacks/Containers、Duplicate/Edit 和公网发布路线。
- [Nginx HLS 反向代理：proxy_buffering、proxy_cache 与 PeerTube 播放排障](./pages/nginx-hls-reverse-proxy.md)：记录 PeerTube 经宝塔 Nginx 反代后 HLS 播放异常，以及单独关闭缓冲无效、同时显式关闭缓存的验证边界。
- [PeerTube 私人视频平台：部署、HLS/WebTorrent、发布与分享边界](./pages/peertube-private-video-platform.md)：说明 PostgreSQL/Redis/Docker run、反向代理/登录、HLS/WebTorrent、转码、账号频道、隐私与嵌入。
- [Coturn STUN/TURN 服务器：Docker 部署、IPv4/IPv6 与穿透边界](./pages/coturn-stun-turn-server.md)：说明 STUN/TURN 原理、Coturn Docker host/端口映射、IPv4/IPv6、测试、动态 IP/端口和 Tailscale 替代。
- [Cloudflare Worker + KV 的 WordPress 边缘 HTML 缓存：Edge Cache HTML 实践](./pages/cloudflare-worker-wordpress-edge-cache.md)：说明 Worker/KV、流量序列、Edge Cache HTML 部署、TTFB 验证、静态模板和 Free 额度限制。
- [Cloudflare WAF 与 DDoS 防护：攻击类型、配置和残余风险](./pages/cloudflare-waf-and-ddos-protection.md)：区分 DoS/DDoS 类型，说明 CDN/清洗/源站限流、Cloudflare DDoS 配置和大规模攻击残余风险，后续并入 WAF。
- [家庭数据中心 DDoS 攻击与内部防护演进：Cloudflare、WAF、负载均衡与限流](./pages/home-datacenter-ddos-defense-evolution.md)：记录压力测试、WAF 白名单、负载均衡端口连接数限制和 Zevenet 可观测性边界，后续并入多次攻击复盘。
- [边缘图片 API 的访问控制与缓存策略](./pages/edge-image-api-access-control-and-caching.md)：爬虫过滤、KV 按 IP 限流、静态路径、缓存控制、配额耗尽降级及其安全边界。
- [唱歌的本质：情感表达与技巧的作用](./pages/singing-as-emotional-expression.md)：作者对唱歌目的、技巧位置、高音文化与普通学习者定位的个人认识和审美判断。
- [身体作为乐器：歌唱发声系统的协作模型](./pages/body-as-instrument-vocal-system-model.md)：作者用呼吸、发声、共鸣、咬字解释歌唱的身体协作模型，以及其简化性质和科学依据边界。
- [身体觉察与声乐学习路径](./pages/body-awareness-and-singing-learning-paths.md)：作者关于身体感受、常见发声问题、觉察修正、觉察型与学院派路径及融合学习的实践反思。
- [Cloudflare AI Search 与托管式 RAG：能力与边界](./pages/cloudflare-ai-search-managed-rag.md)：托管式 RAG 的摄取、分块、索引、混合检索与生成，AI Search 与 Vectorize 的层次差异，以及 Search/Chat 测试结果和来源边界。
- [博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./pages/blog-ai-knowledge-base-practice.md)：多节点博客的索引需求、Sitemap/Discover 接入问题、同步状态、摄入成本，以及保留为个人知识库的决策和 R2 备选方向。
- [AI 知识库的对外供给：接口、Agent 接入与访问治理](./pages/ai-knowledge-access-mcp-public-endpoints.md)：Search、Chat、MCP、Search for Agents 的接入方式，以及公开端点的内容暴露、访问控制和成本治理。
- [TrinityCore 私服：搭建、扩展与长期维护](./pages/trinitycore-server-version-and-maintenance.md)：从 3.3.5a 与 master 的选型、Debian 12/PVE 服务端搭建和 WoWSimpleRegistration 注册入口，到 NPCBot 补丁安装、命令管理、中文名定制及长期维护边界。
- [Komga 漫画库：需求、选型与部署边界](./pages/komga-comic-library-selection-and-deployment.md)：格式兼容、阅读端、进度同步和文件夹组织需求，Kavita 比较，以及 Docker 与 NAS/SMB 存储条件。
- [群晖 NAS 数据盘自动休眠：RAID 隔离与定时维护](./pages/synology-hdd-spin-down-and-raid-maintenance.md)：默认 RAID1 唤醒问题、SSD/HDD 分离、mdadm 故障标记、hdparm 休眠、重启差异和每日回同步。
- [家庭 NAS 存储扩展：QNAP 多盘位方案、硬盘柜与硬盘采购边界](./pages/qnap-nas-storage-expansion.md)：比较直接购买 NAS 与威联通扩展柜方案，说明硬盘采购、USB 扩展、TR-004/TL-D800C 初始化及兼容性边界。
- [Safari“欺骗性网站警告”：安全浏览、地区提供商与隐私边界](./pages/safari-deceptive-website-warning.md)：说明 Safari 警告、地区安全浏览提供商、Lookup/Update API、隐私取舍和是否关闭的边界。
- [macOS 自动挂载 SMB 网络磁盘](./pages/macos-automount-smb-network-drive.md)：autofs 的 auto_smb/auto_master、/System/Volumes/Data 路径、Docker 共享目录、SMB 专用账号和系统升级覆盖风险。
- [Chevereto 图片水印配置](./pages/chevereto-watermark-configuration.md)：后台启用水印、适用用户选择，以及位置、面积占比、边距和透明度四项参数的实践取值。
- [个人移动通信方案：实体 SIM、eSIM 与号码分流](./pages/personal-mobile-communication-resource-plan.md)：多号码分配、iPhone 实体卡/eSIM 组合限制、Pixel VoLTE/IMS 调整、短信盒子与 Bark 转发及其边界。
- [HIV 与艾滋病：感染机制、联合治疗与预防边界](./pages/hiv-aids-infection-treatment-prevention.md)：HIV 入侵与整合、CD4⁺ T 细胞损耗、cART 与病毒储存库、U=U、机会性感染、PEP/PrEP 及医疗边界。
- [Web 页面生命周期：从完整加载到持续运行的应用](./pages/web-page-lifecycle-from-full-reload-to-spa.md)：MPA、AJAX、PJAX、SPA 的生命周期演化，初始化责任、导航状态、组件创建更新销毁和资源清理。
- [Ajax、同源策略与跨域：非程序员视角的 Web 基础概念](./pages/ajax-cross-origin-web-basics.md)：梳理 Ajax 历史、前后端分工、同源策略、JSONP/CORS/反向代理和现代 SPA/SSR 数据请求。
- [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./pages/wordpress-availability-monitoring-and-frontend-incident.md)：204探活、Cloudflare多区域健康检查、Bark/邮件告警，以及插件内网资源导致外部访客加载失败的排查。
- [WGCloud 运维监控：主机、进程、端口、Docker、数据源和告警功能](./pages/wgcloud-ops-monitoring.md)：梳理主机/进程/端口/日志/文件/Docker/数据/接口/PING/SNMP/FTP、巡检、指令下发、告警和免费额度边界。
- [从经验到模型：人类与机器如何推断未知](./pages/from-experience-to-models-human-machine-inference.md)：传统象征体系、经验偏差、统计与科学验证、概率模型、机器学习、深度学习、通用模型及未来推演边界。
- [人体细胞与免疫防御：从细胞结构到三层协作网络](./pages/human-cells-and-immune-defense.md)：细胞膜、细胞质、细胞核、分裂分化，以及细胞自身防御、先天免疫和特异性免疫的协作框架。
- [个人博客的轻量级知识索引体系](./pages/lightweight-blog-knowledge-index.md)：从搜索引擎直达单篇内容的问题出发，说明首次访问提示卡、Embedding 语义推荐、AI 摘要、系列导航、右侧语义菜单、知识地图入口和轻量级知识索引的整体链路。
- [缘起性空：佛教如何理解“存在”](./pages/dependent-origination-and-emptiness.md)：从自性、缘起、空和色空关系出发，说明“缘起性空”如何重新理解存在。
- [理解他人的四层认知模型：从行为信号到人性结构](./pages/understanding-others-cognitive-models.md)：行为信号、模式经验、心理机制和人性结构四层理解他人的方式及其偏差边界。
- [Model Context Protocol（MCP）：AI 应用与外部能力的标准化连接](./pages/model-context-protocol.md)：RAG、Agent 与 MCP 的分工，MCP 的 Client/Server、Tool/Resource/Prompt 结构及 Chatbox/GitHub 示例。
- [AI 时代的通才：跨领域学习、认知负荷与认知协作](./pages/generalist-learning-in-ai-era.md)：通才的核心、跨领域学习的三个障碍、认知负荷，以及 AI 作为认知外骨骼的作用与边界。
- [从日本动漫的演化看社会与文化变迁](./pages/japanese-anime-evolution-and-social-change.md)：80 年代黄金时代、90 年代主题转变、21 世纪多元生态及其社会与产业背景。
- [大语言模型如何生成语言：预测、训练、上下文与注意力](./pages/llm-language-generation.md)：从熟读类比、逐步预测、参数训练、上下文和注意力机制解释大语言模型的语言生成。
- [个人数字人格与 AI 可理解的个人博客](./pages/personal-digital-persona-and-ai-readable-blog.md)：从 SEO 到 GEO、平台碎片化、个人博客载体、JSON-LD/作者实体、AI 画像观察与数字孪生边界。
- [个人知识工程：从认知结构到可维护的知识网络](./pages/personal-knowledge-engineering.md)：认知结构、外部化方法、实体/属性/关系、知识图谱及 AI 时代的知识组织者角色。
- [LLM Wiki：设计原则、工程架构与知识摄入实践](./pages/llm-wiki-design-and-practice.md)：从实体抽取困境转向知识页面语义层，说明 LLM Wiki 的组成、规则与工程机制、第一阶段摄入实践、模型偏差及传统博客演进边界。
- [Cloudflare Precursor 与 AI Agent 时代的 Bot 防护](./pages/cloudflare-precursor-bot-protection.md)：JavaScript Detection、浏览器自动化与 AI Agent、Precursor 持续风险评估及两种安全策略模式。
- [WordPress SSRF 防护与 Fake-IP 冲突：一次联网请求失败排查](./pages/wordpress-ssrf-and-fake-ip.md)：WordPress 7.0.3 SSRF 防护、透明代理 Fake-IP、冲突根因、修复方案与安全边界。
- [语义向量与相似度：AI 如何比较文本内容](./pages/semantic-vectors-and-similarity.md)：从词到文章/主题的向量生成、位置/长度/方向、归一化、余弦相似度及其作为语义投影的边界。
- [Web 页面生成权的迁移与分配：静态页、SSR、SSG 与 CSR](./pages/web-page-generation-allocation.md)：从静态网页到 SSR、SSG、CSR，再到现代框架按页面部分分配生成方式。
- [Emby 公网影视展示站：Cloudflare Tunnel、Guest 账号与访问体验优化](./pages/emby-public-display-with-cloudflare.md)：从家庭媒体服务器到公开展示站，说明 Cloudflare Tunnel、独立展示实例、Guest 只读入口、边缘缓存、Worker 启动页及静态化设想。
- [AI 使用的四个层次与创作协作：从答案获取到认知增强](./pages/ai-usage-levels-and-creative-collaboration.md)：答案获取、生产提效、结构协同、认知增强四层使用方式，以及 AI 时代创作流程和内容架构师的角色变化。
- [魔兽世界：熊猫人之谜——从升级体验到职业输出模型](./pages/wow-mists-of-pandaria-class-mechanics.md)：从升级路径、版本设计和五种职业体验，归纳资源、节奏与时间组织的不同输出模型。
- [韩国民主化：两次中断与1987年制度突破](./pages/korean-democratization-interruptions-and-1987-breakthrough.md)：从李承晚时期、军方接管、双十二政变和光州事件，到1987年六月民主运动与制度遗产。
- [从页面集合到内容系统：WordPress 与前后端分离的演进](./pages/web-content-model-and-page-separation.md)：从页面中心到内容实体、缓存与实时交互张力，再到前后端职责分离的 Web 认知演进。
- [Bing favicon 展示：站点识别、展示判断与内容区分度](./pages/bing-favicon-site-recognition-and-display.md)：从 favicon 不显示现象出发，讨论站点识别、展示判断、标题重复、内容区分度和 Support 刷新的边界。
- [拉马努金与错位的时代：直觉型天才、证明体系与 AI 辅助](./pages/ramanujan-intuition-and-era-mismatch.md)：从身份、教育和哈代合作观察直觉与证明体系的冲突，以及 AI 作为外部稳定器的可能性。
- [系统视角：从局部到整体的认知方式](./pages/systems-thinking-from-parts-to-whole.md)：从技术、声乐、医学、自然、社会与艺术中的共通结构，说明部分、关系、反馈和动态平衡。
- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./pages/embedding-service-pve-lxc.md)：从实验性能力到长期服务，说明 PVE/LXC、Debian、Ollama systemd、模型加载与商业 API 的边界。
- [Proxmox VE 跨版本升级：pve-apt-hook 报错、依赖链与备份边界](./pages/proxmox-ve-upgrade-issues.md)：记录 PVE 7.4→8.1 的 hook 报错、Ceph 依赖补齐、重装 proxmox-ve、备份和全新安装替代方案。
- [Home Assistant OS on PVE：小米设备接入、HomeKit Bridge 与智能家居边界](./pages/home-assistant-pve-smart-home.md)：说明 HA OS/PVE 部署、Xiaomi Miot Auto、Samba share、configuration.yaml、HomeKit Bridge 和自动化。
- [本地 RAG 最小闭环：Mac mini 上的 Transformers + FAISS 实践](./pages/local-rag-demo-transformers-faiss.md)：文档切分、向量化、FAISS 索引、检索与本地生成的最小流程，以及单篇文章问答和跨文章聚合的边界。
- [除颤器与起搏器：心脏节律、除颤与起搏的区别](./pages/cardiac-rhythm-defibrillation-and-pacemaker.md)：从心脏电节律、心脏骤停语义、颤动、AED、除颤器到起搏器的区别和医疗边界。
- [音程、和弦与和声：从键盘结构到听觉路径](./pages/intervals-chords-and-harmony.md)：从键盘全音/半音、自然大调/小调、三和弦到和声路径、张力和转调的基础听觉结构。
- [跨境访问治理与“白名单”趋势：从协议、路径到主体](./pages/cross-border-access-whitelist-trends.md)：从稳定错觉、三层博弈、主体层评估和白名单规则反转分析个人跨境访问的可持续性边界。
- [Telegram Passkey 登录：从短信验证码到设备信任根](./pages/telegram-passkey-login.md)：从 SMS Fee 现象出发，说明 Passkey 私钥/公钥、iCloud/密码库同步、Telegram 绑定、网络链路和备用通道边界。
- [WordPress 邮件机制与多节点发送控制](./pages/wordpress-mail-control-multinode.md)：从 wp_mail() 默认行为、事件耦合和同步副作用，到多节点常量与 mu-plugin 的节点级邮件隔离。
- [个人域名邮箱的发送链路：Amazon SES、Resend、Cloudflare 路由与 Gmail](./pages/personal-domain-email-ses-resend.md)：说明 SES 初始化、域名验证、DKIM/SPF/DMARC、MAIL FROM、SMTP 凭证、沙盒/生产访问和代发边界。
- [poste.io 自建邮件服务器：端口、DNS 认证、Docker 与投递边界](./pages/poste-io-mail-server.md)：说明 25 端口、A/MX/SPF/DKIM/DMARC/PTR、Docker/反向代理、Webmail、rDNS 与投递评分边界。
- [低音、中音与高音：声部体系与流行演唱的舒适区](./pages/voice-types-and-comfortable-range.md)：区分美声声部与流行音区，说明舒适区、高音负荷区、可持续音区和先站稳再扩展的判断方法。
- [理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界](./pages/iptables-packet-flow-and-docker-boundaries.md)：从 netfilter 数据包路径、表链顺序、Docker DNAT/FORWARD、端口绑定和 conntrack 性能解释防火墙规则。
- [简谱与演唱前的旋律结构分析：从相对音级到实际 Key](./pages/jianpu-and-vocal-score-reading.md)：从音名/唱名差异、简谱结构视图、调式与 Key 推算，到旋律重心和演唱风险分析。
- [WordPress 数据库连接错误：入门级 VPS、Docker 与架构稳定性](./pages/wordpress-database-connection-errors-on-low-end-vps.md)：从应用/数据库两类原因、Docker I/O 放大、VPS 资源波动，到 SQL 备份恢复和双活预防。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./pages/self-hosted-vs-managed-service-tradeoffs.md)：从自建 Umami 的升级、迁移和资源负担出发，说明自建与托管的比较维度、数据控制边界和作者的选择框架。
- [Umami 流量分析系统：源码/Docker 部署、配置优化与升级边界](./pages/umami-deployment-and-upgrade.md)：说明早期 SQL 初始化、Docker Compose、追踪代码、后续源码/Docker 升级、脚本外置、域名过滤和备份。
- [佛教理论的觉醒之树：从缘起、五蕴到苦与解脱](./pages/buddhist-theory-awakening-tree.md)：以“根—干—枝—叶—花果”为线索整理缘起、无我、五蕴、业与轮回、四圣谛、八正道、智慧和涅槃，并标明作者的跨学科类比边界。
- [佛教与科学的对话：方法论、因果、心智和伦理边界](./pages/buddhism-and-science-dialogue.md)：比较佛教与科学在观察、实践和验证上的相通与差异，整理缘起/业力与系统论、禅修/正念与心理学、伦理实践及二者边界。
- [WordPress 内网管理地址与评论回复链接：多域名环境的 URL 一致性](./pages/wordpress-internal-ip-comment-reply-links.md)：从内网 IP 回复评论导致访客无法打开链接出发，说明评论 URL 规范化、Hook 部署、多节点差异和邮件链接遗留边界。
- [概率思维与信息更新：蒙提霍尔问题和 21 点算牌](./pages/probability-thinking-monty-hall-and-card-counting.md)：从换门概率、Hi-Lo 计数与真计数出发，说明新信息如何改变判断，以及期望值、波动、团队策略和赌场反制的边界。
- [Emby 媒体库的预处理、刮削与去重：TinyMediaManager 实践](./pages/emby-media-library-scraping-and-deduplication.md)：说明 Emby 与 TMM 的职责分工、NFO/图片预处理、免费版与 Pro 版差异、客户端刮削、重复统计方法和人工复核边界。
- [日常骑行配件的选择与安全优先：从折腾到稳定](./pages/cycling-accessories-and-safety-priorities.md)：从三辆车和多次更换经历出发，整理舒适、安全、扩展类配件的取舍，以及车把空间、个人适配和安全优先原则。
- [歌曲的耐听性：创作目标、旋律歌词与演唱制作的时代差异](./pages/song-durability-and-creation-context.md)：从怀旧之外讨论老歌与部分新歌在创作目标、旋律歌词、演唱制作上的差异，并保留作者音乐评论的边界。
- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./pages/obsidian-picgo-core-chevereto-image-upload.md)：从 PicGo App 通信故障出发，说明 PicGo-Core 本地安装、Chevereto 上传器配置、分层验证、Node.js 兼容和 macOS 排错边界。
- [Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界](./pages/nextcloud-docker-personal-cloud.md)：说明 MariaDB/public-net、目录挂载、可信域名/代理、HSTS、Redis、升级、多平台客户端和 Obsidian 同步。
- [AI 时代个人博客的价值重构：成为可信知识锚点](./pages/personal-blog-trusted-knowledge-anchor.md)：从 AI 的五类局限出发，说明个人博客的独特视角、真实经历、持续更新、深度分析和可信知识锚点的价值边界。
- [Ollama 自建嵌入模型与 Chatbox 知识库：本地 RAG 的最小可用闭环](./pages/chatbox-ollama-knowledge-base.md)：从嵌入模型和自建取舍出发，说明 Ollama 模型选择、Chatbox 知识库配置、LobeChat 对比和长中文文档兼容性边界。
- [RAG 的原理与完整流程：从外部知识到增强生成](./pages/rag-principles-and-pipeline.md)：从大语言模型的知识限制出发，说明切分、向量化、向量存储、检索、生成、应用场景、维护挑战和优化策略。
- [Chatbox AI 客户端：前端选型、模型接入、MCP 与知识库](./pages/chatbox-ai-client.md)：比较 LobeChat、BetterChatGPT 和 Chatbox，说明模型提供方、默认模型、联网搜索、MCP、知识库、助手和跨设备同步边界。
- [OpenRouter 多模型 API 网关：账户、支付、预设与安全边界](./pages/openrouter-api-gateway-and-payment.md)：说明 OpenRouter 的定位、国内支付渠道、模型路由、Presets、API Key、BYOK、隐私、Activity 和地区风控边界。
- [Stripe 账户激活与跨境收款边界：国内个人用户的实践记录](./pages/stripe-account-activation-and-payout-boundaries.md)：区分 Stripe 注册、激活、沙盒/正式模式和真实提现条件，并标明地区、KYC、税务和合规风险边界。
- [跨国 VPS 文件同步：rsync 断点续传、目录同步与自动重试](./pages/cross-border-rsync-and-vps-file-sync.md)：从 SCP 传输中断出发，说明 rsync 的 partial/append-verify、版本要求、目录同步、SSH 传输、脚本重试和跨境网络边界。
- [家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机](./pages/home-soft-router-hardware-and-firmware.md)：从低功耗选型和退役 x86 小主机利旧出发，说明 NanoPi/FriendlyWrt、X-WRT、镜像刷机、eMMC/本地盘、网络 NAT 和常用服务。
- [OpenWrt 路由与容器部署：旁路由、Docker、PVE 和插件边界](./pages/openwrt-router-and-docker-deployment.md)：讨论旁路由/单臂问题、Docker OpenWrt 作为代理节点、浏览器/App/CLI 代理及原生部署稳定性。
- [家庭宽带 IPv6 入向访问：双栈/过渡方案、路由器中心化与 Lucky 网关](./pages/ipv6-inbound-access-and-lucky-gateway.md)：说明双栈/6to4/DNS64+NAT64、路由器中心化/边缘化、IPv6 防火墙/反代/TLS/WAF 和虚拟组网替代。
- [WordPress 多活评论同步：Cloudflare Worker 中转与双写边界](./pages/wordpress-multinode-comment-sync-worker.md)：比较跨域、反向代理和 Worker 评论写入，说明单点写入、双写、评论 ID/审核状态、手动同步和 Webhook/Bark 通知边界。
- [WordPress 全站静态化：Simply Static 导出、部署与还原边界](./pages/wordpress-static-site-generation-simply-static.md)：说明 Simply Static 的爬虫式预渲染、URL/目录设置、Docker 挂载、兼容性诊断、主题还原、Font Awesome 和自动化边界。
- [家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy](./pages/home-dns-split-routing-dnsmasq-smartdns.md)：比较 dnsmasq、SmartDNS 的规则/DoH/DoT/测速/兜底，并说明 dnscrypt-proxy、stamp、Cloudflare Tunnel DoH 和 AdGuard Home 下游集成。
- [Bind9 DNS 服务器：Docker/Webmin 部署、转发、递归与区域边界](./pages/bind9-dns-server-webmin.md)：说明 eafxx/bind、Webmin、转发器、递归范围、DNSSEC 提示、区域和公网发布边界。
- [Kali Linux 安全评估实验环境：PVE 部署、远程访问与授权边界](./pages/kali-linux-security-assessment-lab.md)：说明 Kali 定位、安装方式比较、PVE 预装 VM、默认凭据/SSH/VNC 和仅限授权测试的安全边界。
- [WordPress 社交分享按钮与 Cookie 同意：插件取舍、缓存和隐私边界](./pages/wordpress-social-sharing-and-cookie-consent.md)：比较分享插件，说明 GDPR/CCPA、Cookie 同意、Sassy Social Share 设置、分享计数器和 APO 缓存边界。
- [Cloudflare 精准缓存清除：Cache-Tag、路径前缀与 API](./pages/cloudflare-cache-invalidation-cache-tag-prefix.md)：说明 Cache-Tag 源站设置、URL 前缀、仪表盘/API 清除、验证方法和 APO 结构性修改边界。
- [Cloudflare API Shield：终结点登记、架构验证与失败规则](./pages/cloudflare-api-shield.md)：说明 API 终结点、手动/架构上传/Discover、OpenAPI 架构验证、失败 WAF 规则、WordPress API 示例和其他安全措施。
- [Cloudflare Worker + KV 文章阅读统计：云端计数、前端展示与主题适配](./pages/cloudflare-worker-kv-reading-stats.md)：说明 Worker+KV 计数流程、PHP slug、首页/详情页展示、无刷新加载、主题适配和统计准确性边界。
- [Cloudflare Free 与 Pro 的取舍：速度、APO、WAF、Bot 与可观测性](./pages/cloudflare-free-vs-pro-tradeoffs.md)：从 TTFB、规则配额、Polish/Mirage、Rocket Loader、APO、托管 WAF、Bot 和日志分析比较 Free/Pro，并说明国内速度和站点类型边界。
- [Cloudflare Zaraz：第三方脚本的云端加载、迁移与性能边界](./pages/cloudflare-zaraz-third-party-scripts.md)：说明 TBT、Zaraz 模板/触发器、Font Awesome/Umami/AdSense/GA4 迁移、缓存清理、性能结果和适用边界。
- [Roxy-WI 与 HAProxy：图形化负载均衡管理的部署和取舍](./pages/roxy-wi-haproxy-management.md)：说明 Roxy-WI 功能、Docker/APT 部署、SSH 目标、HAProxy Stats/Logs、rsyslog 配置和作者对 GUI 管理的反思。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./pages/cloudflare-tunnel-transport-and-edge-ports.md)：比较 QUIC/HTTP2、UDP/TCP 443、长连接、配置验证，以及非标准边缘端口与 SEO/WAF 边界。
- [Cloudflare Zero Trust：Tunnel、Connector、Routes 与 Access 访问控制](./pages/cloudflare-zero-trust-access.md)：说明零信任与 VPN、Tunnel/connector/Public Hostname、Routes、Access、OTP/OAuth 和国内使用边界。
- [Cloudflare 平台与接入路径：边缘网络、橙云、回源方式与 SSL 模式](./pages/cloudflare-platform-and-access-paths.md)：说明边缘网络、橙云、自选 IP/Workers/WARP、公网 IP/Tunnel 回源、端口和 SSL/TLS 模式。
- [Cloudflare CDN、Anycast 与“自选/优选 IP”：加速原理和优化优先级](./pages/cloudflare-cdn-ip-selection.md)：解释 DNS/CDN/Anycast、国内访问与回源、缓存/Worker/Argo/Tunnel 优化，以及自选 IP 的边界。
- [Cloudflare 流量规则：请求处理顺序、缓存规则与重定向](./pages/cloudflare-traffic-rules-and-cache.md)：说明页面规则/重定向规则、静态/动态重定向、批量列表、表达式字段和规则优先级，后续并入流量序列与 Cache Rules。
- [个人博客搭建：路线选择、WordPress 基础与 Argon 主题](./pages/personal-blog-setup-and-argon-theme.md)：比较国内/国外、静态/动态建站路线，说明图床、反向代理、CDN、运维及后续 WordPress/Argon 基础。
- [工信部 ICP 备案系统：个人备案流程、巡检要求和处置链路](./pages/miit-icp-filing-system.md)：说明三级备案架构、授权码、页面标题/备案号/解析巡检、服务器到期和域名处置边界；原文隐藏部分未补写。
- [静态站点托管：Hexo、GitHub、Cloudflare Pages 与国内 COS/CDN 路线](./pages/static-site-hosting-options.md)：说明 Hexo/GitHub/Cloudflare Pages 构建、主题/搜索/缓存边界，后续并入导航页和腾讯云 COS+CDN 路线。
- [自建导航页：宝塔静态公共导航、备案检查与 Heimdall 私有入口](./pages/self-hosted-navigation-pages.md)：说明宝塔 Nginx/PHP 部署 NAS-Nav 模板、图标/链接/切换按钮、备案标题/备案号和 Docker 备选，后续并入 Heimdall。
- [浏览器怀旧游戏：DOS 游戏库与 EmulatorJS 模拟器部署/按键同步](./pages/browser-retro-games-emulatorjs.md)：说明 DOS 游戏镜像内置资源复制/挂载、访问操作和公网发布，后续并入 EmulatorJS/Profile 按键同步。
- [TurnKey GameServer LXC：Minecraft 基岩版服务器部署与运行边界](./pages/minecraft-bedrock-server-lxc.md)：说明 PVE CT 模板、初始化、mcb 命令行安装、gameuser、start/monitor 和 UDP 19132 边界。
- [IPTVnator Web 版：前后端 Docker、M3U/EPG 与 udpxy 播放兼容边界](./pages/iptvnator-web-iptv-player.md)：说明前后端 Docker、播放列表/EPG、HTML5/Video.js/MPV/VLC 和 udpxy HTTP 播放测试边界。
- [爱快 IPTV 全媒体播放：鉴权、组播地址与 udpxy 协议转换](./pages/ikuai-iptv-multiscreen.md)：说明电信 IPTV 组播、PPPoE/DHCP option 鉴权、多 WAN、udpxy、M3U 和客户端播放边界。
- [Traefik 文件动态配置：家庭内网负载均衡与优先级热备](./pages/traefik-file-provider-load-balancing.md)：说明 Traefik/Nginx/HAProxy 比较、静态/动态配置、文件 provider、优先级热备、serversTransports 和配置边界。
- [NginxWebUI：图形化 Nginx 反向代理、负载均衡、Stream 与证书管理](./pages/nginxwebui-graphical-nginx.md)：说明 Docker 预配置、反向代理/Stream/upstream、静态网页、证书、替换文件和远程服务器边界。
- [WordPress Rank Math SEO：模块、站点地图与结构化数据边界](./pages/wordpress-rank-math-seo.md)：比较 Yoast/AIOSEO/Rank Math，说明 Sitemap、Titles & Meta、Schema、404/重定向、Instant Indexing、SEO Analyzer 和 SiteLink/排名边界。
- [WordPress AI Engine 插件：聊天机器人、内容/图像工具与 API 成本边界](./pages/wordpress-ai-engine.md)：梳理 AI Engine 的模型环境、Chatbots 设置、站点级聊天、Content/Images/Playground 和标题/摘要生成的成本与资源边界。
- [WordPress 上传大小限制：php.ini、.htaccess、functions.php 与直接上传的边界](./pages/wordpress-file-upload-limits.md)：比较修改 PHP/Apache/Nginx、functions.php、插件和绕过 PHP 直接上传的适用环境与失败边界。
- [WordPress 多语言翻译与 SEO：GTranslate、TranslatePress 与索引边界](./pages/wordpress-multilingual-translation-seo.md)：比较静态/动态翻译、GTranslate/TranslatePress、CSR/SSR、多语言 SEO 和短期统计观察。
- [WordPress 致命错误恢复：插件/主题定位、debug 日志与多节点自动更新边界](./pages/wordpress-fatal-error-recovery.md)：说明后台不可用时的目录隔离/重启、debug 日志、恢复邮件和多节点自动更新风险。
- [WordPress admin-ajax.php 遭受大规模 DDoS：Cloudflare、内网 WAF 与源站分层](./pages/cloudflare-ddos-incident-admin-ajax.md)：记录 admin-ajax DDoS、Cloudflare/内网 WAF/源站分层、统计差异和作者对速率限制/负载均衡的反思。
- [Mac 本地 AI 图像生成：Draw Things 与 Diffusion Bee 的工具路线](./pages/local-ai-image-generation-mac.md)：对比 Draw Things/Diffusion Bee，说明模型、脚本、PEFT、gRPC 服务器协助和本地隐私/算力边界。
- [本地大语言模型：Ollama、LobeChat 与 API 供应商接入](./pages/local-llm-ollama-and-clients.md)：整理 Ollama 本地模型、Mac 硬件与跨域访问、LobeChat 接入、Llama 3.2 Vision 和 API 供应商边界。
- [多模态 AI 生成与聚合前端：图像、视频、语音、音乐及 chatgpt-web-midjourney-proxy](./pages/multimodal-ai-generation-and-proxy.md)：梳理文字生成图像/视频/语音/音乐的主要模型，并记录聚合前端的部署方式和作者实测边界。
- [Telegram 群验证：Policr Mini 自建机器人与 Webhook 部署边界](./pages/telegram-group-verification-policr-mini.md)：说明现成机器人与自建方案取舍、BotFather、Docker/PostgreSQL、后台令牌、Webhook/长轮询、本地 Bot API 和网络边界。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./pages/debian-disk-space-cleanup.md)：按 df/du 排查顺序说明系统/应用日志、Docker 镜像、overlay2、APT 缓存和临时文件的清理边界。
- [Docker 镜像拉取代理：systemd 代理配置与 proxychains 边界](./pages/docker-proxy-image-pull.md)：说明 Docker daemon 的 proxy.conf、重启与环境检查，以及 proxychains 未定位的差异。
- [Proxifier 与 gost：桌面应用局部代理、转发服务与代理链](./pages/proxifier-and-gost-proxy-routing.md)：说明 Proxifier 的 Proxies/Rules/DNS/HTTP 技巧和代理链，后续并入 gost 代理服务器/转发链。
- [acme.sh 与 ACME 协议：SSL 证书自动申请、验证、部署和续期](./pages/acme-sh-certificate-automation.md)：说明 HTTP-01/DNS-01/TLS-ALPN-01、CA 与账户、证书文件、install 部署、Docker 和运维边界。
- [MASQUE 与 WARP：QUIC/HTTP/3 传输、平台配置和 UDP 443 边界](./pages/masque-and-warp.md)：说明 WireGuard/MASQUE 差异、QUIC/HTTP3、Zero Trust 与非 Zero Trust 平台配置、UDP 443 可用性边界。
- [虚拟组网与 Tailscale DERP：内网穿透、源站与安全访问](./pages/tailscale-virtual-networking-and-derp.md)：说明家庭宽带 IPv4/IPv6 限制、虚拟组网、Tailscale、远程运维、家庭源站、代理和 NAS SMB 边界。
- [Next-terminal 开源堡垒机：Guacamole、数据库与浏览器远程接入](./pages/next-terminal-bastion-host.md)：说明 guacd、MariaDB 初始化、`public-net`、容器名通信、默认账号和资产接入边界。
- [家庭数据中心架构与应用地图：入口、存储、媒体和运维](./pages/home-datacenter-architecture-and-application-map.md)：梳理博客、Web/数据层、图床/网盘/对象存储、媒体/文件分享、反代/WAF、虚拟组网和监控运维。
- [Debian 系统运维：开机启动、SSH 公钥、初始化与 SMB 挂载](./pages/debian-system-operations-and-autostart.md)：说明 systemd/rc.local/面板守护、SSH 公钥、系统初始化、SMB 和 PVE LXC 挂载边界。
- [WordPress + MinIO 视频画廊：All-in-One Video Gallery 与对象存储发布](./pages/minio-and-wordpress-video-gallery.md)：说明视频分类、URL 引用、短代码页面、免费版体验，以及后续 MinIO 服务端/匿名策略。
- [NAS 选型与 VM/LXC/Docker：家庭基础设施的资源与隔离取舍](./pages/nas-selection-and-virtualization-models.md)：说明 NAS 用户分类、品牌/黑群晖、扩展存储、mini 主机、网口/盘位/硬解和虚拟化模型。
- [Emby 播放链路、客户端选择与媒体库迁移](./pages/emby-playback-selection-and-library-migration.md)：说明高清播放机/Apple TV/AV 功放链路、Emby 外部播放器、源码输出、Emby/Plex 取舍和 programdata 迁移。
- [反向代理原理与 Nginx 多站点发布：Host、转发头、部署模式与 PHP 容器](./pages/reverse-proxy-principles-and-nginx-multisite.md)：说明 Host/动态 DNS、X-Real-IP/X-Forwarded-For、正反向代理和 Nginx/PHP 多站点容器。
- [Uptime Kuma 与 Bark：应用健康监测、Webhook 推送和通知链路](./pages/uptime-kuma-and-bark-monitoring.md)：说明 Uptime Kuma 监控项、状态码/关键字/认证、通知渠道、Bark Server、客户端 token 和 Webhook 边界。
- [宝塔 Linux 面板：LNMP/LAMP、软件市场、堡垒云控与反向代理入口](./pages/baota-linux-panel.md)：说明 LNMP/LAMP、1Panel 对比、堡垒云控、虚拟组网固定 IP、面板菜单和安全边界。
- [家庭宽带多拨与出口设备选择：链路、分流、上行与公网地址](./pages/home-broadband-multidial-and-egress.md)：说明多出口/多拨、公网 IPv4、上下行、分流策略、建站收益、爱快多拨和出口设备选择。
- [Proxychains：命令行局部代理、虚拟组网入口与代理链](./pages/proxychains-cli-proxy.md)：说明 TCP 局部代理、代理配置、Tailscale/家庭代理、Docker 拉取和 strict/dynamic/random 代理链。
- [MariaDB/MySQL 数据库初始化：新建库、用户、权限与 DBeaver/CLI 边界](./pages/mysql-database-initialization.md)：说明复用数据库、DBeaver/CLI 建库建用户、主机范围、赋权和工具边界。
- [Shlink 长链转短链：前后端分离、GeoIP、数据库与访问统计](./pages/shlink-url-shortener.md)：说明工具比较、MaxMind、后端/前端、数据库驱动、API key、连接和重定向性能边界。
