---
title: "本地大语言模型：Ollama、LobeChat 与 API 供应商接入"
created: 2026-12-23
updated: 2026-12-23
---

## 核心说明

本页整理作者从本地运行开源大语言模型到选择前端和 API 供应商的实践。当前先记录 Mac mini M4 Pro 上通过 Ollama 运行 Llama 3.2 3B、处理跨域访问并接入 LobeChat 的经验：作者把此前 Intel CPU 上约每秒 1—2 字的输出体验，与 M4 Pro 约 5 秒完成同一请求的体验作对比，并测试 Llama 3.2 Vision 11B 的图文输入。文章中的硬件、模型版本和性能数字均来自作者当时的测试环境，不是对所有 Mac 或模型的性能承诺。

## 详细内容

### Mac mini M4 Pro 与 Ollama 部署

作者此前在 Intel i5-13400 迷你主机上以 Docker、仅 CPU 方式运行 Llama 3.2 3B，输出速度约为每秒 1—2 字；换到 M4 Pro Mac mini 后，选择源码方式安装 Ollama（文章记录为 v0.4.1），再下载并运行 Llama 3.2 3B。作者解释，M4 与 M4 Pro 的神经网络引擎核心数相同，但 CPU/GPU 核心、计算能力和内存带宽不同，因此 M4 Pro 在大模型推理上可能更快；这是作者对硬件差异的解释，具体性能仍取决于模型和任务。

Ollama 在没有本地模型时会自动拉取；作者提醒 Ollama 中的模型通常使用 4-bit 量化，以降低权重和激活值的精度、内存占用和计算负载，同时尽量控制精度损失。量化原理属于文章附加解释，本页只保留其与本地资源约束的关系。

### 跨域访问与 macOS 启动方式

作者的本机 LobeChat 可以调用同机 Ollama，但家庭数据中心中的 LobeChat 服务端需要跨主机访问 Ollama，因此必须处理 Ollama 的 CORS/跨域限制。文章区分了 Docker、Linux 源码和 macOS 源码部署：Docker 和 Linux 可通过环境变量或 systemd 服务配置允许跨域；macOS 上作者尝试 `launchctl setenv` 后没有立即生效，最终通过在终端设置环境变量（如 `OLLAMA_ORIGINS`）或写入 shell 配置文件，再启动 Ollama 命令的方式解决。作者也观察到 Ollama 桌面应用与命令行进程的启动、退出关系随版本变化，具体行为应以当前版本验证。

文章没有保留完整的命令和配置文件内容，因此本页不补写具体环境变量值或启动命令；作者的个人结论是：对于从终端启动的 Ollama，终端会话中的 `export` 通常比只依赖 `launchctl setenv` 更直接，但是否生效仍取决于 macOS 版本和实际进程启动方式。

### Llama 3.2 Vision 与本地图文测试

作者进一步尝试 Llama 3.2 Vision 11B：文章把 Llama 3.2 Vision 描述为由 Llama 3.1 LLM、视觉塔和图像适配器组成的多模态模型，支持图像与文本联合输入，也支持纯文本输入；图像—文本模式使用英文输入，纯文本模式支持包括英语、德语、法语、意大利语、葡萄牙语、印地语、西班牙语和泰语在内的多语言。作者在 LobeChat 中配置 Ollama 的 Vision 模型并测试图片识别，认为效果不错，观察到 GPU 利用率在 0—33% 间波动；这是其单次测试的观察，不能据此推断所有任务的资源占用。

### Ollama 的部署方式与模型管理

Post ID 12702 对 Ollama 做了更完整的入门说明。作者把 Ollama 定位为本地运行和管理大语言模型的框架，强调数据留在本地、支持命令行和图形界面、可下载和管理多个模型，并支持通过 Modelfile 和 GGUF 格式导入自定义模型。文章列举的模型包括 LLaMA 系列等；这些模型名称和参数规模是作者当时的概览，实际可用模型应以 Ollama 当前列表为准。

