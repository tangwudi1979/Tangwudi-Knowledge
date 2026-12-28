---
title: "Home Assistant OS on PVE：小米设备接入、HomeKit Bridge 与智能家居边界"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录作者在 PVE 上部署 Home Assistant OS（HA OS），把小米智能设备批量接入，再通过 HomeKit Bridge 暴露给苹果“家庭”App 的实践。作者选择 HA OS 是因为它提供完整加载项和官方推荐功能；在 PVE 中下载 HA OS qcow2、创建 UEFI/OVMF 虚拟机、导入磁盘并启动，即可通过 8123 端口访问。文章还介绍 Xiaomi Miot Auto、Samba share、configuration.yaml、自动化场景和 HomeKit Bridge/设备的方向区别。本页是作者在特定 PVE、HA OS 版本、小米设备和苹果生态下的实践，具体版本/集成/设备兼容性需以当前文档为准。

## 详细内容

### 安装形式与 PVE 虚拟机

Home Assistant 提供 HA OS、HA Container、HA Supervised、HA Core 等形式；作者引用官方建议选择 HA OS，因为其他形式可能缺少加载项/完整功能，但高级用户可按需选择。作者已有 PVE，因此下载 HA OS 的 qcow2 镜像，上传到 PVE，创建虚拟机并导入磁盘，BIOS 改为 OVMF/UEFI，调整引导顺序后启动。启动后 HA OS 会显示 IP，Web 端口为 8123。

作者提醒，HA OS 首次初始化可能需要访问外部资源；在其网络环境下，没有合适的网络条件会卡在初始化步骤。它还提到 IPv6 与某些网络方式的兼容性问题，建议必要时在 DNS 中禁用 AAAA 记录。这些属于作者网络环境经验，不是通用网络配置；部署时应保证 HA OS 能正常访问其依赖资源。

### 小米设备批量接入

作者家里已有大量小米智能设备，希望统一到 Home Assistant 并接入苹果 HomeKit。HA 默认的 Xiaomi Miio 集成在作者环境中登录小米云平台报错，因此改用 HACS/加载项商店中的 **Xiaomi Miot Auto**，选择账号集成方式，把同一小米账号下的设备批量导入；连接模式使用自动，首次可能提示错误，作者选择继续并配置设备黑白名单（Exclude 留空表示全部接入）。文章中的 HACS 安装命令、账号信息和设备列表未保留，本页不补写。

接入后，HA 概览会出现小米设备。作者提醒设备数量多时（其环境约48个设备、157个实体）不要一次性把所有域都暴露给 HomeKit，否则配对和管理会非常繁琐；应只选择需要的域，后续可在桥接选项中调整。

### Samba share 与 configuration.yaml

Home Assistant 的 `configuration.yaml` 位于配置目录，很多自定义功能需要直接编辑。作者在加载项商店安装 **Terminal & SSH**，可在 CLI 中用编辑器修改；为了更方便，又安装 **Samba share** 加载项，把配置目录共享给 Windows 资源管理器，用本地文本编辑器编辑 `configuration.yaml`。作者提醒，加载项、共享账号和目录权限应限制在可信网络内；具体配置和路径未保留，本页不补写。

### HomeKit Bridge 与自动化

作者说明两个容易混淆的集成：

- **HomeKit Bridge：** 把 Home Assistant 中的设备暴露给苹果 HomeKit；
- **HomeKit 设备/Controller：** 把苹果 HomeKit 设备接入 Home Assistant，方向相反。

添加 HomeKit Bridge 后选择要包含的域（如灯、开关、传感器等），HA 会生成多个配对二维码/通知；在 iPhone“家庭”App 中逐个扫描，最后添加 HomeKit Bridge 本身，即可在家庭 App 中看到设备。作者提醒，选择域过多会导致大量配对项，建议先少选、后续再调整。

Home Assistant 的“自动化与场景”可用图形界面创建规则，作者示例是打开马兰士功放时点亮电视墙灯。HA OS 还可通过加载项商店扩展功能，但作者个人更倾向“专一设备/虚拟化隔离”，不把所有服务堆在一个 HA 实例中；这是个人偏好，不是通用架构要求。

## 关键认识

- Home Assistant OS 提供完整加载项和官方推荐功能；在 PVE 中部署时需使用 UEFI/OVMF、正确导入 qcow2 和引导顺序，首次初始化依赖外部网络。
- Xiaomi Miot Auto 等集成可批量接入同一账号设备，但设备数量多时应控制暴露范围；HACS/加载项安装和账号登录过程可能随版本变化。
- `configuration.yaml` 是 HA 自定义配置核心，Terminal & SSH/Samba share 只是编辑方式；共享目录应限制访问范围。
- HomeKit Bridge 是 HA → Apple HomeKit，HomeKit 设备集成是反方向；选择域过多会造成大量配对项。
- 自动化可把不同品牌设备联动，但智能家居的可靠性取决于设备、网络、集成和 HA 版本；文章中的设备数量和网络经验不代表所有环境。

## 来源与依据

- 个人原始文章：**《使用PVE基于Home Assistant OS打造自己的智能设备管理平台》**，WordPress Post ID `11900`，原文 URL：`https://blog.tangwudi.com/technology/skill11900/`。本页依据原文对 HA 安装形式、PVE/HA OS 部署、Xiaomi Miot Auto、Samba share、HomeKit Bridge 和自动化的说明整理。
- 性质与范围：文章是作者在特定 PVE、HA OS 12.2.rc1、小米设备和苹果生态下的实践；当前输入未保留完整命令/配置/截图，本页未补写或外部核实当前版本/设备兼容性。

## 相关知识

- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./embedding-service-pve-lxc.md)：该页讨论 PVE 虚拟化服务；本页讨论 PVE 上的 HA OS 智能家居。
- [家庭软路由硬件与固件实践：NanoPi R2S Plus、FriendlyWrt 与 X-WRT 小主机](./home-soft-router-hardware-and-firmware.md)：该页讨论家庭网络设备；本页补充智能设备管理平台。
- [家庭数据中心 DDoS 攻击与内部防护演进：Cloudflare、WAF、负载均衡与限流](./home-datacenter-ddos-defense-evolution.md)：该页讨论家庭数据中心服务；本页补充家庭自动化服务。
