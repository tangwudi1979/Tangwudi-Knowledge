---
title: "poste.io 自建邮件服务器：端口、DNS 认证、Docker 与投递边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者在家庭数据中心自建域名邮箱的过程：比较 EwoMail、Postal、mailcow 等方案后选择 poste.io，并梳理 SMTP 25 端口的入站/出站、A/MX/SPF/DKIM/DMARC/PTR 记录、Docker 部署、反向代理、Web 管理和邮件评分。作者的实际结论是：家庭宽带可以在没有 80/443/4190 的情况下搭建并收发邮件，但没有 rDNS/PTR 会严重影响向 Gmail、QQ 等大型服务商投递；若要认真运营邮件服务器，更适合使用支持 rDNS 的 VPS。本页是特定网络与版本环境下的实践，不构成绕过运营商限制或保证邮件送达的建议。

## 详细内容

### 软件选择与 poste.io 功能范围

作者的需求包括 Webmail、邮件收发、Docker 部署和较低资源占用。EwoMail 因依赖已结束生命周期的 CentOS 7/8 而在安装脚本上遇到问题；Postal 等功能偏单一，mailcow 等功能又较重，最终选择 poste.io。

文章列出的 poste.io 能力包括 SMTP、IMAP、POP3、反垃圾邮件、防病毒、Web 管理、Webmail、SPF/DKIM/DMARC/SRS、ClamAV、RSPAMD、Roundcube、Sieve 重定向/自动回复/过滤、邮箱配额、系统管理员/域管理员/邮箱所有者权限、Microsoft/Thunderbird 自动发现、域和邮件服务器诊断，以及加盐 SHA512 密码哈希。功能清单属于文章对 poste.io 的介绍，具体版本差异需另行确认。

### SMTP 25 端口与可选端口

文章把端口分为两类：

- **25 端口是邮件服务器的核心：** `outbound` 是发信服务器访问对方服务器的 25 端口，`inbound` 是其他服务器访问本机 25 端口。发信时 outbound 必须可用，收信时 inbound 必须可用。
- **110、143、587、993、995：** 主要用于邮件客户端的 POP3/IMAP/SMTP 及其 TLS 连接；缺失时只是对应客户端方式不可用，仍可通过 Webmail 收发。
- **80、443、4190：** 作者的家庭宽带环境没有这些端口，但邮件仍可正常收发；Let's Encrypt 自动申请可能需要 443，4190 属于可选功能。

作者还解释，云服务商常封锁云主机的 25 端口 outbound 以防止垃圾邮件；即使 outbound 被封，inbound 25 仍可能接收其他邮件服务器投来的邮件。由于作者使用的轻量云主机无法申请解封，最终改用家庭宽带部署。

### 域名解析与邮件认证记录

作者要求先在域名服务商处配置邮件相关记录：

- **A 与 MX：** 让域名和邮件服务器地址能够被解析并接收邮件；
- **SPF（可用 SPF 或 TXT）：** 声明允许发信的主机；
- **DKIM（TXT）：** 在 poste.io 中生成密钥后，把公钥写入 DNS，用于验证邮件签名；
- **DMARC（TXT）：** 基于 SPF/DKIM 规定验证失败时的处理策略，如 `none`、`quarantine`、`reject`，并可设置汇总/失败报告邮箱；
- **PTR/rDNS：** 接收方按发信 IP 反查域名并与发件人域名比对；PTR 与发件域名不一致或缺失会影响邮件评分。

文章指出 CNAME 记录只是方便客户端记忆，不是收发的必需项；如果邮箱后缀使用二级域名，MX/SPF 等记录的 `@` 也要相应调整。家庭宽带使用动态公网 IPv4 时，需要把出口地址同步到 DNS 服务商，作者用爱快的动态域名工具完成。

### rDNS 与投递评分边界

作者通过邮件评分工具观察到，自己家庭宽带无法配置 PTR，是最大的扣分项；PYZOR_CHECK 等内容真实性相关评分也可能扣分。作者的实测结果是：163 和 139 邮箱可以收到，Gmail 和 QQ 收不到，连进入垃圾箱都没有。作者据此认为，评分工具只能作为参考，真正能否进入收件箱还受 rDNS、IP、黑名单、内容和收件方策略影响；如果要稳定发信，应优先考虑支持 rDNS 的 VPS，而不是只优化 SPF/DKIM/DMARC。

### Docker 部署与反向代理

文章的 Docker 参数重点包括：