部署方式分为 Docker 和源码安装：

- **Docker：** 可按 CPU、NVIDIA GPU 或 AMD GPU 选择不同运行方式；NVIDIA 需要宿主机驱动和容器工具包，命令中的 `--gpus=all` 只有在驱动和 GPU 支持就绪时才有效；可通过 `OLLAMA_KEEP_ALIVE` 等环境变量调整模型在显存中的保持时间。
- **源码安装：** 支持 macOS、Linux 和 Windows；可通过 `OLLAMA_HOST` 调整监听地址，默认是 `127.0.0.1:11434`。本机 UI 和 Ollama 同机时可使用默认值，跨主机访问时才需要考虑监听地址、防火墙和跨域设置。

文章给出了按参数规模估算内存的粗略方法（例如 7B 模型约需 8 GB 内存，再按比例估算更小模型），但作者明确说这只是粗略参考，实际需求受模型架构、量化和加载方式影响。GGUF 被描述为面向本地推理的二进制模型格式，便于跨平台加载和共享；Ollama 可以通过 Modelfile 的 `FROM` 指令导入本地 GGUF 文件，但当前输入没有保留完整 Modelfile 示例，本页不补写。

### Ollama 命令行与 LobeChat 接入

文章展示了 Ollama 的常规使用路径：安装/拉取模型、运行模型、查看已下载模型、查看运行中的模型、删除模型，以及在容器内直接进入交互界面。作者认为命令行交互主要用于测试，真正日常使用仍应接入本地大模型 UI。

在 LobeChat 中接入 Ollama 有两种方式：手动新建 Llama 3.2 3B 模型配置，或点击“获取模型列表”直接读取 Ollama 已下载的模型。作者推荐后者，但记录了一个具体问题：当 Ollama 和 LobeChat 在同一台设备、服务地址留空并默认使用 `127.0.0.1` 时，检查可能失败；把地址改为设备网卡的真实 IP 后可以通过。这个现象是作者当时遇到的具体问题，不应直接推断为所有版本的固定行为。

作者在仅 CPU 的 Intel 迷你主机上测试 Llama 3.2 3B 和 1B：CPU 利用率很高，1B 的输出速度只比 3B 快一点，作者判断瓶颈主要在 CPU；这说明模型参数更小不一定带来线性速度提升，具体仍取决于硬件和运行时。

### LobeChat 的设置与使用

Post ID 12697 从 API 供应商和第三方 API 供应商的区别讲起，再系统介绍 LobeChat 的设置和使用。作者把直接使用官方 API 与通过第三方中转平台使用 API 分开：前者需要官方 API Key 和可访问的网络环境，后者用一个统一地址和密钥访问多家模型；第三方平台通过渠道管理和请求转发，让 LobeChat 可以用 OpenAI 兼容的配置界面调用其他供应商的模型。作者以 OhMyGPT 为例说明：在 LobeChat 的 OpenAI 设置中填写第三方 API Key、代理地址和模型列表，即使界面显示为 OpenAI，请求也会由第三方平台按模型名转发到对应供应商。这个做法依赖平台的模型命名和兼容性，不能保证所有模型或接口都一致。

LobeChat 也可以作为 PWA 安装到桌面或移动设备。文章说明，PWA 安装后看起来像独立应用，但底层仍依赖默认浏览器引擎；Chrome、Edge、Firefox、Safari 等对 Service Worker、Web App Manifest 和 HTTPS 的支持不同，iOS Safari 对推送通知和后台更新等功能也有限制。作者建议使用较新的 Chrome/Edge 以获得更完整的 PWA 体验，但具体支持仍取决于浏览器和系统。

LobeChat 的应用设置包括：

