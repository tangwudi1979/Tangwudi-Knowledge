---
title: "Debian 系统运维：开机启动、SSH 公钥、初始化与 SMB 挂载"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整合作者对 Debian 常用运维操作的记录：以 systemd service、rc.local 或 Linux 面板进程守护实现开机启动，配置 SSH 公钥登录，整理系统初始化步骤，以及在 Debian/PVE LXC 中挂载 SMB 共享。文章中的命令和配置文件在当前摄入输入中多有缺失，本页保留操作结构、前提、权限和适用边界，不补写未出现的完整脚本或命令。

## 详细内容

### 开机启动：systemd service

作者以 Tailscale DERP 中继服务为例，说明 Debian 推荐把开机脚本注册为 systemd service。service 文件需要提前定义启动和停止行为，通常配合两个脚本：启动脚本负责运行程序并记录 PID，停止脚本按 PID 结束进程；启动行为必须有，停止行为可按需省略。脚本需要赋予执行权限，然后注册 service 文件并执行 `systemctl enable` 设置为开机启动。

文章示例中的 DERP 路径、域名、端口、证书目录和 PID 文件路径都需要按实际环境修改。具体 service 内容和脚本在当前摄入输入中未完整保留，本页不补写。

### 开机启动：rc.local

rc.local 是较老的开机加载脚本方式。作者指出 Debian 9 之后默认不再自带 rc.local 文件，但系统中可能仍保留 `rc-local` 服务，且默认处于关闭状态。要使用这种方式，需要：

1. 检查并重新配置 `rc-local` 服务；
2. 创建 `/etc/rc.local`；
3. 给文件执行权限；
4. 启动/启用 `rc-local` 服务；
5. 把需要开机执行的命令或脚本放在 `exit 0` 之前。

作者提到可以用 screen 启动后台程序，便于切换终端；也可以直接执行启动脚本。以 DERP 为例，启动命令或脚本放在 rc.local 中；TrinityCore 的 worldserver/authserver 也可用这种方式开机启动。当前输入未保留具体 service 和 rc.local 文本。

### 开机启动：Linux 面板进程守护

作者使用宝塔 Linux 面板的免费进程守护管理器，在软件中心安装后添加守护进程。作者认为这是最简单的方式，但前提是已经安装宝塔或其他具有类似功能的面板。该方式属于面板管理，不改变程序本身的启动依赖和日志/权限要求。

### SSH 公钥登录

文章说明 SSH 认证有 Password、Keyboard Interactive 和 Public Key 三类；公钥认证不在网络上传输密码，作者认为是最安全的方式，也是云服务器常见的默认方式。可以在目标服务器上生成公私钥，也可以在客户端生成后把公钥上传到目标服务器的 `~/.ssh/authorized_keys`。作者给出在客户端生成并用 `ssh-copy-id` 上传的思路，并提醒：当本地存在多个公私钥对时，应通过 `-i` 明确指定目标公钥，否则 `ssh-copy-id` 可能选用非预期密钥。

本质上，SSH 客户端用私钥证明身份，目标服务器把允许登录的公钥放入 `authorized_keys` 白名单并验证；需要分别设置密钥目录和公私钥文件权限，修改 sshd 配置启用公钥认证。若要允许 root 公钥登录，还要单独配置 root 相关选项，最后重启 SSH 服务。作者也指出，公钥可以在目标服务器生成，也可以在客户端统一生成后上传；大量服务器统一配置时，客户端集中生成更适合批量部署。当前输入未保留完整命令、权限数值和 sshd 配置行，本页不补写具体参数。

### Debian 系统初始化与 SMB 挂载

后续文章补充 Debian 常规初始化、自动开机挂载 SMB，以及 PVE 无特权 LXC 挂载 SMB 共享目录。它们共同属于系统初始化/存储挂载运维：需要确认网络、共享地址、凭据、挂载点和权限，并在重启后验证自动挂载是否生效。LXC 无特权容器的 UID/GID 映射和宿主权限会额外影响挂载结果，不能把普通 Debian 主机的挂载命令直接复制到所有容器。

### PVE 无特权 LXC 挂载 SMB 的限制与绕行

文章说明，无特权 LXC 的 root UID 映射到宿主机非 root UID，目的是降低容器被攻破后取得宿主机 root 权限的风险；代价是容器内执行普通 `mount` 挂载 SMB 共享时可能因权限报错。作者给出的绕行路径是：

1. 在 PVE 宿主机安装 `cifs-utils`；
2. 创建宿主机挂载目录；
3. 在宿主机把 NAS 的 SMB 共享挂载到该目录；
4. 再通过 PVE 把宿主机目录映射进无特权 LXC（后续目录依次使用 `mp1`、`mp2` 等）；
5. 重启 LXC 后检查目录内容。

若需要 PVE 宿主机开机自动挂载 SMB，需要编辑宿主机 `/etc/fstab`；作者把具体配置指向其 Debian 自动挂载 SMB 文章。当前输入未保留 cifs 挂载命令、凭据文件、`pct set` 命令和 fstab 行，本页不补写。该方案的本质是把“容器内挂载”改为“宿主机挂载 + 目录映射”，并不能消除凭据、网络和权限管理。

### Debian 自动挂载 SMB

文章以 Debian 12 为例：先安装 CIFS 挂载所需组件，用命令验证能登录 NAS 共享，创建 `/mnt/share` 挂载目录，再把 SMB 共享挂载到该目录，并用挂载查询命令确认。若 Debian 12 实际运行在无特权 LXC 中，容器内直接挂载会因权限报错；文章指出此时需要特权 LXC，或改用宿主机挂载再映射进容器的方案（见 PVE 无特权 LXC 一节）。

