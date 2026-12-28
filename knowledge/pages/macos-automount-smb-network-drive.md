---
title: "macOS 自动挂载 SMB 网络磁盘"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录在 macOS 上通过 autofs 的 `auto_smb` 与 `auto_master` 配置，实现开机自动挂载 SMB 网络共享的实践。关键限制是 Catalina、Big Sur 及之后的系统采用只读系统卷与独立的用户数据卷，自定义挂载点需要位于 `/System/Volumes/Data` 下；同时要避免直接挂载到用户主目录，并为 SMB 使用受限专用账户。该记录针对作者当时的 macOS 版本，系统升级后配置文件可能被覆盖，仍需按当前系统核实。

## 详细内容

### autofs 配置结构

作者使用两个系统配置文件：

- `/etc/auto_master`：在自动挂载主配置中引用 `auto_smb`。
- `/etc/auto_smb`：描述 SMB 共享地址、账号密码和本机挂载点。原文明确给出该文件路径，并说明 `auto_smb` 与 `auto_master` 位于相同路径的文件夹下。

文章输入中保留了配置思路，但代码块缺失；因此本页只记录路径和约束，不补写具体配置语法。配置中的用户名、密码、IP 地址和共享名都应替换为实际环境信息，知识页面不保存任何真实凭据。

### 挂载路径必须放在数据卷

文章强调，在 macOS Catalina 10.15、Big Sur 11 及之后版本，自动挂载路径应放在：

```text
/System/Volumes/Data
```

作者给出的原因是 macOS 将用户数据放入第二个 APFS 卷，系统安装则位于只读 APFS 卷。因此不能沿用旧系统直接把自定义挂载点当作普通根目录路径的做法。

文章还建议不要直接挂载到 `/Users/用户名` 用户主目录，而是使用类似：

```text
/System/Volumes/Data/Users/用户名/shared
```

的独立子目录。这样可以避免 autofs 直接接管整个主目录。

### Docker Desktop 与共享目录

作者提到 Docker Desktop for Mac 默认允许共享 `/Users` 下的目录，因此可在 `Users/Shared` 下为不同服务创建挂载目录，例如 `/System/Volumes/Data/Users/Shared/nextcloud`。文章同时指出，直接在用户主目录下的子文件夹创建自动挂载可能使 autofs 出问题，因此更推荐公共共享目录结构。这是作者在 Docker Desktop 使用场景下的经验，具体行为仍取决于 macOS 与 Docker Desktop 版本。

### SMB 账号与安全边界

文章建议：

- 为 SMB 挂载单独创建只对目标共享目录具有必要读写权限的账户。
- 不要直接使用管理员账号挂载。
- 作者记录 SMB 用户密码不能包含 `@`。原文没有说明这一限制的技术原因；将其解释为 SMB URL 分隔语法冲突属于未经外部核实的模型分析，本页不作为确定事实。

这些是作者当时遇到的配置约束；密码本身不应写入知识页面或提交到版本库。文章也没有说明凭证如何安全存储。“结合系统密钥管理”属于模型补充的安全建议，不是原文经验或结论，长期使用时应另行评估。

### 生效与升级风险

配置完成后，作者执行 `automount` 使自动挂载生效。文章特别提醒：macOS 系统升级可能覆盖 `auto_master`，升级后需要重新加入对 `auto_smb` 的引用并再次验证挂载。这说明该方案不是一次配置永久有效，而是需要随系统升级检查的运维配置。

## 关键认识

- macOS Catalina、Big Sur 及之后版本的 autofs 自定义挂载点应放在 `/System/Volumes/Data` 下，不能照搬旧系统根路径。
- 不应直接把网络共享挂载到用户主目录；使用 `Users/Shared` 或独立子目录更利于 autofs 与 Docker Desktop 共享。
- SMB 应使用只拥有目标目录必要权限的专用账号，避免管理员凭证；密码不能直接写入知识库。
- 作者记录 SMB 密码中的 `@` 不能使用，但原文未说明技术原因；该限制应在实际系统版本中再次确认。
- 系统升级可能覆盖 `auto_master`，自动挂载配置需要持续维护和复验。
- 文章只提供配置思路与约束，输入缺少完整配置代码，不能据此还原未经核实的命令或凭证格式。

## 来源与依据

- 个人原始文章：**《macos开机自动加载SMB分享的网络磁盘》**，WordPress Post ID `165`，原文 URL：`https://blog.tangwudi.com/technology/skill165/`。本页依据作者对 autofs 配置、数据卷路径、SMB 账户和系统升级注意事项的说明整理。
- 资料范围：输入中的代码块未保留，文章针对特定 macOS 版本和作者环境；本页未引入外部文档验证，也未记录任何实际账号或密码。

## 相关知识

- [Komga 漫画库：需求、选型与部署边界](./komga-comic-library-selection-and-deployment.md)：该页记录大容量漫画库可能需要考虑 NAS SMB 存储以及 Docker 部署条件；本页补充 macOS 端通过 autofs 自动挂载 SMB 共享的路径和配置边界。
