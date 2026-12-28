---
title: "Next-terminal 开源堡垒机：Guacamole、数据库与浏览器远程接入"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者基于 Next-terminal 搭建开源堡垒机/远程接入平台的过程，重点是复用已有 MariaDB、初始化数据库、通过 Guacamole guacd 提供 RDP/VNC/SSH 浏览器网关，以及用 Docker 网络连接应用组件。作者选择 Next-terminal 的原因是对家庭数据中心而言功能够用、部署比 JumpServer 直观；本页保留数据库利旧、容器网络和默认账号的实践边界，不将默认配置当作生产安全方案。

## 详细内容

### 工具定位与组件关系

作者把堡垒机用于通过浏览器远程接入 RDP、VNC、SSH 等资产。Next-terminal 依赖数据库，文章使用已有 MariaDB 代替 MySQL；同时部署 Guacamole 的 `guacd` 作为远程桌面网关。作者解释，如果没有 guacd，就需要单独跳板机或更复杂的接入方式；guacd 与 Next-terminal 需要位于同一非默认 bridge 网络，才能通过容器名互相访问，作者不建议依赖 `--link`，因为组件增多后关系容易混乱。

文章称 Next-terminal 比 JumpServer 简单，JumpServer 的概念和高级功能对家庭数据中心偏重。这是作者的个人使用判断，不代表两者在安全、审计或企业能力上的完整比较。

### 数据库初始化与网络规划

Next-terminal 的官方环境变量说明需要通过官方文档、GitHub 或 Docker Hub 核对；作者强调不要只照搬网络教程，因为环境变量和数据库类型可能与实际版本不符。文章实际采用 MariaDB，并先创建名为 `next-terminal` 的数据库和同名数据库用户，再赋予该用户访问权限。数据库初始化步骤另见作者的数据库文章；如果本机没有数据库，则先创建 MariaDB 容器，再执行初始化。

作者还创建 `public-net` bridge，并让数据库、guacd 和 Next-terminal 容器进入同一网络。同网容器可用容器名通信；跨宿主机则需填写数据库宿主机的 IP 和对外端口。当前输入未保留完整数据库初始化 SQL、Docker 命令、环境变量值和端口参数，本页不补写。

### Guacamole guacd 与 Next-terminal 部署

部署顺序是先运行 guacd，再运行 Next-terminal。guacd 的挂载目录与 Next-terminal 的挂载目录需要按文章中的容器规划对应，两个容器都要加入 `public-net`。Next-terminal 的 `8088` 容器端口映射到宿主机 `8088`（可按实际环境修改），并挂载数据目录和宿主机时区。

Next-terminal 的环境变量需要指定数据库类型、数据库主机/容器名、端口、用户名、密码、库名、guacd 主机名和 guacd 默认端口 `4822`。若数据库与应用不在同一台宿主机，应使用可达 IP 和映射端口；若在同一 bridge，则可用容器名。文章没有保留完整命令和变量名，不能据此直接生成部署脚本。

### 登录、资产与接入边界

部署完成后访问 Next-terminal Web 页面，文章给出的默认用户名和密码均为 `admin`。登录后添加资产并点击“接入”即可连接远程桌面或终端。作者认为对于家庭数据中心，资产管理和浏览器接入已满足主要需求，因此没有继续使用 JumpServer 的高级概念。

默认账号、数据库密码、guacd 访问和 Web 管理入口都属于敏感边界；文章主要记录搭建流程，没有展开 TLS、反向代理认证、审计和权限加固。将 Next-terminal 发布到公网前仍需单独设计访问控制，不能把内网可用状态直接外推为公网安全状态。

## 关键认识

- Next-terminal 的浏览器远程接入依赖 Guacamole `guacd`；两者必须处于同一可达网络，使用非默认 bridge 的容器名通信比 `--link` 更清晰。
- 复用已有 MariaDB 前要先创建数据库、用户和权限；数据库地址、端口和容器名取决于是否同机、是否同 bridge。
- 文章中的 Next-terminal 部署参数需要以当前官方文档为准；当前输入未保留完整命令和变量，不能靠模型记忆补全。
- 默认 `admin/admin` 和 Web 入口只适合初始验证；公网发布、TLS、账号密码和权限隔离需要另行加固。

## 来源与依据

- 个人原始文章：**《搭建基于next-terminal的开源堡垒机》**，WordPress Post ID `841`，原文 URL：`https://blog.tangwudi.com/technology/docker841/`。本页依据原文对数据库利旧、MariaDB 初始化、`public-net`、guacd、Next-terminal 环境变量、默认账号和资产接入的说明整理。
- 性质与范围：文章是作者在特定 Next-terminal、Guacamole、MariaDB、Docker 和家庭数据中心环境下的实践；当前输入未保留完整命令、变量名和截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [Nextcloud Docker 个人网盘：MariaDB、Redis、域名/反代与升级边界](./nextcloud-docker-personal-cloud.md)：该页讨论另一种复用 MariaDB 的容器应用；本页是远程接入网关。
- [Proxifier 与 gost：桌面应用局部代理、转发服务与代理链](./proxifier-and-gost-proxy-routing.md)：该页讨论网络代理；本页讨论堡垒机和远程资产接入。
