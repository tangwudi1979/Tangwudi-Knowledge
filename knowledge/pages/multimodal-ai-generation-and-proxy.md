---
title: "多模态 AI 生成与聚合前端：图像、视频、语音、音乐及 chatgpt-web-midjourney-proxy"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章从作者对 AI 需求的分层出发，梳理文字生成图片、视频、语音和音乐等模态的主要模型、技术思路和应用场景，并介绍 `chatgpt-web-midjourney-proxy` 作为统一多模态生成前端。作者认为，多模态工具分散在不同官方平台会增加切换成本，而该代理项目可以把 ChatGPT、Midjourney、DALL-E、Ideogram、Suno、Luma、Runway、可灵和 Viggle 等服务集中到一个界面。本页整理文章中的模型概览和作者实测，不把文章对模型架构、产品能力或商业状态的描述当作已外部核实的定论。

## 详细内容

### 文章中的 AI 需求分层

作者把 AI 需求从简单到复杂分为七层：信息查询与模糊解答、开放性内容生成、可运行的任务生成、高精度生成与决策支持、复杂多步骤多模态任务、实时动态决策，以及完全自主的多模态协作与创造性任务。作者同时提醒，普通人日常接触的主要是前三层，第四层以后属于高级应用；这一分层是作者用于组织文章的概念框架，不是行业统一标准。

### 多模态生成的主要方向

文章把多模态 AI 描述为能够理解、处理和生成文本、图像、音频、视频等多种数据，并在模态之间建立关联的系统。作者重点讨论四类文字生成：

- **文字生成图片：** DALL-E 使用 Transformer 和图像—文字对训练；Stable Diffusion 基于扩散模型并具有开源、可本地部署和可定制的特点；Midjourney 以在线社群和 Discord 为主要入口，文章称其技术细节未公开。DALL-E 和 Stable Diffusion 可通过部分本地大模型 UI 调用，Midjourney 则需要代理或第三方服务接入。
- **文字生成视频：** 文章列举 Make-A-Video、Imagen Video、Luma、Runway Gen-2、Pika 和可灵，并讨论扩散模型、GAN、自回归生成和多模态特征嵌入等可能的技术路径；这些模型的使用方式差异很大，有的提供 API，有的仅在官方平台使用。
- **文字生成语音：** 文章介绍 TTS 及 Tacotron、Azure TTS、Whisper 等名称，说明语音合成可用于虚拟助手、客服和教育等场景；其中 Whisper 通常用于语音识别，文章在 TTS 段落中的列举和归类属于作者概述，不能据此替代官方模型说明。
- **文字生成音乐：** 文章介绍 Jukebox、MusicLM、Bark 和 AIVA，讨论 Seq2Seq、自回归和情感/风格映射等思路；作者认为部分音乐模型仍偏实验或商业化程度有限，具体状态具有时间背景。

文章还提到图片生成文字、视频生成文字等反向任务，并说明它们与生成任务共享多模态理解能力、数据集和应用场景，但本页不将这些概述扩展为完整技术综述。

### 统一前端：chatgpt-web-midjourney-proxy

作者把文字生成类工具的主要痛点概括为入口分散：ChatGPT、Midjourney、Suno、Luma、Runway 等往往需要不同平台，难以在同一个界面中管理。`chatgpt-web-midjourney-proxy` 的定位是统一 UI 和代理层，把 ChatGPT 对话与 Midjourney 图片生成、Suno 音频、Runway/Luma/可灵等视频服务连接到同一个前端。

文章记录该项目支持 Docker、Vercel 一键部署和 Serverless 个人桌面版；Docker 部署时可通过环境变量指定各服务供应商或自建 proxy 的 API 地址和密钥，也可以在部署后通过 UI 设置。当前摄入输入没有保留完整 Docker 命令、环境变量和 Vercel 配置，因此本页不补写具体部署参数。

作者使用第三方 API 供应商 OpenAi-HK 作为示例，理由是它同时提供 GPT、DALL-E、Midjourney、Suno、Luma、Runway、可灵和 Viggle 等多类服务，且作者当时的网络和充值条件较方便；这是作者在特定时间的选择，不代表这些服务长期可用或价格不变。作者在 UI 中配置总览、模型和服务端参数后，测试了：

- Midjourney 文生图、参考图和换脸/混图；
- Suno/Bark 的文字生成音乐和上传样本定制；
- Luma、Runway、Pika、可灵等文字生成视频；
- Viggle 的舞蹈模板替换；
- 实时语音对话（Whisper + TTS）。

作者的体验是：Midjourney 图片生成最实用，其他音乐、视频和舞蹈功能在当时仍偏简单或玩票，若要认真使用仍应回到专业服务商的官方方式。该评价是作者的单次使用感受，不是对项目或模型能力的全面评测。

## 关键认识

- 多模态生成覆盖图像、视频、语音、音乐等多种输出，模型的技术路线、开放程度和使用入口差异很大，不能只看“能生成”就视为同一种能力。
- Midjourney、Suno、视频模型等入口分散，统一代理前端可以降低切换成本，但也引入第三方 API、密钥、配额和服务稳定性依赖。
- `chatgpt-web-midjourney-proxy` 的价值主要在聚合和统一操作；作者认为其图片生成较实用，其他模态在当时的体验仍有限。
- 文章中的模型架构、商业状态和功能描述带有作者整理和时间背景，具体产品能力应以官方文档为准。
- 当前摄入输入没有保留完整部署命令和配置，本页没有自行补写 API 地址、密钥或代理实现。

## 来源与依据

- 个人原始文章：**《AI多模态的模型梳理：从文字生成图像、视频等到chatgpt-web-midjourney-proxy实操》**，WordPress Post ID `12718`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12718/`。本页依据原文对 AI 需求分层、图像/视频/TTS/音乐模型、chatgpt-web-midjourney-proxy 部署方式和作者实测的说明整理。
- 性质与范围：文章是作者对多模态模型和第三方聚合工具的概览与体验记录，不是模型技术规格或产品官方文档；当前输入未保留完整配置和截图，本页未补写或开展外部核实。

## 相关知识

- [本地大语言模型：Ollama、LobeChat 与 API 供应商接入](./local-llm-ollama-and-clients.md)：该页讨论本地语言模型和客户端接入；本页讨论云端多模态生成和统一代理前端。
- [Mac 本地 AI 图像生成：Draw Things 与 Diffusion Bee 的工具路线](./local-ai-image-generation-mac.md)：该页关注本地 Stable Diffusion 工具；本页关注云端多模态模型和聚合 UI。
- [OpenRouter 多模型 API 网关：账户、支付、预设与安全边界](./openrouter-api-gateway-and-payment.md)：该页讨论多模型 API 网关；本页补充图像、视频、音乐等生成服务的聚合入口。
- [AI 使用的四个层次与创作协作：从答案获取到认知增强](./ai-usage-levels-and-creative-collaboration.md)：该页从认知协作角度划分 AI 使用层次；本页提供作者按任务复杂度划分的七层需求框架和多模态实例。