- **通用设置：** 主题、显示语言、对话样式等界面偏好；
- **系统助手：** 用于话题命名、翻译和助理元数据生成等系统级任务，作者建议按任务选择合适的模型；
- **语言模型：** 配置模型供应商、API Key、代理地址、模型列表和模型参数，是使用本地/第三方模型的核心入口；
- **语音服务：** 配置语音识别和语音合成；
- **默认助手：** 设置默认助手的角色、提示词、对话风格、随机性等参数，每个会话中的助手也可以独立配置。

文章还介绍“会话”“文件”和“发现”三个工作区：会话界面用于多助手、话题管理和参数调整；文件界面支持上传、分类、搜索和知识库整合，但服务端数据库版的文件/知识库功能依赖对象存储等部署参数，作者本人尚未深入使用；发现界面用于添加助手、插件、模型和模型服务商。插件可以让助手获得当前时间等外部能力，但有些插件需要特定网络环境，作者提醒要关注插件权限和可用性。

### 本地 UI 选型与 API 供应商概览

Post ID 12677 是一篇面向 AI 入门者的长文，先比较本地大语言模型 UI，再介绍常见 API 供应商和模型。作者把本地 UI 看作连接用户与模型 API 的交互层，认为选择 UI 时要关注默认支持的供应商数量、模型更新速度、是否支持自定义 API 地址和模型列表，以及部署和维护成本。

文章比较了三种 UI：

- **LobeChat：** 功能丰富、支持插件、多语言和对话管理，部署相对简单；分为客户端数据库模式和服务端数据库模式。客户端模式把会话和配置保存在浏览器/本地数据库，部署轻量但受浏览器缓存和设备更换影响；服务端模式使用 PostgreSQL、MinIO 对象存储和 Logto 等组件，支持多设备同步和集中管理，但部署更复杂。作者当时称 LobeChat 默认支持约 30 家 API 供应商，并支持自定义 API 地址和模型列表。
- **ChatGPT Next Web：** 支持 Vercel、Docker 和传统服务器部署，采用模块化设计，提供多用户、提示词库、对话导出、深色模式和多语言等功能；作者当时称其默认支持约 10 家 API 供应商，模型列表相对固化，但可通过 Custom Endpoint 接入兼容 OpenAI API 的第三方服务。它主要采用客户端数据库模式，也可通过 WebDAV 或 UpStash 做数据同步，作者未详细测试。
- **Chatbot UI：** 提供对话分类、标签、搜索、分析、主题、语音输入和 TTS 等功能，但作者认为部署比前两者麻烦、对新手不够友好，因此不推荐作为入门首选。文章还提到 GPT4All Web UI、Oobabooga、StableLM、Vicuna、LangChain UI、Hugging Face Inference API UI 等其他 UI，但认为它们安装或使用门槛较高。

文章随后用 Transformer、GPT、知识截止日期和 Token 等基础知识解释 API 供应商和计费：Transformer 以自注意力、并行计算、编码器—解码器和位置编码为核心；GPT 基于 Transformer 解码器、通过预训练和微调进行自回归文本生成；`knowledge cutoff` 表示模型训练数据的时间边界，不等于模型发布/更新日期；Token 是模型处理文本和计费的拆分单位，输入和输出 Token 通常共同计入调用成本。这些是文章面向入门者的解释，具体模型的架构、上下文长度、价格和可用性会随时间变化。

文章列举的 API 供应商包括 OpenAI（GPT-4o、GPT-4o-mini、GPT-3.5、O1 等）、Azure OpenAI、Google Gemini、Anthropic Claude，以及 Hugging Face、Mistral、Meta LLaMA 等开源/研究模型；作者还介绍第三方聚合平台 OhMyGPT，强调它不拥有模型，而是通过统一接口和预付费积分整合多家 API，适合需要频繁切换模型或统一查看消费的用户。作者最后按预算、响应速度、复杂任务、多模态和安全/稳定性给出选择建议，并提醒模型名称、价格、地区可用性和接口兼容性具有时间背景；本页不把这些建议当作当前选型结论。

