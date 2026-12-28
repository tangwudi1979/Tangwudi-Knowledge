---
title: "浏览器怀旧游戏：DOS 游戏库与 EmulatorJS 模拟器部署/按键同步"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理用 Docker 搭建浏览器端怀旧游戏的实践。当前先记录 Post ID 3408：使用 `oldiy/dosgame-web-docker` 镜像部署中文 DOS 游戏库，镜像内置 42 款游戏，首次需先不带挂载启动、把容器 `/app/static/games` 复制到宿主机，再用挂载目录重建容器，避免空目录覆盖内置游戏。后续 Post ID 2650 将补充 EmulatorJS 的 ROM/管理控制台/配置文件，Post ID 2775 将补充 Profile 按键配置同步。本页只记录自建/个人娱乐部署，游戏 ROM/镜像的版权与授权需使用者自行确认。

## 详细内容

### DOS 游戏库部署

镜像内置游戏位于容器 `/app/static/games`，如果首次就用 `-v 宿主机空目录:/app/static/games`，空目录会覆盖容器内置游戏。正确顺序：

1. 先不带 `-v` 启动容器，确认运行；
2. 用 `docker cp` 把容器 `/app/static/games` 复制到宿主机目录（作者示例 `/docker/dosgame/games`）；
3. 删除临时容器；
4. 用 `-v /docker/dosgame/games:/app/static/games` 重新启动，后续可直接在宿主机目录添加游戏；
5. 通过映射端口访问游戏页面。

文章中的完整 Docker 命令/端口未保留，本页不补写。DOS 游戏操作因游戏而异：Enter 确认、Shift 选择、方向键移动、Z/X 对应手柄 B/A，部分游戏支持鼠标、部分只支持键盘；作者认为 42 款内置游戏足够体验怀旧。公网发布可用 NPM/宝塔非443端口、备案云主机或 Cloudflare Tunnel；作者倾向 Tunnel 避免直接暴露源站，但需考虑版权、访问控制和公网滥用。

### EmulatorJS Profile 与按键配置同步

Post ID 2775 解决 EmulatorJS 默认按键布局不合理的问题：默认方向键在键盘右侧、Z/X 在左侧，需要交叉手操作；作者尝试直接修改 `emu-main.js` 的按键映射失败（还涉及 `loader.js` 加载顺序），于是改用 RetroArch 的 profile/`retroarch.cfg` 配置同步。

思路：在浏览器中按 F1 进入 RetroArch 配置，设置 Input/按键后保存，配置会存在当前浏览器/当前访问地址的本地存储中；EmulatorJS 管理控制台的 Profile Management 可为账号保存 `states` 游戏存档和 `retroarch.cfg` 按键配置。前端游戏页面登录该账号后，用 **Push to Server** 把当前浏览器配置上传到服务器，用 **Pull from Server** 把服务器配置下载到其他浏览器，实现跨浏览器/设备的按键跟随。

管理员还可管理 `default` 配置：在管理控制台用 DL Full Backup 下载当前默认配置，再用 Upload Full Backup 覆盖，最后在前端未登录状态下点击 Pull Default Config，把修改后的默认配置同步到浏览器。作者强调这并未真正修改 EmulatorJS 源码默认值，而是通过 profile 配置文件间接实现；具体按钮/配置路径以当前版本为准。

### EmulatorJS 部署：ROM、管理控制台与默认按键

Post ID 2650 记录用 `linuxserver/emulatorjs` Docker 部署 Web 怀旧模拟器。EmulatorJS 基于 RetroArch，支持 3do、arcade、atari、gb/gba/gbc、n64、nds、nes、psx、sega、snes、vb 等多种游戏机类型；ROM 按 `data/<系统>/roms` 目录组织，作者提前创建 `gba`、`nes` 目录并挂载，部署后通过管理控制台初始化/扫描。

管理控制台包括：

- **初始化：** 首次点击 Download 下载 EmulatorJS/RetroArch 所需文件，显示 Downloaded All Files 后关闭；
- **Rom Management：** 扫描各系统 ROM，点击 Add All Roms to Config 把游戏加入配置；后续更新 ROM 需重新扫描；
- **Config Management：** 各模拟器关键参数，作者建议不要随意修改；
- **File Management：** 管理挂载的 data 目录，可上传 ROM 到 `/gba/roms/` 等后回 Rom Management 扫描；
- **Profile Management：** 创建账号/密码及 `retroarch.cfg` 配置，前端用账号登录后 Push/Pull 配置。