- `--hostname` 指定邮件服务器公网域名，对应 MX 记录值；
- 环境变量控制 ClamAV、RSPAMD、Roundcube 等功能开关；
- 配合反向代理时设置 `HTTPS=OFF`，关闭 HTTP 到 HTTPS 的重定向，并由反向代理负责外部 HTTPS；
- 挂载 `/docker/poste.io/data` 到 `/data` 保存数据，并挂载 `/etc/localtime` 同步时区；
- 使用 `analogic/poste.io` 镜像（作者说明免费版/专业版镜像名有区别）。

文章建议：有公网 IP 的云主机除 Webmail 的 8080/8443 可按环境调整外，其余宿主机映射端口尽量保持文章中的值；家庭宽带内网部署时，宿主机端口可按自己的路由器端口映射调整。当前输入未保留完整 `docker run` 命令、端口表和参数值，本页不补写。

### 初始化、DKIM 与 TLS 证书

首次进入 poste.io 管理页面时，需要设置邮件服务器公网域名（如 `mail.example.com`）、管理员邮箱和密码。随后在虚拟域中创建 DKIM key，将生成的主机记录和 TXT 值加入域名 DNS。

如果需要 SMTPs/IMAPs/POP3s 等加密客户端连接，还需设置 TLS 证书。poste.io 支持 Let's Encrypt 自动申请和手动上传；作者因家庭宽带没有 443，Let's Encrypt 失败，改用腾讯云免费证书并手动上传私钥和公钥证书。保存后界面可能没有明显成功提示，但证书文件会出现在映射目录的 `ssl` 文件夹中。当前输入未保留证书文件名和完整界面步骤。

### 公网发布与接收-only 替代

作者沿用 NPM、宝塔非 443、备案云主机和 Cloudflare Tunnel 等管理页面/Webmail 发布路线；其中 Tunnel 在没有公网 IP 时也可用，但文章也强调邮件服务器本身的 25 端口入站/出站和 DNS 记录不能由 Tunnel 替代。作者最后指出，如果只需要收邮件，Cloudflare 电子邮件路由比自建完整邮件服务器更简单。

## 关键认识

- 自建邮件服务器的核心网络条件是 25 端口入站/出站；80/443/4190 和部分客户端端口缺失会影响 Webmail/自动证书/客户端协议，但不必然阻断基础邮件收发。
- A/MX、SPF、DKIM、DMARC 和 PTR 各自解决不同问题；家庭宽带最难补的是 PTR/rDNS，它直接影响大型服务商对发信来源的判断。
- 作者的家庭宽带实践能向 163/139 投递，但 Gmail/QQ 拒收，说明“能发出 SMTP 连接”不等于“能进入收件箱”，不能把 DNS 记录配置当作投递保证。
- poste.io 的 Docker 部署、反向代理和证书配置要区分 Web 管理/Webmail 与邮件协议端口；Let's Encrypt 可能依赖 443，手动证书是可替代路径。
- 只收邮件时，Cloudflare 电子邮件路由更简单；需要完整收发和可控邮箱时，poste.io 仍需面对网络、rDNS 和运维边界。

## 来源与依据

- 个人原始文章：**《搭建基于poste.io的邮件服务器》**，WordPress Post ID `970`，原文 URL：`https://blog.tangwudi.com/technology/docker970/`。本页依据原文对软件选择、端口、SMTP 流程、DNS 认证、邮件评分、Docker、初始化、DKIM/TLS、反向代理和后续建议的说明整理。
- 性质与范围：文章是作者在家庭宽带、动态公网 IPv4、poste.io Docker 和反向代理环境下的实践；当前输入未保留完整命令、端口表、界面截图和证书参数，本页未补写或保证当前版本行为。

## 相关知识

- [个人域名邮箱的发送链路：Amazon SES、Resend、Cloudflare 路由与 Gmail](./personal-domain-email-ses-resend.md)：该页讨论托管发信与收件别名；本页讨论完整自建 SMTP/IMAP/Webmail 服务。
- [家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy](./home-dns-split-routing-dnsmasq-smartdns.md)：该页讨论家庭 DNS；本页涉及 MX/SPF/DKIM/DMARC/PTR 记录。
- [Cloudflare Zero Trust：Tunnel、Connector、Routes 与 Access 访问控制](./cloudflare-zero-trust-access.md)：该页讨论 Tunnel；本页提醒 Tunnel 不能替代邮件协议的 25 端口和 DNS 认证。
