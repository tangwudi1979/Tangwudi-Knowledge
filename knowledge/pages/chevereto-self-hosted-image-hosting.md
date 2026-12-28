---
title: "Chevereto 自建图床：Docker、MariaDB、反向代理 HTTPS 与相册/API"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍用 Docker 部署 Chevereto 自建图床，作为家庭数据中心建站的基础设施。Chevereto 提供相册、图片上传、链接格式、隐私、水印和 API 等功能；文章记录 MariaDB 初始化、容器目录挂载、Web 安装、HTTPS/反向代理、相册创建、上传和公网发布，并提到与 PicGo/Obsidian 自动上传的后续配置。本页是作者在特定 Chevereto 版本、Docker、MariaDB 和反向代理环境下的实践，具体镜像/数据库/域名配置以当前官方文档为准。

## 详细内容

### 数据库与 Docker 部署

Chevereto 可用 Docker Compose（内含数据库初始化）或 Docker run + 外部 MariaDB/MySQL。Docker run 方式需准备数据库 host、库名、用户名/密码和表前缀（同一库多实例时用前缀区分）；数据库可独立容器运行，需创建 `chevereto` 库和完全权限用户。

宿主机需创建并挂载 Chevereto 的配置、图片存储等目录；若以后要用 PicGo/Obsidian 自动上传，还需挂载/修改 `route.api.php` 等 API 配置（作者建议先启动容器复制文件到宿主机，再重新挂载）。当前输入未保留完整 Docker 命令/挂载路径，本页不补写。

### 安装、HTTPS 与反向代理

首次通过 Web 安装页面填写数据库信息并安装；之后用管理员账号登录，在 Settings 中配置站点、时区和 HTTPS 选项。Chevereto 的 HTTPS 选项有 Automatic/Disabled/Forced：

- **Automatic：** 自动检测访问协议；作者通过 HTTPS 反向代理访问时，因反代到容器是 HTTP，Chevereto 可能误判并返回 HTTP 链接；
- **Forced：** 强制所有对外链接使用 HTTPS，适合全部对外入口都是 HTTPS 的站点；
- **Disabled/Automatic + 反向代理头：** 若同时存在 HTTP/HTTPS 多入口，可在 Nginx 等反向代理上传递正确协议头（如 `X-Forwarded-Proto`）解决，具体配置未保留。

作者提醒，反向代理/HTTPS 配置错误会导致登录、图片链接或资源地址异常；需要同时检查 Chevereto 设置和反向代理头。

### 相册、上传与公网发布

在 Admin/Albums 创建相册，设置 Public/Private 隐私；第一个相册 ID 通常为 1，便于 PicGo 等工具配置。上传支持本地图片或 URL，批量上传时选择相册；图片详情页提供多种链接格式。公网发布可按 NPM/宝塔非443端口、备案云主机、Cloudflare Tunnel 等路线；作者倾向 Tunnel 避免直接暴露源站，但国内访问/合规边界仍需考虑。Chevereto 还支持水印、API、CDN 动态路由等，文章未展开。

### 反向代理后的 HTTPS 协议问题

文章记录了一个常见现象：Chevereto 通过 Docker 映射 HTTP 端口，外部由反向代理提供 HTTPS；由于 Chevereto 不知道客户端实际使用 HTTPS，返回的页面和图片链接仍使用 `http://`，浏览器在 HTTPS 页面中加载 HTTP 资源时会报错或显示异常。这个问题不只出现在 Chevereto，很多应用在“容器 HTTP + 反向代理 HTTPS”下都可能遇到。

作者给出两种修复思路：

1. **传递真实协议：** 在反向代理中加入 `X-Forwarded-Proto: https`，告诉后端客户端真实协议，让 Chevereto 生成 HTTPS 响应链接；
2. **改写响应：** 使用 Nginx `proxy_redirect` 把响应中的 `http://` 改为 `https://` 后再返回客户端。

两种方式可以同时使用作双保险。作者还讨论多级链路，例如 `CDN → 总反向代理 → WAF（也是 HTTP 反向代理）→ Chevereto`：若采用 `X-Forwarded-Proto`，应在最接近 Chevereto 的 WAF 设置，或由总反向代理设置并由 WAF 继续传递；若采用 `proxy_redirect`，可在总反向代理统一改写响应。`proxy_redirect` 很强大，甚至可以改写 Host/响应中的其他 URL，但过度改写会掩盖应用自身配置问题。

作者对比 WordPress：WordPress 可以在应用内配置访问 URL（协议、域名、端口），反向代理只需传递 Host；Chevereto 没有同等自定义协议/域名/端口的能力，因此更依赖代理头或响应改写。当前输入未保留完整 Nginx/WAF 配置代码，本页不补写具体指令。

## 关键认识

- Chevereto 是完整的自建图床（相册、隐私、上传、链接、API、水印），比 go-file 的简易图床更丰富；Docker 可用 Compose 或外部 MariaDB。
- Docker run 部署需先准备数据库和挂载目录；PicGo/Obsidian 自动上传还需挂载/修改 API 配置，不能只启动 Web。
- 反向代理 HTTPS 下要处理 Chevereto 的 HTTPS Automatic/Forced 与代理协议头，否则图片/登录链接可能错误；多入口场景不能简单强制 HTTPS。
- 相册 ID、隐私和 API Key 是 PicGo/自动上传的关键；公网发布应结合反向代理/TLS/备案或 Tunnel，并限制源站暴露。
- 文章中的镜像、数据库、相册 ID 和配置命令具有版本背景，具体应以当前 Chevereto 文档为准。

## 来源与依据

- 个人原始文章：**《使用docker基于chevereto搭建属于自己的图床》**，WordPress Post ID `7628`，原文 URL：`https://blog.tangwudi.com/technology/docker7628/`。本页依据原文对 MariaDB 初始化、Docker/目录、Web 安装、HTTPS/反向代理、相册/上传、公网发布和 API 后续的说明整理。
- 个人原始文章：**《解决chevereto部署在反向代理后工作异常的问题》**，WordPress Post ID `282`，原文 URL：`https://blog.tangwudi.com/technology/docker282/`。本页依据原文对 HTTP/HTTPS 混合、`X-Forwarded-Proto`、`proxy_redirect`、多级 CDN/反向代理/WAF 和 WordPress 对比的说明整理。
- 性质与范围：文章是作者在特定 Chevereto、Docker、反向代理/WAF 和网络环境下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./obsidian-picgo-core-chevereto-image-upload.md)：该页讨论 Chevereto 自动上传链路；本页补充 Chevereto 服务端部署。
- [Cloudflare R2 图床：对象存储、PicGo 上传与 Chevereto 迁移](./cloudflare-r2-image-hosting.md)：该页讨论 R2 图床/迁移；本页讨论自建 Chevereto。
- [Chevereto 图床多节点同步：Syncthing、MariaDB 导出/导入与灾备边界](./chevereto-multinode-sync.md)：该页讨论多节点灾备；本页补充单节点部署。
