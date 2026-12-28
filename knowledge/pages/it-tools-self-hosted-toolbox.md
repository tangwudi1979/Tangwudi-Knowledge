---
title: "IT-Tools 自建在线工具箱：Docker 部署、工具分类与公网发布"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章介绍用 Docker 部署 IT-Tools，作为个人自建在线工具箱：它把 UUID 生成、YAML/配置转换、编码/格式化等常用开发/运维工具集中到一个网页，支持分类导航和搜索，避免频繁依赖第三方在线工具。文章给出 Docker 启动、访问和公网发布思路，认为可用反向代理、国内 CDN/备案或 Cloudflare Tunnel 等方式发布；但未展开具体反向代理/安全配置。本页是作者在特定 IT-Tools 版本下的简短实践，具体镜像、端口和工具列表以当前项目文档为准。

## 详细内容

### 部署与使用

IT-Tools 通过 Docker 运行；作者用 `docker run` 启动容器后，通过浏览器访问映射端口。界面左侧是工具分类，右侧是工具列表，顶部搜索框可按名称查找（如 UUID），回车进入具体工具。文章中的完整 Docker 命令和端口未保留，本页不补写。

### 公网发布

作者列出与其它自建应用相同的发布路线：

- 有公网 IP 但无合法 80/443：反向代理/NPM 或非标准端口，配合 Cloudflare Origin Rules 自定义源站端口；
- 国内备案云主机：可用国内 CDN/备案域名；
- 无公网 IP 或希望不直接暴露源站：Cloudflare Tunnel 是作者更推荐的方式。

作者认为直接公网跑 HTTPS 虽然内容加密，但入向 HTTPS 流量本身仍可见；Tunnel 可避免源站直接暴露公网入口。该观点是作者在特定网络环境下的判断，不构成规避监管的建议。IT-Tools 本身包含多种工具，部分工具可能处理敏感文本/配置，公网发布应加访问控制、TLS、反向代理和必要的认证，不应默认对所有人开放。

## 关键认识

- IT-Tools 把 UUID、格式转换等常用小工具集中到自建 Web 页面，支持分类和搜索，适合个人/小团队日常使用。
- Docker 部署简单，但公网发布仍需反向代理/TLS/访问控制；不能因为工具“只是小工具”就忽略敏感输入和暴露面。
- 有公网 IP、备案云主机、无公网 IP 的发布路线不同；Cloudflare Tunnel 可减少源站公网暴露，但仍有国内访问速度和合规边界。
- 文章中的 Docker 命令、端口和发布配置未完整保留，具体部署应以当前 IT-Tools 文档为准。

## 来源与依据

- 个人原始文章：**《使用docker基于IT-Tools搭建自己的在线工具箱》**，WordPress Post ID `10142`，原文 URL：`https://blog.tangwudi.com/technology/docker10142/`。本页依据原文对 IT-Tools Docker 部署、分类/搜索和公网发布方式的说明整理。
- 性质与范围：文章是作者在特定 Docker 和网络环境下的简短实践；当前输入未保留完整命令/截图，本页未补写或外部核实当前项目功能。

## 相关知识

- [Nginx Proxy Manager：Docker 反向代理、证书与高级配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论反向代理；本页补充 IT-Tools 的发布入口。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 传输协议与边缘入口端口；本页把 Tunnel 作为无公网 IP 发布方案。
- [自建文件分享工具：go-file、Pingvin Share 与轻量级分发边界](./self-hosted-file-sharing-tools.md)：该页讨论文件分享；本页讨论工具集合。
