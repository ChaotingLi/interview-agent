#!/usr/bin/env python3
"""解析 data/leetcode/newdata，加入 leetcode-other.json"""

import json
import os
import re

SCRIPT_DIR = os.path.dirname(__file__)
NEWDATA = os.path.join(SCRIPT_DIR, "..", "data", "leetcode", "newdata")

KEYWORDS_POOL = [
    "数组", "哈希表", "链表", "双指针", "字符串", "栈", "队列",
    "树", "二叉树", "二叉搜索树", "堆", "图", "排序", "搜索",
    "二分查找", "动态规划", "贪心", "回溯", "分治", "递归",
    "滑动窗口", "前缀和", "并查集", "位运算", "数学", "设计",
    "深度优先", "广度优先", "单调栈", "拓扑排序", "字典树",
    "线段树", "树状数组", "快速选择", "BFS", "DFS",
]


def parse_problems(filepath):
    """解析问题文件"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    problems = []
    # 按题号分割
    header_re = re.compile(r'^(\d+)\.\s+(.+)$', re.MULTILINE)
    headers = list(header_re.finditer(content))

    for idx, match in enumerate(headers):
        num = match.group(1)
        title = match.group(2)
        start = match.end()
        end = headers[idx + 1].start() if idx + 1 < len(headers) else len(content)
        block = content[start:end]

        # 提取 link
        link = ""
        link_m = re.search(r'(https?://leetcode\.cn/problems/[^\s]+)', block)
        if link_m:
            link = link_m.group(1)

        # 提取 difficulty
        diff_m = re.search(r'\b(easy|mid|hard|Easy|Mid|Hard)\b', block)
        difficulty = diff_m.group(1).lower() if diff_m else ""
        diff_cn = {"easy": "简单", "mid": "中等", "hard": "困难"}.get(difficulty, "")

        # 提取 notes (difficulty 之后，class 之前)
        notes = ""
        if diff_m:
            after_diff = block[diff_m.end():]
        else:
            after_diff = block

        code_match = re.search(r'(?:public\s+)?class\s+\w+', after_diff)
        if code_match:
            before_code = after_diff[:code_match.start()]
            note_lines = [l.strip() for l in before_code.split('\n') if l.strip()
                          and not l.strip().startswith('http')
                          and not l.strip().startswith('$env')
                          and not l.strip().startswith('//')]
            notes = ' '.join(note_lines)

        # 提取所有代码
        codes = []
        for cm in re.finditer(r'(?:public\s+)?class\s+\w+[^{]*\{', block):
            line_start = block.rfind('\n', 0, cm.start())
            if line_start == -1:
                line_start = 0
            pos = cm.end()
            brace_count = 1
            while pos < len(block) and brace_count > 0:
                if block[pos] == '{': brace_count += 1
                elif block[pos] == '}': brace_count -= 1
                pos += 1
            code = block[line_start:pos].strip()
            if code and len(code) > 50:
                codes.append(code)

        # 提取 keywords
        full_text = title + ' ' + notes
        keywords = [kw for kw in KEYWORDS_POOL if kw in full_text][:6]

        # 构建 answer
        parts = []
        if diff_cn:
            parts.append(f"难度：{diff_cn}")
        if keywords:
            parts.append(f"算法标签：{'、'.join(keywords[:5])}")
        if notes:
            parts.append(f"\n解题思路：{notes}")
        if codes:
            code_text = '\n\n'.join(codes)
            parts.append(f"\n参考代码：\n```java\n{code_text}\n```")
        if link:
            parts.append(f"\n在线做题：{link}")

        problems.append({
            "question": f"{num}. {title}",
            "answer": '\n'.join(parts),
            "keywords": keywords,
        })

    return problems


def main():
    print(f"解析 {NEWDATA}")
    problems = parse_problems(NEWDATA)
    print(f"  解析到 {len(problems)} 道题")

    # 加载现有 other JSON
    other_file = os.path.join(SCRIPT_DIR, "..", "data", "leetcode", "leetcode-other.json")
    with open(other_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 去重合并
    existing = {q["question"].split('.')[0] for q in data["questions"]}
    added = 0
    for p in problems:
        num = p["question"].split('.')[0]
        if num not in existing:
            data["questions"].append(p)
            existing.add(num)
            added += 1

    data["count"] = len(data["questions"])
    print(f"  新增 {added} 道，共 {data['count']} 道")

    # 更新 summary
    summary_file = os.path.join(SCRIPT_DIR, "..", "data", "leetcode", "summary.json")
    with open(summary_file, "r", encoding="utf-8") as f:
        summary = json.load(f)

    for cat in summary["categories"]:
        if cat[0] == "其他":
            cat[1] = data["count"]
    summary["total_questions"] = sum(c[1] for c in summary["categories"])

    # 保存
    for path, d in [(other_file, data), (summary_file, summary)]:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)

    # 同步到 public
    import shutil
    for fname in ["leetcode-other.json", "summary.json"]:
        src = os.path.join(SCRIPT_DIR, "..", "data", "leetcode", fname)
        dst = os.path.join(SCRIPT_DIR, "..", "public", "data", "leetcode", fname)
        shutil.copy(src, dst)

    print("完成！已同步到 public/")
    print(f"\n各分类题数: {summary['categories']}")


if __name__ == "__main__":
    main()
