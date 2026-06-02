#!/usr/bin/env python3
"""爬取 CSDN Kubernetes 面试题 — 基于 HTML 结构"""

import json
import os
import re
from bs4 import BeautifulSoup
import requests

URL = "https://blog.csdn.net/MssGuo/article/details/125267817"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "devops")
PUBLIC_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "data", "devops")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}


def clean_text(text: str) -> str:
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_keywords(text: str) -> list:
    kw_pool = [
        "Docker", "容器", "镜像", "Kubernetes", "k8s", "pod", "Pod",
        "service", "Service", "deployment", "Deployment",
        "kubelet", "kube-proxy", "etcd", "API Server", "调度",
        "PV", "PVC", "存储", "网络", "安全", "Node", "节点",
        "探针", "钩子", "回滚", "滚动更新", "集群", "生命周期",
        "重启", "镜像拉取", "pause", "命名空间", "标签",
        "Scheduler", "Controller", "Dockerfile", "copy-on-write",
    ]
    found = []
    for kw in kw_pool:
        if kw.lower() in text.lower():
            found.append(kw)
    return found[:6]


def main():
    print(f"爬取 {URL}")
    resp = requests.get(URL, headers=HEADERS, timeout=30)
    soup = BeautifulSoup(resp.text, "html.parser")
    article = soup.find("div", id="content_views")
    if not article:
        print("找不到文章内容")
        return

    # 移除无关元素，但保留代码块内容
    for tag in article.find_all(["img", "svg", "style"]):
        tag.decompose()
    # 把 <pre><code> 转为 markdown 代码块
    for pre in article.find_all("pre"):
        code_tag = pre.find("code")
        code_text = code_tag.get_text() if code_tag else pre.get_text()
        pre.replace_with(f"\n```\n{code_text}\n```\n")

    # 找到所有 h3 标签作为问题标题
    h3_tags = article.find_all("h3")
    questions = []

    for h3 in h3_tags:
        q_text = h3.get_text(strip=True)
        # 过滤不是问题的 h3（如"前言"、"目录"等）
        skip_words = ["前言", "目录", "关注", "推荐", "版权", "转载"]
        if any(w in q_text for w in skip_words) or len(q_text) < 5:
            continue

        # 收集答案：h3 后面的所有兄弟节点，直到下一个 h3
        answer_parts = []
        current = h3.next_sibling
        while current:
            if current.name == "h3":
                break
            if hasattr(current, "get_text"):
                text = current.get_text(strip=True)
                if text and len(text) > 5:
                    answer_parts.append(text)
            elif hasattr(current, "string") and current.string:
                text = current.string.strip()
                if text and len(text) > 5:
                    answer_parts.append(text)
            current = current.next_sibling

        answer = clean_text('\n'.join(answer_parts))
        if not answer:
            answer = "（参考答案待补充）"

        questions.append({
            "question": q_text,
            "answer": answer,
            "keywords": extract_keywords(q_text + " " + answer),
        })

    print(f"提取到 {len(questions)} 个问题")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    output = {
        "category": "Kubernetes",
        "category_key": "kubernetes",
        "url": URL,
        "count": len(questions),
        "questions": questions,
    }

    for d in [OUTPUT_DIR, PUBLIC_DIR]:
        fpath = os.path.join(d, "kubernetes.json")
        with open(fpath, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

    summary = {
        "total_categories": 1,
        "total_questions": len(questions),
        "categories": [["Kubernetes", len(questions)]],
    }
    for d in [OUTPUT_DIR, PUBLIC_DIR]:
        with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"完成！{len(questions)} 道题")


if __name__ == "__main__":
    main()
