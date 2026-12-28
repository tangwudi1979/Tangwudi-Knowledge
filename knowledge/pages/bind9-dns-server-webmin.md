---
title: "Bind9 DNS 服务器：Docker/Webmin 部署、转发、递归与区域边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者用 Docker 镜像 `eafxx/bind` 和 Webmin 界面搭建可控 Bind9 DNS 服务器，作为家庭数据中心的内网 local DNS 或实验环境 DNS。配置重点是上游转发器、监听地址、允许递归查询的网段、递归开关和 DNSSEC 验证选项；作者同时指出，单纯需要本地 DNS 转发、DoH/DoT 或广告过滤时，AdGuard Home 往往比完整 Bind9 更简单。本页保留作者在特定镜像、Webmin、内网和反向代理环境下的配置经验，不补写未保留的截图和代码。

## 详细内容

### 使用场景与工具取舍

作者把自建 DNS 的典型需求分为几类：

- 内网实验环境需要自定义测试域名，统一把测试机指向可控 DNS，避免逐台修改 hosts；
- 作为内网设备的 local DNS，随时添加自定义解析，并把部分被 DNS 污染的域名转发到安全 DNS；
- 作为自己域名的二级/三级域名授权 DNS。

作者承认路由器上的 dnsmasq 已能实现大部分功能，但为了家庭数据中心的完整性仍选择独立 DNS 服务器。文章同时提醒：如果只是需要本地 DNS 转发器，直接使用 AdGuard Home 更省事，并能提供 DoH、DoT 和广告过滤；Bind9 更适合需要区域、授权或实验控制的场景。

### Docker/Webmin 部署参数

作者使用 Docker Hub 上的 `eafxx/bind` 镜像，通过 Webmin 提供的 BIND 管理界面操作。文章称镜像所带 Bind 版本为 `9.1.6`，但版本属于该文章的时间背景。部署参数中与访问和管理直接相关的包括：

- Webmin 访问端口，可按实际情况修改；
- 启用 Webmin 访问；
- 设置 Webmin 登录密码，默认用户名是 `root`；
- 放在反向代理后时禁用 Webmin 的 SSL，因为作者让反向代理处理外部 HTTPS；
- 指定反向代理对应的域名和端口，否则管理界面可能无法通过代理访问；
- 备案云主机使用 443，家庭宽带使用实际反向代理端口。

当前摄入输入未保留完整 Docker 命令、镜像标签、挂载路径和端口参数，本页不补写具体命令。

### 转发器与递归查询边界

进入 Webmin 的“服务器 → BIND DNS 服务器”后，作者按内网 DNS 场景配置：

- **转发和传输：** 在转发器填入上游 DNS，例如 `223.5.5.5` 或 `8.8.8.8`（作者注明使用后者可能需要相应网络条件）。选项对应 BIND 的 `forward` 参数：`forward first` 表示转发器无响应时 DNS 服务器自行查询，`forward only` 表示只使用转发器；文章称默认是 first。
- **地址和拓扑：** 设置监听地址与端口，默认端口通常无需修改；`any` 表示任意地址，也可限定具体接口。`Allow recursive queries from` 应选择列出的网段并填入内网 IP 段，也可填 `any`，但作者提醒这表示接受所有来源的递归查询。
- **杂类选项：** 是否响应客户端递归查询。作为内网 local DNS 可保持 `yes`；作为公网授权 DNS 且不提供递归时应改为 `no`；如果公网服务器还要接受递归查询，则应设为 `yes`，并同时配置 `allow-recursion` 限定客户端范围，以及 `recursive-clients` 限制最大并发递归客户端数量。

这些选项共同决定 Bind9 是内网解析器、转发器还是公网授权服务器；不能只设置转发器而忽略递归访问范围。

### DNSSEC、区域与重启

作者在 Webmin 的 `DNSSEC Verification` 页面看到两个 DNSSEC 相关选项，并建议按截图修改，否则可能出现报错。由于当前输入没有保留选项名、报错文本和修改后的值，本页不补写具体设置。

完成配置后需要重启 Bind9 容器，使其成为可用的内网 local DNS。若要为测试域名提供解析，还需要创建对应区域；作者没有在本文展开区域文件格式，而是让读者参考其他教程。文章也未提供完整区域文件或域名记录。

### 公网访问与反向代理

若要把 Webmin 管理页面发布到公网，作者沿用 NPM、宝塔非 443 端口、备案云主机和 Cloudflare Tunnel 等路径；其中 NPM/宝塔适合有公网 IP 但无法使用合法 443 的环境，备案云主机适合已有备案的场景，Tunnel 适合没有公网 IP 的环境，也是作者更推荐的方式，因为无需直接在公网上运行 HTTPS。该建议只针对管理界面的发布，不等于建议把递归 DNS 服务无边界地开放给公网。

## 关键认识

- Bind9 适合需要可控区域、实验域名或授权 DNS 的场景；如果目标只是本地转发、DoH/DoT 和广告过滤，作者明确认为 AdGuard Home 更简单。
- 转发器配置中的 `forward first`/`forward only` 与递归开关、允许递归来源共同决定解析行为，不能只看上游地址。
- 公网授权 DNS 与公网递归 DNS 的边界不同：不提供递归时应关闭递归，提供递归时则需限制 `allow-recursion` 和并发数量。
- 文章中的镜像版本、Webmin 选项、DNSSEC 修改和区域配置具有版本背景；当前输入未保留截图和完整配置，不能据此直接生成生产配置。

## 来源与依据

- 个人原始文章：**《搭建基于bind9的DNS服务器》**，WordPress Post ID `1050`，原文 URL：`https://blog.tangwudi.com/technology/docker1050/`。本页依据原文对使用场景、`eafxx/bind`、Webmin 参数、转发器、递归范围、DNSSEC 提示、区域和公网发布路线的说明整理。
- 性质与范围：文章是作者在特定 Docker 镜像、Webmin、内网 DNS 和反向代理环境下的实践；当前输入未保留 Docker 命令、Webmin 截图、DNSSEC 选项名和区域文件，本页未补写或外部核实当前版本行为。

## 相关知识

- [家庭 DNS 国内外分流与加密中继：dnsmasq、SmartDNS 与 dnscrypt-proxy](./home-dns-split-routing-dnsmasq-smartdns.md)：该页讨论家庭 DNS 分流和加密中继；本页补充独立 Bind9/Webmin 的区域与递归配置。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论管理界面的反向代理发布路径。
- [宝塔 Nginx 非 443 端口反向代理：站点、SSL 与转发边界](./baota-nginx-nonstandard-port-reverse-proxy.md)：该页讨论端口受限时的 Web 管理页面发布。
