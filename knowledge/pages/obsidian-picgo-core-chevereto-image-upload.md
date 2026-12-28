---
title: "Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

作者在 macOS 上用 Obsidian 写博客，图片先上传到家庭自建的 Chevereto 图床，再由 rclone 同步到 Cloudflare R2 作为容灾副本。原先 Obsidian 的 Image Auto Upload 插件通过 PicGo App 上传时，偶尔出现 `upload failed, check dev consol` 一类通信错误；升级 macOS Tahoe 26 后问题再次出现，作者于是改用 PicGo-Core：不启动桌面 App，也不经过本地环回接口，而由 Obsidian 插件直接调用 Node.js 上传核心。文章重点是这条链路的安装、配置、验证和排错顺序，不是 PicGo-Core 或 Chevereto 的完整官方教程。

## 详细内容

### 背景：Obsidian、Chevereto 与 R2 容灾链路

作者的博客最终把图床托管在 Cloudflare R2，但写作时图片先上传到本地网络中的 Chevereto，再通过 rclone 同步复制到 R2，以形成容灾备份。因此，Obsidian 插入图片后需要完成两件事：把图片上传到 Chevereto，并把可访问的图片 URL 返回给 Markdown。

Image Auto Upload 插件默认可以使用 PicGo(App) 作为上传器，但作者多次遇到上传失败；常见做法是重启 Obsidian、禁用/启用插件、重启系统或重装 PicGo App，作者认为这些只是绕过问题，并没有解决插件与桌面 App 之间通信不稳定。作者把这种失败归因于跨应用通信和本地环回接口增加了中间环节；这是他对自己环境的判断，不是对所有 PicGo 用户的统一结论。

### PicGo App 与 PicGo-Core 的区别

作者把 PicGo-Core 理解为 PicGo 的命令行核心版：它是一个基于 Node.js 的上传引擎，不带图形界面，图床上传逻辑由核心程序执行，Obsidian 插件可以直接调用。PicGo App 则更像 PicGo-Core 的 UI 封装，插件需要通过本地环回接口与它通信。

在作者看来，PicGo-Core 的优点是轻量、直接、不依赖本地桌面 App，也可以在无头服务器环境中运行，链路更少、稳定性更可控；PicGo App 则更适合习惯可视化配置和拖拽上传的用户。作者明确认为两者没有绝对优劣，只是自己更看重写作过程中的少报错和可控制。

### 安装方式：本地安装与 Node.js 版本

作者比较了全局安装和本地安装：

- 全局安装的好处是 `picgo` 命令随处可用，但配置、依赖和权限分散在系统目录中，升级系统或 Node.js 后可能出现权限或路径失效。
- 本地安装把配置、插件和核心程序集中到用户目录（文章以 `~/.picgo/` 为例），更自给自足，也不易受系统目录权限变化影响；代价是需要记住完整执行路径，或通过插件设置/alias 调用。

作者在 M 系列芯片 macOS 上遇到全局安装的权限和 Obsidian Electron 沙箱 PATH 问题，因此选择本地安装。文章还说明，Obsidian 要正常配合 PicGo-Core，PicGo 的主目录需要是 `.picgo`；在较新的 Node.js/npm 中，用 `npm init -y` 生成名为 `.picgo` 的 package 可能因名称以点号开头而报 `Invalid name`，作者因此建议手动创建合法的 `package.json`。当前摄入输入没有保留具体命令和文件内容，本页不补写命令。

作者使用 Node.js 20 LTS，并解释 PicGo 的部分依赖仍基于 CommonJS，而 Node.js 22+ 对 ESM 模块加载更严格，可能出现 `ERR_REQUIRE_ESM`；如果已经使用 Node 22+ 并遇到该错误，可以改用 Node.js 20 LTS。这里的具体版本兼容性属于作者当时的环境经验，具有版本和时间背景。

### 安装插件与配置 Chevereto 上传器

在本地安装 PicGo-Core 和 `picgo-plugin-chevereto` 后，需要配置 Chevereto 上传器。作者原本希望通过 `picgo set uploader chevereto` 交互式输入 Chevereto API URL、API Key 和上传文件字段名，让 PicGo-Core 自动生成或更新 `config.json`。但在非默认目录（如 `~/picgo` 而非 `~/.picgo`）或其他系统差异下，命令可能报 `No uploader named chevereto`，无法正常生成配置。

作者的解决思路是先手动创建一个合法的 `config.json`，再在命令中显式指定配置文件路径，使 PicGo-Core 能加载插件和上传器；配置文件中的 URL 和 Key 可以是真实值，也可以先填占位内容，之后通过交互式命令输入真实信息。当前输入没有保留实际 JSON、命令行参数和 API 地址，本页只记录配置逻辑，不补写具体配置。

### 分步验证：先服务端，再核心，最后 Obsidian

作者强调排错顺序：

1. **先验证 Chevereto API：** 用 `curl` 直接向 Chevereto API 上传一张图片，确认服务端接口和网络正常；成功时返回 JSON，其中包含图片 URL。作者指出，如果 curl 都失败，PicGo-Core 无论怎样配置都不会成功。
2. **再验证 PicGo-Core：** 用本地安装的 PicGo-Core 执行上传测试，确认 `picgo-plugin-chevereto` 和本地配置正确，并返回图片 URL。
3. **最后配置 Obsidian：** 在 Image Auto Upload 插件中把默认上传器改为 `PicGo-Core`，填写本地 PicGo-Core 的完整路径，并打开“修改 PATH”选项。

