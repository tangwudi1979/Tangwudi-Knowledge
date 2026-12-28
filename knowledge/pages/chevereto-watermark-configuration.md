---
title: "Chevereto 图片水印配置"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章记录在 Chevereto 后台启用图片上传水印并调整显示参数的基本配置。入口位于 `Dashboard → Settings → Image upload → Watermarks`，主要选择包括启用水印、适用的上传用户、水印位置、面积占比、边距和透明度。内容属于 Chevereto 特定后台选项的操作记录，不代表其他版本或图片平台的参数完全一致。

## 详细内容

### 启用水印与选择用户

在 `Dashboard → Settings → Image upload` 中找到 `Watermarks`：

- 默认状态为 `Disable`，选择 `Enable` 后启用水印。
- `Watermark user toggles` 用于选择哪些用户上传的图片需要加水印；作者说明默认全选，可按实际需求调整。
- 作者选择启用后按自己的图片效果调整参数，文章没有展开多用户权限策略。

### 水印参数

文章介绍了四个可调参数：

| 参数 | 含义 | 作者实践或默认值 |
|---|---|---|
| `Watermark position` | 水印在图片中的位置，共 9 个可选位置 | 作者选择中下位置 |
| `Watermark percentage` | 水印占图片面积的百分比 | 默认值为 4%，作者未修改 |
| `Watermark margin` | 图片边界到水印图像的边距 | 作者调整为 35 后认为较合适 |
| `Watermark opacity` | 水印的透明程度 | 作者建议按个人喜好设置，未记录固定值 |

这些数值是作者当时的个人效果选择，不构成所有图片都应采用的标准。文章中的界面截图和具体输入框代码未保留，本页只记录文字可确认的配置项。

## 关键认识

- Chevereto 水印功能在后台 Image upload 设置的 Watermarks 区域启用。
- 可先通过用户开关控制哪些上传用户的图片加水印。
- 原文记录的作者实践是：中下位置、默认 4% 面积、35 边距，透明度按个人偏好调整。**LLM 一般性分析（非原文直接结论）：** 这些参数可能共同影响水印可见度与图片干扰程度。
- 文章仅记录后台配置经验，没有讨论水印文件制作、批量处理效果、版权保护强度或不同版本兼容性。

## 来源与依据

- 个人原始文章：**《使用chevereto给图片增加水印》**，WordPress Post ID `167`，原文 URL：`https://blog.tangwudi.com/technology/docker167/`。本页依据作者对 Chevereto 水印开关、用户范围和四项参数的说明整理。
- 资料范围：文章篇幅较短，输入未保留截图；本页未引入外部文档，也不将作者的参数偏好推广为通用配置。
- [Obsidian 图片自动上传：PicGo-Core 与 Chevereto 图床链路](./obsidian-picgo-core-chevereto-image-upload.md)：该页记录图片从 Obsidian 通过 PicGo-Core 上传到 Chevereto 的客户端链路；本页记录图片进入 Chevereto 后的水印配置，两者分别覆盖上传写入和内容处理。
