# Tangwudi Knowledge — Personal LLM Wiki

## 1. Project Overview

This is a **Personal LLM Wiki** built and continuously evolving around the knowledge accumulated in my personal blog.

The project uses original blog articles as its primary knowledge sources. With the assistance of AI, it extracts, organizes, connects, and maintains knowledge from these articles, gradually transforming scattered information into a structured, interconnected, and continuously evolving knowledge system.

Rather than simply archiving articles or building a traditional RAG knowledge base, this project focuses on the knowledge behind the documents. It uses original source materials as evidence and continuously develops them into a personal knowledge system.

**Using this repository for your own blog:**

- This repository was originally built around Tangwudi's personal blog.
- Before using it as the knowledge base for your own blog, set `BLOG_BASE_URL` in `AGENTS.md` (section 2.5) to the public base URL for your blog articles, without a trailing slash.
- Subsequent ingestion workflows use `BLOG_BASE_URL` automatically; you do not need to edit `workflows/ingest.md`.
- Changing `BLOG_BASE_URL` does not automatically rewrite existing knowledge pages or source data. The existing knowledge pages, knowledge map, and source data are the original author's personal knowledge assets and should not be treated as your own knowledge data.

## 2. Key Characteristics

- **Built on Personal Blog Content**: Knowledge is primarily derived from original blog articles, with source references preserved for traceability.
- **Knowledge over Documents**: The focus is on identifying and organizing the knowledge contained in documents, rather than merely managing the documents themselves.
- **AI-Assisted Knowledge Engineering**: LLMs assist with knowledge extraction, page organization, relationship discovery, and ongoing maintenance.
- **Continuous Evolution**: The knowledge structure is not a fixed, one-time result. It evolves as new articles, knowledge, and structural improvements are introduced.

## 3. Directory Structure

```text
Tangwudi-Knowledge/
├── knowledge/       # Knowledge content and navigation
│   ├── pages/       # Individual knowledge pages
│   └── audits/      # Knowledge structure audit and review reports
├── sources/         # Source documentation and local-only source data
├── workflows/       # Workflows for ingestion, querying, and maintenance
├── templates/       # Templates for knowledge pages and related documents
├── scripts/         # Supporting tools and automation scripts
│   └── wordpress/   # WordPress source preparation scripts
├── runtime/         # Runtime state and task records
│   ├── state/       # Workflow state
│   └── tasks/       # Task records and stage reports
└── AGENTS.md        # Overall project rules and agent behavior guidelines
```

The directory structure may evolve as the project develops.

## 4. Core Files

| File | Purpose |
|---|---|
| `AGENTS.md` | Defines the project mission, knowledge organization principles, source requirements, and behavioral rules for AI agents. |
| `knowledge/index.md` | An index of knowledge pages, providing an entry point for discovering specific content. |
| `knowledge/knowledge-map.md` | A knowledge map illustrating the major knowledge domains and their overall organization. |
| `workflows/ingest.md` | Defines how to extract knowledge from source materials and build knowledge pages. |
| `workflows/query.md` | Defines how to retrieve information and answer questions based on the Wiki. |
| `workflows/maintenance.md` | Defines procedures for reviewing, updating, organizing, and maintaining knowledge pages. |

## 5. How to Explore the Wiki

If you want to explore the knowledge already organized in this Wiki, the following reading order is recommended:

1. **Knowledge Map**: Start with `knowledge/knowledge-map.md` to understand the major knowledge domains and the overall structure of the Wiki.
2. **Knowledge Index**: Browse `knowledge/index.md` to discover individual knowledge pages.
3. **Knowledge Pages**: Explore the content under `knowledge/pages/` to understand specific topics and their connections.
4. **Original Sources**: Follow the source references in each knowledge page to trace the information back to the corresponding blog articles and original materials.

## 6. Related Resources

- **Project Development and Implementation**: [Personal Knowledge Engineering (Part 3): From Blog Posts to an LLM Wiki — Design and Practice](https://blog.tangwudi.com/en/technology/homedatacenter14906/)
