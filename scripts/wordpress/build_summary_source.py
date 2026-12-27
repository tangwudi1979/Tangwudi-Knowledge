import requests
import re
import html
import json
import os
from urllib.parse import urlparse

# --------------------------
# WordPress 站点访问地址
# 建议优先使用本机地址访问（如 http://127.0.0.1），
# 避免请求经过 Cloudflare WAF、防火墙等外部安全策略而被拦截。
# 如果使用远程地址，请确保运行脚本的主机能够正常访问 WordPress REST API。
# --------------------------
BASE_URL = "http://127.0.0.1"
 
 
# -------------------------
# 获取 WordPress 文章
# -------------------------
def fetch_posts(base_url):
    posts = []
    page = 1
 
    while True:
        url = f"{base_url}/wp-json/wp/v2/posts?page={page}&per_page=100"
 
        resp = requests.get(url)
 
        if resp.status_code != 200:
            break
 
        data = resp.json()
        posts.extend(data)
 
        total_pages = int(resp.headers.get("X-WP-TotalPages", 1))
 
        print(f"Fetched page {page}/{total_pages}")
 
        if page >= total_pages:
            break
 
        page += 1
 
    return posts
 
 
# -------------------------
# URL -> Path
# -------------------------
def extract_path(url: str) -> str:
    if not url:
        return ""
 
    return urlparse(url).path
 
 
# -------------------------
# 提取 headings
# -------------------------
def extract_headings(html_content):
    headings = re.findall(
        r"<h[1-6][^>]*>(.*?)</h[1-6]>",
        html_content,
        flags=re.IGNORECASE | re.DOTALL
    )
 
    result = []
 
    for h in headings:
        h = re.sub(r"<[^>]+>", "", h)
        h = html.unescape(h).strip()
 
        if h:
            result.append(h)
 
    return result
 
 
# -------------------------
# HTML 清洗
# -------------------------
def clean_html(raw_html):
    text = raw_html or ""
 
    # code
    text = re.sub(
        r"<pre.*?>.*?</pre>",
        " ",
        text,
        flags=re.DOTALL | re.IGNORECASE
    )
 
    text = re.sub(
        r"<code>.*?</code>",
        " ",
        text,
        flags=re.DOTALL | re.IGNORECASE
    )
 
    # script/style
    text = re.sub(
        r"<script.*?>.*?</script>",
        " ",
        text,
        flags=re.DOTALL | re.IGNORECASE
    )
 
    text = re.sub(
        r"<style.*?>.*?</style>",
        " ",
        text,
        flags=re.DOTALL | re.IGNORECASE
    )
 
    # figure
    text = re.sub(
        r"<figure.*?>.*?</figure>",
        " ",
        text,
        flags=re.DOTALL | re.IGNORECASE
    )
 
    # img
    text = re.sub(
        r"<img[^>]*>",
        " ",
        text,
        flags=re.IGNORECASE
    )
 
    # shortcode
    text = re.sub(r"\[/?[^\]]+\]", " ", text)
 
    # headings -> markdown
    for level in range(1, 7):
        text = re.sub(
            rf"<h{level}[^>]*>",
            "\n\n# ",
            text,
            flags=re.IGNORECASE
        )
 
        text = re.sub(
            rf"</h{level}>",
            "\n\n",
            text,
            flags=re.IGNORECASE
        )
 
    # paragraph
    text = re.sub(
        r"</?p[^>]*>",
        "\n",
        text,
        flags=re.IGNORECASE
    )
 
    # br
    text = re.sub(
        r"<br\s*/?>",
        "\n",
        text,
        flags=re.IGNORECASE
    )
 
    # ul / ol
    text = re.sub(
        r"</?(ul|ol)[^>]*>",
        "\n",
        text,
        flags=re.IGNORECASE
    )
 
    # li
    text = re.sub(
        r"<li[^>]*>",
        "\n- ",
        text,
        flags=re.IGNORECASE
    )
 
    text = re.sub(
        r"</li>",
        "",
        text,
        flags=re.IGNORECASE
    )
 
    # 删除剩余 HTML
    text = re.sub(r"<[^>]+>", " ", text)
 
    text = html.unescape(text)
 
    # 删除 URL
    text = re.sub(r"https?://\S+", " ", text)
 
    # 特殊符号
    text = re.sub(r"[丨|｜•·■◆►▶●]+", " ", text)
 
    # 压缩空格
    text = re.sub(r"[ \t]+", " ", text)
 
    # 压缩空行
    text = re.sub(r"\n{3,}", "\n\n", text)
 
    return text.strip()
 
 
# -------------------------
# 构建正文
# -------------------------
def build_content(clean_text):
    return clean_text.strip()
 
 
# -------------------------
# 构建 summary-source
# -------------------------
def build_summary_source(posts):
    result = []
 
    for post in posts:
        raw_html = post.get("content", {}).get("rendered", "")
 
        title = html.unescape(
            post.get("title", {}).get("rendered", "")
        )
 
        post_id = str(post.get("id", ""))
 
        url = extract_path(post.get("link", ""))
 
        headings = extract_headings(raw_html)
 
        clean_text = clean_html(raw_html)
 
        article = {
            "id": post_id,
            "title": title,
            "url": url,
            "headings": headings,
            "content_length": len(clean_text),
            "content": build_content(clean_text)
        }
 
        result.append(article)
 
    return result
 
 
# -------------------------
# 输出 JSON
# -------------------------
def write_json(data, filename="summary-source.json"):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, filename)
 
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=2
        )
 
    print(f"\nSaved: {output_path}")
 
 
# -------------------------
# Main
# -------------------------
if __name__ == "__main__":
    posts = fetch_posts(BASE_URL)
 
    print(f"\nFetched posts: {len(posts)}")
 
    summary_source = build_summary_source(posts)
 
    print(
        f"Built summary source: "
        f"{len(summary_source)} articles"
    )
 
    write_json(summary_source)
 
    if summary_source:
        print("\nSample:\n")
        print(
            json.dumps(
                summary_source[0],
                ensure_ascii=False,
                indent=2
            )[:2000]
        )