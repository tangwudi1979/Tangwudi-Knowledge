# LLM Wiki 首次全量摄入盘点与计划

- 生成时间：2026-12-23T08:08:35+08:00
- 任务模式：只读盘点与计划生成；未执行同步写入、知识摄入或 Git 修改
- 同步检查：`scripts/sync-blog-data.sh --check` 退出码 0；`state.json` 为 `COMMITTED`
- 正式输入：`summary-source.json` SHA-256 `d9ac4ea16f3c990e52d112d72bd41c3d6424b29ba7e61bd3cc103f0cb06cbf00`
- 辅助输入：`summary-index.json` SHA-256 `54bac7cadf4b5b788392e5c221a00990bc1dbae4283bc44ea348b34cf48028a7`

## 1. 数据概况

| 指标 | 数量 |
|---|---:|
| `summary-source.json` 文章总数 | 271 |
| `summary-index.json` 摘要记录数 | 264 |
| 有摘要文章 | 264 |
| 无摘要文章 | 7 |
| 排除文章 | 7 |
| 已完成、无需处理 | 5 |
| 需要重新摄入 | 0 |
| 首次摄入 | 259 |
| 状态异常、待检查 | 0 |
| **正式摄入总数（首次 + 重新）** | 259 |

五类互斥且合计等于 271。排除规则优先；已完成文章只有在原文记录哈希、任务记录、对应页面存在性与来源标识、最后记录页面哈希均一致时才归入“已完成、无需处理”。

## 2. 分类明细

### 2.1 排除文章（7）

| Post ID | 正式标题 | URI slug | URL | 分类依据 |
|---|---|---|---|---|
| 12021 | 网站地图 | `map` | `/map/` | URI slug 精确命中排除列表: map |
| 12097 | 关于我 | `me` | `/me/` | URI slug 精确命中排除列表: me |
| 12529 | cloudflare学习地图 | `cloudflaremap` | `/cloudflaremap/` | URI slug 精确命中排除列表: cloudflaremap |
| 12713 | AI学习地图 | `aimap` | `/aimap/` | URI slug 精确命中排除列表: aimap |
| 13541 | 博客知识地图 | `roadmap` | `/roadmap/` | URI slug 精确命中排除列表: roadmap |
| 13797 | 音乐与声音认知专题地图 | `singingmap` | `/singingmap/` | URI slug 精确命中排除列表: singingmap |
| 14764 | WordPress 学习地图 | `wordpressmap` | `/wordpressmap/` | URI slug 精确命中排除列表: wordpressmap |

### 2.2 已完成、无需处理（5）

| Post ID | 正式标题 | 历史任务 | 原文变化 | 对应知识页面核对 |
|---|---|---|---|---|
| 13070 | 构建高效且安全的随机图片API：Cloudflare Worker + R2 + KV 实战指南 | `task-20261222-003` | 无变化（状态/任务/当前记录 SHA-256 一致） | 2/2 页面存在、含 Post ID/标题/URL、哈希与最后任务一致并已进入索引/地图 |
| 13517 | WordPress 也能玩命令行：wp-cli 入门与实战 | `task-20261222-002` | 无变化（状态/任务/当前记录 SHA-256 一致） | 2/2 页面存在、含 Post ID/标题/URL、哈希与最后任务一致并已进入索引/地图 |
| 13710 | 声音的觉醒（一）：身体里的乐器——重新认识唱歌的本质 | `task-20261222-004` | 无变化（状态/任务/当前记录 SHA-256 一致） | 3/3 页面存在、含 Post ID/标题/URL、哈希与最后任务一致并已进入索引/地图 |
| 14844 | WordPress 性能优化：从请求处理到内容交付 | `task-20261222-001` | 无变化（状态/任务/当前记录 SHA-256 一致） | 2/2 页面存在、含 Post ID/标题/URL、哈希与最后任务一致并已进入索引/地图 |
| 14860 | Cloudflare AI Search 实战：从博客知识库搭建到实际应用 | `task-20261222-005` | 无变化（状态/任务/当前记录 SHA-256 一致） | 3/3 页面存在、含 Post ID/标题/URL、哈希与最后任务一致并已进入索引/地图 |

### 2.3 需要重新摄入（0）

无。五篇历史文章的当前原文记录 SHA-256 均与 `ingest-state.json` 和对应任务记录的 `input_record_sha256` 一致，未发现原始正文变化。

### 2.4 首次摄入（259）

