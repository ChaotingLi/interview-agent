#!/usr/bin/env python3
"""
从 leetcode-host100.md 中提取用户写的答案和代码，
更新到 leetcode-hot100.json 的 answer 字段中。
采用分段切割方式解析，更稳定。
"""

import json
import os
import re

SCRIPT_DIR = os.path.dirname(__file__)
MD_FILE = os.path.join(SCRIPT_DIR, "..", "leetcode-host100.md")
JSON_FILE = os.path.join(SCRIPT_DIR, "..", "data", "java", "leetcode-hot100.json")
PUBLIC_JSON_FILE = os.path.join(SCRIPT_DIR, "..", "public", "data", "java", "leetcode-hot100.json")


def parse_md(filepath):
    """解析 MD 文件，按题号分段提取信息"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # 用正则找到所有题目头的起始位置
    header_re = re.compile(r'^(\d+)\.\s+(.+)$', re.MULTILINE)
    headers = list(header_re.finditer(content))

    problems = {}
    for idx, match in enumerate(headers):
        num = match.group(1)
        title = match.group(2)
        start = match.end()  # 内容从 header 行之后开始
        end = headers[idx + 1].start() if idx + 1 < len(headers) else len(content)
        block = content[start:end]

        # 提取 link
        link = ""
        link_m = re.search(r'(https?://leetcode\.cn/problems/[^\s]+)', block)
        if link_m:
            link = link_m.group(1)

        # 提取 difficulty
        diff = ""
        diff_m = re.search(r'\b(easy|mid|hard|Easy|Mid|Hard)\b', block)
        if diff_m:
            diff = diff_m.group(1).lower()

        # 提取 notes: difficulty 之后、class 定义之前的所有非空非链接行
        notes = ""
        # 先去掉代码块
        code_match = re.search(r'(class\s+\w+|public\s+class\s+\w+)', block)
        before_code = block[:code_match.start()] if code_match else block

        # 从 difficulty 之后取 notes
        if diff_m:
            after_diff = before_code[diff_m.end():]
        else:
            after_diff = before_code

        # 清理 notes
        note_lines = []
        for line in after_diff.split("\n"):
            s = line.strip()
            if s and not s.startswith("http") and not s.startswith("//"):
                note_lines.append(s)
        notes = " ".join(note_lines).strip()

        # 提取所有代码块
        codes = []
        for code_match in re.finditer(r'(?:public\s+)?class\s+\w+[^{]*\{', block):
            code_start = code_match.start()
            # 向前找到 class 声明的真正开始行
            line_start = block.rfind('\n', 0, code_start)
            if line_start == -1:
                line_start = 0
            else:
                line_start += 1

            # 向后匹配括号
            pos = code_match.end()
            brace_count = 1
            while pos < len(block) and brace_count > 0:
                if block[pos] == '{':
                    brace_count += 1
                elif block[pos] == '}':
                    brace_count -= 1
                pos += 1

            code = block[line_start:pos].strip()
            if code and len(code) > 50:
                codes.append(code)

        problems[num] = {
            "title": title,
            "link": link,
            "difficulty": diff,
            "notes": notes,
            "code": "\n\n".join(codes),
        }

    return problems


def main():
    print(f"解析 MD 文件: {MD_FILE}")
    problems = parse_md(MD_FILE)
    print(f"  解析到 {len(problems)} 道题")

    # 加载 JSON
    print(f"读取 JSON: {JSON_FILE}")
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 更新
    updated = 0
    missing = 0
    for q in data["questions"]:
        num_match = re.match(r'^(\d+)\.', q["question"])
        if not num_match:
            continue
        num = num_match.group(1)
        if num not in problems:
            missing += 1
            continue

        p = problems[num]
        notes = p["notes"]
        code = p["code"]

        parts = []
        if p["difficulty"]:
            diff_map = {"easy": "简单", "mid": "中等", "hard": "困难"}
            parts.append(f"难度：{diff_map.get(p['difficulty'], p['difficulty'])}")

        if q["keywords"]:
            parts.append(f"算法标签：{'、'.join(q['keywords'][:5])}")

        if notes:
            parts.append(f"\n解题思路：{notes}")

        if code:
            formatted_code = f"```java\n{code}\n```"
            parts.append(f"\n参考代码：{formatted_code}")

        if p["link"]:
            parts.append(f"\n在线做题：{p['link']}")

        q["answer"] = "\n".join(parts)
        updated += 1

    print(f"  更新了 {updated} 道题，{missing} 道未找到")

    # 保存
    for path in [JSON_FILE, PUBLIC_JSON_FILE]:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"保存到 {path}")

    print("完成！")


if __name__ == "__main__":
    main()
