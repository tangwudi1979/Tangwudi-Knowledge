---
title: "家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者在家庭网络中折腾软路由的两段实践：一是用低功耗 NanoPi R2S Plus 搭配官方 FriendlyWrt，替换待机约 20W 的 J2900 x86 小主机，比较 NanoPi 型号、固件和 SD/eMMC/USB 刷机方式，记录 eMMC 刷写、OpenClash 依赖冲突和双重 NAT 问题；二是把退役 J2900 小主机刷入 X-WRT，作为未来主路由替代方案，记录镜像/引导、x86 克隆到本地盘、网络/防火墙、Docker 与常用服务。本页是作者在特定硬件、固件版本和网络拓扑下的实践，不是通用路由器选型或刷机规范。

## 详细内容

### 为什么选择低功耗 ARM 软路由

作者此前用退役 J2900 x86 小主机运行 X-WRT，性能足够、系统稳定，但它不是主要科学访问设备，长期待机 20W 以上，利用率很低。作者希望找到价格不高、体积小、功耗低、可长期开机、同时能运行 OpenWrt 类固件和插件的设备，最终选择 NanoPi R2S Plus。

作者对 NanoPi 系列的选购思路是：

- **R2S / R2S Plus：** 预算有限、轻度使用，足够稳定省心；
- **R3S：** 希望多跑一些服务时的平衡选择；
- **R4S / R4SE：** 多用户、高负载旁路、ZeroTier、广告过滤等场景；
- **R5S：** 高带宽、多网口、透明代理或软路由聚合，价格更高但更耐用。

作者选择 R2S Plus 的理由是：自己的实际带宽需求不高，主要是网页、搜索和对话类使用；R4S/R5S 性能过剩；R2S Plus 有 Type-C 供电、内置 eMMC，可从 eMMC 引导，价格不到 300 元。文章中的“科学访问”是作者个人网络环境用语，本页不展开规避网络限制的配置。

### FriendlyWrt 与其他固件

作者把 FriendlyWrt 描述为友善基于 OpenWrt 定制的官方固件，包含针对 NanoPi 的驱动适配、图形界面和常用插件，适合希望开箱即用、少折腾的用户。FriendlyWrt 固件按硬件型号区分，不能混刷；作者建议先按具体型号从官方页面下载。

如果希望更多控制和定制，也可以选择 X-WRT、ImmortalWrt 等社区固件；作者认为“想稳用 FriendlyWrt，想玩用社区版本（TF 卡引导）”。此外，友善还提供 buildroot、Debian/Ubuntu core、friendlywrt-focal、openmediavault 等官方支持系统，适合轻量服务器、旁路由、边缘网关或 NAS 场景，但有的没有 Web 管理界面，需要命令行操作。

FriendlyWrt 完整版与 minimal 精简版的主要区别是是否预装 Docker；精简版还精简了部分命令行和网络工具，需要时可通过 opkg 补装。作者不建议在内存小于 2GB 的设备上跑 Docker，也不建议在 TF 卡上频繁运行 Docker，因为内存和随机 I/O 容易成为瓶颈；如果确实需要 Docker，最好有 eMMC 或 USB 3.0 外置存储，或直接选择更高端型号。

### SD 卡、eMMC 与刷机方式

作者把固件分成三类：

- **01_SD 卡固件：** 直接从 TF 卡启动运行；
- **02_SD 卡刷机固件（SD-to-eMMC）：** 先从 TF 卡启动，再用 eflasher 把系统刷入 eMMC；
- **03_USB 线刷固件（USB-to-eMMC）：** 电脑通过 USB 连接设备，把固件刷入 eMMC。

TF 卡刷写可使用 Balena Etcher 等工具把 `.img` 写入卡；作者建议 8—32GB 卡即可，系统镜像通常只有几百 MB，剩余空间作为 overlay；卡的品质和速度比容量更重要。eMMC 则被视为固定盘，适合长期运行系统，不适合频繁换系统；一旦引导损坏，需要 TF 卡、USB maskrom 或串口等外部手段恢复，处理成本高。

作者认为 eMMC 启动优先选择官方 FriendlyWrt，因为驱动、分区和引导适配更完整；第三方固件即使可用，也可能在 eMMC 引导、分区布局或驱动支持上有差异。eMMC 刷写方式按推荐程度排序：

