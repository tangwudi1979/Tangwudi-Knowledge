---
title: "个人域名邮箱的发送链路：Amazon SES、Resend、Cloudflare 路由与 Gmail"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理个人域名邮箱的收发方案。Post ID 12258 先记录直接使用 Amazon SES 发送邮件的初始化、域名验证、DKIM/SPF/DMARC、MAIL FROM、SMTP 凭证和沙盒/生产访问门槛；后续 Post ID 12243 将补充 Cloudflare 电子邮件路由 + Resend + Gmail 的低成本收发方案。作者的核心判断是：自建完整邮件服务器在送达率、反垃圾和运维上代价很高，使用专业发信服务的 SMTP/API，再配合域名 DNS 验证，更适合个人低频使用；但国内邮箱仍可能显示“代发”提示，免费额度和生产访问政策也会变化。

## 详细内容

### Amazon SES 初始化与身份验证

作者从“Resend 最终也通过 Amazon SES 发信”出发，尝试直接使用 Amazon SES。前置条件是拥有 Amazon 账号（文章提到 root user 管理不同权限账号），进入 SES 控制台后先验证一个可接收验证邮件的邮箱，再添加要发送的域名和可选的 MAIL FROM 域。

域名验证需要在 DNS 供应商处添加 SES 给出的记录：

- **DKIM CNAME：** 用于证明发件域名的所有权和邮件签名；如果使用 Cloudflare DNS，CNAME 应设为“仅 DNS”，不能开启代理（小橙云）。
- **MX 和 SPF：** 按 SES 提示添加；MX 记录优先级在文章中为 10，SPF 要与已有 SPF 记录合并，避免出现多条 SPF。
- **DMARC：** 按 SES 提示添加 DMARC 记录。
- **自定义 MAIL FROM（可选）：** 用于让退回邮件和信封发件人使用自己的子域，便于 SPF/DKIM/DMARC 对齐；不设置也可正常发信，只是邮件源代码中的 envelope sender 可能是 Amazon 的地址。

作者提醒，MAIL FROM 与收件人看到的 From 地址不同：From 是邮件头中显示的发件人，MAIL FROM/envelope sender 是 SMTP 层用于退信和错误通知的地址。收件人通常在查看邮件源代码时才能看到 MAIL FROM。若使用自定义 MAIL FROM，需要按 SES 提示添加对应 DNS 记录；文章中的完整记录值未保留，本页不补写。

### SMTP 凭证、沙盒与生产访问

SES 默认没有 SMTP 凭证，需要在 SMTP Settings 中创建 SMTP Credentials，保存用户名和密码，并取得 SMTP 服务器和端口。文章中的凭证只用于示例，不应写入知识页面。

SES 新账号通常处于沙盒状态，只能向已验证的邮箱发送邮件；若要向任意收件人发信，需要申请“生产访问”（Production Access）。作者提交了营销/交易用途和网站信息，但因其描述为低频回复访客邮件，申请被拒绝。作者据此认为：SES 的生产访问有审核门槛，适合已有业务或能说明合理用途的用户；个人只为偶尔发信时，Resend 等封装服务更简单。这个审核结果具有时间和账号背景，不能推断所有申请都会失败。

### SES 与 Resend 的代发差异

作者用 Gmail 客户端分别通过 SES SMTP 和 Resend SMTP 给 QQ 邮箱发信，观察到国内邮箱可能显示“代发”提示。对比邮件源代码后，作者认为当 From 地址与 MAIL FROM/实际发送地址不一致时，邮件会多出 `Sender` 等信息；国内邮箱可能据此提示代发，即使使用自定义 MAIL FROM，只要实际发送服务是国外域名，仍可能出现提示。作者也说明，他没有条件验证国内企业邮箱之间是否互通，因此“国内邮箱一定提示代发”不能作为普遍结论。

作者认为直接使用 SES 与使用 Resend 在最终发信链路上相近，Resend 是更简化的二传手；SES 的优势是发送量/服务能力，但需要 Amazon 账号、生产访问审核和更多 DNS 配置；Resend 的优势是注册和配置简单、个人免费额度足够低频使用。两者都不能保证邮件一定进入收件箱，仍受域名验证、内容、收件方策略和发送信誉影响。

### Cloudflare 电子邮件路由 + Resend + Gmail 方案

Post ID 12243 给出作者最终采用的低成本个人域名邮箱方案：**Cloudflare 电子邮件路由负责收信，Resend 负责用自己域名发信，Gmail 作为收件/发送客户端**。

