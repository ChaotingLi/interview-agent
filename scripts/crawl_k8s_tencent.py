#!/usr/bin/env python3
"""爬取腾讯云 K8s 面试题 — 独立分类"""

import json
import os
import re
import requests
from bs4 import BeautifulSoup

URL = "https://cloud.tencent.com.cn/developer/article/2503899"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "devops")
PUBLIC_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "data", "devops")

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}


def clean_text(text: str) -> str:
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_keywords(text: str) -> list:
    kw_pool = [
        "Kubernetes", "k8s", "Pod", "Deployment", "Service", "Ingress",
        "ConfigMap", "Secret", "StatefulSet", "DaemonSet", "etcd",
        "kubelet", "kube-proxy", "调度", "网络", "存储", "PVC",
        "探针", "亲和性", "安全", "监控", "日志", "容器",
        "Docker", "镜像", "Node", "集群", "CI/CD", "Helm",
        "HPA", "VPA", "RBAC", "CRD", "Operator", "CNI",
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

    article = soup.find("div", class_=lambda c: c and "article" in " ".join(c).lower())
    if not article:
        for div in soup.find_all("div"):
            text = div.get_text(strip=True)
            if len(text) > 5000 and "Kubernetes" in text:
                article = div
                break

    if not article:
        print("找不到文章内容")
        return

    for pre in article.find_all("pre"):
        code_text = pre.get_text()
        pre.replace_with(f"\n```\n{code_text.strip()}\n```\n")

    for tag in article.find_all(["img", "svg", "style", "script"]):
        tag.decompose()

    text = article.get_text(separator="\n", strip=True)
    lines = [l.strip() for l in text.split('\n') if l.strip()]

    q_pattern = re.compile(
        r'^(.+?)[？?]$|'
        r'^(.+?(?:是什么|有什么区别|有哪些|怎么|如何|为什么|是什么|作用是|区别是|适用于|实现方式|应用场景|原因有哪些|方式有哪些|策略有哪些|分别是)).*$'
    )

    questions = []
    current_q = None
    current_a = []

    for line in lines:
        m = q_pattern.match(line)
        if m and len(line) > 10:
            if current_q and current_a:
                questions.append({
                    "question": current_q,
                    "answer": clean_text('\n'.join(current_a)),
                })
            current_q = line
            current_a = []
        else:
            if current_q:
                current_a.append(line)

    if current_q and current_a:
        questions.append({
            "question": current_q,
            "answer": clean_text('\n'.join(current_a)),
        })

    questions = [q for q in questions if len(q["answer"]) > 20]
    for q in questions:
        q["keywords"] = extract_keywords(q["question"] + " " + q["answer"])

    print(f"提取到 {len(questions)} 个问题")

    # 保存为独立分类
    category_name = "K8s高频面试题(腾讯云)"
    category_key = "k8s-tencent"

    output = {
        "category": category_name,
        "category_key": category_key,
        "url": URL,
        "count": len(questions),
        "questions": questions,
    }

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    for d in [OUTPUT_DIR, PUBLIC_DIR]:
        with open(os.path.join(d, f"{category_key}.json"), "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

    # 更新 summary
    for d in [OUTPUT_DIR, PUBLIC_DIR]:
        with open(os.path.join(d, "summary.json"), "r", encoding="utf-8") as f:
            summary = json.load(f)
        # 检查是否已存在
        found = False
        for cat in summary["categories"]:
            if cat[0] == category_name:
                cat[1] = len(questions)
                found = True
                break
        if not found:
            summary["categories"].append([category_name, len(questions)])
            summary["total_categories"] += 1
        summary["total_questions"] = sum(c[1] for c in summary["categories"])
        with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"完成！{len(questions)} 道题 -> {category_key}.json")


if __name__ == "__main__":
    main()