1. TF 卡启动 FriendlyWrt，在 Web 界面的“eMMC 刷机助手”上传镜像并刷写，最简单；
2. TF 卡启动官方 eFlasher 镜像，通过图形界面/VNC 刷写，可安装到 eMMC、USB 或 M.2，但流程更复杂；
3. 电脑通过 USB OTG 线刷，需要 maskrom、专用工具和驱动，作者最不推荐，除非前两种方式不可行。

### eMMC 刷写中的关键注意事项

作者在 eFlasher 中特别提醒两个选项：

- **start automatically at startup：** 让设备插入 TF 卡后自动进入上次刷写流程，适合批量或无人值守；普通手动刷写不必勾选。
- **disable overlay filesystem：** 决定刷入 eMMC 的系统运行时是否启用 Overlay 文件系统。默认不勾选时，配置修改可以持久保存；如果勾选，系统可能变成只读，配置无法写入，某些 minimal 固件甚至可能启动失败。作者建议长期使用的系统不要勾选。

作者还强调，eFlasher 显示刷写成功后不能直接拔电：应先点击 Finish/Shutdown，或按提示弹出 TF 卡，让系统执行 sync、卸载分区、清理临时标记、刷新 U-Boot 启动参数等收尾工作。作者曾因直接断电导致 eMMC 启动失败，卡了三个小时；这是文章中最具体的操作教训。当前摄入输入没有保留完整命令、截图和镜像名，本页不补写刷机命令。

### 初始化与接口

R2S Plus 刷入 FriendlyWrt 后，LAN 口默认启用 DHCP，管理地址为 `192.168.2.1`，默认账号密码为 `root/password`；作者提醒进入后修改密码、按需切换中文界面。默认 SSH 已开放，不像某些固件需要手动开启。网络接口中，作者说明 R2S Plus 的 WAN 是 `eth0`，LAN 是 `eth1`；其他设置与 OpenWrt 系大致相同，缺少的软件包可用 opkg 安装。作者还指出 R2S Plus 的 CPU 不支持直接从 USB 或 M.2 引导，系统可以安装到外接存储，但引导仍必须落在 eMMC 或 TF 卡。

### OpenClash 依赖冲突

作者记录了 FriendlyWrt 上安装 OpenClash 时的一个坑：OpenClash 某些版本或 Web UI 的“依赖修复/更新核心”操作可能拉取与当前系统不完全兼容的 libcurl、libmbedtls 等依赖，覆盖系统库后导致 `curl` 报 `symbol not found` 或 relocation 错误，并让 OpenClash 无法工作。

作者的建议是：尽量手动下载 `.ipk` 安装，并先安装好系统基础依赖；如果已经出现 curl 错误，需要卸载相关 curl/依赖组件，再重新用 opkg 安装正确版本，最后重新安装 OpenClash。文章中的具体命令在当前摄入输入中未完整保留，本页不补写。作者也承认自己因此反复刷了几次 eMMC。

### 双重 NAT 下 masquerade 不生效

作者的主路由是爱快，网络拓扑为：爱快 WAN2 接到 FriendlyWrt 的 LAN（eth1），FriendlyWrt 的 WAN（eth0）再接回爱快 LAN2，由爱快做端口分流，把部分流量交给 FriendlyWrt。作者发现 OpenClash 配置正常、日志无报错，但 HTTP/HTTPS 全部超时；最终定位到 FriendlyWrt 的 NAT 没有真正下发 masquerade 规则。

作者解释：`/etc/config/firewall` 中虽然有 `option masq '1'`，但没有正确转换成 nftables 的 masquerade 规则；在这种双重 NAT 拓扑下，流量经过爱快已经做过一次 NAT，FriendlyWrt 的状态跟踪可能无法命中对应 NAT 链，导致 WAN 出口没有做 SNAT，内网源 IP 被原样发出。若让内网设备直接把默认网关指向 FriendlyWrt 的 LAN，则能触发正常的 LAN→WAN NAT 流程。作者给出的临时/永久修复命令在当前输入中未完整保留，本页不补写。文章提醒，商用路由器通常对常见 NAT 场景处理更完整，而 OpenWrt 系不同发行版、iptables/nftables 和配置向导的行为可能不同。

