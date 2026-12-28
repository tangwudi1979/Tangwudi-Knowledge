---
title: "Chevereto 图床多节点同步：Syncthing、MariaDB 导出/导入与灾备边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者把 Chevereto 图床从单点扩展为“家庭主图床 + 家庭备用图床 + 云镜像图床”的多节点冗余结构。Chevereto 的数据由程序目录中的图片和 MariaDB 数据库两部分组成，因此同步也分成两条链路：Syncthing 同步图片/程序挂载目录，主节点定时用 `mysqldump` 导出 Chevereto 数据库到同步目录，备用/镜像节点再用脚本导入本地数据库。作者的目标是让主节点断网/断电时，云镜像仍能提供博客所需图床；数据库导入按周或按需执行，因此图片是近实时同步，数据库内容最多可能滞后一个周期。本页是作者在特定 Docker、Syncthing、MariaDB 和宝塔计划任务环境下的实践，具体命令和路径应以实际部署为准。

## 详细内容

### 为什么只同步图片不够

Chevereto 的图片存放在程序目录下的 `images` 等目录，但相册、用户、图片元数据、配置等还保存在 MariaDB 的 `chevereto` 数据库中。只同步图片目录，备用节点可能缺少数据库记录；只同步数据库，图片文件又不完整。因此作者把同步拆为：

1. Chevereto 程序/图片目录的 Syncthing 多点同步；
2. 主节点数据库定时导出到同步目录；
3. 备用/镜像节点定时导入同步过来的 SQL。

作者的主节点是 Mac mini，备用节点是 Intel mini，镜像节点是腾讯云服务器；Syncthing 以主节点为同步源，其他节点接收共享。Docker 部署时，需要把宿主机的 Chevereto 目录挂载到 Syncthing 容器的 `/data2` 等路径，并在其他节点提前创建可写目录，确保容器启动前同步目标存在。

### Syncthing 同步图片和程序数据

作者在 Syncthing 中将 Chevereto 的数据目录添加为同步文件夹，共享给备用和镜像节点；主节点选择“仅发送”或相应同步类型，其他节点选择接收/双向类型。这样图片和程序目录会随主节点变化同步到其他节点。具体文件夹类型和权限需要根据拓扑设置，文章没有保留完整 Syncthing 配置；不要让多个节点同时写入同一同步目录，以免产生冲突。

### 数据库定时导出

主节点在 Chevereto 容器挂载目录下创建 `db` 子目录，并让 Syncthing 同步该目录。作者用 `mysqldump` 把 `chevereto` 数据库导出为 `chevereto.sql`，通过 macOS 的脚本和宝塔计划任务/SSH 定期执行；文章示例按每周一次导出，和 WordPress 的备份周期保持一致。当前输入未保留完整 `mysqldump` 命令和脚本，本页不补写。

### 备用/镜像节点定时导入

备用和镜像节点的导入流程大致是：

1. 将 Syncthing 同步到 Chevereto 挂载目录的 `chevereto.sql` 复制到 MariaDB 容器的挂载目录；
2. 在 MariaDB 容器挂载目录放置 `chevereto_import.sh` 导入脚本；
3. 宿主机定时执行脚本，把 SQL 导入本地 MariaDB；
4. 导入前需要清理 Chevereto 数据库现有表（或删除/重建库），否则重复导入可能失败或产生冲突；
5. 导入完成后启动/保持 Chevereto 容器，确保其数据库连接参数与主节点兼容（主机名/端口/用户/密码等）。

作者通过宝塔计划任务定时执行导入。图片本身由 Syncthing 近实时同步，数据库按周期导入，因此其“7天内最新数据”的说法主要指数据库导入周期，不代表所有节点始终强一致。文章中的完整脚本、路径和计划任务配置未保留，本页不补写。

## 关键认识

- Chevereto 多节点同步必须同时处理图片/程序目录和 MariaDB 数据库；只同步图片或只同步数据库都不完整。
- Syncthing 适合图片/程序目录的多点同步，主节点作为写入源、其他节点作为接收/镜像更清晰，避免多写冲突。
- 数据库通过 `mysqldump` 导出到同步目录，再由备用/镜像节点导入；导入前清理旧表/库是作者实践中的关键步骤。
- 图片同步接近实时，数据库导入按计划周期执行，因此灾备节点可能滞后；需要根据恢复目标调整导出/导入频率。
- 多节点数据库参数、挂载路径和容器启动顺序必须一致；文章中的脚本和配置未完整保留，具体实现应结合部署环境验证。

## 来源与依据

- 个人原始文章：**《chevereto图床多节点定时自动同步教程》**，WordPress Post ID `12153`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12153/`。本页依据原文对 Chevereto 图片/数据库同步、Syncthing、`mysqldump`、备用/镜像节点导入、计划任务和数据新鲜度的说明整理。
- 性质与范围：文章是作者在特定家庭数据中心、腾讯云、Docker、Syncthing 和 MariaDB 环境下的实践；当前输入未保留完整脚本、路径和截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移](./cloudflare-r2-image-hosting.md)：该页讨论 R2 异地容灾图床；本页讨论自建 Chevereto 多节点同步。
- [WordPress 多站点与多节点：网络迁移、程序/数据库同步和边界](./wordpress-multisite-and-multinode.md)：该页讨论 WordPress 多节点同步；本页是 Chevereto 的类似数据同步问题。
- [Syncthing 多节点文件同步：Docker 部署、发现/中继与虚拟组网](./syncthing-multinode-file-sync.md)：该页讨论 Syncthing 的通用部署；本页是其在 Chevereto 图床上的具体应用。
