---
title: "AI 知识库的对外供给：接口、Agent 接入与访问治理"
created: 2026-12-22
updated: 2026-12-22
---

## 核心说明

Cloudflare AI Search 不只是 Playground 中的搜索和聊天，还可以通过 Public Endpoint 提供 Search、Chat Completions 和 MCP 等接口，并借助 UI Snippets、MCP 客户端或 Search for Agents 让网站访客、外部应用和 AI Agent 使用知识库。文章实际验证了搜索栏和 ChatGPT 调用 MCP，也说明不同接口返回的内容与资源消耗不同。Public Endpoint 一旦开启就是公开 API，授权主机主要依靠 CORS 限制浏览器，不能阻止脚本直接调用；公开服务还面临内容批量获取、查询额度消耗和 Agent 调用成本由谁承担的问题。相关产品能力和规则均为文章当时的实践背景。

## 详细内容

### 知识库的几种使用入口

文章区分了知识库的检索、生成和外部调用方式：

- **Search：** 直接检索并返回相关文本块及信息，适合查找原文和核对依据。
- **Chat Completions：** 基于检索内容生成自然语言回答，适合综合理解，但可能混入模型自身知识。
- **MCP：** 让支持 MCP 的 AI 客户端或 Agent 把知识库作为可调用服务；MCP 并不改变知识库内容，而是提供标准化的外部调用入口。
- **Public Endpoint：** 为实例提供外部访问地址，可分别控制 Search、Chat Completions、MCP 是否开放。它可以配合官方 UI Snippets 或自建前端使用。
- **Search for Agents：** 尝试让尚未预先集成的 AI Agent 通过网站声明的元数据发现搜索能力，再调用站内搜索；它返回检索内容供 Agent 自行分析，并不直接生成最终答案。

这些入口并非同一能力的简单别名。调用方要检索原始片段、生成回答、让 Agent 使用工具，或让未预集成的 Agent 自动发现服务，所需接口和治理重点不同。

### UI 集成与 MCP 的实际验证

作者在 WordPress 多节点博客中测试了官方组件。Cloudflare 提供 Search Bar、Search Modal、Chat Bubble、Chat Page 等 UI Snippets，用户填写 Public Endpoint 和提示文字后即可生成前端代码。为避免分别修改每个节点主题文件，作者用 Code Snippets 插件保存 HTML Snippet，再用 PHP Snippet 和输出钩子把短代码渲染到页面位置。这样前端代码随 WordPress 数据库从主写节点同步到只读节点，符合原有部署方式。搜索栏测试返回的结果与 Playground 的 Search 模式一致，说明该集成路径在当时可用。

MCP 方面，作者把开启 Public Endpoint 后得到的 MCP 地址添加为 ChatGPT 的 MCP 服务器，并在会话中调用博客知识库。实际提问要求检索 WordPress 性能优化文章并总结 Cloudflare CDN、Redis 对象缓存和静态化的关系；回复检索到多篇文章并进行了归纳。该测试证明这一具体客户端和配置下能够调用 MCP，但不代表所有客户端、Agent 或问题都能得到同样质量的结果。作者认为，MCP 让知识库能被外部 AI 助手按需调用，与他此前探索的“RAG 之外的知识获取方式”相连接；从文章可确认的是调用路径，不是所有外部 AI 生态都已兼容。

### Search for Agents 的发现机制

文章把 Search for Agents 定位为解决“Agent 事先不知道网站有搜索能力”的机制。调用方原本需要预先知道 Public Endpoint 或 MCP 地址；Search for Agents 则尝试让网站主动声明能力：

- 在 Cloudflare AI Crawl Control 中启用后，服务可自动创建 AI Search 实例、抓取索引，并在网站域名下提供搜索入口。
- 网站在 HTML 中加入元数据，声明站内搜索接口的用途和调用方式；Agent 访问页面时据此发现并调用。
- 搜索入口使用 `.well-known` 路径形式。文章指出 RFC 8615 定义了这类路径机制，但该搜索后缀在当时尚未注册到 IANA 的 Well-Known URI 注册表，因此更准确地说是 Cloudflare 提出的约定，是否有效取决于外部 Agent 是否支持。
- 返回的是 Markdown 格式的相关检索内容，不是 Cloudflare 生成的最终答案；分析、推理和回答仍由 Agent 完成。

作者还记录了当时自动创建流程的域名限制，并给出替代做法：先用 Web 抓取方式为真正需要开放的域名手动创建 AI Search 实例，再在该实例中开启搜索智能体。这说明“自动发现”依赖具体配置入口，文章的经验不应被理解为任意域名都能无额外配置启用。

### Public Endpoint 的访问边界

文章最重要的安全认识是：**Public Endpoint 是公开 API，博客上的搜索框只是交互入口，不是访问边界。** 知道默认公共地址的人可以绕过博客前端，直接用程序调用 Search、Chat 或 MCP。作者当时使用 Cloudflare 默认公共域名，接口不要求身份认证，因此存在两类风险：