- **收信：** Cloudflare 电子邮件路由把发往自己域名地址的邮件转发到 Gmail；作者此前尝试自建完整邮件服务器，发现不少收件方拒收或进垃圾箱，因此放弃自建，改为只处理收信路由。
- **发信：** Resend 是专业发信平台，通过域名验证和 DKIM 为发信背书；作者当时获得的免费额度为每天约 100 封、每月约 3000 封，适合低频个人使用。Resend 提供 API 和 SMTP 地址，Gmail 只是作为普通邮件客户端使用 Resend SMTP，不是用 Gmail 的“代发”功能直接冒充域名。
- **域名验证：** 在 Resend 中添加域名后，需要按提示在 DNS 添加 DKIM、SPF、MX 等记录。若域名已启用 Cloudflare 电子邮件路由，已有 MX 和 SPF 记录：Resend 的验证 MX 优先级需低于/让位于现有邮件路由 MX（文章示例为 10），SPF 只能有一条，应把 Resend 的 `include:...` 合并进原 SPF，而不是新增第二条 SPF。作者也提到可先临时停用/删除已有 SPF/MX，验证后再按合并方式恢复，但这是其操作顺序，不是唯一做法。
- **发信测试：** 添加并验证自己域名下的发件地址后，在 Gmail 中配置 Resend SMTP，发件人使用自己域名地址给 QQ 邮箱测试；国内邮箱可能显示“代发”或返回路径，但邮件能进入收件箱。作者通过邮件源代码分析 DKIM 签名：Resend/Amazon SES 链路的 DKIM 与域名 DNS 中的公钥匹配，证明域名和实际发送服务；不同邮箱客户端对 `Sender`/返回路径的显示方式不同。
- **与 Gmail 代发的区别：** 作者认为 Gmail 免费账号直接“以自己域名代发”缺少自己域名的 DKIM 验证，容易失败或进垃圾箱；Resend 通过域名 DKIM/SPF 让收件方验证发件域。但 Resend 仍是第三方发信服务，邮件最终可能经 Amazon SES 等基础设施发出，国内邮箱仍可能提示代发。
- **替代服务：** 作者提到 Brevo 也提供类似发信服务，且其当时免费额度更高（文章称每天 300 封），但返回路径/代发显示不同；选择应看额度、域名验证、客户端兼容和收件方表现。

当前输入未保留完整 DNS 记录、Resend API Key、SMTP 地址和截图，本页不补写敏感信息或具体记录值。文章中的免费额度、MX 优先级和国内邮箱提示均具有时间与服务商背景，需以当前官方文档和实际测试为准。

### Cloudflare 电子邮件路由：自定义域名邮箱小号

Post ID 11562 介绍 Cloudflare 的“电子邮件路由”（Email Routing）：把自定义域名下的任意前缀（如 `xxx@example.com`）转发到真实目标邮箱，实现隐藏真实地址、按用途创建多个别名、随时更换前缀。作者认为它很适合“只需要收信”的个人域名邮箱，比在家庭宽带上自建 poste.io 等邮件服务器更省事，也不暴露源站。

配置流程：

1. 在 Cloudflare 域名后台进入“电子邮件—电子邮件路由”，开始设置；
2. 填写自定义地址前缀和目标邮箱，创建并继续；
3. 在目标邮箱中点击 Cloudflare 验证邮件；
4. 按提示配置 MX 记录和 DMARC TXT 记录，点击“添加记录并启用”；
5. 在“路由规则”添加/编辑/删除自定义地址，在“目标地址”管理绑定邮箱；也可为子域启用邮件路由。

作者遇到 Cloudflare 界面在验证后跳回开始页的 bug，重新走流程/换一个自定义地址后才看到 MX/DMARC 配置页；这属于其当时界面体验，不是通用流程。当前输入未保留完整 DNS 记录值和截图，本页不补写。

**发信边界：** Cloudflare 电子邮件路由主要负责收信和转发，不提供完整的域名发信身份。若要使用自定义地址发信，作者尝试 Gmail“代发”：部分收件方能收到但显示“代发”（Gmail/QQ），Outlook/网易等可能进垃圾箱，企业邮箱甚至可能提示身份验证失败。因此作者认为它适合收信/联系方式，不适合作为可靠的域名发信方案；真正发信仍应使用 SES/Resend 等带 DKIM/SPF 验证的服务。Cloudflare 路由与 SES/Resend 的 MX/SPF 记录可能冲突，实际配置需协调。

