---
title: "WGCloud 运维监控：主机、进程、端口、Docker、数据源和告警功能"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理作者使用 WGCloud 搭建个人/小型团队运维监控系统的功能与部署经验。Post ID 11952 先介绍功能：主机资源、异常进程、指定进程、端口、日志、文件防篡改、Docker、数据库、服务接口、看板、PING/SNMP、FTP/SFTP、中间件、巡检报告、指令下发、告警和资产管理；后续 Post ID 11910 将补充 Java/MariaDB、server/agent 部署和初始化步骤。作者认为 WGCloud 符合国内使用习惯，免费版核心功能足够个人使用，但每个功能项约10个监控目标的数量限制需要提前规划。

## 详细内容

### 主机与进程监控

WGCloud 的“主机管理”展示安装了 agent 的主机的 CPU、内存、上下行速率、连接数、进程数、系统和图表，Linux 主机还可通过 Web SSH 操作。文章强调主机不是手动添加，而是由 agent 自动注册，因此 agent 与 server 的通信必须正常。

“主机异常进程”根据资源消耗识别异常进程，作者提醒其判定规则未必准确，需结合主机实际情况判断；“进程监控”则允许手动添加重点关注进程，作者示例监控魔兽服务器的 `authserver`/`worldserver`。这说明异常检测和关键进程监控是两种不同目的：前者是通用告警，后者是按业务重要性配置。

### 端口、日志、文件和 Docker

- **端口监测：** 可监测主机上的指定端口；作者认为它特别适合监测 `localhost` 端口，这是外部 Uptime 工具无法直接覆盖的。
- **日志监控：** 指定日志文件和告警关键字；需要对应用日志位置和内容有了解。
- **文件防篡改：** 监测文件变化，作者称其为“有中国特色”的功能，设置方式与日志监控类似。
- **Docker 监测：** 添加需要监控的容器/项目，查看 Docker 状态；具体配置未保留。

### 数据、接口和网络设备

- **数据监控：** 分为数据源管理（数据库/库）和数据表管理（库中某张表的数值变化）；作者配置了数据源示例，但没有深入数据表监控。
- **服务接口监测：** 通过访问 URL 并检查返回状态码判断服务健康。
- **展示看板：** 汇总监控项展示。
- **数通监测：** 支持 PING 和 SNMP。PING 只能判断目标是否在线，可能需要防火墙允许 ICMP；SNMP 可采集流量、速率、CPU、内存、温度、电压等，但目标需支持 SNMP，部分功能可能需要 SNMP v3。
- **FTP/SFTP 监测：** 手动添加 FTP/SFTP 服务器进行可用性检查。
- **中间件监测：** 需要额外的 `server-backup` 组件作为辅助工具，作者没有深入配置。

### 运维、告警和资产管理

WGCloud 提供巡检日报/周报/月报、系统日志、指令下发（可立即或定时执行，例如数据库备份）、邮件告警、脚本告警、自定义阈值告警、资产管理和设备账号管理。作者认为这些功能对个人/小型团队较实用；免费版每个功能项约有10个监控目标限制（如10台主机、10个进程、10个 Docker 等），只监控重点目标通常够用，但需要提前规划。

文章中的界面、功能和免费额度具有作者当时的版本背景；当前输入未保留完整截图和配置，本页不补写具体阈值、脚本或告警地址。

### WGCloud 搭建：Java、数据库、Server 与 Agent

Post ID 11910 记录 WGCloud 的部署流程。作者此前使用 Uptime Kuma + Bark 做外部探测和报警，但缺少主机资源、进程、Docker、日志、文件、数据库等内部视角，因此选择 WGCloud。

部署要点：