| Post ID | 正式标题 | URI slug | 摘要 | 分类依据 |
|---|---|---|---|---|
| 1 | 从 TrinityCore 开始：为什么我会选择搭建一个属于自己的魔兽世界服务器 | `trinitycore1` | 有 | 无历史完成记录且未命中排除列表 |
| 124 | 为什么我选择komga来搭建我的漫画库？ | `skill124` | 有 | 无历史完成记录且未命中排除列表 |
| 139 | 群晖NAS HDD数据硬盘自动休眠 | `nas139` | 有 | 无历史完成记录且未命中排除列表 |
| 165 | macos开机自动加载SMB分享的网络磁盘 | `skill165` | 有 | 无历史完成记录且未命中排除列表 |
| 167 | 使用chevereto给图片增加水印 | `docker167` | 有 | 无历史完成记录且未命中排除列表 |
| 169 | 搭建基于bark server的消息推送服务器 | `docker169` | 有 | 无历史完成记录且未命中排除列表 |
| 180 | Trinitycore系列 魔兽世界Trinitycore 3.3.5(24011)版本搭建傻瓜书 | `trinitycore180` | 有 | 无历史完成记录且未命中排除列表 |
| 192 | 单容器nginx、单容器php(一个版本)之多站点共用 | `docker192` | 有 | 无历史完成记录且未命中排除列表 |
| 222 | 搭建基于shlink的长链转短链工具 | `docker222` | 有 | 无历史完成记录且未命中排除列表 |
| 225 | Trinitycore系列 部署魔兽世界Trinitycore 3.3.5注册网站 | `trinitycore225` | 有 | 无历史完成记录且未命中排除列表 |
| 282 | 解决chevereto部署在反向代理后工作异常的问题 | `docker282` | 有 | 无历史完成记录且未命中排除列表 |
| 289 | 为nextcloud部署onlyoffice容器 | `docker289` | 有 | 无历史完成记录且未命中排除列表 |
| 299 | debian系列 系统常规初始化步骤整理 | `debian299` | 有 | 无历史完成记录且未命中排除列表 |
| 310 | emby系列 高端：快速迁移新旧emby服务器的媒体库数据 | `emby310` | 有 | 无历史完成记录且未命中排除列表 |
| 315 | 手动初始化数据库：新建空库以及给对应用户赋予权限 | `skill315` | 有 | 无历史完成记录且未命中排除列表 |
| 325 | emby系列 为什么我最终选择了emby，而非plex | `emby325` | 有 | 无历史完成记录且未命中排除列表 |
| 331 | 强大的局部代理工具：proxychains(cli) | `skill331` | 有 | 无历史完成记录且未命中排除列表 |
| 347 | debian系列 配置ssh公钥登录 | `debian347` | 有 | 无历史完成记录且未命中排除列表 |
| 350 | Trinitycore系列 3.3.5(24011)版本添加npcbots机器人 | `trinitycore350` | 有 | 无历史完成记录且未命中排除列表 |
| 359 | debian系列 自动开机挂载SMB | `debian359` | 有 | 无历史完成记录且未命中排除列表 |
| 370 | 为什么需要以及如何搭建家庭数据中心？ | `homedatacenter370` | 有 | 无历史完成记录且未命中排除列表 |
| 378 | 家庭数据中心-出口设备如何选择？ | `homedatacenter378` | 有 | 无历史完成记录且未命中排除列表 |
| 388 | 爱快软路由系列 最强多拨软路由：爱快 | `ikuai388` | 有 | 无历史完成记录且未命中排除列表 |
| 400 | 多拨到底能做什么以及如何最大化多拨的收益 | `homedatacenter400` | 有 | 无历史完成记录且未命中排除列表 |
| 410 | debian系列 PVE中的无特权Linux容器挂载SMB共享目录 | `debian410` | 有 | 无历史完成记录且未命中排除列表 |
| 417 | 家庭数据中心-硬件选择篇 | `homedatacenter417` | 有 | 无历史完成记录且未命中排除列表 |
| 429 | 家庭数据中心-软件环境选择篇 | `homedatacenter429` | 有 | 无历史完成记录且未命中排除列表 |
| 436 | 家庭数据中心-运维工具篇 | `homedatacenter436` | 有 | 无历史完成记录且未命中排除列表 |
| 445 | linux面板系列 宝塔面板介绍 | `linuxpanel445` | 有 | 无历史完成记录且未命中排除列表 |
| 452 | 搭建基于uptime和bark的应用实时健康监测及报警系统 | `docker452` | 有 | 无历史完成记录且未命中排除列表 |
| 464 | 家庭数据中心-应用发布之反向代理篇（上） | `homedatacenter464` | 有 | 无历史完成记录且未命中排除列表 |
| 488 | 家庭数据中心-应用发布之反向代理篇（下） | `homedatacenter488` | 有 | 无历史完成记录且未命中排除列表 |
| 499 | 家庭数据中心-内部应用访问流程及知识点梳理 | `homedatacenter499` | 有 | 无历史完成记录且未命中排除列表 |
| 546 | emby系列 搭建高清播放机+emby的完美播放解决方案 | `emby546` | 有 | 无历史完成记录且未命中排除列表 |
| 571 | 我的家庭拓扑结构之变迁 | `homedatacenter571` | 有 | 无历史完成记录且未命中排除列表 |
| 577 | 浅谈三种虚拟技术：Virtual Machine、LXC、docker | `homedatacenter577` | 有 | 无历史完成记录且未命中排除列表 |
| 602 | 浅谈如何选择最适合你的NAS | `nas602` | 有 | 无历史完成记录且未命中排除列表 |
| 632 | 搭建基于minio的私人COS平台 | `docker632` | 有 | 无历史完成记录且未命中排除列表 |
| 708 | 使用”All-in-One Video Gallery”插件搭建基于wordpress+minio的简易视频画廊 | `docker708` | 有 | 无历史完成记录且未命中排除列表 |
| 743 | 搭建tailscale DERP server(中继服务器)之傻瓜书 | `skill743` | 有 | 无历史完成记录且未命中排除列表 |
| 774 | debian系列 设置命令或脚本开机启动的3种常见方式 | `debian774` | 有 | 无历史完成记录且未命中排除列表 |
| 792 | 搭建家庭数据中心所涉及到的关键应用介绍 | `homedatacenter792` | 有 | 无历史完成记录且未命中排除列表 |
| 841 | 搭建基于next-terminal的开源堡垒机 | `docker841` | 有 | 无历史完成记录且未命中排除列表 |
| 936 | 虚拟组网技术的运用 | `homedatacenter936` | 有 | 无历史完成记录且未命中排除列表 |
| 970 | 搭建基于poste.io的邮件服务器 | `docker970` | 有 | 无历史完成记录且未命中排除列表 |
| 1050 | 搭建基于bind9的DNS服务器 | `docker1050` | 有 | 无历史完成记录且未命中排除列表 |
| 1071 | 搭建基于umami的网站流量监测系统 | `docker1071` | 有 | 无历史完成记录且未命中排除列表 |
| 1086 | linux面板系列 配置反向代理并使用非443端口进行发布 | `linuxpanel1086` | 有 | 无历史完成记录且未命中排除列表 |
| 1282 | 搭建基于portainer的图形化docker管理界面 | `docker1282` | 有 | 无历史完成记录且未命中排除列表 |
| 1288 | 爱快软路由系列 实现电信IPTV全媒体播放 | `ikuai1288` | 有 | 无历史完成记录且未命中排除列表 |
| 1328 | 搭建基于peertube的私人视频分享平台(上) | `docker1328` | 有 | 无历史完成记录且未命中排除列表 |
| 1732 | 搭建基于peertube的私人视频分享平台(下) | `docker1732` | 有 | 无历史完成记录且未命中排除列表 |
| 1972 | linux面板系列 使用宝塔面板(nginx)配置peertube(HLS)反向代理 | `linuxpanel1972` | 有 | 无历史完成记录且未命中排除列表 |
| 2133 | 使用LXC基于Turnkey-gameserver架设我的世界(Minecraft)基岩版服务器 | `docker2133` | 有 | 无历史完成记录且未命中排除列表 |
| 2650 | 使用docker基于emulatorjs部署web端怀旧游戏模拟器 | `docker2650` | 有 | 无历史完成记录且未命中排除列表 |
| 2775 | emulatorjs模拟器实现按键配置同步 | `entertainment2775` | 有 | 无历史完成记录且未命中排除列表 |
| 3408 | 使用docker搭建基于浏览器的DOS怀旧游戏库 | `docker3408` | 有 | 无历史完成记录且未命中排除列表 |
| 3911 | 通过国内备案云主机白嫖cloudflare实现国外快速访问国内站点 | `skill3911` | 有 | 无历史完成记录且未命中排除列表 |
| 5518 | linux面板系列 基于宝塔面板以源码方式部署V免签 | `linuxpanel5518` | 有 | 无历史完成记录且未命中排除列表 |
| 5601 | Trinitycore系列 3.3.5版本npcbot常用命令 | `entertainment5601` | 有 | 无历史完成记录且未命中排除列表 |
| 5849 | 使用docker基于pingvin-share部署轻量级文件共享平台 | `docker5849` | 有 | 无历史完成记录且未命中排除列表 |
| 6071 | 使用IPTVnator搭建基于web的IPTV在线播放平台 | `docker6071` | 有 | 无历史完成记录且未命中排除列表 |
| 6526 | 使用docker基于Heimdall搭建自己的专属导航页 | `docker6526` | 有 | 无历史完成记录且未命中排除列表 |
| 6719 | 通过tunnel技术，让无公网IP的家庭宽带也能白嫖cloudflare实现快速建站(推荐) | `skill6719` | 有 | 无历史完成记录且未命中排除列表 |
| 7137 | linux面板系列 使用宝塔linux面板搭建供公众访问的导航页 | `linuxpanel7137` | 有 | 无历史完成记录且未命中排除列表 |
| 7416 | 通过cloudflare的Origin Rules解决建站有公网IP却没有合法的80、443端口的问题 | `skill7416` | 有 | 无历史完成记录且未命中排除列表 |
| 7628 | 使用docker基于chevereto搭建属于自己的图床 | `docker7628` | 有 | 无历史完成记录且未命中排除列表 |
| 7812 | 使用docker基于bitwarden搭建自己的密码管理系统 | `docker7812` | 有 | 无历史完成记录且未命中排除列表 |
| 8423 | 使用docker基于wordpress架设博客从站点并实现主从站点配置定期备份 | `docker8423` | 有 | 无历史完成记录且未命中排除列表 |
| 8569 | chevereto+PicGo+Obsidian实现高效的图床图片上传及图片url获取 | `skill8569` | 有 | 无历史完成记录且未命中排除列表 |
| 8875 | 使用docker基于NPM搭建自己的反向代理 | `docker8875` | 有 | 无历史完成记录且未命中排除列表 |
| 9156 | 使用docker基于cryptgeon搭建自己的阅后即焚应用 | `docker9156` | 有 | 无历史完成记录且未命中排除列表 |
| 9943 | docker系列 使用docker基于ADguard home搭建自己的无广告、无污染且支持DOH(DOT)的DNS服务器 | `docker9943` | 有 | 无历史完成记录且未命中排除列表 |
| 10142 | 使用docker基于IT-Tools搭建自己的在线工具箱 | `docker10142` | 有 | 无历史完成记录且未命中排除列表 |
| 11092 | 使用docker基于go-file搭建支持用户认证的轻量级文件分享系统 | `docker11092` | 有 | 无历史完成记录且未命中排除列表 |
| 11257 | 跨设备文本和文件传输方案推荐 | `skill11257` | 有 | 无历史完成记录且未命中排除列表 |
| 11365 | 爱快软路由系列 爱快IPv6功能配置教程 | `ikuai11365` | 有 | 无历史完成记录且未命中排除列表 |
| 11472 | SSL证书一站式管理工具OHTTPS使用教程 | `homedatacenter11472` | 有 | 无历史完成记录且未命中排除列表 |
| 11503 | 有公网IP的家庭宽带建站注意事项 | `homedatacenter11503` | 有 | 无历史完成记录且未命中排除列表 |
| 11562 | 使用cloudflare打造使用你自己域名后缀的邮箱小号 | `homedatacenter11562` | 有 | 无历史完成记录且未命中排除列表 |
| 11617 | 合理利用cloudflare WARP来提高自己访问网站的速度(桌面版) | `homedatacenter11617` | 有 | 无历史完成记录且未命中排除列表 |
| 11772 | 家庭数据中心IPv4/IPv6双栈网络架构及应用访问流程优化 | `homedatacenter11772` | 有 | 无历史完成记录且未命中排除列表 |
| 11796 | 使用gost搭建自己的代理服务器及转发代理链 | `homedatacenter11796` | 有 | 无历史完成记录且未命中排除列表 |
| 11807 | 使用proxifier让不支持而又需要使用代理的应用走代理(桌面版) | `homedatacenter11807` | 有 | 无历史完成记录且未命中排除列表 |
| 11813 | wordpress支持多域名访问功能简易设置教程 | `skill11813` | 有 | 无历史完成记录且未命中排除列表 |
| 11822 | 使用docker基于coturn搭建自己的stun/turn服务器 | `docker11822` | 有 | 无历史完成记录且未命中排除列表 |
| 11827 | 使用docker基于nextcloud搭建自己的个人网盘 | `docker11827` | 有 | 无历史完成记录且未命中排除列表 |
| 11853 | OpenWrt软路由系列 PVE部署OpenWrt(23.05.2)详细教程 | `ikuai11853` | 有 | 无历史完成记录且未命中排除列表 |
| 11855 | OpenWrt软路由系列 必装软件3剑客：openclash+sftpserver+tailscale安装教程 | `ikuai11855` | 有 | 无历史完成记录且未命中排除列表 |
| 11859 | 软路由系列 爱快+openwrt最佳部署方案探讨(再见吧，旁路由) | `ikuai11859` | 有 | 无历史完成记录且未命中排除列表 |
| 11873 | OpenWrt软路由系列 docker版openwrt最佳使用方式探讨 | `ikuai11873` | 有 | 无历史完成记录且未命中排除列表 |
| 11882 | 使用docker基于lucky搭建简版公网IPv6访问入向网关 | `docker11882` | 有 | 无历史完成记录且未命中排除列表 |
| 11890 | 家庭宽带IPv6公网地址入向访问解决方案探讨 | `homedatacenter11890` | 有 | 无历史完成记录且未命中排除列表 |
| 11900 | 使用PVE基于Home Assistant OS打造自己的智能设备管理平台 | `skill11900` | 有 | 无历史完成记录且未命中排除列表 |
| 11904 | 使用docker基于nginxWebUI搭建图形化的nginx | `docker11904` | 有 | 无历史完成记录且未命中排除列表 |
| 11910 | 通过wgcloud部署自己的运维监控系统(上)：搭建篇 | `homedatacenter11910` | 有 | 无历史完成记录且未命中排除列表 |
| 11916 | 云主机上部署cloudflare warp来提高网络访问速度(Linux cli版) | `homedatacenter11916` | 有 | 无历史完成记录且未命中排除列表 |
| 11939 | 使用docker基于syncthing实现多点文件夹同步之详细教程 | `docker11939` | 有 | 无历史完成记录且未命中排除列表 |
| 11952 | 通过wgcloud部署自己的运维监控系统(下)：功能篇 | `homedatacenter11952` | 有 | 无历史完成记录且未命中排除列表 |
| 11955 | PVE 7.4升级8.1的时候”pve-apt-hook”报错导致升级失败问题的解决 | `skill11955` | 有 | 无历史完成记录且未命中排除列表 |
| 11968 | Trinitycore系列 修改npcbot机器人的名字为中文名的图文教程 | `entertainment11968` | 有 | 无历史完成记录且未命中排除列表 |
| 12030 | 从我的博客诞生始末观当下个人博客存在的意义 | `homedatacenter12030` | 有 | 无历史完成记录且未命中排除列表 |
| 12037 | 惨遭破处！记博客第一次被DDOS攻击 | `homedatacenter12037` | 有 | 无历史完成记录且未命中排除列表 |
| 12054 | 使用github+cloudflare pages为www导航页搭建新家 | `homedatacenter12054` | 有 | 无历史完成记录且未命中排除列表 |
| 12100 | 采用腾讯云COS+CDN实现高性价比的静态页面托管(需备案域名) | `homedatacenter12100` | 有 | 无历史完成记录且未命中排除列表 |
| 12110 | 从技术的角度分析工信部备案系统的实现原理 | `skill12110` | 有 | 无历史完成记录且未命中排除列表 |
| 12120 | 二次攻击！新形势下内部博客访问流程的优化 | `homedatacenter12120` | 有 | 无历史完成记录且未命中排除列表 |
| 12126 | 压力测试成功完成！感谢兄弟的帮忙，已经可以了！ | `homedatacenter12126` | 有 | 无历史完成记录且未命中排除列表 |
| 12145 | 使用hexo搭建静态博客并部署到到cloudflare pages | `homedatacenter12145` | 有 | 无历史完成记录且未命中排除列表 |
| 12153 | chevereto图床多节点定时自动同步教程 | `homedatacenter12153` | 有 | 无历史完成记录且未命中排除列表 |
| 12163 | 使用rclone和cloudflare R2打造chevereto的异地容灾图床 | `homedatacenter12163` | 有 | 无历史完成记录且未命中排除列表 |
| 12174 | wordpress多节点”半自动”、”近乎”实时同步方案 | `homedatacenter12174` | 有 | 无历史完成记录且未命中排除列表 |
| 12188 | 活用cloudflare tunnel实现wordpress主站点故障时灾备站点自动接管 | `homedatacenter12188` | 有 | 无历史完成记录且未命中排除列表 |
| 12198 | 从这次家里被断网谈当下个人博客建站的可选方式 | `homedatacenter12198` | 有 | 无历史完成记录且未命中排除列表 |
| 12211 | wordpress启用多站点模式并进行老站点到新站点的数据迁移 | `homedatacenter12211` | 有 | 无历史完成记录且未命中排除列表 |
| 12219 | 配置代理解决docker pull命令无法拉取镜像的问题 | `skill12219` | 有 | 无历史完成记录且未命中排除列表 |
| 12230 | umami(2.11.3)详细搭建教程 | `homedatacenter12230` | 有 | 无历史完成记录且未命中排除列表 |
| 12243 | 使用cloudflare+resend+gmail打造免费的个人级企业邮箱 | `homedatacenter12243` | 有 | 无历史完成记录且未命中排除列表 |
| 12252 | 独立个人博客搭建及避坑指南 | `homedatacenter12252` | 有 | 无历史完成记录且未命中排除列表 |
| 12258 | 使用Amazon SES代发邮件之详细教程 | `homedatacenter12258` | 有 | 无历史完成记录且未命中排除列表 |
| 12266 | 谈谈Safari浏览器中的”欺骗性网站警告”功能 | `skill12266` | 有 | 无历史完成记录且未命中排除列表 |
| 12280 | 由Ajax跨域问题开始的对当下Web开发核心基础概念的梳理(非程序员视角) | `homedatacenter12280` | 有 | 无历史完成记录且未命中排除列表 |
| 12289 | 适用于家庭环境的威联通(QNAP)可扩展且兼顾高性价比存储方案 | `homedatacenter12289` | 有 | 无历史完成记录且未命中排除列表 |
| 12297 | emby系列 emby进阶功能不完全指南 | `emby12297` | 有 | 无历史完成记录且未命中排除列表 |
| 12303 | cloudflare教程(一) CF相关介绍及其对个人站长的助益 | `homedatacenter12303` | 有 | 无历史完成记录且未命中排除列表 |
| 12311 | wordpress遭遇”此站点遇到了致命错误”问题的处理方式 | `skill12311` | 有 | 无历史完成记录且未命中排除列表 |
| 12320 | cloudflare教程(二) CF整体方案流量序列中各技术节点功能简介 | `homedatacenter12320` | 有 | 无历史完成记录且未命中排除列表 |
| 12329 | cloudflare教程(三) 如何进入CF的边缘网络及如何选择适合的回源方式 | `homedatacenter12329` | 有 | 无历史完成记录且未命中排除列表 |
| 12336 | cloudflare教程(四) CF WAF功能介绍及详细配置教程 | `homedatacenter12336` | 有 | 无历史完成记录且未命中排除列表 |
| 12344 | cloudflare教程(五) DDoS攻击介绍及CF DDoS防护配置教程 | `homedatacenter12344` | 有 | 无历史完成记录且未命中排除列表 |
| 12361 | cloudflare教程(六) CF Cache Rules(缓存规则)功能介绍及详细配置教程 | `homedatacenter12361` | 有 | 无历史完成记录且未命中排除列表 |
| 12413 | WordPress站点实现多语言自动翻译及多语言SEO最佳实践(GTranslate及TranslatePress) | `homedatacenter12413` | 有 | 无历史完成记录且未命中排除列表 |
| 12422 | cloudflare教程(七) CF worker功能介绍及基于worker实现”乞丐版APO for WordPress”功能加速网站访问的实操、验证及相关技术原理研究 | `homedatacenter12422` | 有 | 无历史完成记录且未命中排除列表 |
| 12452 | cloudflare教程(八) CF R2功能介绍及基于R2搭建图床的详细教程 | `homedatacenter12452` | 有 | 无历史完成记录且未命中排除列表 |
| 12466 | WordPress 上传文件大小超过php.ini限制问题的解决方案汇总 | `skill12466` | 有 | 无历史完成记录且未命中排除列表 |
| 12490 | WordPress极速搭建个人博客之零基础新人直升大礼包 | `homedatacenter12490` | 有 | 无历史完成记录且未命中排除列表 |
| 12507 | cloudflare教程(九) Zero Trust常用功能介绍及多场景使用教程 | `homedatacenter12507` | 有 | 无历史完成记录且未命中排除列表 |
| 12522 | cloudflare教程(十)最终章 重定向功能介绍及多场景配置教程 | `homedatacenter12522` | 有 | 无历史完成记录且未命中排除列表 |
| 12540 | 从零开始搭建个人博客之完整攻略(最低成本) | `homedatacenter12540` | 有 | 无历史完成记录且未命中排除列表 |
| 12554 | 从Cloudflare CDN实现网站加速访问的”核心理念与实践”谈大家耳熟能详的”自选IP”、”优选IP”、”优选域名” | `homedatacenter12554` | 有 | 无历史完成记录且未命中排除列表 |
| 12586 | 基于开源大语言模型UI框架:Lobechat的详细部署教程 | `docker12586` | 有 | 无历史完成记录且未命中排除列表 |
| 12613 | 新协议”MASQUE”震撼来袭，WARP”暂时”满血复活！ | `homedatacenter12613` | 有 | 无历史完成记录且未命中排除列表 |
| 12627 | 告别”SSL证书即将过期”的烦恼：acme.sh原理介绍及详细使用教程 | `homedatacenter12627` | 有 | 无历史完成记录且未命中排除列表 |
| 12665 | WordPress聊天机器人插件”AI Engine”的功能探索及内置工具的研究 | `homedatacenter12665` | 有 | 无历史完成记录且未命中排除列表 |
| 12677 | 开启AI之旅：本地大语言模型UI与大语言模型API供应商的入门详解 | `homedatacenter12677` | 有 | 无历史完成记录且未命中排除列表 |
| 12690 | debian系列 释放你的磁盘空间：Linux存储空间清理与优化指南 | `debian12690` | 有 | 无历史完成记录且未命中排除列表 |
| 12697 | 解锁Lobechat的全部潜能：从设置到实战的完整攻略 | `homedatacenter12697` | 有 | 无历史完成记录且未命中排除列表 |
| 12702 | 打造私有AI：基于Ollama在本地搭建开源大语言模型的详细教程 | `homedatacenter12702` | 有 | 无历史完成记录且未命中排除列表 |
| 12718 | AI多模态的模型梳理：从文字生成图像、视频等到chatgpt-web-midjourney-proxy实操 | `homedatacenter12718` | 有 | 无历史完成记录且未命中排除列表 |
| 12726 | 在 Mac mini(M4 Pro)上部署 Llama 3.2：通过 Ollama 实现高效运行与跨域访问优化全攻略 | `homedatacenter12726` | 有 | 无历史完成记录且未命中排除列表 |
| 12759 | Policr Mini实战：构建安全高效的Telegram群验证系统 | `homedatacenter12759` | 有 | 无历史完成记录且未命中排除列表 |
| 12771 | 破解WordPress AJAX的防护难题：利用Cloudflare Tunnel实现网站正常访问与攻击流量的”分流”防护 | `homedatacenter12771` | 有 | 无历史完成记录且未命中排除列表 |
| 12788 | Mac上免费的入门级本地AI图像生成工具(上篇)：Diffusion Bee设置参数详解与实操演示 | `homedatacenter12788` | 有 | 无历史完成记录且未命中排除列表 |
| 12799 | 一个”馒头”引发的血案:记因为升级tailscale而引发的这几天博客访问异常的现象 | `homedatacenter12799` | 有 | 无历史完成记录且未命中排除列表 |
| 12805 | Mac上免费的入门级本地AI图像生成工具(下篇)：Draw Things安装及使用教程 | `homedatacenter12805` | 有 | 无历史完成记录且未命中排除列表 |
| 12829 | Cloudflare Tunnel建站的潜在隐患:非标准端口及对SEO的影响 | `homedatacenter12829` | 有 | 无历史完成记录且未命中排除列表 |
| 12840 | 2024.12.25攻击简报：目前最大规模DDoS攻击记录 | `homedatacenter12840` | 有 | 无历史完成记录且未命中排除列表 |
| 12865 | Rank Math SEO 设置与优化：从安装到常用功能模块介绍 | `homedatacenter12865` | 有 | 无历史完成记录且未命中排除列表 |
| 12880 | Traefik文件动态配置实战：本地网络负载均衡的高效实现 | `docker12880` | 有 | 无历史完成记录且未命中排除列表 |
| 12902 | 揭秘WordPress加速的”障眼法”：Instant.page 的极简优化之道 | `homedatacenter12902` | 有 | 无历史完成记录且未命中排除列表 |
| 12925 | 从 QUIC 到 HTTP2：打造更隐秘与稳定的Cloudflare Tunnel方案 | `homedatacenter12925` | 有 | 无历史完成记录且未命中排除列表 |
| 12964 | HAProxy 实战教程：多场景部署与常用功能配置解析 | `homedatacenter12964` | 有 | 无历史完成记录且未命中排除列表 |
| 13054 | Roxy-WI部署与 HAProxy 实战：图形化管理的全新体验 | `homedatacenter13054` | 有 | 无历史完成记录且未命中排除列表 |
| 13092 | 优化网站加载速度：通过 Cloudflare Zaraz 实现第三方脚本的云端加载及管理 | `homedatacenter13092` | 有 | 无历史完成记录且未命中排除列表 |
| 13116 | Cloudflare Pro 深度体验：从 Free 到 Pro，到底值不值得升级？ | `homedatacenter13116` | 有 | 无历史完成记录且未命中排除列表 |
| 13164 | Cloudflare APO 缓存失效解析：Cf-Cache-Status BYPASS 的原因与解决方案 | `homedatacenter13164` | 有 | 无历史完成记录且未命中排除列表 |
| 13181 | Cloudflare Worker + KV：打造 WordPress 云端文章阅读统计 | `homedatacenter13181` | 有 | 无历史完成记录且未命中排除列表 |
| 13204 | WordPress 图标字体优化：本地托管 FontAwesome，告别 API 限制 | `homedatacenter13204` | 有 | 无历史完成记录且未命中排除列表 |
| 13215 | “API Shield” 深度解析：构建更安全的 Cloudflare API 防护体系 | `homedatacenter13215` | 有 | 无历史完成记录且未命中排除列表 |
| 13224 | 通过 Cloudflare 实现精准缓存清除：Cache-Tag 与前缀方式实战 | `homedatacenter13224` | 有 | 无历史完成记录且未命中排除列表 |
| 13256 | Cloudflare 监控告警组合实战：运行状况检查 + 事件警报带来的轻量化运维体验 | `homedatacenter13256` | 有 | 无历史完成记录且未命中排除列表 |
| 13292 | 使用Sassy Social Share插件为WordPress添加社交分享按钮 | `homedatacenter13292` | 有 | 无历史完成记录且未命中排除列表 |
| 13305 | 基于 HTTP 代理的轻量旁路网关搭建：redsocks2 + iptables 实战指南 | `homedatacenter13305` | 有 | 无历史完成记录且未命中排除列表 |
| 13334 | 我的博客安全性评估(上)：测试工具准备篇之Kali Linux安装及初始化 | `homedatacenter13334` | 有 | 无历史完成记录且未命中排除列表 |
| 13360 | 博客架构的第二次重构：VPS搬家引发的服务迁移与双活容灾实践 | `homedatacenter13360` | 有 | 无历史完成记录且未命中排除列表 |
| 13376 | dnscrypt-proxy(v2.1.8) 多场景配置指南：从上游部署到下游集成 | `homedatacenter13376` | 有 | 无历史完成记录且未命中排除列表 |
| 13384 | 自建”非直连”科学节点的架构与原理：sing-box 与 Cloudflare 的组合实践 | `homedatacenter13384` | 有 | 无历史完成记录且未命中排除列表 |
| 13400 | 数据变更感知到自动导出：构建 WordPress 双活同步自动化运维的最后一跳(已废弃) | `homedatacenter13400` | 有 | 无历史完成记录且未命中排除列表 |
| 13412 | 从 dnsmasq 到 smartdns：打造一个靠谱的家庭 DNS 国内外查询分流系统 | `homedatacenter13412` | 有 | 无历史完成记录且未命中排除列表 |
| 13421 | WordPress网站通过Simply Static插件实现站点静态化 | `homedatacenter13421` | 有 | 无历史完成记录且未命中排除列表 |
| 13434 | 用 Cloudflare Worker 解决 WordPress 多活架构中的评论同步难题 | `homedatacenter13434` | 有 | 无历史完成记录且未命中排除列表 |
| 13447 | 用 X-WRT 改造退役小主机：主路由的另类选择 | `homedatacenter13447` | 有 | 无历史完成记录且未命中排除列表 |
| 13463 | 友善 NanoPi 系列软路由选型与刷机：R2S Plus + FriendlyWrt 实战 | `homedatacenter13463` | 有 | 无历史完成记录且未命中排除列表 |
| 13475 | 用 rsync 优雅解决跨国 VPS 文件同步的顽疾 | `homedatacenter13475` | 有 | 无历史完成记录且未命中排除列表 |
| 13504 | WordPress多活架构(简版)在个人博客中的落地方案 | `homedatacenter13504` | 有 | 无历史完成记录且未命中排除列表 |
| 13534 | WordPress 健康检查接口优化：使用 204 响应打造探活插件 | `homedatacenter13534` | 有 | 无历史完成记录且未命中排除列表 |
| 13549 | Stripe 收款指南：国内用户如何注册、激活并绑定有效提现账户 | `skill13549` | 有 | 无历史完成记录且未命中排除列表 |
| 13555 | 国际认可度极高的 ChatGPT API 中转方案：OpenRouter 全面解析 + 国内支付指南 | `homedatacenter13555` | 有 | 无历史完成记录且未命中排除列表 |
| 13567 | 最便捷的 AI App 前端：Chatbox 全面介绍 + 使用指南 | `homedatacenter13567` | 有 | 无历史完成记录且未命中排除列表 |
| 13578 | 从零理解 RAG(一)：原理与完整流程解析 | `homedatacenter13578` | 有 | 无历史完成记录且未命中排除列表 |
| 13590 | 使用Ollama自建嵌入模型 + Chatbox 知识库实战 | `homedatacenter13590` | 有 | 无历史完成记录且未命中排除列表 |
| 13602 | 让 Cloudflare 与 WordPress 缓存联动：Super Page Cache 插件实战指南 | `homedatacenter13602` | 有 | 无历史完成记录且未命中排除列表 |
| 13618 | AI时代个人博客的价值重构（一）：成为可信知识锚点 | `homedatacenter13618` | 有 | 无历史完成记录且未命中排除列表 |
| 13630 | AI 语义空间探索（一）：向量——AI 世界里的通用语言 | `homedatacenter13630` | 有 | 无历史完成记录且未命中排除列表 |
| 13652 | Obsidian 图片自动上传：PicGo-Core 对接 Chevereto 图床实战 | `skill13652` | 有 | 无历史完成记录且未命中排除列表 |
| 13659 | 耳熟能详的老歌，为何比流行新歌更耐听？ | `innerlight13659` | 有 | 无历史完成记录且未命中排除列表 |
| 13669 | 行于日常系列 骑行配件经验谈：从折腾到稳定的过程 | `lifeway13669` | 有 | 无历史完成记录且未命中排除列表 |
| 13677 | emby系列 TinyMediaManager 实战指南：从媒体刮削到多版本检测的完整体验 | `emby13677` | 有 | 无历史完成记录且未命中排除列表 |
| 13693 | 算牌之外：电影《决胜 21 点》里的概率思维 | `skill13693` | 有 | 无历史完成记录且未命中排除列表 |
| 13700 | WordPress 内网 IP 回复评论导致访客无法回复：一场“半成品”的修复折腾记 | `skill13700` | 有 | 无历史完成记录且未命中排除列表 |
| 13704 | 佛教理论系统梳理（一）：从兴趣到理性理解佛教 | `innerlight13704` | 有 | 无历史完成记录且未命中排除列表 |
| 13725 | 佛教理论系统梳理（二）：觉醒之树——佛教理论的生长脉络：缘起、五蕴与因果 | `innerlight13725` | 有 | 无历史完成记录且未命中排除列表 |
| 13746 | 为什么我从自建 Umami 迁移到 Umami Cloud？ ——兼谈自部署和托管服务的取舍 | `homedatacenter13746` | 有 | 无历史完成记录且未命中排除列表 |
| 13751 | 声音的觉醒（二）：被误解的声音——高音的错觉与低音的幻觉 | `innerlight13751` | 有 | 无历史完成记录且未命中排除列表 |
| 13762 | 为什么 WordPress 在入门级 VPS 上更容易出现”建立数据库连接时出错”？从数据库到架构的系统性分析 | `homedatacenter13762` | 有 | 无历史完成记录且未命中排除列表 |
| 13767 | 声音的觉醒（三）：”高位置”的误区与科学解读 | `innerlight13767` | 有 | 无历史完成记录且未命中排除列表 |
| 13773 | 声音的觉醒（四）：科班声乐体系与普通人自学唱歌的天然断层——语言、方式与结构的差异 | `innerlight13773` | 有 | 无历史完成记录且未命中排除列表 |
| 13781 | 声音的觉醒（五）：原 key 迷思——为什么有时候“不按原 key 唱”，反而更能唱出你自己的声音 | `innerlight13781` | 有 | 无历史完成记录且未命中排除列表 |
| 13789 | 博客架构的第三次优化：WordPress双活节点调整与数据库导入注意事项 | `homedatacenter13789` | 有 | 无历史完成记录且未命中排除列表 |
| 13800 | 一首歌为什么好听：三维理论解析唱歌的秘密 | `innerlight13800` | 有 | 无历史完成记录且未命中排除列表 |
| 14017 | 声音的觉醒 · 基础篇（一）：音高结构与听觉稳定性 | `innerlight14017` | 有 | 无历史完成记录且未命中排除列表 |
| 14026 | 声音的觉醒 · 基础篇（二）：从音名到简谱 | `innerlight14026` | 有 | 无历史完成记录且未命中排除列表 |
| 14037 | 理解 iptables：你真正需要掌握的不是规则，而是数据包的流向 | `skill14037` | 有 | 无历史完成记录且未命中排除列表 |
| 14048 | 声音的觉醒（六）：如何判断自己属于低音、中音还是高音？ | `innerlight14048` | 有 | 无历史完成记录且未命中排除列表 |
| 14059 | WordPress 邮件机制探索：一次自嗨实验 | `skill14059` | 有 | 无历史完成记录且未命中排除列表 |
| 14070 | Telegram 新设备登录提示 SMS fee？一次不依赖短信验证码的 Passkey 登录实践 | `skill14070` | 有 | 无历史完成记录且未命中排除列表 |
| 14083 | 当白名单成为常态：个人跨境访问的趋势与可持续性分析 | `homedatacenter14083` | 有 | 无历史完成记录且未命中排除列表 |
| 14092 | 声音的觉醒 · 基础篇（三）：音程结构的可视化与历史约定 | `innerlight14092` | 有 | 无历史完成记录且未命中排除列表 |
| 14105 | 电击不是为了“重启心脏”：关于除颤器与起搏器的真相 | `skill14105` | 有 | 无历史完成记录且未命中排除列表 |
| 14111 | 从零理解 RAG(二)：在 Mac mini 上跑本地 RAG demo——最小架构实战指南 | `homedatacenter14111` | 有 | 无历史完成记录且未命中排除列表 |
| 14126 | 让 Embedding 成为基础设施：在 PVE + LXC 中部署独立嵌入服务 | `homedatacenter14126` | 有 | 无历史完成记录且未命中排除列表 |
| 14136 | 从局部到整体：站在”系统”视角看世界 | `cognition14136` | 有 | 无历史完成记录且未命中排除列表 |
| 14147 | 文化视角看世界（一）：拉马努金与一个错位的时代——直觉型天才与现代文明的失配 | `cognition14147` | 有 | 无历史完成记录且未命中排除列表 |
| 14154 | 为什么 Bing 的 favicon 看起来像“玄学”？一次从现象到机制的拆解 | `skill14154` | 有 | 无历史完成记录且未命中排除列表 |
| 14164 | Web的形态演化（一）：从页面到内容——WordPress改变了什么？ | `cognition14164` | 有 | 无历史完成记录且未命中排除列表 |
| 14183 | 文化视角看世界（二）：从“首尔之春”看韩国民主化——两次中断与一次突破 | `cognition14183` | 有 | 无历史完成记录且未命中排除列表 |
| 14191 | 为博客构建“轻量级知识索引”（一）：从内容到结构——低成本的博客脉络演化思路 | `cognition14191` | 有 | 无历史完成记录且未命中排除列表 |
| 14204 | 魔兽世界-熊猫人之谜：从体验到理解的一段阶段性旅程 | `entertainment14204` | 有 | 无历史完成记录且未命中排除列表 |
| 14228 | 为博客构建“轻量级知识索引”（二）：结构设计与构建流程 | `homedatacenter14228` | 有 | 无历史完成记录且未命中排除列表 |
| 14244 | 为博客构建“轻量级知识索引”（三）：JSON 结构与生成脚本的实现 | `homedatacenter14244` | 有 | 无历史完成记录且未命中排除列表 |
| 14257 | 为博客构建“轻量级知识索引”（四）：基于预计算语义索引的 WordPress 轻量推荐系统设计与实现 | `homedatacenter14257` | 有 | 无历史完成记录且未命中排除列表 |
| 14289 | AI与认知（一）：AI时代的创作重构——从信息处理到认知协作 | `cognition14289` | 有 | 无历史完成记录且未命中排除列表 |
| 14310 | 基于 Cloudflare 的 Emby 影视展示站改造：从公网发布到访问体验优化 | `homedatacenter14310` | 有 | 无历史完成记录且未命中排除列表 |
| 14334 | 为博客构建“轻量级知识索引”（五）：系列文章导航与阅读路径设计 | `homedatacenter14334` | 有 | 无历史完成记录且未命中排除列表 |
| 14419 | 为博客构建“轻量级知识索引”（六）：猜你所想——embedding的真正引入 | `homedatacenter14419` | 有 | 无历史完成记录且未命中排除列表 |
| 14445 | 为博客构建“轻量级知识索引”（七）：AI摘要与可编辑语义层设计 | `homedatacenter14445` | 有 | 无历史完成记录且未命中排除列表 |
| 14464 | 为博客构建“轻量级知识索引”（八）：右侧菜单——语义空间与分类体系的统一组织机制 | `homedatacenter14464` | 有 | 无历史完成记录且未命中排除列表 |
| 14554 | AI 语义空间探索（二）：从一个词到一篇文章——语义向量是如何生成的 | `homedatacenter14554` | 有 | 无历史完成记录且未命中排除列表 |
| 14585 | Web的形态演化（二）：页面生成的迁移与分配 | `cognition14585` | 有 | 无历史完成记录且未命中排除列表 |
| 14601 | AI 语义空间探索（三）：AI 如何判断两个向量是否相似？ | `homedatacenter14601` | 有 | 无历史完成记录且未命中排除列表 |
| 14616 | 为博客构建“轻量级知识索引”（九）：基于系列数据的全站内容导航 | `homedatacenter14616` | 有 | 无历史完成记录且未命中排除列表 |
| 14627 | 个人知识工程（一）：从文章索引到知识结构——一次 AI 协作探索个人知识体系的实践 | `homedatacenter14627` | 有 | 无历史完成记录且未命中排除列表 |
| 14641 | WordPress 7.0.3 升级后联网请求失败：一次 SSRF 防护与 Fake-IP 冲突的排查 | `homedatacenter14641` | 有 | 无历史完成记录且未命中排除列表 |
| 14651 | AI Agent 时代，Cloudflare Precursor 正在重新定义 Bot 防护 | `homedatacenter14651` | 有 | 无历史完成记录且未命中排除列表 |
| 14664 | 个人知识工程（二）：从认知结构到知识工程——为什么知识需要被结构化？ | `homedatacenter14664` | 有 | 无历史完成记录且未命中排除列表 |
| 14690 | AI时代个人博客的价值重构（二）：从内容记录到数字人格——如何让 AI 理解“我是谁” | `cognition14690` | 有 | 无历史完成记录且未命中排除列表 |
| 14702 | AI与认知（二）：AI语言能力——从表象到机制 | `cognition14702` | 有 | 无历史完成记录且未命中排除列表 |
| 14713 | 文化视角看世界（三）：从日本动漫的演化看社会与文化的变迁 | `cognition14713` | 有 | 无历史完成记录且未命中排除列表 |
| 14722 | AI时代观察（一）：通才，不再只是天才的特权 | `cognition14722` | 有 | 无历史完成记录且未命中排除列表 |
| 14729 | 从知识获取到能力调用：MCP 如何改变 AI 应用架构 | `homedatacenter14729` | 有 | 无历史完成记录且未命中排除列表 |
| 14747 | 人类如何理解他人：从行为信号到人性模型 | `cognition14747` | 有 | 无历史完成记录且未命中排除列表 |
| 14755 | 佛教理论系统梳理（三）：如果一切皆由因缘而生，那么“存在”究竟是什么？ | `cognition14755` | 有 | 无历史完成记录且未命中排除列表 |
| 14773 | 为博客构建“轻量级知识索引”（十）：从知识地图到首次访问提示卡 | `homedatacenter14773` | 有 | 无历史完成记录且未命中排除列表 |
| 14797 | 生命与医学（一）：从细胞到免疫系统——认识人体的防御机制 | `cognition14797` | 有 | 无历史完成记录且未命中排除列表 |
| 14816 | AI时代观察（二）：从算命到人工智能，人类如何从已知推断未知？ | `cognition14816` | 有 | 无历史完成记录且未命中排除列表 |
| 14823 | 服务正常，页面却未必正常：一次 WordPress 前端故障排查 | `homedatacenter14823` | 有 | 无历史完成记录且未命中排除列表 |
| 14831 | Web的形态演化（三）： 页面生命周期的重新定义 | `cognition14831` | 有 | 无历史完成记录且未命中排除列表 |
| 14837 | 生命与医学（二）：HIV 与艾滋病——从感染机制到现代医学的攻防战 | `cognition14837` | 有 | 无历史完成记录且未命中排除列表 |
| 14853 | 六张 SIM 卡、两台手机：一次个人通信方案的重新整理 | `lifeway14853` | 有 | 无历史完成记录且未命中排除列表 |