### X-WRT 与退役 J2900 x86 小主机

作者的主路由原本是爱快，主要看重多拨、多链路负载均衡和流量管理；但运营商政策可能收紧多拨/公网 IPv4，而爱快的 Docker 和虚拟机扩展又不够灵活。作者购入 Intel N150、6 个千兆网口的小主机作为新的爱快主路由，把退役的 J2900 四口小主机用来试验 X-WRT，作为未来替代方案的探索。

作者把 X-WRT 描述为 OpenWrt 的深度二次开发版本：保留 OpenWrt 底层架构和驱动兼容性，同时在 Web 界面、默认功能、插件集成和用户体验上做了增强。原版 OpenWrt 更偏“极简基础版”，需要自己配置；X-WRT 更像“增强开箱版”，网络管理、DHCP、防火墙、端口转发等常用功能都有明确 UI，完整版还预装 Aria2、KSmbd、DDNS、UPnP、Docker 等。作者认为 X-WRT 的定位更偏向稳定、功能完备、省心部署的主路由，而不是把科学访问功能作为主打；它默认不集成相关功能，新版软件包体系也从 opkg 转向 apk，可选科学组件有限。主路由应优先稳定，科学访问更适合交给旁路由，是作者的个人架构判断。

### 镜像、引导与系统克隆

X-WRT 的安装方式不是 ISO 安装，而是把 `.img` 镜像写入 U 盘或 TF 卡，让设备直接从引导存储运行。作者提醒要根据目标主板选择镜像：

- 传统 BIOS/MBR 设备选 `x86-64-generic-ext4-combined.img.gz`；
- UEFI 或 GPT 分区设备选带 `efi` 的 x86 镜像；
- ARM 设备（如 R2S Plus）要选对应 `armsr-armv8` 的 EFI 镜像，不能把 x86 镜像混用；
- 精简版与完整版的主要区别是完整版预装 Docker CE 和 LuCI 管理面板，精简版更适合轻量设备。

作者把镜像写入 U 盘后用其启动，连接 `eth0` 通过 DHCP 获取管理地址，登录 Web GUI 默认账号密码 `admin/admin`，修改语言和密码并启用 SSH。对于 x86 设备，作者进一步用 `dd` 把 U 盘上的整个 X-WRT 系统克隆到本地磁盘 `/dev/sda`，再执行 `sync` 确保缓存写入磁盘后重启并拔掉 U 盘。作者特别强调：x86 的 BIOS/UEFI 和存储接口标准化，克隆相对简单；ARM 设备依赖特定 bootloader、设备树和分区布局，直接 `dd` 很可能无法引导，不能照搬。文章还提到 BusyBox 的 `dd` 可能不支持 `status=progress`，以及可以把镜像文件放到 FAT32/NTFS U 盘后从挂载目录写入本地磁盘，当前输入未保留完整命令，本页不补写。

### 网络、防火墙与服务

X-WRT 默认通常提供 `lan`、`wan`、`wan6` 等接口：`lan` 对应 `br-lan` 网桥，默认常包含 `eth0`；`wan`/`wan6` 常绑定 `eth1` 作为 DHCP 客户端。DHCP/DNS 支持地址池、静态租约、DNS 转发、内网域名和广告过滤等；防火墙 UI 是 iptables 规则的具象化，普通家庭场景默认配置通常足够，只有旁路由透明代理、特殊端口映射或复杂 VLAN 才需要深入调整。

作者特别解释三个概念：Masquerading（IP 动态伪装/NAT）是内网经 WAN 出网时改写源 IP 的基本操作；Full Cone NAT（NAT 类型 1）让外部响应更容易回到内网，适合 P2P、游戏和远程连接，但相对开放、安全性略低；NAT Flow/fastpath 通过首次匹配后的流转发加速降低 CPU 占用。作者认为普通家庭可结合使用，但不应把 Full Cone NAT 当作无风险默认项。