### LobeChat 服务端数据库版部署

Post ID 12586 聚焦 LobeChat 服务端数据库版的部署。作者先区分本地部署版与服务端数据库版：本地版部署简单，适合只在单机使用；服务端数据库版把会话、配置和文件存储放到远程组件中，支持多设备/多用户和数据持久化，但部署和维护更复杂。

文章列出服务端数据库版的主要组件：

- **PostgreSQL：** 保存 LobeChat 的会话和配置数据；
- **MinIO 或兼容 S3 的对象存储：** 保存多模态会话中上传的文件、图片和文档；作者使用自建 MinIO，也提到 Cloudflare R2 等兼容服务；
- **Logto 或其他身份认证：** 通过 OAuth/OIDC/NextAuth 等方式提供登录和用户管理；作者使用本地 Logto，也说明可用 GitHub、Auth0、Azure AD、Authentik、Zitadel 等替代；
- **反向代理与域名：** 作者准备了 LobeChat、MinIO UI/API、Logto UI/API 五个域名，并强调 CORS、回调地址和 `X-Forwarded-Proto` 等代理配置会影响登录。

部署不是一次 `docker compose up` 就能结束：第一次启动后需要进入 Logto 创建应用并取得应用 ID/密钥，进入 MinIO 创建桶、访问策略和 API Key，再把这些值补回配置，重新执行一次 `docker compose up -d`。作者还说明，如果使用 GitHub 身份认证和第三方对象存储，可能减少部分二次配置；但如果使用 Cloudflare Tunnel 代替反向代理，可能因回源行为不易调整而导致 Logto 异常，必要时仍需增加 Nginx 反向代理。当前输入没有保留完整 `docker-compose.yml`、环境变量和命令，本页不补写具体配置。

作者还提供 `docker run` 分离部署各容器的思路，认为它便于单独维护和排错，但多容器项目的依赖关系更复杂；本地部署版则适合不想折腾且只在本地使用的人。部署完成后，LobeChat 的基本设置包括登录、显示语言、语言模型供应商、系统助手、会话、文件和发现等，与 Post ID 12697 的界面说明相互衔接。文章中的域名、端口、镜像和认证配置都是作者当时的示例，具体部署应以 LobeChat 当前官方文档和环境为准。

## 关键认识

- Ollama 把模型下载、加载和本地调用封装起来，适合在个人设备上验证私有 AI；模型大小、量化和硬件决定实际速度。
- 同一台设备上的 LobeChat 调用本地 Ollama 与局域网/服务端 LobeChat 调用 Ollama 是不同网络场景，后者需要处理 CORS 和监听地址。
- macOS 上 `launchctl setenv`、shell `export` 和 Ollama 应用/命令行进程的启动方式会影响环境变量是否被读取；作者的实际结果具有版本和环境背景。
- Llama 3.2 Vision 是图文多模态模型，但其输入语言、模型架构和性能表现应区分文章说明与作者单次测试。
- Ollama 支持 Docker、源码安装、CPU/GPU 和多种模型管理方式；`OLLAMA_HOST`、GPU 驱动、容器工具包和模型量化会影响部署与性能。
- LobeChat 可以直接读取 Ollama 模型列表；本机回环地址检查失败时可尝试网卡 IP，但这是作者遇到的具体现象，不是通用修复保证。
- 模型参数规模和内存需求只是粗略估算，实际表现受模型架构、量化、硬件和加载方式影响。
- 官方 API 与第三方 API 中转的差别在于凭证、计费、模型覆盖和网络依赖；OpenAI 兼容界面只是接入形式，不代表请求仍由 OpenAI 处理。
- LobeChat 的功能分布在应用设置、会话、文件和发现界面；系统助手、默认助手、插件和知识库依赖具体模型、部署方式和权限配置。
- PWA 能改善桌面/移动端入口体验，但仍受默认浏览器和平台特性限制；插件和第三方 API 也会引入网络与可用性边界。
- 本地 UI 的差异不仅在界面，还在供应商覆盖、自定义模型、部署模式、数据存储位置和插件生态；客户端数据库与服务端数据库的隐私、同步和维护成本不同。
- API 供应商、模型版本、Token 计费、知识截止日期和第三方聚合平台都具有明显时间背景，文章中的模型比较和价格只能作为当时概览。
- 第三方聚合平台能统一接入多家模型，但依赖其接口兼容性、渠道稳定性、计费规则和合规边界。
- LobeChat 服务端数据库版由 PostgreSQL、S3/MinIO、Logto/GitHub 等组件和反向代理共同组成，部署需要处理域名、CORS、回调和二次启动。
- 本地版与服务端版的主要差别在数据存储位置、多设备同步和维护复杂度；选择前者还是后者取决于使用人数、隐私和运维能力。
- Cloudflare Tunnel 能简化发布，但在 Logto 等依赖精确回源头/回调的应用上可能带来额外限制，不能替代对所有反向代理行为的验证。

