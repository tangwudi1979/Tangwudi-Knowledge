---
title: "Syncthing 多节点文件同步：Docker 部署、发现/中继与虚拟组网"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章比较局域网同步工具、Nextcloud 网盘、rclone/第三方存储和 Syncthing，认为如果只是跨 macOS/Linux/Windows 同步几个目录，Syncthing 不需要中心服务器或第三方存储，适合多节点文件同步。作者用 Docker 部署 Syncthing，在 Mac mini、Intel mini 和腾讯云节点之间同步 WordPress/Chevereto 等目录；文章介绍设备发现、中继、Docker 目录映射/权限、添加远程设备和共享文件夹，以及自建发现/中继服务器或配合 Tailscale 的进阶用法。本页是作者在特定 Docker、局域网/云主机和 Syncthing 版本下的实践，具体端口、权限和拓扑需按环境验证。

## 详细内容

### 方案比较与 Syncthing 定位

作者把常见同步/备份方案分为三类：

- **局域网同步 App（如 Sync Folders）：** 桌面端简单，但主要限局域网和 Windows/macOS；
- **网盘类（如 Nextcloud）：** 有中心 server 和客户端，支持广域网，但需要部署 server/公网入口，客户端多为桌面，速度和维护受服务器影响；
- **第三方存储/备份类（rclone、duplicati）：** 适应广域网、桌面/CLI，但需要云存储或 FTP/SFTP/WebDAV 中转，更偏备份/恢复而非直接目录同步。

Syncthing 是去中心化的可执行程序：每个节点都运行它，不需要中心服务器或第三方存储；跨广域网时依靠全局发现服务器、NAT 穿透和中继服务器建立连接。作者认为纯桌面局域网场景 Sync Folders 可能更简单，混合桌面/CLI 或广域网场景更适合 Syncthing。

### Docker 部署与目录权限

作者用 Docker 运行 Syncthing，在宿主机创建要映射到容器的目录，并将需要同步的目录挂载到容器内（如 `/data1`、`/data2`）。每个节点都要先创建可写目录，确保 Syncthing 能在同步文件夹中创建 `.stfolder`；如果 Web 界面提示无法创建，通常是宿主机/容器权限问题，可通过正确的 UID/GID 映射或调整目录权限解决，但不应盲目使用 777。

Docker 部署时，Syncthing 对局域网/中继路径的判断可能不如 host 网络准确；作者建议在远程设备的地址列表中手动指定内网地址或 Tailscale 地址，避免同一局域网节点错误走中继。腾讯云节点如使用公网直连，需要在防火墙开放 Syncthing 使用的 TCP/UDP 22000、Web UI 8384、发现/广播 21027 等端口（文章所列，具体以当前版本为准）。

### 添加设备与共享文件夹

在 Syncthing Web UI 中：

1. 初始化节点并记录设备 ID；
2. 在“远程设备”中添加其他节点的设备 ID/地址，其他节点接受连接；
3. 在主节点添加同步文件夹，选择版本控制、忽略模式等；
4. 将该文件夹共享给其他远程设备；
5. 在其他节点接受共享请求并选择本地路径；
6. 在 Web UI 查看同步状态。

文章强调，如果节点之间未选择最优路径，可能出现局域网内却走中继的情况；手动在远程设备地址列表填写正确的内网/Tailscale 地址可避免。同步文件夹的写入方向/多节点同时写入需要规划，避免冲突。

### 自建发现/中继与 Tailscale

Syncthing 默认使用公共发现服务器和中继服务器；在纯内网、运营商限制或无法访问公共服务时，可以自建发现服务器和中继服务器（官方提供独立 Docker 镜像，也有合并镜像），并在 Syncthing 设置中替换 default 地址。纯内网环境可只用发现服务器，必要时在远程设备地址列表手动填写 `tcp://对方IP:22000`。

作者还推荐配合 Tailscale：在所有节点安装 Tailscale 后，直接在 Syncthing 远程设备地址列表使用对方的 Tailscale 地址，云主机无需开放 Syncthing 公网端口，因为流量通过 WireGuard 虚拟组网进入设备。文章中的自建发现/中继命令和地址示例未完整保留，本页不补写。

## 关键认识

- Syncthing 是去中心化同步工具，适合跨平台、多节点目录同步；局域网纯桌面场景可能用更简单的 Sync Folders，云存储备份场景则 rclone 更合适。
- Docker 部署要处理目录映射和 UID/权限，否则 `.stfolder` 创建失败；网络路径判断可能受 Docker 网络影响，可手动指定内网/Tailscale 地址。
- 发现服务器负责节点发现/NAT 穿透，中继服务器在无法直连时转发；纯内网或受限网络可自建，Tailscale 可减少公网端口暴露。
- 同步文件夹需要规划写入源和冲突策略；公网节点要正确配置防火墙端口，云主机和家庭节点之间优先考虑虚拟组网。
- 文章中的端口、镜像和命令具有版本/环境背景，具体配置应以当前 Syncthing 文档为准。

## 来源与依据

- 个人原始文章：**《使用docker基于syncthing实现多点文件夹同步之详细教程》**，WordPress Post ID `11939`，原文 URL：`https://blog.tangwudi.com/technology/docker11939/`。本页依据原文对同步方案比较、Syncthing 原理、Docker 部署、权限、设备/文件夹配置、自建发现/中继和 Tailscale 的说明整理。
- 性质与范围：文章是作者在特定 macOS/Linux、Docker、Syncthing 和腾讯云环境下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [Chevereto 图床多节点同步：Syncthing、MariaDB 导出/导入与灾备边界](./chevereto-multinode-sync.md)：该页是 Syncthing 在图床同步中的具体应用。
- [WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界](./wordpress-multisite-and-multinode.md)：该页讨论 WordPress 多节点同步；本页补充通用文件同步工具。
- [Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移](./cloudflare-r2-image-hosting.md)：该页讨论 rclone/对象存储；本页对比 Syncthing 与第三方存储方案。
