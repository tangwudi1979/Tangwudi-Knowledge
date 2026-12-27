#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import os
import time
import re
import argparse
from datetime import datetime

# -------------------------
# 模型及 API 配置
# -------------------------
MODEL = "******"
API_URL = "*****"
API_KEY = "*****"

OUTPUT_FILE = "summary-index.json"
SOURCE_FILE = "summary-source.json"

# 不限制文章长度，完整发送原文
MAX_CONTENT_LENGTH = 0

# 摘要长度校验范围
MIN_LEN = 80
MAX_LEN = 400

# 重试控制
MAX_RETRY = 2
REGEN_RETRY = 3
API_TIMEOUT = 300

# -------------------------
# 排除“结构型页面 / 地图页”,可选项，需根据自己实际场景进行修改
# -------------------------
EXCLUDE_SLUGS = {
    "me",
    "map",
    "cloudflaremap",
    "aimap",
    "singingmap",
    "roadmap",
    "wordpressmap",
}


def is_excluded(article):
    url = article.get("url", "")
    for slug in EXCLUDE_SLUGS:
        if f"/{slug}/" in url:
            return True
    return False


# -------------------------
# 命令行参数
# -------------------------
def parse_args():
    parser = argparse.ArgumentParser(
        description="生成 WordPress 文章 AI 摘要索引"
    )
    parser.add_argument(
        "--id",
        nargs="+",
        metavar="POST_ID",
        help="指定一个或多个 Post ID，强制重新生成对应摘要"
    )
    return parser.parse_args()


# -------------------------
# 读取 source
# -------------------------
def load_source():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, SOURCE_FILE)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# -------------------------
# 加载 cache
# -------------------------
def load_cache():
    if not os.path.exists(OUTPUT_FILE):
        return {}
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# -------------------------
# 原子写入
# -------------------------
def save_cache(cache):
    sorted_cache = dict(
        sorted(cache.items(), key=lambda x: int(x[0]), reverse=True)
    )
    tmp_path = OUTPUT_FILE + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(sorted_cache, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, OUTPUT_FILE)


# -------------------------
# 摘要清洗
# -------------------------
def clean_summary(text):
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# -------------------------
# Prompt
# -------------------------
def build_prompt(article, last_summary=None):
    title = article.get("title", "")
    headings = "\n".join(article.get("headings", []))
    content = article.get("content", "")

    if MAX_CONTENT_LENGTH > 0:
        content = content[:MAX_CONTENT_LENGTH]

    # 重新生成时，加入上一次摘要的失败反馈
    regen_instruction = ""
    if last_summary is not None:
        regen_instruction = f"""
重新生成说明：
此前生成的摘要未通过长度校验或质量检查，内容如下：

{last_summary}

请注意：
- 上一次摘要仅供了解此前的生成结果，不应将其作为本次摘要的主要依据。
- 必须重新阅读下面提供的完整原始文章，独立提炼核心内容。
- 不要仅仅扩写、改写或修补上一次的摘要。
- 如果上一次摘要遗漏了原文的重要信息，应以原文为准。
"""

    prompt = f"""
你是一名中文技术博客编辑。

任务：
阅读文章内容，生成一段面向读者的摘要。

摘要要求：
- 单段输出，不使用标题、分点或其他结构化格式。
- 使用中文撰写。
- 摘要以信息完整、逻辑清晰为优先，不刻意追求短小。通常控制在200～300字，内容较简单的文章可以适当缩短，内容丰富、涉及多个重要知识点或复杂技术机制的文章可以适当增加篇幅，不要为了满足字数而重复表达或堆砌信息。
- 禁止出现“本文”“文章”“作者”“介绍”等指代写作行为或文章本身的表达，直接描述内容及其价值。
- 必须覆盖文章的核心问题、主要思路或解决方案，以及实际结果、结论或认知收获；如果原文没有明确的结果或结论，不得自行补充。
- 在适当情况下体现必要的技术背景、应用场景或现实问题，使读者能够理解相关内容产生的背景和实际意义。
- 如果属于系列内容或体系化主题，可简要体现其在整个知识体系中的位置、与前后内容的关联方向，但不要为了强调系列关系而生硬添加背景。
- 如果属于单篇实践内容，重点突出实际问题、解决思路和关键经验；如果包含架构设计、实践过程或技术演进，应适当体现核心设计思路、关键决策及其原因，而不仅仅描述操作步骤。
- 优先呈现核心知识点及其内在联系，适当保留具有代表性的专业概念、技术机制和关键细节。不要为了追求简洁而过度省略重要信息，也不要将摘要写成知识点清单。
- 不要简单复述章节标题或按照原文目录逐项罗列内容，应当提炼并组织出文章的核心逻辑脉络。
- 不要分析写作过程、文章结构安排或作者的写作意图。
- 不要虚构原文未提及的背景、技术能力、实践效果或结论。
- 不要将实验性探索、尚未验证的设想或阶段性尝试描述为已经成熟或得到验证的方案。
- 保持表达自然、准确、连贯，避免空泛的总结性套话和明显的 AI 腔。

{regen_instruction}

文章标题：
{title}

章节结构：
{headings}

正文：
{content}

只输出摘要：
""".strip()

    return prompt