## 来源与依据

- 个人原始文章：**《在 Mac mini(M4 Pro)上部署 Llama 3.2：通过 Ollama 实现高效运行与跨域访问优化全攻略》**，WordPress Post ID `12726`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12726/`。本页依据原文对 M4 Pro/Ollama 部署、Llama 3.2 3B 与 Vision 11B、量化、跨域访问和 macOS 启动方式的说明整理。
- 个人原始文章：**《打造私有AI：基于Ollama在本地搭建开源大语言模型的详细教程》**，WordPress Post ID `12702`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12702/`。本页依据原文对 Ollama 定位、模型、Docker/源码部署、`OLLAMA_HOST`、GGUF/Modelfile、命令行和 LobeChat 接入的说明整理。
- 个人原始文章：**《解锁Lobechat的全部潜能：从设置到实战的完整攻略》**，WordPress Post ID `12697`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12697/`。本页依据原文对 API/第三方 API 供应商、PWA、应用设置、语言模型、系统助手、默认助手、会话、文件和发现/插件功能的说明整理。
- 个人原始文章：**《开启AI之旅：本地大语言模型UI与大语言模型API供应商的入门详解》**，WordPress Post ID `12677`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter12677/`。本页依据原文对 LobeChat/ChatGPT Next Web/Chatbot UI、Transformer/GPT/Token、OpenAI/Azure/Gemini/Claude、OhMyGPT 和模型选择的说明整理。
- 个人原始文章：**《基于开源大语言模型UI框架:Lobechat的详细部署教程》**，WordPress Post ID `12586`，原文 URL：`https://blog.tangwudi.com/technology/docker12586/`。本页依据原文对 LobeChat 本地版/服务端版、PostgreSQL、MinIO、Logto/GitHub、五域名、反向代理、二次部署和基本设置的说明整理。
- 性质与范围：文章是作者在特定 Mac mini、Ollama 版本、LobeChat 部署和测试任务下的实践；当前输入未保留完整命令和截图，性能数字和 GPU 利用率仅代表作者观察，未开展外部核实。

## 相关知识

- [Embedding 作为基础设施：PVE + LXC 中的 Ollama 服务](./embedding-service-pve-lxc.md)：该页把 Ollama 用于长期 embedding 服务；本页关注 Ollama 的本地对话模型、跨域访问和 Mac 硬件体验。
- [Chatbox AI 客户端：前端选型、模型接入、MCP 与知识库](./chatbox-ai-client.md)：该页讨论 AI 客户端选型；本页讨论本地模型服务与 LobeChat 接入。
- [Mac 本地 AI 图像生成：Draw Things 与 Diffusion Bee 的工具路线](./local-ai-image-generation-mac.md)：该页关注本地图像生成；本页关注本地语言/视觉模型的推理与客户端连接。
