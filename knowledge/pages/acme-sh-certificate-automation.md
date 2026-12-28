---
title: "acme.sh 与 ACME 协议：SSL 证书自动申请、验证、部署和续期"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章从作者收到的 SSL 证书过期提醒出发，介绍用 `acme.sh` 自动管理 Let’s Encrypt/ZeroSSL 等 CA 证书的实践。文章先说明 ACME 协议的域名验证和证书签发流程，再比较 HTTP-01、DNS-01、TLS-ALPN-01 三种挑战方式，随后记录脚本/Docker 安装、CA 选择、证书申请、`install` 部署、Docker 环境传递、升级和调试。作者选择 `acme.sh` 的原因是轻量、依赖少，适合只需要把证书更新到本地目录的场景；它不等于 CDN 上证书的自动管理方案。

## 详细内容

### ACME 协议与挑战方式

ACME 是自动管理 SSL/TLS 证书获取、安装和更新的协议，核心包括验证域名所有权，以及生成、签发和管理证书。`acme.sh` 是一个用 Shell 实现的 ACME 客户端；其他客户端还包括 certbot、lego。作者认为 certbot 与 Nginx/Apache 的集成更完整，`acme.sh` 则更轻量、依赖少；如果使用宝塔、1Panel 等面板，通常已集成 ACME 功能，不一定需要单独配置 `acme.sh`。

文章介绍三种主要域名验证方式：

- **HTTP-01（webroot）：** 在目标域名的 `.well-known/acme-challenge` 路径提供验证文件，由 ACME 服务器通过 HTTP 访问；适合已有 Web 服务器且能提供该路径的站点。`standalone` 模式会临时启动 Web 服务器监听端口，但要求端口空闲，通常不如 webroot 实用。
- **DNS-01：** 在域名 DNS 中添加 ACME 服务器指定的 TXT 记录；不需要暴露 HTTP 端口，适合无法控制目标服务器或需要泛域名证书的场景，但必须有 DNS 写入权限。手动添加 TXT 和通过 DNS 供应商 API 自动添加都属于这一类。
- **TLS-ALPN-01：** 通过 `acme-tls/1` ALPN 在 TLS 握手阶段完成验证；不需要 HTTP 端口，但需要精确控制 TLS 配置并占用 443 端口。

作者强调，证书续期时 ACME 服务器会再次按申请时的方式验证域名所有权，因此 `.well-known` 路径或 DNS 记录/API 权限需要持续可用。HTTP-01 一般只能验证单个主机名；泛域名证书必须使用 DNS-01。Cloudflare 的 DNS API 还区分 Global API Key（`CF_Key` + `CF_Email`）和区域 API Token（`CF_Token`），作者提醒不要混用。

### 安装、CA 与证书文件

`acme.sh` 可以通过脚本、GitHub、`git clone` 或 Docker 安装。脚本安装默认会放到用户目录下的 `.acme.sh`，并尝试创建每日检查证书的 cron 任务；作者在自己的环境中发现 alias 没有自动生效，因此额外说明了手动创建 alias。安装前应确保系统根证书列表较新，否则 HTTPS 连接和签发可能失败。文章中的完整安装命令在当前摄入输入中没有保留，本页不补写具体参数。

`acme.sh` 曾默认使用 ZeroSSL；作者更倾向切回 Let’s Encrypt，因为 ZeroSSL 首次使用通常要求有效邮箱验证。作者建议提供真实邮箱，以便接收证书到期或安全通知；即使某些 CA 不强制注册，也建议保留有效联系方式。文章还说明初次申请后通常会在域名目录生成私钥、证书、完整证书链和 CA 证书文件；续期时会更新证书/链文件，CA 文件也可能因更换 CA 或中间证书变化而更新。`acme.sh` 内部目录不推荐被其他程序直接引用，应该用 `install` 参数把证书部署到实际服务使用的路径。

### 申请、部署与运维

文章区分了脚本方式和 Docker 方式：脚本方式可直接在宿主机申请；Docker 方式可让 `acme.sh` 以容器运行，再通过 `docker exec` 执行申请，或使用一次性容器命令。作者认为 Docker 方式配合 DNS API 验证较方便，但具体命令和路径需要按环境调整。

证书部署时，`acme.sh` 的 `install` 参数会把证书复制到 Nginx、Apache 或其他目标位置，并让后续续期继续更新这些目标文件；直接 `cp` 内部证书目录不是推荐做法。Nginx 通常使用证书和私钥（中间证书可合并），Apache 通常需要证书、私钥和单独的中间证书。对于 Docker 中的 Nginx/Apache，作者提到需要标签、环境变量和 acme.sh 的 Docker 部署参数；这部分较复杂，文章只做了提示，未展开完整实现。

