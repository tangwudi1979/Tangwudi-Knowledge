---
title: "MariaDB/MySQL 数据库初始化：新建库、用户、权限与 DBeaver/CLI 边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者在复用已有 MariaDB/MySQL 时，为 Docker 应用新建数据库、用户并赋予权限的两种方式：DBeaver 图形操作和命令行操作。作者选择复用已有数据库而不是为每个应用启动独立数据库容器，以减少容器数量和便于备份；代价是需要手动创建库、账号和权限，并处理主机范围（`%`、`localhost` 或具体 IP）。文章以 Next-terminal 为例，但方法适用于其他需要 MySQL/MariaDB 数据库的应用。

## 详细内容

### 复用数据库的前提

作者把 Docker 应用依赖数据库的选择分为两种：使用 Compose 为该应用新建专用数据库，或复用已有数据库。作者倾向复用已有 MariaDB，因为家庭数据中心不希望每个应用都拉起一个数据库容器，集中数据库也便于统一备份。因此，部署应用前要先创建数据库和专用用户，不能直接把应用连接到空白数据库或 root 账号。

文章假设数据库为 MariaDB，客户端为 DBeaver 社区版；应用示例为 Next-terminal，但它只是说明数据库名、用户名和权限的使用场景，方法不绑定该应用。

### DBeaver 图形化初始化

DBeaver 方式的基本顺序是：

1. 连接 MariaDB，在数据库节点上右键新建数据库，填写数据库名，其他参数按默认或实际需要调整；
2. 在用户节点上新建用户，设置用户名和密码；主机字段 `%` 表示可从任意 IP 连接，`localhost` 表示仅本机，也可以填写具体 IP；
3. 保存后执行生成的 SQL；
4. 在用户权限/架构权限中选中刚创建的数据库，授予全部权限并保存执行。

作者特别强调“先创建用户，再赋权”，否则可能报错。`%` 的开放范围也意味着账号可从更多网络来源连接，应根据应用和网络边界选择主机限制，不能为了省事默认放开所有来源。

### 命令行初始化

命令行方式适用于源码/apt 安装的数据库（直接在宿主机执行 mysql 客户端）和 Docker 数据库（先进入容器内部或通过 `docker exec` 执行）。作者以 root 身份登录数据库后，执行创建数据库、创建用户和授权的 SQL；第二行中的密码应按实际修改。当前输入未保留完整 SQL、容器名、端口和密码示例，本页不补写可直接执行的命令。

作者还提到 phpMyAdmin 也能完成相同操作，但 DBeaver 不仅支持 MySQL/MariaDB，还支持 PostgreSQL、SQLite、SQL Server、Oracle 等，长期运维更方便；这是工具选择偏好，不代表 phpMyAdmin 无法管理数据库。

## 关键认识

- 复用已有 MariaDB 前必须为新应用创建独立数据库、账号和权限；不要默认使用 root 或空白库。
- 用户主机范围（`%`/`localhost`/具体 IP）决定连接来源，开放 `%` 会扩大攻击面，应结合容器网络和访问控制选择。
- DBeaver 的图形操作和 CLI 的 SQL 操作达到相同目标；关键是先建用户再赋权、库名/用户名/密码一致。
- 当前输入未保留完整 SQL 和命令，实际部署时应按数据库版本和容器网络验证；DBeaver 的多数据库支持是作者选择它的主要原因之一。

## 来源与依据

- 个人原始文章：**《手动初始化数据库：新建空库以及给对应用户赋予权限》**，WordPress Post ID `315`，原文 URL：`https://blog.tangwudi.com/technology/skill315/`。本页依据原文对复用数据库、DBeaver 新建库/用户/赋权、主机范围、命令行/Docker 内执行和工具选择的说明整理。
- 性质与范围：文章是作者在 MariaDB、DBeaver、Docker 和家庭数据中心环境下的实践；当前输入未保留完整 SQL、命令、容器名和截图，本页未补写具体凭据或命令。

## 相关知识

- [Next-terminal 开源堡垒机：Guacamole、数据库与浏览器远程接入](./next-terminal-bastion-host.md)：该页记录 Next-terminal 复用数据库的应用场景。
- [Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界](./nextcloud-docker-personal-cloud.md)：该页讨论另一个 MariaDB 应用；本页补充数据库初始化前置。
- [WordPress 数据库连接错误：低配 VPS、查询与连接边界](./wordpress-database-connection-errors-on-low-end-vps.md)：该页讨论数据库连接故障；本页讨论建库/用户/权限初始化。
