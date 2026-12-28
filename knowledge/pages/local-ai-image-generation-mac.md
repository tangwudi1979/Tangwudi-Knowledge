---
title: "Mac 本地 AI 图像生成：Draw Things 与 Diffusion Bee 的工具路线"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

文章是作者介绍 Mac 本地 AI 图像生成工具 Draw Things 的下篇，重点不是完整参数教程，而是把它与上篇的 Diffusion Bee 对比，说明 Draw Things 为什么更像“进阶版”：支持 Stable Diffusion、ControlNet、LoRA、插件、脚本、PEFT 和 gRPC 服务器协助，可在 Mac、iPhone、iPad 上运行，并把重计算任务分发到局域网内更强设备。作者认为 Diffusion Bee 更适合零基础新手，Draw Things 更适合对扩散模型有一定了解、需要复杂工作流和远程算力的用户。本页整理工具定位、主要功能、服务器协助和边界，不构成完整图像生成或模型训练教程。

## 详细内容

### Draw Things 与 Diffusion Bee 的定位

两者都是面向 Apple M 系列 Mac 的免费本地 AI 图像生成工具，支持 Stable Diffusion 等模型、文本生成图像和图像生成图像。文章比较：

- **Draw Things：** 支持多种 SD 模型、ControlNet/LoRA 等扩展模型、插件、脚本、PEFT 和服务器协助；基础模型切换无需重新加载；功能更丰富、配置更灵活，适合进阶用户和高需求任务。
- **Diffusion Bee：** 界面更简单、开箱即用，支持最多约3个 LoRA 组合，但没有插件，改变基础模型版本需重新加载，适合完全没有技术基础的新手。

作者认为 Draw Things 默认配置对有一定基础的新手也友好，中文界面比 Diffusion Bee 的英文选项更易理解；但如果只是“一键生成”，Diffusion Bee 更直接。两者都支持中文提示词的前提是所用模型经过中文内容训练，否则通常仍需英文提示词。

文章先解释扩散模型常用概念：LoRA（轻量微调）、ControlNet（用边缘图/其他条件控制生成）、Strength（图生图输入影响程度）、Seed（随机种子/复现）、Steps（迭代步数）、Text Guidance（文本引导）和 Sampler（Euler、DDIM 等采样策略）；具体参数效果参考 Diffusion Bee 上篇，本页不重复展开。

### 安装、模型与基本界面

Draw Things 可从 Mac App Store 安装，也有 iPhone/iPad 版本；首次使用需要自行选择并下载基础模型（文章示例约4个 ckpt、总大小接近5GB）。界面有“基本”“高级”“全部”模式：基本模式覆盖常见生成选项，高级模式提供图生图、放大器等开关，全部模式同时显示；Draw Things 把图生图、修复、放大器等作为选项，而 Diffusion Bee 更常把它们拆成独立功能。当前输入未保留完整界面截图和模型列表，本页不补写。

### 脚本与 PEFT

Draw Things 的脚本功能用于扩展和自定义生成过程，Diffusion Bee 没有对应功能。预设脚本可能只是组合若干参数，社区脚本则可以集成文字生成图像、批量处理、随机提示词、扩展画布、多模型/参数自动适配和性能模式等复杂工作流。作者以 “Flux Auto Workflow” 为例，说明脚本适合反复调整多个参数、批量生成或调用界面未直接提供的功能；脚本能力也是 Draw Things 被视为进阶工具的重要原因。

PEFT（Parameter-Efficient Fine-Tuning）模块用于管理轻量微调模型。它与“设置”中的 LoRA 配置不同：

- **基础 LoRA 配置：** 快速加载一个或多个 LoRA，调整权重/顺序，适合简单风格叠加；
- **PEFT 模块：** 提供更深入的兼容性优化、多 LoRA 叠加、动态切换/参数控制，并可能扩展到 P-Tuning、Adapter 等其他 PEFT 技术，还能与脚本和批量生成集成，适合复杂工作流。

文章没有给出完整 PEFT 参数和模型训练步骤；这些能力的具体实现需参考软件文档和实际测试。

### gRPC 服务器协助

Draw Things 的“服务器协助”通过 gRPC API 把图像生成任务分发到同一局域网内的其他设备（如算力更强的 Mac 或带 GPU 的服务器），主设备只负责界面和轻量任务，重推理在远程设备执行。其优点包括：利用远程 GPU 加速高分辨率/多任务生成、降低主设备资源占用和发热、保持数据在本地网络而不上传公共云。注意事项包括：主/远程设备模型版本要兼容、网络需高带宽低延迟、远程服务端需要相应依赖/GPU 支持、防火墙需允许端口通信。

文章给出简要步骤：在远程设备安装支持 Stable Diffusion 的服务端并启动 gRPC API；在 Draw Things 设置中填写远程 IP/端口并测试连接；选择服务器协助模式生成；检查网络和防火墙。作者明确说实际配置“可没这么简单”，以后会专门写详细文章；当前输入未保留命令和代码，本页不补写。

文章还列出其他支持类似远程算力的工具，如 Automatic1111 WebUI、ComfyUI、Oobabooga、Runway ML、Blender Dream Textures、Ray Serve、TensorFlow/PyTorch Serving、DeepFaceLab、DreamBooth 工具、NVIDIA Omniverse 和 Hugging Face Inference API。它们分别面向图像、文本、视频、3D、分布式训练或云推理，具体能力和配置需要按产品文档核实。

