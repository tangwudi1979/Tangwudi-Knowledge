# WordPress 数据源适配工具

本目录提供两个 Python 脚本，用于从 WordPress 博客获取文章数据，并生成 LLM Wiki 知识摄取工作流所需的 JSON 数据文件。

这两个脚本属于 LLM Wiki 的可选数据源适配工具，并非知识管理机制本身的组成部分。其作用是将 WordPress 文章转换为 LLM Wiki 能够使用的标准输入数据，为后续知识摄取提供数据基础。

## 1. 适用范围

- 适用于使用 WordPress 建站的个人博客及其他内容型网站。
- 通过 WordPress REST API 获取已公开发布的文章。
- 默认摘要提示词针对中文技术博客的内容特点进行了优化，其他类型的网站可以根据自身内容和摘要风格调整提示词。
- 不依赖特定的 WordPress 主题，但需要能够正常访问 WordPress REST API。

**注意：** 这两个脚本仅负责 WordPress 数据获取和摘要生成，不是通用的数据导入工具。使用其他博客平台或内容管理系统的用户，需要自行实现对应的数据适配程序，只要最终生成的数据符合 LLM Wiki 的输入格式即可。

## 2. 脚本说明

| 脚本 | 功能 |
|---|---|
| `build_summary_source.py` | 通过 WordPress REST API 获取文章，整理并生成 `summary-source.json` |
| `build_summary_index.py` | 读取 `summary-source.json`，调用大语言模型生成文章摘要，最终生成 `summary-index.json` |

两个脚本分别承担原始数据获取和 AI 摘要生成任务。

### summary-source.json

保存从 WordPress 获取的文章原始数据，包括文章 ID、标题、URL、章节结构和正文内容等，具体字段以脚本实际生成结果为准。

该文件是后续 AI 摘要生成及知识摄取的数据基础。

### summary-index.json

保存文章对应的 AI 摘要及相关元数据，包括文章 ID、标题、摘要内容、使用的模型和更新时间等。

摘要用于辅助后续知识摄取过程中的文章理解和知识定位，不代替原始文章作为事实依据。

## 3. 运行环境

- Python 3
- Python 第三方依赖：`requests`

安装依赖：

```bash
pip install requests
```

## 4. 配置说明

### 4.1 WordPress 访问地址

在 `build_summary_source.py` 中配置：

```python
BASE_URL = "http://127.0.0.1"
```

建议优先使用本机地址访问 WordPress，例如 `http://127.0.0.1`，避免请求经过 Cloudflare WAF、防火墙等外部安全策略而被拦截。

如果使用远程地址，请确保运行脚本的主机能够正常访问 WordPress REST API。

默认情况下，WordPress REST API 允许匿名读取已公开发布的文章，因此获取公开文章通常不需要额外认证。

### 4.2 模型 API 配置

在 `build_summary_index.py` 中配置：

```python
MODEL = "模型名称"
API_URL = "API 接口地址"
API_KEY = "API 密钥"
```

脚本采用兼容 OpenAI Chat Completions 格式的 API 接口，实际使用的模型及服务商由用户自行配置。

请勿将真实 API Key 提交到公开代码仓库。

### 4.3 摘要生成参数

`build_summary_index.py` 中还提供了一些可调整参数：

- `MIN_LEN` / `MAX_LEN`：摘要长度校验范围。
- `MAX_RETRY`：首次生成的尝试次数。
- `REGEN_RETRY`：摘要不符合长度要求时，重新阅读原文生成的尝试次数。
- `API_TIMEOUT`：模型 API 请求超时时间。
- `EXCLUDE_SLUGS`：排除不需要生成摘要的结构型页面或特殊页面。

默认摘要提示词针对中文技术博客进行了优化。如果使用其他类型的网站，可以根据实际内容修改 `build_prompt()` 中的提示词要求。

## 5. 使用方法

建议按照以下顺序执行两个脚本。

### 第一步：生成原始文章数据

运行：

```bash
python3 build_summary_source.py
```

脚本通过 WordPress REST API 获取文章，并生成：

```text
summary-source.json
```

### 第二步：生成 AI 摘要索引

确认 `summary-source.json` 已生成后，运行：

```bash
python3 build_summary_index.py
```

脚本读取原始文章数据，调用配置好的模型 API，为尚未生成摘要的文章创建摘要，并生成：

```text
summary-index.json
```

### 第三步：重新生成指定文章的摘要

如果需要重新生成某篇文章的摘要，可以使用 `--id` 参数指定 WordPress Post ID：

```bash
python3 build_summary_index.py --id 12345
```

也可以一次指定多个文章 ID：

```bash
python3 build_summary_index.py --id 12345 12346 12347
```

指定 ID 模式会重新生成对应文章的摘要，即使缓存中已经存在该文章的摘要，也会重新调用模型。

## 6. 数据文件与安全说明

两个脚本生成的 JSON 文件属于本地数据文件：

- `summary-source.json`
- `summary-index.json`

默认不纳入 Git 版本控制，也不应直接提交到公开仓库。

生成的文件应放入 LLM Wiki 对应的数据源目录：

```text
sources/
└── blog/
    └── json/
        ├── summary-source.json
        └── summary-index.json
```

该目录仅用于存放本地数据文件，仓库中提供的 README 用于说明目录用途。

**需要注意：** `summary-source.json` 包含博客文章的原始正文数据，`summary-index.json` 包含由模型生成的摘要。请根据自身的数据管理和隐私要求妥善保存，不要因为使用了公开文章就默认将整个数据文件公开。

---

这两个脚本提供的是一种 WordPress 数据接入参考实现。其他内容平台的用户可以参考其数据组织方式，实现自己的数据适配程序，而不需要改变 LLM Wiki 后续的知识摄取和维护机制。