# -------------------------
# 调用 LLM API
# -------------------------
def call_llm(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }
    resp = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=API_TIMEOUT
    )
    resp.raise_for_status()
    result = resp.json()
    content = result["choices"][0]["message"]["content"]
    return clean_summary(content)


# -------------------------
# 重新生成摘要
# -------------------------
def regenerate(article, last_summary):
    prompt = build_prompt(
        article,
        last_summary=last_summary
    )
    return call_llm(prompt)


# -------------------------
# 校验
# -------------------------
def validate_summary(text):
    return MIN_LEN <= len(text) <= MAX_LEN


# -------------------------
# cache entry
# -------------------------
def build_cache_entry(article, summary):
    return {
        "version": "v1",
        "source_version": "v1",
        "title": article.get("title", ""),
        "summary": summary,
        "model": MODEL,
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


# -------------------------
# 生成单篇文章摘要
# -------------------------
def process_article(article, cache):
    post_id = str(article.get("id"))
    print(f"Processing {post_id}...")

    prompt = build_prompt(article)
    summary = None

    # 首轮生成及重试
    for _ in range(MAX_RETRY):
        summary = call_llm(prompt)
        if validate_summary(summary):
            break

    # 长度不符合要求时，重新阅读原文生成
    if not validate_summary(summary):
        success = False

        for _ in range(REGEN_RETRY):
            summary = regenerate(article, summary)

            if validate_summary(summary):
                success = True
                break

        if not success:
            print(f"Skip {post_id}: invalid summary length ({len(summary)})")
            return False

    # 写入或覆盖缓存
    cache[post_id] = build_cache_entry(article, summary)
    save_cache(cache)

    print(f"Saved {post_id}")
    return True


# -------------------------
# 主逻辑
# -------------------------
def build_cache(target_ids=None):
    source = load_source()
    cache = load_cache()

    # 排除结构型页面和地图页
    source = [
        article for article in source
        if not is_excluded(article)
    ]

    # 指定 ID 模式
    if target_ids:
        article_map = {
            str(article.get("id")): article
            for article in source
        }

        missing_ids = [
            post_id for post_id in target_ids
            if post_id not in article_map
        ]

        if missing_ids:
            print(f"Error: Post ID not found or excluded: {', '.join(missing_ids)}")
            return

        target_articles = [
            article_map[post_id]
            for post_id in target_ids
        ]

        print("Mode: Single article regeneration")
        print(f"Target articles: {len(target_articles)}")

        saved_count = 0
        failed_count = 0

        for article in target_articles:
            try:
                if process_article(article, cache):
                    saved_count += 1
                else:
                    failed_count += 1
            except Exception as e:
                failed_count += 1
                print(f"Failed {article.get('id')}: {e}")
                time.sleep(1)

        print("\nFinished")
        print(f"Saved: {saved_count}")
        print(f"Failed: {failed_count}")
        return

    # 普通批量模式
    total = len(source)
    print("Mode: Batch generation")
    print(f"Total articles (after filter): {total}")

    saved_count = 0
    skipped_count = 0
    failed_count = 0

    for idx, article in enumerate(source, 1):
        post_id = str(article.get("id"))

        if post_id in cache:
            skipped_count += 1
            continue

        print(f"[{idx}/{total}] Processing {post_id}...")

        try:
            if process_article(article, cache):
                saved_count += 1
            else:
                failed_count += 1
            time.sleep(0.3)

        except Exception as e:
            failed_count += 1
            print(f"Failed {post_id}: {e}")
            time.sleep(1)

    print("\nFinished")
    print(f"Saved: {saved_count}")
    print(f"Skipped(existing): {skipped_count}")
    print(f"Failed: {failed_count}")


# -------------------------
# main
# -------------------------
if __name__ == "__main__":
    args = parse_args()
    build_cache(target_ids=args.id)