### Diffusion Bee：本地 Stable Diffusion 的入门界面与参数

上篇从 Diffusion Bee 的零配置体验讲起。Diffusion Bee 是基于 Stable Diffusion 的 macOS 桌面应用，隐藏 Python 环境和依赖，下载安装后即可使用，利用 Apple Metal 和 M 系列芯片在本地生成图像，不需要把数据上传云端。它支持 Stable Diffusion 1.x/2.x、SDXL、Inpainting、ControlNet 和 LoRA，提供文本生成图像、提示词优化、不同分辨率、批量处理等功能，适合初学者、创作者快速生成灵感图或草图。

文章按功能梳理 Diffusion Bee：

- **Text to Image：** 输入正向/负向提示词，调整采样步数、文本指导、种子、采样器等；作者展示了默认参数、复杂提示词、不同模型/参数的实际效果。
- **Image to Image：** 以输入图片为基础，通过 Strength 控制原图影响，结合提示词和参数生成新图；可使用 Mask 限制区域。
- **Illusion Generator：** 文章介绍的幻觉/风格生成功能。
- **Inpainting：** 绘制遮罩后重新生成局部内容，适合修复、替换或补充图像；需要相应的 Inpainting 模型。
- **Upscaler：** 对图像进行放大/提升分辨率。
- **AI Canvas：** 组合 Text to Image、Image to Image、Inpainting 和 Generative Fill 的画布式工作区；作者演示了空白画布生成、基于已有图像填充、用 Inpainting 模型替换局部等用法。

高级选项中，作者讨论了 Diffusion/Seed、ControlNet、LoRA 和 Misc 等设置：固定 Seed 可以复现结果，ControlNet 可用草图/姿态等条件控制生成，LoRA 可叠加风格或主题，但要注意模型兼容性和资源消耗；复杂提示词、模型版本、采样参数和负向提示词都会影响输出。作者也承认自己只是初学者，部分说法未必准确，文章是入门参考而非专业图像生成教程。

Diffusion Bee 的核心优势是“开箱即用、学习成本低”；功能深度不如 Midjourney 或专业 Stable Diffusion UI，也不如 Draw Things 的脚本/PEFT/服务器协助丰富。它适合本地隐私、快速体验和基础创作；需要复杂工作流或远程 GPU 时，Draw Things 更合适。当前输入未保留完整参数表、模型链接和截图，本页不补写。

## 关键认识

- Draw Things 与 Diffusion Bee 都是 Apple M 系列本地图像生成工具；Diffusion Bee 更简单、适合新手，Draw Things 功能更全、适合进阶和复杂工作流。
- Draw Things 的扩展性主要来自 ControlNet/LoRA、插件、脚本、PEFT 和 gRPC 服务器协助；这些能力也提高了学习和配置门槛。
- 脚本可把批量生成、随机提示词、画布扩展、模型适配等组合成工作流；PEFT 比基础 LoRA 配置更适合多模型、动态控制和复杂创作流程。
- 服务器协助利用局域网远程 GPU 加速，保持本地数据隐私，但依赖模型兼容、网络质量、远程服务端和防火墙配置，不是“一键可用”。
- 作者明确自己只是入门者，文章重点是工具特性和使用思路，不是完整参数、提示词或模型训练教程；当前输入未保留命令/配置。
- Diffusion Bee 以零配置、本地隐私和简单界面为核心，适合 Mac 新手快速体验；功能深度不如专业 Stable Diffusion UI，也不如 Draw Things 的脚本/PEFT/远程协助。
- Text2Image、Image2Image、Inpainting、Upscaler 和 AI Canvas 通过提示词、Seed、Strength、ControlNet、LoRA、Mask 等参数组合工作，模型版本、兼容性和资源消耗会影响结果。

## 来源与依据

- 个人原始文章：**《Mac上免费的入门级本地AI图像生成工具(下篇)：Draw Things安装及使用教程》**，WordPress Post ID `12805`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12805/`。本页依据原文对 Draw Things/Diffusion Bee 对比、模型/界面、脚本、PEFT、gRPC 服务器协助、其他远程算力工具和作者后话的说明整理。
- 个人原始文章：**《Mac上免费的入门级本地AI图像生成工具(上篇)：Diffusion Bee设置参数详解与实操演示》**，WordPress Post ID `12788`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12788/`。本页依据原文对 Diffusion Bee 本地运行、SD/SDXL/ControlNet/LoRA、Text2Image/Image2Image/Inpainting/Upscaler/AI Canvas 和参数边界的说明整理。
- 性质与范围：文章是作者在 Apple M 系列 Mac、Draw Things 和本地模型环境下的入门体验，不是完整图像生成教程、模型评测或性能基准；当前输入未保留完整命令/配置/截图，本页未补写或开展外部核实。

## 相关知识

- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./embedding-service-pve-lxc.md)：该页讨论本地 AI 基础服务的长期运行边界；本页讨论本地图像生成、脚本和远程 GPU 协助。
- [本地 RAG 最小闭环：Mac mini 上的 Transformers + FAISS 实践](./local-rag-demo-transformers-faiss.md)：该页记录 Mac 本地模型和检索流程；本页记录另一种本地 AI 应用形态（图像生成）及其远程算力协助。
