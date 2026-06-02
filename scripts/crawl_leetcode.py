#!/usr/bin/env python3
"""
爬取 LeetCode Hot 100 题目数据
使用 leetcode.cn GraphQL API — 通过 studyPlanV2Detail 获取真正的热题100列表
"""

import json
import os
import re
import time
import requests

GRAPHQL_URL = "https://leetcode.cn/graphql/"
LEETCODE_URL = "https://leetcode.cn/problems"

HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://leetcode.cn/",
}

# 获取 Hot 100 题单（PlanQuestionLightNode 字段）
HOT100_LIST_QUERY = """
query {
  studyPlanV2Detail(planSlug: "top-100-liked") {
    name
    planSubGroups {
      slug
      questions {
        titleSlug
        translatedTitle
        questionFrontendId
        difficulty
        paidOnly
      }
    }
  }
}
"""

# 题目详情
QUESTION_DETAIL_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    translatedTitle
    translatedContent
    difficulty
    topicTags {
      name
      translatedName
    }
    solution {
      content
    }
  }
}
"""


def clean_html(text: str) -> str:
    """清理 HTML 标签"""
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


def fetch_hot100_list():
    """获取真正的 Hot 100 题单"""
    print("正在获取 LeetCode Hot 100 题单 (top-100-liked)...")
    resp = requests.post(GRAPHQL_URL, json={
        "query": HOT100_LIST_QUERY,
    }, headers=HEADERS, timeout=30)

    data = resp.json()

    if "errors" in data:
        print(f"  API 错误: {data['errors']}")
        return None

    plan = data.get("data", {}).get("studyPlanV2Detail", {})
    plan_name = plan.get("name", "Unknown")
    print(f"  题单名称: {plan_name}")

    problems = []
    for group in plan.get("planSubGroups", []):
        for q in group.get("questions", []):
            if q.get("paidOnly"):
                continue
            problems.append({
                "titleSlug": q["titleSlug"],
                "title": q.get("translatedTitle") or q.get("title", ""),
                "frontendId": q["questionFrontendId"],
            })

    print(f"  共获取 {len(problems)} 道题")
    return problems


def fetch_question_detail(title_slug):
    """获取单道题的详细信息"""
    resp = requests.post(GRAPHQL_URL, json={
        "query": QUESTION_DETAIL_QUERY,
        "variables": {"titleSlug": title_slug},
    }, headers=HEADERS, timeout=30)

    data = resp.json()
    question = data.get("data", {}).get("question", {})
    return question


def generate_answer(question_detail):
    """根据题目信息生成答案"""
    difficulty = question_detail.get("difficulty", "")
    difficulty_map = {"Easy": "简单", "Medium": "中等", "Hard": "困难"}
    cn_difficulty = difficulty_map.get(difficulty, difficulty)

    tags = question_detail.get("topicTags", [])
    tag_names = [t.get("translatedName") or t.get("name", "") for t in tags]
    tag_str = "、".join(tag_names[:5]) if tag_names else "待分类"

    lines = [
        f"难度：{cn_difficulty}",
        f"算法标签：{tag_str}",
    ]

    # 官方题解
    solution = question_detail.get("solution")
    if solution and solution.get("content"):
        solution_text = clean_html(solution["content"])
        if len(solution_text) > 600:
            solution_text = solution_text[:600] + "..."
        lines.append(f"\n解题思路：{solution_text}")

    lines.append(f"\n在线做题：{LEETCODE_URL}/{question_detail.get('titleSlug', '')}")

    return "\n".join(lines)


def main():
    output_dir = os.path.join(os.path.dirname(__file__), "..", "data", "java")
    os.makedirs(output_dir, exist_ok=True)

    # Step 1: 获取 Hot 100 题单
    problems = fetch_hot100_list()
    if not problems:
        print("获取失败，退出")
        return

    # Step 2: 逐个获取题目详情
    questions = []
    for i, problem in enumerate(problems):
        print(f"  [{i+1}/{len(problems)}] {problem['frontendId']}. {problem['title']}")

        detail = fetch_question_detail(problem["titleSlug"])

        if not detail:
            questions.append({
                "question": f"{problem['frontendId']}. {problem['title']}",
                "answer": f"题目链接：{LEETCODE_URL}/{problem['titleSlug']}",
                "keywords": [],
            })
            continue

        tags = detail.get("topicTags", [])
        keywords = [t.get("translatedName") or t.get("name", "") for t in tags[:6]]

        title = detail.get("translatedTitle") or detail.get("title") or problem["title"]

        # 题目描述
        content = detail.get("translatedContent") or ""
        desc = clean_html(content)
        if len(desc) > 500:
            desc = desc[:500] + "..."

        question_text = f"{problem['frontendId']}. {title}"
        if desc:
            question_text += f"\n\n{desc}"

        answer = generate_answer(detail)

        questions.append({
            "question": question_text,
            "answer": answer,
            "keywords": keywords,
        })

        time.sleep(0.3)

    # Step 3: 保存
    output_data = {
        "category": "LeetCode Hot 100",
        "category_key": "leetcode-hot100",
        "url": "https://leetcode.cn/problem-list/2cktk81i/",
        "count": len(questions),
        "questions": questions,
    }

    output_file = os.path.join(output_dir, "leetcode-hot100.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    print(f"\n保存到 {output_file}")

    public_dir = os.path.join(os.path.dirname(__file__), "..", "public", "data", "java")
    os.makedirs(public_dir, exist_ok=True)
    public_file = os.path.join(public_dir, "leetcode-hot100.json")
    with open(public_file, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    print(f"复制到 {public_file}")

    print(f"\n完成！共 {len(questions)} 道 Hot 100 题目")


if __name__ == "__main__":
    main()