X-WRT 完整版还提供 Aria2、动态 DNS、p910nd 打印服务器、Docker CE + luci-app-dockerman、轻量 SMB、natcap 连接捕获与分流、tinyproxy、UPnP IGD/PCP、iperf3/tcpdump/ethtool 等工具和诊断组件。作者认为它更像一个定制化的“小型网络操作系统”，覆盖下载、共享、打印、远程访问和旁路由等需求；但科学访问和透明代理仍属于作者个人网络场景，本页不展开具体绕过网络限制的配置。

### 固件选择与结论

作者认为 X-WRT 不是唯一选择：Lede、ImmortalWrt、OpenWrt-Rockchip 以及一些集成 sing-box、Clash、Xray 的社区固件各有目标用户。选型应先明确设备、功能、稳定性和维护精力，再决定用官方增强固件还是社区分支。文章最后把 X-WRT 定位为退役 x86 小主机的再利用方案：在 Web 后台即可完成主路由配置，稳定性和扩展性较均衡；但如果追求多拨/多链路管理的成熟度，作者仍认为爱快更强。

## 关键认识

- 低功耗 ARM 软路由适合轻度家庭网络、旁路由和低负载服务；R2S Plus 的优势是低功耗、价格、Type-C 供电和 eMMC，而不是高性能。
- NanoPi 型号选择应按带宽、插件、多网口和负载需求匹配；作者认为 R4S/R5S 对低需求用户可能性能过剩。
- FriendlyWrt 提供针对硬件的官方适配，适合 eMMC 长期运行；社区固件更灵活，但 eMMC 适配和恢复风险更高。
- eMMC 应作为长期固定盘，TF 卡适合测试和换系统；刷写成功后必须走完收尾流程，不能直接断电。
- OpenClash 依赖覆盖和双重 NAT 下的 masquerade 不生效是软路由常见坑；具体命令和拓扑相关，不能直接照搬。
- 软路由不是插电即用的成品路由器；愿意动手、需要自定义的人适合，追求一劳永逸的用户更适合商用路由器。
- X-WRT 是面向主路由稳定性和易用性的 OpenWrt 深度定制版；完整版预装 Docker 和常用服务，精简版适合轻量设备，但不能把科学访问功能当作其默认主打。
- x86 设备可借助统一 BIOS/UEFI 把引导 U 盘系统 dd 到本地盘并 sync，ARM 设备则受 bootloader、设备树和分区布局限制，不能照搬。
- Masquerading、Full Cone NAT 和 NAT Flow 分别涉及源地址伪装、NAT 开放程度和转发性能，应按安全与兼容需求选择，不能把 Full Cone NAT 当作无风险默认项。

## 来源与依据

- 个人原始文章：**《友善 NanoPi 系列软路由选型与刷机：R2S Plus + FriendlyWrt 实战》**，WordPress Post ID `13463`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13463/`。本页依据原文对 NanoPi 选型、FriendlyWrt/其他固件、SD/eMMC/USB 刷机、初始化、OpenClash 依赖和双重 NAT 问题的说明整理。
- 个人原始文章：**《用 X-WRT 改造退役小主机：主路由的另类选择》**，WordPress Post ID `13447`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter13447/`。本页依据原文对爱快多拨/Docker 局限、X-WRT 定位、镜像/引导、x86 克隆、网络防火墙、Full Cone NAT、NAT Flow、服务和固件选择的说明整理。
- 性质与范围：文章是作者在特定 NanoPi R2S Plus、FriendlyWrt 版本、爱快主路由和家庭网络环境中的实践，不是通用硬件评测或刷机教程；硬件价格、功耗、固件版本、命令和网络拓扑均具有时间与环境背景，本页未开展外部核实。

## 相关知识

- [理解 iptables：从数据包路径到 Docker 与 NAT 的责任边界](./iptables-packet-flow-and-docker-boundaries.md)：该页解释 Linux netfilter、NAT 和 Docker 转发路径；本页记录 FriendlyWrt 在双重 NAT 拓扑下 masquerade 不生效的具体现象，两者可对照理解 SNAT/NAT 规则。
- [家庭 DNS 国内外分流：dnsmasq 与 SmartDNS 的选择和部署边界](./home-dns-split-routing-dnsmasq-smartdns.md)：该页记录家庭 DNS 分流、SmartDNS/dnsmasq 和上游兜底；本页记录主路由/软路由硬件、固件和 NAT 实践，两者共同构成家庭网络基础设施。