### 2.5 状态异常、待检查（0）

无文章级状态异常。五篇历史文章对应的全部知识页面均存在，页面中的 Post ID、正式标题和原文 URL 与当前原文一致，当前页面 SHA-256 与最后更新该页面的已完成 ingest 任务记录一致。

## 3. 正式摄入顺序

以下共 259 篇，按 Post ID 数值从小到大统一排序；当前无重新摄入文章，全部为首次摄入。

1. `1` — 从 TrinityCore 开始：为什么我会选择搭建一个属于自己的魔兽世界服务器 — `first_ingestion`
2. `124` — 为什么我选择komga来搭建我的漫画库？ — `first_ingestion`
3. `139` — 群晖NAS HDD数据硬盘自动休眠 — `first_ingestion`
4. `165` — macos开机自动加载SMB分享的网络磁盘 — `first_ingestion`
5. `167` — 使用chevereto给图片增加水印 — `first_ingestion`
6. `169` — 搭建基于bark server的消息推送服务器 — `first_ingestion`
7. `180` — Trinitycore系列 魔兽世界Trinitycore 3.3.5(24011)版本搭建傻瓜书 — `first_ingestion`
8. `192` — 单容器nginx、单容器php(一个版本)之多站点共用 — `first_ingestion`
9. `222` — 搭建基于shlink的长链转短链工具 — `first_ingestion`
10. `225` — Trinitycore系列 部署魔兽世界Trinitycore 3.3.5注册网站 — `first_ingestion`
11. `282` — 解决chevereto部署在反向代理后工作异常的问题 — `first_ingestion`
12. `289` — 为nextcloud部署onlyoffice容器 — `first_ingestion`
13. `299` — debian系列 系统常规初始化步骤整理 — `first_ingestion`
14. `310` — emby系列 高端：快速迁移新旧emby服务器的媒体库数据 — `first_ingestion`
15. `315` — 手动初始化数据库：新建空库以及给对应用户赋予权限 — `first_ingestion`
16. `325` — emby系列 为什么我最终选择了emby，而非plex — `first_ingestion`
17. `331` — 强大的局部代理工具：proxychains(cli) — `first_ingestion`
18. `347` — debian系列 配置ssh公钥登录 — `first_ingestion`
19. `350` — Trinitycore系列 3.3.5(24011)版本添加npcbots机器人 — `first_ingestion`
20. `359` — debian系列 自动开机挂载SMB — `first_ingestion`
21. `370` — 为什么需要以及如何搭建家庭数据中心？ — `first_ingestion`
22. `378` — 家庭数据中心-出口设备如何选择？ — `first_ingestion`
23. `388` — 爱快软路由系列 最强多拨软路由：爱快 — `first_ingestion`
24. `400` — 多拨到底能做什么以及如何最大化多拨的收益 — `first_ingestion`
25. `410` — debian系列 PVE中的无特权Linux容器挂载SMB共享目录 — `first_ingestion`
26. `417` — 家庭数据中心-硬件选择篇 — `first_ingestion`
27. `429` — 家庭数据中心-软件环境选择篇 — `first_ingestion`
28. `436` — 家庭数据中心-运维工具篇 — `first_ingestion`
29. `445` — linux面板系列 宝塔面板介绍 — `first_ingestion`
30. `452` — 搭建基于uptime和bark的应用实时健康监测及报警系统 — `first_ingestion`
31. `464` — 家庭数据中心-应用发布之反向代理篇（上） — `first_ingestion`
32. `488` — 家庭数据中心-应用发布之反向代理篇（下） — `first_ingestion`
33. `499` — 家庭数据中心-内部应用访问流程及知识点梳理 — `first_ingestion`
34. `546` — emby系列 搭建高清播放机+emby的完美播放解决方案 — `first_ingestion`
35. `571` — 我的家庭拓扑结构之变迁 — `first_ingestion`
36. `577` — 浅谈三种虚拟技术：Virtual Machine、LXC、docker — `first_ingestion`
37. `602` — 浅谈如何选择最适合你的NAS — `first_ingestion`
38. `632` — 搭建基于minio的私人COS平台 — `first_ingestion`
39. `708` — 使用”All-in-One Video Gallery”插件搭建基于wordpress+minio的简易视频画廊 — `first_ingestion`
40. `743` — 搭建tailscale DERP server(中继服务器)之傻瓜书 — `first_ingestion`
41. `774` — debian系列 设置命令或脚本开机启动的3种常见方式 — `first_ingestion`
42. `792` — 搭建家庭数据中心所涉及到的关键应用介绍 — `first_ingestion`
43. `841` — 搭建基于next-terminal的开源堡垒机 — `first_ingestion`
44. `936` — 虚拟组网技术的运用 — `first_ingestion`
45. `970` — 搭建基于poste.io的邮件服务器 — `first_ingestion`
46. `1050` — 搭建基于bind9的DNS服务器 — `first_ingestion`
47. `1071` — 搭建基于umami的网站流量监测系统 — `first_ingestion`
48. `1086` — linux面板系列 配置反向代理并使用非443端口进行发布 — `first_ingestion`
49. `1282` — 搭建基于portainer的图形化docker管理界面 — `first_ingestion`
50. `1288` — 爱快软路由系列 实现电信IPTV全媒体播放 — `first_ingestion`
51. `1328` — 搭建基于peertube的私人视频分享平台(上) — `first_ingestion`
52. `1732` — 搭建基于peertube的私人视频分享平台(下) — `first_ingestion`
53. `1972` — linux面板系列 使用宝塔面板(nginx)配置peertube(HLS)反向代理 — `first_ingestion`
54. `2133` — 使用LXC基于Turnkey-gameserver架设我的世界(Minecraft)基岩版服务器 — `first_ingestion`
55. `2650` — 使用docker基于emulatorjs部署web端怀旧游戏模拟器 — `first_ingestion`
56. `2775` — emulatorjs模拟器实现按键配置同步 — `first_ingestion`
57. `3408` — 使用docker搭建基于浏览器的DOS怀旧游戏库 — `first_ingestion`
58. `3911` — 通过国内备案云主机白嫖cloudflare实现国外快速访问国内站点 — `first_ingestion`
59. `5518` — linux面板系列 基于宝塔面板以源码方式部署V免签 — `first_ingestion`
60. `5601` — Trinitycore系列 3.3.5版本npcbot常用命令 — `first_ingestion`
61. `5849` — 使用docker基于pingvin-share部署轻量级文件共享平台 — `first_ingestion`
62. `6071` — 使用IPTVnator搭建基于web的IPTV在线播放平台 — `first_ingestion`
63. `6526` — 使用docker基于Heimdall搭建自己的专属导航页 — `first_ingestion`
64. `6719` — 通过tunnel技术，让无公网IP的家庭宽带也能白嫖cloudflare实现快速建站(推荐) — `first_ingestion`
65. `7137` — linux面板系列 使用宝塔linux面板搭建供公众访问的导航页 — `first_ingestion`
66. `7416` — 通过cloudflare的Origin Rules解决建站有公网IP却没有合法的80、443端口的问题 — `first_ingestion`
67. `7628` — 使用docker基于chevereto搭建属于自己的图床 — `first_ingestion`
68. `7812` — 使用docker基于bitwarden搭建自己的密码管理系统 — `first_ingestion`
69. `8423` — 使用docker基于wordpress架设博客从站点并实现主从站点配置定期备份 — `first_ingestion`
70. `8569` — chevereto+PicGo+Obsidian实现高效的图床图片上传及图片url获取 — `first_ingestion`
71. `8875` — 使用docker基于NPM搭建自己的反向代理 — `first_ingestion`
72. `9156` — 使用docker基于cryptgeon搭建自己的阅后即焚应用 — `first_ingestion`
73. `9943` — docker系列 使用docker基于ADguard home搭建自己的无广告、无污染且支持DOH(DOT)的DNS服务器 — `first_ingestion`
74. `10142` — 使用docker基于IT-Tools搭建自己的在线工具箱 — `first_ingestion`
75. `11092` — 使用docker基于go-file搭建支持用户认证的轻量级文件分享系统 — `first_ingestion`
76. `11257` — 跨设备文本和文件传输方案推荐 — `first_ingestion`
77. `11365` — 爱快软路由系列 爱快IPv6功能配置教程 — `first_ingestion`
78. `11472` — SSL证书一站式管理工具OHTTPS使用教程 — `first_ingestion`
79. `11503` — 有公网IP的家庭宽带建站注意事项 — `first_ingestion`
80. `11562` — 使用cloudflare打造使用你自己域名后缀的邮箱小号 — `first_ingestion`
81. `11617` — 合理利用cloudflare WARP来提高自己访问网站的速度(桌面版) — `first_ingestion`
82. `11772` — 家庭数据中心IPv4/IPv6双栈网络架构及应用访问流程优化 — `first_ingestion`
83. `11796` — 使用gost搭建自己的代理服务器及转发代理链 — `first_ingestion`
84. `11807` — 使用proxifier让不支持而又需要使用代理的应用走代理(桌面版) — `first_ingestion`
85. `11813` — wordpress支持多域名访问功能简易设置教程 — `first_ingestion`
86. `11822` — 使用docker基于coturn搭建自己的stun/turn服务器 — `first_ingestion`
87. `11827` — 使用docker基于nextcloud搭建自己的个人网盘 — `first_ingestion`
88. `11853` — OpenWrt软路由系列 PVE部署OpenWrt(23.05.2)详细教程 — `first_ingestion`
89. `11855` — OpenWrt软路由系列 必装软件3剑客：openclash+sftpserver+tailscale安装教程 — `first_ingestion`
90. `11859` — 软路由系列 爱快+openwrt最佳部署方案探讨(再见吧，旁路由) — `first_ingestion`
91. `11873` — OpenWrt软路由系列 docker版openwrt最佳使用方式探讨 — `first_ingestion`
92. `11882` — 使用docker基于lucky搭建简版公网IPv6访问入向网关 — `first_ingestion`
93. `11890` — 家庭宽带IPv6公网地址入向访问解决方案探讨 — `first_ingestion`
94. `11900` — 使用PVE基于Home Assistant OS打造自己的智能设备管理平台 — `first_ingestion`
95. `11904` — 使用docker基于nginxWebUI搭建图形化的nginx — `first_ingestion`
96. `11910` — 通过wgcloud部署自己的运维监控系统(上)：搭建篇 — `first_ingestion`
97. `11916` — 云主机上部署cloudflare warp来提高网络访问速度(Linux cli版) — `first_ingestion`
98. `11939` — 使用docker基于syncthing实现多点文件夹同步之详细教程 — `first_ingestion`
99. `11952` — 通过wgcloud部署自己的运维监控系统(下)：功能篇 — `first_ingestion`
100. `11955` — PVE 7.4升级8.1的时候”pve-apt-hook”报错导致升级失败问题的解决 — `first_ingestion`
101. `11968` — Trinitycore系列 修改npcbot机器人的名字为中文名的图文教程 — `first_ingestion`
102. `12030` — 从我的博客诞生始末观当下个人博客存在的意义 — `first_ingestion`
103. `12037` — 惨遭破处！记博客第一次被DDOS攻击 — `first_ingestion`
104. `12054` — 使用github+cloudflare pages为www导航页搭建新家 — `first_ingestion`
105. `12100` — 采用腾讯云COS+CDN实现高性价比的静态页面托管(需备案域名) — `first_ingestion`
106. `12110` — 从技术的角度分析工信部备案系统的实现原理 — `first_ingestion`
107. `12120` — 二次攻击！新形势下内部博客访问流程的优化 — `first_ingestion`
108. `12126` — 压力测试成功完成！感谢兄弟的帮忙，已经可以了！ — `first_ingestion`
109. `12145` — 使用hexo搭建静态博客并部署到到cloudflare pages — `first_ingestion`
110. `12153` — chevereto图床多节点定时自动同步教程 — `first_ingestion`
111. `12163` — 使用rclone和cloudflare R2打造chevereto的异地容灾图床 — `first_ingestion`
112. `12174` — wordpress多节点”半自动”、”近乎”实时同步方案 — `first_ingestion`
113. `12188` — 活用cloudflare tunnel实现wordpress主站点故障时灾备站点自动接管 — `first_ingestion`
114. `12198` — 从这次家里被断网谈当下个人博客建站的可选方式 — `first_ingestion`
115. `12211` — wordpress启用多站点模式并进行老站点到新站点的数据迁移 — `first_ingestion`
116. `12219` — 配置代理解决docker pull命令无法拉取镜像的问题 — `first_ingestion`
117. `12230` — umami(2.11.3)详细搭建教程 — `first_ingestion`
118. `12243` — 使用cloudflare+resend+gmail打造免费的个人级企业邮箱 — `first_ingestion`
119. `12252` — 独立个人博客搭建及避坑指南 — `first_ingestion`
120. `12258` — 使用Amazon SES代发邮件之详细教程 — `first_ingestion`
121. `12266` — 谈谈Safari浏览器中的”欺骗性网站警告”功能 — `first_ingestion`
122. `12280` — 由Ajax跨域问题开始的对当下Web开发核心基础概念的梳理(非程序员视角) — `first_ingestion`
123. `12289` — 适用于家庭环境的威联通(QNAP)可扩展且兼顾高性价比存储方案 — `first_ingestion`
124. `12297` — emby系列 emby进阶功能不完全指南 — `first_ingestion`
125. `12303` — cloudflare教程(一) CF相关介绍及其对个人站长的助益 — `first_ingestion`
126. `12311` — wordpress遭遇”此站点遇到了致命错误”问题的处理方式 — `first_ingestion`
127. `12320` — cloudflare教程(二) CF整体方案流量序列中各技术节点功能简介 — `first_ingestion`
128. `12329` — cloudflare教程(三) 如何进入CF的边缘网络及如何选择适合的回源方式 — `first_ingestion`
129. `12336` — cloudflare教程(四) CF WAF功能介绍及详细配置教程 — `first_ingestion`
130. `12344` — cloudflare教程(五) DDoS攻击介绍及CF DDoS防护配置教程 — `first_ingestion`
131. `12361` — cloudflare教程(六) CF Cache Rules(缓存规则)功能介绍及详细配置教程 — `first_ingestion`
132. `12413` — WordPress站点实现多语言自动翻译及多语言SEO最佳实践(GTranslate及TranslatePress) — `first_ingestion`
133. `12422` — cloudflare教程(七) CF worker功能介绍及基于worker实现”乞丐版APO for WordPress”功能加速网站访问的实操、验证及相关技术原理研究 — `first_ingestion`
134. `12452` — cloudflare教程(八) CF R2功能介绍及基于R2搭建图床的详细教程 — `first_ingestion`
135. `12466` — WordPress 上传文件大小超过php.ini限制问题的解决方案汇总 — `first_ingestion`
136. `12490` — WordPress极速搭建个人博客之零基础新人直升大礼包 — `first_ingestion`
137. `12507` — cloudflare教程(九) Zero Trust常用功能介绍及多场景使用教程 — `first_ingestion`
138. `12522` — cloudflare教程(十)最终章 重定向功能介绍及多场景配置教程 — `first_ingestion`
139. `12540` — 从零开始搭建个人博客之完整攻略(最低成本) — `first_ingestion`
140. `12554` — 从Cloudflare CDN实现网站加速访问的”核心理念与实践”谈大家耳熟能详的”自选IP”、”优选IP”、”优选域名” — `first_ingestion`
141. `12586` — 基于开源大语言模型UI框架:Lobechat的详细部署教程 — `first_ingestion`
142. `12613` — 新协议”MASQUE”震撼来袭，WARP”暂时”满血复活！ — `first_ingestion`
143. `12627` — 告别”SSL证书即将过期”的烦恼：acme.sh原理介绍及详细使用教程 — `first_ingestion`
144. `12665` — WordPress聊天机器人插件”AI Engine”的功能探索及内置工具的研究 — `first_ingestion`
145. `12677` — 开启AI之旅：本地大语言模型UI与大语言模型API供应商的入门详解 — `first_ingestion`
146. `12690` — debian系列 释放你的磁盘空间：Linux存储空间清理与优化指南 — `first_ingestion`
147. `12697` — 解锁Lobechat的全部潜能：从设置到实战的完整攻略 — `first_ingestion`
148. `12702` — 打造私有AI：基于Ollama在本地搭建开源大语言模型的详细教程 — `first_ingestion`
149. `12718` — AI多模态的模型梳理：从文字生成图像、视频等到chatgpt-web-midjourney-proxy实操 — `first_ingestion`
150. `12726` — 在 Mac mini(M4 Pro)上部署 Llama 3.2：通过 Ollama 实现高效运行与跨域访问优化全攻略 — `first_ingestion`
151. `12759` — Policr Mini实战：构建安全高效的Telegram群验证系统 — `first_ingestion`
152. `12771` — 破解WordPress AJAX的防护难题：利用Cloudflare Tunnel实现网站正常访问与攻击流量的”分流”防护 — `first_ingestion`
153. `12788` — Mac上免费的入门级本地AI图像生成工具(上篇)：Diffusion Bee设置参数详解与实操演示 — `first_ingestion`
154. `12799` — 一个”馒头”引发的血案:记因为升级tailscale而引发的这几天博客访问异常的现象 — `first_ingestion`
155. `12805` — Mac上免费的入门级本地AI图像生成工具(下篇)：Draw Things安装及使用教程 — `first_ingestion`
156. `12829` — Cloudflare Tunnel建站的潜在隐患:非标准端口及对SEO的影响 — `first_ingestion`
157. `12840` — 2024.12.25攻击简报：目前最大规模DDoS攻击记录 — `first_ingestion`
158. `12865` — Rank Math SEO 设置与优化：从安装到常用功能模块介绍 — `first_ingestion`
159. `12880` — Traefik文件动态配置实战：本地网络负载均衡的高效实现 — `first_ingestion`
160. `12902` — 揭秘WordPress加速的”障眼法”：Instant.page 的极简优化之道 — `first_ingestion`
161. `12925` — 从 QUIC 到 HTTP2：打造更隐秘与稳定的Cloudflare Tunnel方案 — `first_ingestion`
162. `12964` — HAProxy 实战教程：多场景部署与常用功能配置解析 — `first_ingestion`
163. `13054` — Roxy-WI部署与 HAProxy 实战：图形化管理的全新体验 — `first_ingestion`
164. `13092` — 优化网站加载速度：通过 Cloudflare Zaraz 实现第三方脚本的云端加载及管理 — `first_ingestion`
165. `13116` — Cloudflare Pro 深度体验：从 Free 到 Pro，到底值不值得升级？ — `first_ingestion`
166. `13164` — Cloudflare APO 缓存失效解析：Cf-Cache-Status BYPASS 的原因与解决方案 — `first_ingestion`
167. `13181` — Cloudflare Worker + KV：打造 WordPress 云端文章阅读统计 — `first_ingestion`
168. `13204` — WordPress 图标字体优化：本地托管 FontAwesome，告别 API 限制 — `first_ingestion`
169. `13215` — “API Shield” 深度解析：构建更安全的 Cloudflare API 防护体系 — `first_ingestion`
170. `13224` — 通过 Cloudflare 实现精准缓存清除：Cache-Tag 与前缀方式实战 — `first_ingestion`
171. `13256` — Cloudflare 监控告警组合实战：运行状况检查 + 事件警报带来的轻量化运维体验 — `first_ingestion`
172. `13292` — 使用Sassy Social Share插件为WordPress添加社交分享按钮 — `first_ingestion`
173. `13305` — 基于 HTTP 代理的轻量旁路网关搭建：redsocks2 + iptables 实战指南 — `first_ingestion`
174. `13334` — 我的博客安全性评估(上)：测试工具准备篇之Kali Linux安装及初始化 — `first_ingestion`
175. `13360` — 博客架构的第二次重构：VPS搬家引发的服务迁移与双活容灾实践 — `first_ingestion`
176. `13376` — dnscrypt-proxy(v2.1.8) 多场景配置指南：从上游部署到下游集成 — `first_ingestion`
177. `13384` — 自建”非直连”科学节点的架构与原理：sing-box 与 Cloudflare 的组合实践 — `first_ingestion`
178. `13400` — 数据变更感知到自动导出：构建 WordPress 双活同步自动化运维的最后一跳(已废弃) — `first_ingestion`
179. `13412` — 从 dnsmasq 到 smartdns：打造一个靠谱的家庭 DNS 国内外查询分流系统 — `first_ingestion`
180. `13421` — WordPress网站通过Simply Static插件实现站点静态化 — `first_ingestion`
181. `13434` — 用 Cloudflare Worker 解决 WordPress 多活架构中的评论同步难题 — `first_ingestion`
182. `13447` — 用 X-WRT 改造退役小主机：主路由的另类选择 — `first_ingestion`
183. `13463` — 友善 NanoPi 系列软路由选型与刷机：R2S Plus + FriendlyWrt 实战 — `first_ingestion`
184. `13475` — 用 rsync 优雅解决跨国 VPS 文件同步的顽疾 — `first_ingestion`
185. `13504` — WordPress多活架构(简版)在个人博客中的落地方案 — `first_ingestion`
186. `13534` — WordPress 健康检查接口优化：使用 204 响应打造探活插件 — `first_ingestion`
187. `13549` — Stripe 收款指南：国内用户如何注册、激活并绑定有效提现账户 — `first_ingestion`
188. `13555` — 国际认可度极高的 ChatGPT API 中转方案：OpenRouter 全面解析 + 国内支付指南 — `first_ingestion`
189. `13567` — 最便捷的 AI App 前端：Chatbox 全面介绍 + 使用指南 — `first_ingestion`
190. `13578` — 从零理解 RAG(一)：原理与完整流程解析 — `first_ingestion`
191. `13590` — 使用Ollama自建嵌入模型 + Chatbox 知识库实战 — `first_ingestion`
192. `13602` — 让 Cloudflare 与 WordPress 缓存联动：Super Page Cache 插件实战指南 — `first_ingestion`
193. `13618` — AI时代个人博客的价值重构（一）：成为可信知识锚点 — `first_ingestion`
194. `13630` — AI 语义空间探索（一）：向量——AI 世界里的通用语言 — `first_ingestion`
195. `13652` — Obsidian 图片自动上传：PicGo-Core 对接 Chevereto 图床实战 — `first_ingestion`
196. `13659` — 耳熟能详的老歌，为何比流行新歌更耐听？ — `first_ingestion`
197. `13669` — 行于日常系列 骑行配件经验谈：从折腾到稳定的过程 — `first_ingestion`
198. `13677` — emby系列 TinyMediaManager 实战指南：从媒体刮削到多版本检测的完整体验 — `first_ingestion`
199. `13693` — 算牌之外：电影《决胜 21 点》里的概率思维 — `first_ingestion`
200. `13700` — WordPress 内网 IP 回复评论导致访客无法回复：一场“半成品”的修复折腾记 — `first_ingestion`
201. `13704` — 佛教理论系统梳理（一）：从兴趣到理性理解佛教 — `first_ingestion`
202. `13725` — 佛教理论系统梳理（二）：觉醒之树——佛教理论的生长脉络：缘起、五蕴与因果 — `first_ingestion`
203. `13746` — 为什么我从自建 Umami 迁移到 Umami Cloud？ ——兼谈自部署和托管服务的取舍 — `first_ingestion`
204. `13751` — 声音的觉醒（二）：被误解的声音——高音的错觉与低音的幻觉 — `first_ingestion`
205. `13762` — 为什么 WordPress 在入门级 VPS 上更容易出现”建立数据库连接时出错”？从数据库到架构的系统性分析 — `first_ingestion`
206. `13767` — 声音的觉醒（三）：”高位置”的误区与科学解读 — `first_ingestion`
207. `13773` — 声音的觉醒（四）：科班声乐体系与普通人自学唱歌的天然断层——语言、方式与结构的差异 — `first_ingestion`
208. `13781` — 声音的觉醒（五）：原 key 迷思——为什么有时候“不按原 key 唱”，反而更能唱出你自己的声音 — `first_ingestion`
209. `13789` — 博客架构的第三次优化：WordPress双活节点调整与数据库导入注意事项 — `first_ingestion`
210. `13800` — 一首歌为什么好听：三维理论解析唱歌的秘密 — `first_ingestion`
211. `14017` — 声音的觉醒 · 基础篇（一）：音高结构与听觉稳定性 — `first_ingestion`
212. `14026` — 声音的觉醒 · 基础篇（二）：从音名到简谱 — `first_ingestion`
213. `14037` — 理解 iptables：你真正需要掌握的不是规则，而是数据包的流向 — `first_ingestion`
214. `14048` — 声音的觉醒（六）：如何判断自己属于低音、中音还是高音？ — `first_ingestion`
215. `14059` — WordPress 邮件机制探索：一次自嗨实验 — `first_ingestion`
216. `14070` — Telegram 新设备登录提示 SMS fee？一次不依赖短信验证码的 Passkey 登录实践 — `first_ingestion`
217. `14083` — 当白名单成为常态：个人跨境访问的趋势与可持续性分析 — `first_ingestion`
218. `14092` — 声音的觉醒 · 基础篇（三）：音程结构的可视化与历史约定 — `first_ingestion`
219. `14105` — 电击不是为了“重启心脏”：关于除颤器与起搏器的真相 — `first_ingestion`
220. `14111` — 从零理解 RAG(二)：在 Mac mini 上跑本地 RAG demo——最小架构实战指南 — `first_ingestion`
221. `14126` — 让 Embedding 成为基础设施：在 PVE + LXC 中部署独立嵌入服务 — `first_ingestion`
222. `14136` — 从局部到整体：站在”系统”视角看世界 — `first_ingestion`
223. `14147` — 文化视角看世界（一）：拉马努金与一个错位的时代——直觉型天才与现代文明的失配 — `first_ingestion`
224. `14154` — 为什么 Bing 的 favicon 看起来像“玄学”？一次从现象到机制的拆解 — `first_ingestion`
225. `14164` — Web的形态演化（一）：从页面到内容——WordPress改变了什么？ — `first_ingestion`
226. `14183` — 文化视角看世界（二）：从“首尔之春”看韩国民主化——两次中断与一次突破 — `first_ingestion`
227. `14191` — 为博客构建“轻量级知识索引”（一）：从内容到结构——低成本的博客脉络演化思路 — `first_ingestion`
228. `14204` — 魔兽世界-熊猫人之谜：从体验到理解的一段阶段性旅程 — `first_ingestion`
229. `14228` — 为博客构建“轻量级知识索引”（二）：结构设计与构建流程 — `first_ingestion`
230. `14244` — 为博客构建“轻量级知识索引”（三）：JSON 结构与生成脚本的实现 — `first_ingestion`
231. `14257` — 为博客构建“轻量级知识索引”（四）：基于预计算语义索引的 WordPress 轻量推荐系统设计与实现 — `first_ingestion`
232. `14289` — AI与认知（一）：AI时代的创作重构——从信息处理到认知协作 — `first_ingestion`
233. `14310` — 基于 Cloudflare 的 Emby 影视展示站改造：从公网发布到访问体验优化 — `first_ingestion`
234. `14334` — 为博客构建“轻量级知识索引”（五）：系列文章导航与阅读路径设计 — `first_ingestion`
235. `14419` — 为博客构建“轻量级知识索引”（六）：猜你所想——embedding的真正引入 — `first_ingestion`
236. `14445` — 为博客构建“轻量级知识索引”（七）：AI摘要与可编辑语义层设计 — `first_ingestion`
237. `14464` — 为博客构建“轻量级知识索引”（八）：右侧菜单——语义空间与分类体系的统一组织机制 — `first_ingestion`
238. `14554` — AI 语义空间探索（二）：从一个词到一篇文章——语义向量是如何生成的 — `first_ingestion`
239. `14585` — Web的形态演化（二）：页面生成的迁移与分配 — `first_ingestion`
240. `14601` — AI 语义空间探索（三）：AI 如何判断两个向量是否相似？ — `first_ingestion`
241. `14616` — 为博客构建“轻量级知识索引”（九）：基于系列数据的全站内容导航 — `first_ingestion`
242. `14627` — 个人知识工程（一）：从文章索引到知识结构——一次 AI 协作探索个人知识体系的实践 — `first_ingestion`
243. `14641` — WordPress 7.0.3 升级后联网请求失败：一次 SSRF 防护与 Fake-IP 冲突的排查 — `first_ingestion`
244. `14651` — AI Agent 时代，Cloudflare Precursor 正在重新定义 Bot 防护 — `first_ingestion`
245. `14664` — 个人知识工程（二）：从认知结构到知识工程——为什么知识需要被结构化？ — `first_ingestion`
246. `14690` — AI时代个人博客的价值重构（二）：从内容记录到数字人格——如何让 AI 理解“我是谁” — `first_ingestion`
247. `14702` — AI与认知（二）：AI语言能力——从表象到机制 — `first_ingestion`
248. `14713` — 文化视角看世界（三）：从日本动漫的演化看社会与文化的变迁 — `first_ingestion`
249. `14722` — AI时代观察（一）：通才，不再只是天才的特权 — `first_ingestion`
250. `14729` — 从知识获取到能力调用：MCP 如何改变 AI 应用架构 — `first_ingestion`
251. `14747` — 人类如何理解他人：从行为信号到人性模型 — `first_ingestion`
252. `14755` — 佛教理论系统梳理（三）：如果一切皆由因缘而生，那么“存在”究竟是什么？ — `first_ingestion`
253. `14773` — 为博客构建“轻量级知识索引”（十）：从知识地图到首次访问提示卡 — `first_ingestion`
254. `14797` — 生命与医学（一）：从细胞到免疫系统——认识人体的防御机制 — `first_ingestion`
255. `14816` — AI时代观察（二）：从算命到人工智能，人类如何从已知推断未知？ — `first_ingestion`
256. `14823` — 服务正常，页面却未必正常：一次 WordPress 前端故障排查 — `first_ingestion`
257. `14831` — Web的形态演化（三）： 页面生命周期的重新定义 — `first_ingestion`
258. `14837` — 生命与医学（二）：HIV 与艾滋病——从感染机制到现代医学的攻防战 — `first_ingestion`
259. `14853` — 六张 SIM 卡、两台手机：一次个人通信方案的重新整理 — `first_ingestion`