## 关键认识

- 自建完整邮件服务器的送达率和运维成本很高；使用 SES/Resend 等专业发信服务，重点是把域名身份验证和 SMTP/API 接入做好。
- DKIM、SPF、DMARC、MX 和可选 MAIL FROM 各自解决不同问题；SPF 只能有一条，Cloudflare 代理记录不适合用于邮件验证 CNAME。
- SES 新账号常处于沙盒，生产访问需要说明用途；作者的低频个人用途申请被拒，说明其门槛并非自动通过。
- From 与 MAIL FROM/envelope sender 不一致可能导致 `Sender` 和“代发”提示；国内邮箱的具体判断规则因服务商而异。
- SES 与 Resend 最终都可能通过 Amazon SES 发信，选择取决于账号门槛、免费额度、配置复杂度和使用频率。
- Cloudflare 电子邮件路由负责收信、Resend 负责用自己域名发信、Gmail 作为客户端，是个人低频域名邮箱的低成本组合；自建完整邮件服务器的送达率成本更高。
- 已启用 Cloudflare 邮件路由时，Resend 的 MX 优先级和 SPF 合并必须与现有记录协调；SPF 只能有一条，不能简单叠加。
- Resend 通过域名 DKIM/SPF 提升可信度，但国内邮箱仍可能显示代发；Gmail 仅作为 SMTP 客户端不等于使用 Gmail 代发。
- Cloudflare 电子邮件路由适合按用途创建自定义域名收件别名并转发到真实邮箱，隐藏真实地址、便于更换前缀；主要解决收信，不解决可靠发信。
- 启用邮件路由需配置 MX/DMARC 并验证目标邮箱；与 SES/Resend 的 MX/SPF 可能冲突，需要按当前 DNS 记录协调。
- Gmail 代发自定义地址仍可能显示代发或进垃圾箱；可靠发信应使用带域名 DKIM/SPF 的专业发信服务。

## 来源与依据

- 个人原始文章：**《使用Amazon SES代发邮件之详细教程》**，WordPress Post ID `12258`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12258/`。本页依据原文对 SES 初始化、邮箱/域名验证、DKIM/SPF/DMARC、MAIL FROM、SMTP 凭证、沙盒/生产访问和 SES/Resend 对比的说明整理。
- 性质与范围：文章是作者在特定 Amazon SES 账号、DNS 供应商和测试邮箱环境下的实践；当前输入未保留完整 DNS 记录、截图和邮件原文，本页未补写或外部核实当前 SES 政策。
- 个人原始文章：**《使用cloudflare+resend+gmail打造免费的个人级企业邮箱》**，WordPress Post ID `12243`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12243/`。本页依据原文对 Cloudflare 电子邮件路由、Resend 免费额度/域名验证/SMTP、Gmail 客户端、DKIM 分析和国内代发提示的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare、Resend、Gmail 和国内邮箱环境下的实践；当前输入未保留完整 DNS 记录、API Key 和截图，本页未补写或外部核实当前额度/政策。
- 个人原始文章：**《使用cloudflare打造使用你自己域名后缀的邮箱小号》**，WordPress Post ID `11562`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter11562/`。本页依据原文对 Cloudflare 电子邮件路由、目标邮箱验证、MX/DMARC、路由规则、子域和 Gmail 代发边界的说明整理。
- 性质与范围：文章是作者在特定 Cloudflare 邮件路由、Gmail 和国内邮箱环境下的实践；当前输入未保留完整 DNS 记录/截图，本页未补写或外部核实当前界面/政策。

## 相关知识

- [WordPress 邮件机制与多节点发送控制](./wordpress-mail-control-multinode.md)：该页讨论 WordPress 内部邮件发送和节点隔离；本页讨论外部发信服务的域名验证和 SMTP 接入。
- [Cloudflare Tunnel：传输协议与边缘入口端口](./cloudflare-tunnel-transport-and-edge-ports.md)：该页讨论 Cloudflare Tunnel 的传输协议与边缘入口端口；本页涉及 Cloudflare DNS 的邮件记录配置边界。
- [自部署与托管服务的取舍：以 Umami 迁移为例](./self-hosted-vs-managed-service-tradeoffs.md)：该页讨论自建与托管服务的维护成本；本页是邮件服务从自建转向 SES/Resend 的案例。