运维方面，文章介绍了升级 `acme.sh`、开启/关闭自动升级、`--debug 2` 调试和查看证书信息等操作。作者最后指出，`acme.sh` 也可以配合 Syncthing 等同步方案做“统一签发中心 + 多节点分发”，但文章没有展开，属于延伸思路而非已实践结论。

### OHTTPS：跨宝塔/云 CDN 的证书一站式部署

Post ID 11472 介绍 OHTTPS 作为证书一站式管理工具：它通过域名 API、SSH/面板 API、云供应商 API 等对接多个部署位置，自动申请/续期 Let’s Encrypt 证书并更新宝塔站点、腾讯云 CDN 等资源。作者使用它，是因为腾讯云/阿里云免费证书有数量和有效期限制，而手动把同一张 Let’s Encrypt 证书上传到多个 CDN/反代资源非常繁琐。

文章中的流程：

- 注册 OHTTPS、添加域名（作者建议泛域名），通过 CNAME 验证（免 DNS 授权）或 DNS API 授权；CNAME 方式更安全但 CNAME 需保留，DNS API 更方便但需供应商凭证（Cloudflare 需 Global API Key）。
- 创建/下载证书和私钥，进入证书管理控制台；
- 添加宝塔面板节点：获取面板 API/SSH 信息，在 OHTTPS 配置部署目标；在宝塔站点 SSL 中配置证书；
- 添加腾讯云 CDN 节点：获取 SecretId/SecretKey，在腾讯云 CDN 配置 HTTPS 和关联证书，再把 CDN 域名/节点加入 OHTTPS；
- 设置证书到期前通知、自动更新和更新后自动部署时间。

作者提醒，使用国内云服务通常要求域名备案；OHTTPS 不是免费服务，按节点/更新次数计费，其价格和免费额度具有时间背景。OHTTPS 的证书来自 Let’s Encrypt，受 Let’s Encrypt 自身限制；它不等同于 Cloudflare 自签 15 年源站证书，后者只适合 CDN 回源不校验证书的受控场景，不能替代公网客户端信任的证书。文章中的 API 凭证、节点和费用未保留，本页不补写。

## 关键认识

- ACME 的核心是域名验证和证书签发/续期；HTTP-01、DNS-01、TLS-ALPN-01 在端口、DNS 权限和适用场景上不同。
- 泛域名证书通常需要 DNS-01；续期时验证方式必须继续可用，DNS API 凭证和 Cloudflare 的 Key/Token 类型不能混用。
- `acme.sh` 的内部证书目录不应直接作为服务配置路径，应通过 `install` 部署，让后续续期同步到实际使用位置。
- Docker 中的 Nginx/Apache、CDN 上的证书和本地目录证书是不同部署场景；`acme.sh` 主要解决本地可写证书的自动续期，不自动覆盖 CDN 证书管理。
- 文章中的完整命令和配置在当前输入中没有保留，具体操作应以当前 `acme.sh` 文档和环境为准。
- OHTTPS 通过 API/SSH 把 Let’s Encrypt 证书自动部署到宝塔、云 CDN 等多个节点，适合证书数量多、部署位置多的场景；需域名验证、节点授权和按量/节点费用。
- CNAME 验证需保留记录，DNS API 授权更方便但凭证敏感；国内云服务通常要求备案。OHTTPS 受 Let’s Encrypt 限制，不能与自签源站证书混为一谈。

## 来源与依据

- 个人原始文章：**《告别”SSL证书即将过期”的烦恼：acme.sh原理介绍及详细使用教程》**，WordPress Post ID `12627`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12627/`。本页依据原文对 ACME、HTTP-01/DNS-01/TLS-ALPN-01、安装、CA、证书文件、申请/部署、Docker 和运维的说明整理。
- 性质与范围：文章是作者在特定 Debian/云主机、`acme.sh` 和 DERP 证书场景下的教程；当前输入未保留完整命令、配置和截图，本页未补写或开展外部核实。
- 个人原始文章：**《SSL证书一站式管理工具OHTTPS使用教程》**，WordPress Post ID `11472`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11472/`。本页依据原文对 OHTTPS 域名验证、宝塔/腾讯云 CDN 节点、自动更新、费用和证书限制的说明整理。
- 性质与范围：文章是作者在特定 OHTTPS、宝塔、腾讯云 CDN 和证书额度环境下的实践；当前输入未保留完整 API/截图，本页未补写或外部核实当前价格/政策。

## 相关知识

- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Tunnel 传输协议和边缘入口端口；本页补充 Tunnel 或本地服务证书的自动续期。
- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./debian-disk-space-cleanup.md)：该页讨论主机维护；本页补充证书文件的长期自动更新和部署边界。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建服务的长期维护；本页是证书自动化这一具体维护任务。