- **Java：** WGCloud server 需要 JDK 1.8/11 或更高（OpenJDK 也可），文章在 Debian 12 安装 OpenJDK 11；agent 主机不需要 Java。
- **数据库：** 支持 MySQL 5.x/8.x、MariaDB、Oracle、PostgreSQL（推荐 10+），以及 openGauss/OceanBase 等；作者使用现成 MariaDB，新建 `wgcloud` 库和用户。数据库可以独立部署或 Docker 部署。
- **下载与目录：** 下载 server 包（内含 agent），解压即可，不需要编译；server 端只需一个，每台被监控主机部署 agent，server 自身也要启动 agent；server/agent 版本应一致。
- **初始化数据库：** 使用与数据库类型对应的 SQL 文件（作者用 MySQL/MariaDB 的 SQL）在 phpMyAdmin 或命令行导入。
- **server 配置：** `application.yml` 配置数据库连接、管理员账号密码、Web SSH、集群等；其他参数通常保持默认。server 与 agent 共享 `wgToken` 作为通信密钥。
- **启动：** 启动 server 会同时启动守护进程 `wgcloud-daemon-release`，不要关闭；server 主机需要开放 9999 端口，Web SSH 需要 9998（不用可不开放）。agent 主动向 server 上报，agent 主机不需要开放端口；在 agent 配置中把 `serverUrl` 指向 server 地址（server 自身 agent 可例外），并保证 `wgToken` 一致。
- **工程边界：** server/agent 主机系统时间应尽量一致；不要修改 `wgcloud-server-release.jar`，否则可能触发防篡改校验并停止上报；agent 无法直连 server 时可用 `wgcloud-proxy` 中转；Windows server 路径应避免空格；server/agent 可跨 Linux/Windows 混用，但版本要一致。开机启动可用 systemd/脚本/Windows 服务注册等方式。

当前输入未保留完整安装命令、`application.yml` 和 SQL 内容，本页不补写。文章中的版本（如 v3.5.1/v2.3.7）、端口和路径属于作者当时的部署环境，应以当前 WGCloud 文档为准。

## 关键认识

- WGCloud 的主机监控由 agent 自动注册，server/agent 通信是基础；异常进程检测与关键进程监控是不同功能。
- 端口、日志、文件防篡改、Docker、数据库、接口、PING/SNMP、FTP/SFTP 和中间件监控覆盖不同层次，应按实际需要选择，而不是全部开启。
- 数据源管理和数据表监控不同；服务接口监测用 HTTP 状态码判断，PING 只能判断在线，SNMP 可提供设备指标但依赖协议支持。
- 巡检报告、指令下发和告警适合自动化运维，但免费版按功能项限制监控目标数量，需规划重点。
- 作者的功能评价和免费额度具有版本背景，具体配置应以当前 WGCloud 文档为准。
- WGCloud 部署由 Java server、数据库、server/agent 配置和守护进程组成；server 只需一个，每台主机一个 agent，版本/时间/token 需要一致。
- server 默认需要 9999（及可选 9998 Web SSH）端口；agent 主动上报，通常不需要开放入站端口，不能直连时可用 proxy。
- 不要修改 server jar，否则可能触发防篡改校验；server/agent 可跨系统混用，但版本必须一致，数据库初始化 SQL 要匹配数据库类型。

## 来源与依据

- 个人原始文章：**《通过wgcloud部署自己的运维监控系统(下)：功能篇》**，WordPress Post ID `11952`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11952/`。本页依据原文对主机/进程/端口/日志/文件/Docker/数据/接口/看板/PING/SNMP/FTP/中间件、巡检、指令、告警和资产管理的说明整理。
- 性质与范围：文章是作者在特定 WGCloud 版本和家庭数据中心环境下的使用总结；当前输入未保留完整截图和配置，本页未补写或外部核实当前版本能力。
- 个人原始文章：**《通过wgcloud部署自己的运维监控系统(上)：搭建篇》**，WordPress Post ID `11910`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11910/`。本页依据原文对 Java/数据库、server/agent、application.yml、SQL 初始化、端口、wgToken、守护进程、时间同步和 jar 防篡改的说明整理。
- 性质与范围：文章是作者在特定 WGCloud 版本、Debian 12、MariaDB 和家庭数据中心环境下的部署记录；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本能力。

## 相关知识

- [WordPress 可用性监控与前端故障排查：服务正常不等于页面可用](./wordpress-availability-monitoring-and-frontend-incident.md)：该页讨论外部可用性监控；本页补充主机/进程/端口等内部监控。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./debian-disk-space-cleanup.md)：该页讨论主机维护；本页补充主机资源和日志监控。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建服务维护；本页是自建运维监控的实践。
