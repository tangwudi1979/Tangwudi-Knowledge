# LLM Wiki

## 关于本 Wiki

LLM Wiki 是一个以个人已有知识为锚点、持续积累和扩展的知识系统。它以 Markdown 知识页面为主要载体，整合个人文章、实践经验、研究成果及相关外部知识，并通过知识关联逐步形成可供人和 LLM 理解、查询与维护的知识体系。

本 Wiki 是个人知识工程的基础层，为后续知识结构化、知识关联和知识体系演化提供内容基础。

## 目录导航

| 目录或文件 | 用途 |
|---|---|
| [AGENTS.md](../AGENTS.md) | Wiki 的全局规范，定义系统定位、核心原则、知识组织要求及文件安全边界。 |
| [workflows/](../workflows/) | 工作流程规范，分别定义知识摄入、知识查询和知识维护的具体流程。 |
| [templates/](../templates/) | 知识页面模板，规定正式知识页面的基本结构。 |
| [knowledge/](./) | 知识内容区域，存放知识导航、知识地图及正式知识页面。 |
| [sources/](../sources/) | 原始资料区域，存放博客文章数据及外部参考资料。 |
| [runtime/](../runtime/) | 运行管理区域，存放执行状态、日志和任务记录等非正式知识数据。 |

## 知识导航

- [知识地图](./knowledge-map.md)：查看 Wiki 已积累的知识领域、主题及其关联。
- [知识页面](./pages/)：浏览 Wiki 中已经建立的正式知识页面。

### 已建立的知识页面

- [WordPress 页面请求处理与性能开销](./pages/wordpress-request-processing-and-performance.md)：WordPress 动态请求的处理链路、性能开销来源，以及内部优化与外部优化的划分。
- [WordPress 性能优化：缓存复用与内容交付](./pages/wordpress-performance-optimization.md)：OPcache、对象缓存、页面缓存、插件治理，以及 CDN、多活部署和全站静态导出等性能优化与内容交付方式的作用、适用条件和实践边界。
- [WP-CLI：WordPress 命令行管理与自动化](./pages/wp-cli-wordpress-command-line.md)：WP-CLI 的能力边界、部署方式、常见管理命令，以及用命令行调度静态导出和处理长任务等待的实践研究。
- [Cloudflare Worker + R2 + KV：随机图片 API 架构与演进](./pages/cloudflare-edge-random-image-api.md)：Worker、R2、KV 的职责与协作、基于文件夹的资源管理、随机图片 API 从 v1.0 到 v3.0 的设计演进及实践状态。
- [边缘图片 API 的访问控制与缓存策略](./pages/edge-image-api-access-control-and-caching.md)：爬虫过滤、KV 按 IP 限流、静态路径、缓存控制、配额耗尽降级及其安全边界。
- [唱歌的本质：情感表达与技巧的作用](./pages/singing-as-emotional-expression.md)：作者对唱歌目的、技巧位置、高音文化与普通学习者定位的个人认识和审美判断。
- [身体作为乐器：歌唱发声系统的协作模型](./pages/body-as-instrument-vocal-system-model.md)：作者用呼吸、发声、共鸣、咬字解释歌唱的身体协作模型，以及其简化性质和科学依据边界。
- [身体觉察与声乐学习路径](./pages/body-awareness-and-singing-learning-paths.md)：作者关于身体感受、常见发声问题、觉察修正、觉察型与学院派路径及融合学习的实践反思。
- [Cloudflare AI Search 与托管式 RAG：能力与边界](./pages/cloudflare-ai-search-managed-rag.md)：托管式 RAG 的摄取、分块、索引、混合检索与生成，AI Search 与 Vectorize 的层次差异，以及 Search/Chat 测试结果和来源边界。
- [博客知识库实践：AI Search 接入、索引维护与个人知识库决策](./pages/blog-ai-knowledge-base-practice.md)：多节点博客的索引需求、Sitemap/Discover 接入问题、同步状态、摄入成本，以及保留为个人知识库的决策和 R2 备选方向。
- [AI 知识库的对外供给：接口、Agent 接入与访问治理](./pages/ai-knowledge-access-mcp-public-endpoints.md)：Search、Chat、MCP、Search for Agents 的接入方式，以及公开端点的内容暴露、访问控制和成本治理。