前端游戏页面可选择系统/游戏，按回车进入；默认键盘上下左右对应方向键，Z/X 为 B/A，右 Shift 为选择、Enter 为确认，作者认为默认布局不合理。修改按键可在游戏中按 F1 进入 RetroArch 配置，不要使用 Quick Menu 的 Controls（作者称其只能选择已有映射）；具体修改/同步见 Profile 说明。

公网发布时管理控制台和前端游戏通常使用两个端口：作者建议只发布前端游戏端口；若要同一域名发布两个端口，需要反向代理目录功能并配合部署参数。文章中的镜像、端口、ROM 系统和快捷键具有版本背景；ROM/游戏镜像的版权与授权需自行确认。

## 关键认识

- 内置游戏的 Docker 镜像不能首次直接用空宿主机目录覆盖 `/app/static/games`；应先启动复制内置资源，再挂载重建。
- DOS 游戏库是轻量浏览器怀旧游戏方案，游戏数量/操作/兼容性由镜像和游戏本身决定；作者 42 款游戏是特定镜像内容。
- EmulatorJS 默认按键可通过 RetroArch profile/`retroarch.cfg` 管理；账号登录后 Push/Pull 可在浏览器/设备间同步按键配置，default 配置可通过备份/上传/Pull Default Config 间接修改。
- 直接改 `emu-main.js` 映射失败说明源码加载顺序/默认配置机制复杂；profile 同步是作者采用的可行替代，具体界面随版本变化。
- EmulatorJS 由管理控制台（初始化/ROM/Config/File/Profile）和前端游戏组成；ROM 按系统目录存放，新增后需重新 Scan/Add All Roms，前端和管理端口通常不同。
- 默认按键布局可通过 RetroArch F1 设置和 Profile Push/Pull 调整；Quick Menu Controls 在作者版本中不能直接改映射，直接改源码也未成功。
- 公网发布可只暴露前端端口；同域名发布管理+前端需反向代理目录和对应部署参数，ROM/游戏镜像版权需确认。
- 公网发布需反向代理/TLS/备案或 Tunnel，并考虑游戏 ROM/镜像版权、访问控制和带宽。
- 文章中的镜像、命令、端口和游戏列表具有时间/版本背景，具体以当前项目和授权为准。

## 来源与依据

- 个人原始文章：**《使用docker搭建基于浏览器的DOS怀旧游戏库》**，WordPress Post ID `3408`，原文 URL：`https://blog.tangwudi.com/technology/docker3408/`。本页依据原文对 DOS 游戏镜像、内置游戏复制/挂载、访问操作和公网发布的说明整理。
- 性质与范围：文章是作者在特定 Docker 镜像、DOS 游戏库和家庭网络环境下的实践；当前输入未保留完整命令/截图，本页未补写或外部核实当前镜像/游戏授权。
- 个人原始文章：**《emulatorjs模拟器实现按键配置同步》**，WordPress Post ID `2775`，原文 URL：`https://blog.tangwudi.com/technology/entertainment2775/`。本页依据原文对默认按键问题、RetroArch profile/retroarch.cfg、账号 Push/Pull、default 备份/上传/Pull Default Config 的说明整理。
- 性质与范围：文章是作者在特定 EmulatorJS/RetroArch 版本和浏览器环境下的实践；当前输入未保留完整界面/配置/截图，本页未补写或外部核实当前版本行为。
- 个人原始文章：**《使用docker基于emulatorjs部署web端怀旧游戏模拟器》**，WordPress Post ID `2650`，原文 URL：`https://blog.tangwudi.com/technology/docker2650/`。本页依据原文对 EmulatorJS 系统/ROM、管理控制台、初始化/扫描、Profile、前端按键和公网发布的说明整理。
- 性质与范围：文章是作者在特定 linuxserver/emulatorjs、RetroArch、Docker 和浏览器环境下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本行为。

## 相关知识

- [自建导航页：宝塔静态公共导航、备案检查与 Heimdall 私有入口](./self-hosted-navigation-pages.md)：该页讨论游戏/应用导航入口；本页补充游戏库。
- [Nginx Proxy Manager：Docker 反向代理、证书、网络模式与高级头配置](./nginx-proxy-manager-reverse-proxy.md)：该页讨论公网发布；本页补充 DOS 游戏库发布。
