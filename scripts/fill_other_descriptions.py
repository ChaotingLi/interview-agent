#!/usr/bin/env python3
"""为 leetcode-other.json 的题目补充描述"""

import json
import os
import re
import time
import requests

GRAPHQL_URL = "https://leetcode.cn/graphql/"
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://leetcode.cn/",
}

QUESTION_DETAIL_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    titleSlug
    translatedTitle
    translatedContent
    difficulty
    topicTags { name translatedName }
  }
}
"""


def clean_html(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'&nbsp;', ' ', text)
    text = re.sub(r'&lt;', '<', text)
    text = re.sub(r'&gt;', '>', text)
    text = re.sub(r'&amp;', '&', text)
    text = re.sub(r'&quot;', '"', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def fetch_question_detail(title_slug):
    resp = requests.post(GRAPHQL_URL, json={
        "query": QUESTION_DETAIL_QUERY,
        "variables": {"titleSlug": title_slug},
    }, headers=HEADERS, timeout=30)
    data = resp.json()
    return data.get("data", {}).get("question", {})


def main():
    for data_dir in ["data/leetcode", "public/data/leetcode"]:
        filepath = os.path.join(data_dir, "leetcode-other.json")
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        for i, q in enumerate(data["questions"]):
            # 已经有过描述的跳过
            if "\n\n" in q["question"] and len(q["question"].split("\n\n")[1]) > 50:
                continue

            # 从 answer 提取 titleSlug
            slug_match = re.search(r'problems/([^/\s]+)', q.get("answer", ""))
            if not slug_match:
                print(f"  跳过 #{i}: 无链接")
                continue

            title_slug = slug_match.group(1)
            print(f"  [{i+1}/{data['count']}] {q['question'][:50]} -> {title_slug}")

            detail = fetch_question_detail(title_slug)
            if not detail:
                continue

            # 更新标题
            title = detail.get("translatedTitle") or q["question"]
            num = q["question"].split(".")[0]
            q["question"] = f"{num}. {title}"

            # 追加描述
            content = detail.get("translatedContent") or ""
            desc = clean_html(content)
            if len(desc) > 500:
                desc = desc[:500] + "..."
            if desc:
                q["question"] += f"\n\n{desc}"

            # 获取难度
            diff_map = {"Easy": "简单", "Medium": "中等", "Hard": "困难"}
            cn_diff = diff_map.get(detail.get("difficulty", ""), "")
            tags = detail.get("topicTags", [])
            tag_names = [t.get("translatedName") or t.get("name", "") for t in tags[:5]]

            answer = q.get("answer", "")

            # 重建 answer 开头部分
            new_header_parts = []
            if cn_diff:
                new_header_parts.append(f"难度：{cn_diff}")
            if tag_names:
                new_header_parts.append(f"算法标签：{'、'.join(tag_names)}")
                q["keywords"] = tag_names

            if new_header_parts:
                new_header = '\n'.join(new_header_parts)
                # 替换旧的开头行（难度/标签）或插入
                if "难度：" in answer:
                    # 找到第一个非难度非标签行之前的位置
                    lines = answer.split('\n')
                    body_start = 0
                    for i, line in enumerate(lines):
                        if not line.startswith("难度：") and not line.startswith("算法标签："):
                            body_start = i
                            break
                    body = '\n'.join(lines[body_start:])
                    q["answer"] = new_header + '\n' + body
                else:
                    q["answer"] = new_header + '\n' + answer

            time.sleep(0.3)

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"保存 {filepath}")


if __name__ == "__main__":
    main()