## 4. 异常与风险

### 4.1 文章状态与原始正文

- 文章级状态异常：0。
- 已处理文章原始正文变化：0。
- 五篇历史文章核对结果：
  - `13070`：状态、任务记录、原文哈希、2 个对应页面及索引/地图链接均通过。
  - `13517`：状态、任务记录、原文哈希、2 个对应页面及索引/地图链接均通过。
  - `13710`：状态、任务记录、原文哈希、3 个对应页面及索引/地图链接均通过。
  - `14844`：状态、任务记录、原文哈希、2 个对应页面及索引/地图链接均通过。
  - `14860`：状态、任务记录、原文哈希、3 个对应页面及索引/地图链接均通过。

### 4.2 缺少 AI 摘要

共 7 篇缺少摘要，全部同时命中 URI slug 排除规则：
- `12021` 网站地图 — slug `map` — 分类 `excluded`
- `12097` 关于我 — slug `me` — 分类 `excluded`
- `12529` cloudflare学习地图 — slug `cloudflaremap` — 分类 `excluded`
- `12713` AI学习地图 — slug `aimap` — 分类 `excluded`
- `13541` 博客知识地图 — slug `roadmap` — 分类 `excluded`
- `13797` 音乐与声音认知专题地图 — slug `singingmap` — 分类 `excluded`
- `14764` WordPress 学习地图 — slug `wordpressmap` — 分类 `excluded`