要开机自动挂载，需要编辑 `/etc/fstab`，在末尾加入 SMB 挂载配置，保存后执行 `mount -a` 并用挂载查询命令检查；作者建议重启后再次确认。当前输入未保留 `cifs-utils` 安装命令、`mount.cifs` 参数、凭据文件、`/etc/fstab` 行和输出，本页不补写。SMB 自动挂载的关键是网络就绪、凭据安全、挂载点存在、权限/UID-GID 和失败重试；这些都需要按实际 NAS 和 Debian 环境验证。

### Debian 系统常规初始化

文章以 Debian 官方 mini 镜像为例，按新虚拟机初始化顺序记录：

1. 安装 `vim`，解决控制台编辑问题；
2. 安装并配置 `openssh-server`，按需要允许 root/普通用户密码登录或改用公钥登录；作者更推荐公钥，但因多终端连接而暂时使用密码；
3. 配置时区；
4. 修改 hostname（`hostnamectl`、编辑 hostname 文件或临时 `hostname` 命令，生效/持久性不同）；
5. 修改 IP 地址：Debian 11 使用 `/etc/network/interfaces`，Debian 12 改用 NetworkManager（安装后可命令行/图形配置，配置文件路径和设置方式不同）；
6. 修改 DNS：区分临时修改与 `/etc/resolv.conf` 等永久配置，并按系统版本重启网络；
7. 安装 `net-tools` 一类网络工具（ifconfig、netstat、route、arp 等）和 DNS 排查工具（dig、nslookup、host）；
8. 国内环境按 Debian 版本配置 apt 源（例如 Debian 12 的 bookworm/中科大源），再执行 `apt update` 更新软件包列表；
9. 安装 Docker 所需软件包、添加 Docker GPG 公钥和 apt 源，再安装 Docker。

作者提醒，云主机或已有镜像可能已经集成部分软件，步骤应按实际需求裁剪；Debian 11 与 12 的网络配置差异尤其不能混用。当前输入未保留完整命令、配置文件路径、源地址和 Docker 安装命令，本页不补写具体文本。

## 关键认识

- Debian 开机启动优先使用 systemd service，便于 `start/stop/status` 管理和排错；rc.local 仍可用但需要手动恢复/启用，适合简单脚本；面板进程守护适合已有面板的环境。
- 启动脚本应明确程序路径、参数、PID、日志和停止方式；只把命令放进 rc.local 而不处理后台进程和权限，容易产生重复进程或无法停止。
- SSH 公钥登录需要同时处理密钥生成/上传、文件权限、`authorized_keys`、sshd 配置和 root 登录选项；多密钥环境下应显式指定 `-i`。
- SMB 自动挂载和无特权 LXC 挂载涉及网络、凭据、挂载点、UID/GID 映射和重启验证，不能把主机经验无条件套到容器。

## 来源与依据

- 个人原始文章：**《debian系列 设置命令或脚本开机启动的3种常见方式》**，WordPress Post ID `774`，原文 URL：`https://blog.tangwudi.com/technology/debian774/`。本页依据原文对 systemd service、rc.local、面板守护、DERP/TrinityCore 示例和启动脚本边界的说明整理。
- 个人原始文章：**《debian系列 配置ssh公钥登录》**，WordPress Post ID `347`，原文 URL：`https://blog.tangwudi.com/technology/debian347/`。本页依据原文对 SSH 认证方式、公私钥生成/上传、权限、`authorized_keys`、sshd 和 `-i` 提醒的说明整理。
- 个人原始文章：**《debian系列 PVE中的无特权Linux容器挂载SMB共享目录》**，WordPress Post ID `410`，原文 URL：`https://blog.tangwudi.com/technology/debian410/`。本页依据原文对无特权 LXC UID 映射、SMB 挂载报错、PVE 宿主机 cifs 挂载、目录映射和 fstab 边界的说明整理。
- 个人原始文章：**《debian系列 自动开机挂载SMB》**，WordPress Post ID `359`，原文 URL：`https://blog.tangwudi.com/technology/debian359/`。本页依据原文对 Debian 12 安装 CIFS 组件、验证共享、创建挂载点、mount、无特权 LXC 限制、`/etc/fstab` 和重启检查的说明整理。
- 个人原始文章：**《debian系列 系统常规初始化步骤整理》**，WordPress Post ID `299`，原文 URL：`https://blog.tangwudi.com/technology/debian299/`。本页依据原文对 vim、SSH、时区、hostname、Debian 11/12 网络、DNS、网络/DNS 工具、apt 源和 Docker 安装的说明整理。
- 性质与范围：文章是作者在 Debian 11、宝塔、DERP、SSH 和家庭 NAS/SMB 环境下的实践；当前输入未保留完整命令和配置文件，本页未补写或外部核实当前系统默认行为。

## 相关知识

- [Debian/Linux 磁盘空间清理：日志、Docker 镜像与 APT 缓存](./debian-disk-space-cleanup.md)：该页讨论磁盘清理；本页讨论启动、SSH 和系统初始化。
- [macOS 自动挂载 SMB 网络磁盘](./macos-automount-smb-network-drive.md)：该页讨论 macOS 客户端挂载；本页补充 Debian/LXC 侧挂载边界。
- [Proxmox VE 跨版本升级：pve-apt-hook 报错、依赖链与备份边界](./proxmox-ve-upgrade-issues.md)：该页讨论 PVE 主机升级；本页补充 PVE 无特权 LXC 的共享目录挂载。