- **资源滥用：** 高频检索会消耗语义/全文查询额度；Chat Completions 还会触发回答生成，增加资源和费用消耗，并可能影响正常访客。
- **内容暴露：** Search 直接返回文本块，Chat 也以检索内容为基础。持续构造不同查询可能逐步获取大量知识块。文章谨慎地指出，这不一定意味着能完整导出知识库，但会增加不希望批量公开内容的暴露风险。

Cloudflare 提供的几种控制手段有不同边界：

- **分别开关接口：** 不需要外部 AI 客户端调用 MCP 时，可以直接关闭 MCP，只保留真正需要的入口。
- **授权主机：** 通过 CORS 指定允许访问的浏览器来源域名，只能限制浏览器跨域调用；`curl`、Python 等非浏览器客户端仍可直接请求，因此不能把它当作完整身份认证。
- **Cloudflare Access：** 可在自定义域名前增加身份认证，更适合限制访问对象的私有服务；面向所有博客访客公开搜索时，强制登录通常不符合目标。
- **自定义域名与默认域名：** 作者建议把公共接口放到自己的域名下统一管理，但绑定自定义域名后，默认公共域名仍可能继续可访问，必须手动关闭默认入口，才能避免绕过。
- **请求限制与监控：** 可结合 AI Search 自身速率限制、WAF 规则、按 IP 的频率限制和持续观察异常调用。文章没有把这些配置当作完整解决方案，而是强调公开检索能力需要正式的安全运营。

### 查询成本与 Agent 调用成本

文章把建库的摄入成本与投入使用的查询成本区分开。公开搜索入口越显眼、调用越多，语义查询和全文查询额度消耗越快；文章当时每月各 1000 次免费额度只是其产品背景，不能直接外推到当前。Search for Agents 进一步把成本问题推向外部调用方：作者描述，当时外部 Agent 发起的搜索请求仍计入网站所有者的 AI Search 账户，并消耗该账户的免费查询额度。

如果 Agent 大量使用这类发现机制，成本可能由网站所有者承担。作者没有给出成熟收费或收益分担方案，只提出：如果缺乏合理成本分担机制，这种开放模式能否持续发展仍有疑问。这是文章明确保留的不确定问题，不能被写成已经解决的产品经济模式。

## 关键认识

- Search、Chat、MCP 和 Search for Agents 分别面向片段检索、生成回答、工具调用和 Agent 自动发现，返回内容与责任边界不同。
- UI Snippets 和 MCP 的实际测试说明知识库可接入博客前端和外部 AI 客户端；测试只验证具体配置与样例，不代表全面效果或所有客户端兼容。
- Search for Agents 是文章当时的 Cloudflare 约定，依赖 Agent 支持和正确配置，并非已经普遍采用的标准；它返回检索材料，最终答案仍由 Agent 生成。
- Public Endpoint 是公开 API，授权主机依赖 CORS，只能约束浏览器，不能代替身份认证或阻止脚本调用。
- 开放知识检索会同时消耗查询/生成资源并暴露文本块；应只开放必要接口，使用自定义域名并关闭默认入口，结合速率限制、WAF、监控和必要时的身份认证。
- 外部 Agent 消耗查询额度时，成本由知识库所有者承担，是开放知识服务尚未解决的成本与可持续性问题。

## 来源与依据

- 个人原始文章：**《Cloudflare AI Search 实战：从博客知识库搭建到实际应用》**，WordPress Post ID `14860`，原文 URL：`https://blog.tangwudi.com/technology/homedatacenter14860/`。本页依据原文对 Public Endpoint、UI Snippets、MCP、Search for Agents、安全风险和查询成本的说明及实际测试整理。
- 性质与时效：产品接口、授权主机、CORS、Access、速率限制、Search for Agents 机制及成本均由作者在文章当时描述和测试，本次未查阅官方文档核实现行状态。输入中的部分代码、URL 和界面截图缺失，本页没有补写具体接口地址或代码。

## 相关知识

- [Cloudflare AI Search 与托管式 RAG：能力与边界](./cloudflare-ai-search-managed-rag.md)：该页说明 Search、Chat 的检索与生成机制及产品能力；本页进一步说明这些能力如何经接口、MCP 和 Agent 发现机制提供给外部调用方。
- [博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./blog-ai-knowledge-base-practice.md)：该页记录摄入成本、索引维护和作者最终保留为个人知识库的决定；本页展开公开供给时的查询成本、内容暴露和访问控制边界。
- [边缘图片 API 的访问控制与缓存策略](./edge-image-api-access-control-and-caching.md)：该页记录随机图片 API 面对公开调用、滥用、KV 限流、WAF 和 DDoS 的实践；本页记录 AI 知识库公开接口的访问控制、内容暴露和查询成本，两者都是公开 API 治理的具体案例，但保护对象和资源消耗机制不同。
- [Model Context Protocol（MCP）：AI 应用与外部能力的标准化连接](./model-context-protocol.md)：该页说明 MCP 的 Client/Server 架构、Tool/Resource/Prompt 能力描述以及 AI 应用能力调用的通用背景；本页记录 Cloudflare AI Search 将知识库作为 MCP 服务对外开放的具体实践和治理边界。