因此，259 篇正式待摄入文章均有对应摘要。缺少摘要不构成跳过理由；当前无未排除且缺摘要的文章。

### 4.3 字段与数据质量

- 缺少必要字段的文章：0。
- 重复 Post ID：0。
- 孤立摘要 ID：0。
- `content_length` 与正文实际字符数不一致：0。
- `headings` 为空数组：25 篇，ID：12799, 12219, 12126, 370, 11968, 11955, 350, 5601, 1972, 571, 499, 488, 464, 445, 417, 378, 359, 347, 325, 282, 225, 167, 165, 139, 124。这不影响原文摄入。
- 摘要标题与原文标题不一致：1 篇，`708`。原文正式标题：使用”All-in-One Video Gallery”插件搭建基于wordpress+minio的简易视频画廊；摘要标题：搭建基于wordpress+minio的简易视频画廊。同步已输出 WARNING，正式标题以原文为准，不阻断摄入。
- 271/271 篇文章的 URL 为站内相对路径；后续来源记录沿用当前项目约定记录相对 URL。

### 4.4 全局导航文件哈希说明

- `knowledge/index.md`：task-005 记录哈希 `d9f060f92b244f2410ead0882e28e4fe23483ea1ef6fb3f0fd91cff213cea7ec`，当前哈希 `76b34f55580b7b6cea4217bb4eda5cd0dec27ca713b3fbfb04c53809351964d0`，不一致。
- `knowledge/knowledge-map.md`：task-005 记录哈希 `db15347d992190ee7f968683dc896c4bd42bfa0624ea6029859c4885befe0e73`，当前哈希 `db15347d992190ee7f968683dc896c4bd42bfa0624ea6029859c4885befe0e73`，一致。
- 当前 `index.md` 完整链接全部 11 个知识页面；所有文章对应页面哈希均与最后更新任务一致。该差异属于全局导航文件的记录后变更/元数据漂移，未导致 14860 对应文章页面缺失或内容不一致，因此不将文章判为状态异常，但建议人工知悉此溯源差异。

### 4.5 其他

- 无其他已确认的阻塞问题。
- 本盘点未执行同步写入、知识摄入、知识页面修改、状态修改、提交或推送。

## 5. 后续执行边界

- 正式批量摄入前仍须按规范再次运行 `scripts/sync-blog-data.sh` 和 `--check`，并取得摄入独占锁。
- 仅处理第 3 节的 259 篇首次摄入文章；7 篇排除文章不得进入摄入流程，5 篇已完成文章在原文未变化时不得重复摄入。
- 若后续同步导致已处理文章记录哈希变化，应在执行前重新盘点并改列为“需要重新摄入”。
