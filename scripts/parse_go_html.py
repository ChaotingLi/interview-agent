#!/usr/bin/env python3
"""重新解析 Golang 面试题 HTML，保留代码块格式"""

import json
import os
import re
from bs4 import BeautifulSoup

HTML_FILE = r"E:\Downloads\Golang面试题 _ 小林coding _ Java面试学习.html"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "go")
PUBLIC_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "data", "go")

CATEGORY_KEY_MAP = {
    "1": "go-basics", "2": "go-slice", "3": "go-map", "4": "go-channel",
    "5": "go-sync", "6": "go-context", "7": "go-interface", "8": "go-reflect",
    "9": "go-gmp", "10": "go-memory", "11": "go-gc", "12": "go-code",
}


def clean_text(text: str) -> str:
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_keywords(text: str) -> list:
    kw_pool = [
        "协程", "goroutine", "GMP", "GC", "垃圾回收", "内存",
        "slice", "切片", "map", "channel", "管道", "并发",
        "锁", "Mutex", "sync", "context", "interface", "接口",
        "反射", "reflect", "指针", "defer", "panic", "recover",
        "栈", "堆", "逃逸", "调度", "三色标记", "写屏障",
        "select", "WaitGroup", "string", "rune", "struct",
        "make", "new", "nil", "Golang", "Go",
    ]
    text_lower = text.lower()
    found = []
    for kw in kw_pool:
        if kw.lower() in text_lower:
            found.append(kw)
    return found[:6]


def get_body_text(soup):
    """获取 body 文本，保留代码块"""
    body = soup.find("body")
    if not body:
        return ""

    # 移除无关标签
    for tag in body.find_all(["style", "script", "nav", "footer", "header"]):
        tag.decompose()
    # 移除 darkreader 样式
    for tag in body.find_all("style"):
        if tag.get("class") and "darkreader" in " ".join(tag.get("class", [])):
            tag.decompose()

    # 将 <pre><code> 转为 markdown 代码块
    for pre in body.find_all("pre"):
        lang = ""
        code_tag = pre.find("code")
        if code_tag:
            cls = code_tag.get("class", [])
            if cls:
                for c in cls:
                    if c.startswith("language-"):
                        lang = c[9:]
                        break
            code_text = code_tag.get_text()
        else:
            code_text = pre.get_text()
        # 清理代码文本中的多余空白
        code_text = code_text.rstrip()
        md_block = f"\n```{lang}\n{code_text}\n```\n"
        pre.replace_with(md_block)

    # 将行内 <code> 转为反引号
    for code in body.find_all("code"):
        text = code.get_text().strip()
        if text and "\n" not in text:
            code.replace_with(f"`{text}`")
        else:
            code.replace_with(text)

    text = body.get_text(separator="\n", strip=True)
    return text


def main():
    print("读取 HTML...")
    with open(HTML_FILE, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    text = get_body_text(soup)

    # 用 # 分隔符拆分段落（# 在原文中作为分隔符）
    # 找到所有分类标题和问题位置
    lines = text.split('\n')
    cleaned = []
    for line in lines:
        s = line.strip()
        cleaned.append(s if s else '')
    text = '\n'.join(cleaned)

    # 按 # 分隔符拆分
    sections = re.split(r'\n#\n', text)

    # 匹配分类/问题
    cat_re = re.compile(r'^(\d+)\.\s+(.+面试题.*)$')
    q_re = re.compile(r'^(\d+)\.(\d+)\s+(.+)$')

    categories = {}
    current_category = None
    current_question = None
    current_answer_lines = []

    for section in sections:
        section = section.strip()
        if not section:
            continue

        # 检查是否是分类标题
        first_line = section.split('\n')[0]
        cat_match = cat_re.match(first_line)
        if cat_match:
            # 保存前一个问题
            if current_question and current_category:
                current_question["answer"] = clean_text('\n'.join(current_answer_lines))
                current_question["answer"] = re.sub(r'\n#\n?', '\n', current_question["answer"])
                current_question["answer"] = re.sub(r'^#\n?', '', current_question["answer"])
                current_question["answer"] = current_question["answer"].strip()
                current_question["keywords"] = extract_keywords(current_question["answer"])
                if current_category not in categories:
                    categories[current_category] = []
                categories[current_category].append(current_question)

            cat_num = cat_match.group(1)
            current_category = cat_num + '. ' + cat_match.group(2)
            current_question = None
            current_answer_lines = []

            remaining = '\n'.join(section.split('\n')[1:]).strip()
            if remaining:
                q_match = q_re.match(remaining.split('\n')[0])
                if q_match:
                    current_question = {"question": q_match.group(3)}
                    current_answer_lines = [remaining.split('\n', 1)[1] if '\n' in remaining else '']
            continue

        # 检查是否是新问题
        q_match = q_re.match(first_line)
        if q_match and current_category:
            if current_question:
                current_question["answer"] = clean_text('\n'.join(current_answer_lines))
                current_question["answer"] = re.sub(r'\n#\n?', '\n', current_question["answer"])
                current_question["answer"] = re.sub(r'^#\n?', '', current_question["answer"])
                current_question["answer"] = current_question["answer"].strip()
                current_question["keywords"] = extract_keywords(current_question["answer"])
                if current_category not in categories:
                    categories[current_category] = []
                categories[current_category].append(current_question)

            current_question = {"question": q_match.group(3)}
            current_answer_lines = [section.split('\n', 1)[1] if '\n' in section else '']
        else:
            if current_question:
                current_answer_lines.append(section)

    # 保存最后一个问题
    if current_question and current_category:
        current_question["answer"] = clean_text('\n'.join(current_answer_lines))
        current_question["answer"] = re.sub(r'\n#\n?', '\n', current_question["answer"])
        current_question["answer"] = re.sub(r'^#\n?', '', current_question["answer"])
        current_question["answer"] = current_question["answer"].strip()
        current_question["keywords"] = extract_keywords(current_question["answer"])
        if current_category not in categories:
            categories[current_category] = []
        categories[current_category].append(current_question)

    # 输出
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    total = 0
    summary_cats = []

    for cat_name, questions in categories.items():
        cat_num = cat_name.split('.')[0] if '.' in cat_name else ''
        cat_key = CATEGORY_KEY_MAP.get(cat_num, f"go-{cat_num}")
        count = len(questions)
        total += count

        output = {
            "category": cat_name,
            "category_key": cat_key,
            "url": "https://www.xiaolincoding.com/interview/golang.html",
            "count": count,
            "questions": questions,
        }

        for d in [OUTPUT_DIR, PUBLIC_DIR]:
            fpath = os.path.join(d, f"{cat_key}.json")
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(output, f, ensure_ascii=False, indent=2)
        summary_cats.append([cat_name, count])
        print(f"  {cat_name}: {count} 题 -> {cat_key}.json")

    summary = {
        "total_categories": len(categories),
        "total_questions": total,
        "categories": summary_cats,
    }
    for d in [OUTPUT_DIR, PUBLIC_DIR]:
        with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n完成！共 {len(categories)} 个分类，{total} 道题")


if __name__ == "__main__":
    main()