作者还提到，之前一次 Chevereto 容器故障是因为 M1 Mac mini 升级到 Tahoe 26 后内置 256GB 磁盘空间不足，导致 Docker Desktop for Mac 工作异常，进而引起 Chevereto 容器问题；这提醒排错时不能只盯着 PicGo-Core，也要确认图床服务本身是否正常。

### 后话与边界

作者认为这次折腾涉及插件调用方式、应用间通信和系统安全策略等多个层面；换用 PicGo-Core 后，Obsidian 不再依赖桌面 App 的本地 API 通信，链路更清爽。作者也承认 PicGo App 与 PicGo-Core 各有适用人群：前者偏可视化和拖拽，后者偏命令行和自动化。

文章最后提到 Windows 下原理类似：先安装 Node.js，再安装 PicGo-Core 和插件、配置上传器并验证；但 Windows 可能遇到路径分隔符、管理员权限、防火墙或杀毒软件阻止 Node.js 访问网络等问题。作者没有在 Windows 上主力使用，也未验证这些细节，因此本页不把 macOS 经验外推为 Windows 的确定结论。

### Chevereto + PicGo App + Obsidian 自动上传

Post ID 8569 记录较早的图形化方案：Chevereto + PicGo App + Obsidian 的 Image auto upload 插件。作者希望写文章时截图后直接粘贴，PicGo 自动上传到 Chevereto 并插入图片链接。

配置要点：

- **Chevereto：** 修改 `route.api.php` 中的 `$uploaded_id`，把 PicGo API 上传目标从访客相册改为指定用户名/相册 ID；在 Dashboard/Settings/API 获取 API Key。`route.api.php` 的挂载/修改方式与 Chevereto Docker 部署有关。
- **PicGo App：** 安装 Chevereto 上传插件，在 Chevereto Uploader 中填写图床 URL 和 API Key，并配置图片链接格式/重命名等。
- **Obsidian：** 安装 Image auto upload 插件，配置上传器为 PicGo App（通过本地 PicGo App 的 API 调用）。

作者指出，这种方式依赖本地安装 PicGo App，本质是 Obsidian 插件调用 PicGo App API；另一种 PicGo-Core 方式是不带 GUI 的 Node.js 上传引擎，更轻量、可直接被插件调用、适合无头服务器，详见后续 PicGo-Core 实践。当前输入未保留完整 API URL、配置字段和截图，本页不补写具体参数。该方案适用于个人 Markdown 写作/图床上传，但 API Key 应妥善保存，Chevereto 的 API/相册 ID 需与账户权限匹配。

## 关键认识

- Obsidian 图片上传不是单点问题，而是 Obsidian 插件、PicGo 上传核心、Chevereto API、图床容器和本地网络/文件系统的链路问题；排错应按服务端到客户端的顺序逐层确认。
- PicGo App 通过本地环回接口与 Obsidian 插件通信，PicGo-Core 则由插件直接调用 Node.js 核心，链路更短；两者各有适用场景，没有绝对优劣。
- Chevereto + PicGo App + Obsidian 方案通过 `route.api.php` 的 `$uploaded_id`、API Key、Chevereto 上传插件和 Obsidian Image auto upload 实现截图后自动上传；API Key 与相册权限需匹配。
- PicGo App 方式依赖本地 GUI/API，PicGo-Core 方式更轻量、适合无头环境；两种上传器的配置入口和调用链不同。
- 在 macOS 上，本地安装 PicGo-Core 可减少全局权限、PATH 和系统目录依赖，但需要显式指定执行路径；Node.js 20 LTS 是作者为规避 CommonJS/ESM 兼容问题采用的环境选择。
- `package.json` 的目录名、`config.json` 的上传器配置和 Obsidian 插件路径是容易出错的环节；当前输入未保留具体命令和配置，不能直接照搬。
- 先 curl 验证 Chevereto API，再验证 PicGo-Core，最后配置 Obsidian，是作者总结的有效排错顺序。
- 图床容器或磁盘空间问题也会表现为上传失败，不能把所有错误都归因于 Obsidian 或 PicGo 通信。
- 本页是 macOS 特定版本和作者个人图床环境的实践记录，不是 PicGo-Core、Chevereto 或 Windows 配置的通用规范。

## 来源与依据

- 个人原始文章：**《Obsidian 图片自动上传：PicGo-Core 对接 Chevereto 图床实战》**，WordPress Post ID `13652`，原文 URL：`https://blog.tangwudi.com/technology/skill13652/`。本页依据原文对 Chevereto/R2 容灾链路、PicGo App 通信问题、PicGo-Core 区别、本地安装、Node.js 版本、插件配置、分层验证和 Windows 边界说明的整理。
- 性质与范围：文章是作者在 macOS、M 系列 Mac mini、特定 Node.js/PicGo/Chevereto 版本下的个人排障记录；当前输入未完整保留命令、JSON、API 地址和截图，本页未补写实现，也未开展外部官方文档核实。
- 个人原始文章：**《chevereto+PicGo+Obsidian实现高效的图床图片上传及图片url获取》**，WordPress Post ID `8569`，原文 URL：`https://blog.tangwudi.com/technology/skill8569/`。本页依据原文对 Chevereto `route.api.php`/`$uploaded_id`、API Key、PicGo App、Chevereto 上传器和 Obsidian Image auto upload 的说明整理。
- 性质与范围：文章是作者在特定 Chevereto、PicGo App 和 Obsidian 版本下的实践；当前输入未保留完整配置/截图，本页未补写或外部核实当前插件行为。

## 相关知识

- [Chevereto 图片水印配置](./chevereto-watermark-configuration.md)：该页记录 Chevereto 后台的图片水印设置；本页记录图片进入 Chevereto 之前的 Obsidian/PicGo-Core 上传链路，两者分别覆盖图床的内容处理和写入流程。
