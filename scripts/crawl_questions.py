#!/usr/bin/env python3
"""
爬取 javabetter.cn 面试题数据 - 优化版 v2
"""

import json
import os
import re
from typing import List, Dict, Any
import requests
from bs4 import BeautifulSoup
import time

BASE_URL = "http://javabetter.cn"
CATEGORY_URLS = {
    "javase": f"{BASE_URL}/sidebar/sanfene/javase.html",
    "collection": f"{BASE_URL}/sidebar/sanfene/collection.html",
    "javathread": f"{BASE_URL}/sidebar/sanfene/javathread.html",
    "jvm": f"{BASE_URL}/sidebar/sanfene/jvm.html",
    "mysql": f"{BASE_URL}/sidebar/sanfene/mysql.html",
    "redis": f"{BASE_URL}/sidebar/sanfene/redis.html",
    "spring": f"{BASE_URL}/sidebar/sanfene/spring.html",
    "network": f"{BASE_URL}/sidebar/sanfene/network.html",
    "fenbushi": f"{BASE_URL}/sidebar/sanfene/fenbushi.html",
    "weifuwu": f"{BASE_URL}/sidebar/sanfene/weifuwu.html",
    "rocketmq": f"{BASE_URL}/sidebar/sanfene/rocketmq.html",
    "mybatis": f"{BASE_URL}/sidebar/sanfene/mybatis.html",
}

CATEGORY_NAMES = {
    "javase": "Java基础",
    "collection": "Java集合框架",
    "javathread": "Java并发编程",
    "jvm": "JVM",
    "mysql": "MySQL",
    "redis": "Redis",
    "spring": "Spring",
    "network": "计算机网络",
    "fenbushi": "分布式",
    "weifuwu": "微服务",
    "rocketmq": "RocketMQ",
    "mybatis": "MyBatis",
}

SKIP_KEYWORDS = ["前言", "PDF", "公众号", "星球", "GitHub", "沉默王二", "三分恶", "转载", "回复", "面渣逆袭", "打印", "打印"]


def clean_text(text: str) -> str:
    """清理文本"""
    text = re.sub(r'[🌟💥🔥⭐✅❌🎯📚👍]+', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def is_question_heading(elem) -> bool:
    """判断是否是问题标题"""
    if elem.name not in ["h1", "h2", "h3", "h4"]:
        return False
    text = elem.get_text(strip=True)
    # 必须以数字开头，后面有.或空白
    return bool(re.match(r'^\d+[\.、\s]', text))


def crawl_category(category_key: str, url: str) -> Dict[str, Any]:
    """爬取单个分类"""
    print(f"正在爬取: {CATEGORY_NAMES.get(category_key, category_key)}...")

    try:
        response = requests.get(url, timeout=30)
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")

        questions = []
        seen = set()

        # 找到所有问题标题
        headings = soup.find_all(is_question_heading)

        for heading in headings:
            title_text = heading.get_text(strip=True)

            # 跳过无关内容
            if any(kw in title_text for kw in SKIP_KEYWORDS):
                continue

            # 提取问题编号和内容
            match = re.match(r'^(\d+)[\.、\s]*(.+)$', title_text)
            if not match:
                continue

            question_num = match.group(1)
            question = clean_text(match.group(2))

            if not question or question in seen:
                continue
            seen.add(question)

            # 提取答案 - 标题后面的所有段落
            answer_parts = []
            for sibling in heading.find_next_siblings():
                if sibling.name in ["h1", "h2", "h3", "h4", "hr"]:
                    break
                if sibling.name == "p":
                    text = sibling.get_text(strip=True)
                    if len(text) > 15 and not any(kw in text for kw in SKIP_KEYWORDS):
                        answer_parts.append(text)
                elif sibling.name == "ul" or sibling.name == "ol":
                    # 处理列表
                    items = [li.get_text(strip=True) for li in sibling.find_all("li")]
                    if items:
                        answer_parts.append("• " + "\n• ".join(items))

            answer = "\n\n".join(answer_parts) if answer_parts else "（参考答案待补充）"

            # 提取关键词
            keywords = [kw for kw in [
                "JVM", "JDK", "JRE", "字节码", "编译", "跨平台",
                "面向对象", "封装", "继承", "多态", "接口",
                "HashMap", "ArrayList", "LinkedList", "ConcurrentHashMap",
                "synchronized", "volatile", "CAS", "AQS", "线程池",
                "GC", "垃圾回收", "分代回收",
                "MySQL", "InnoDB", "索引", "B+树", "事务",
                "Redis", "缓存", "持久化", "集群",
                "Spring", "IoC", "AOP", "Bean",
                "TCP", "HTTP", "Socket",
            ] if kw in answer][:8]

            questions.append({
                "question": question,
                "answer": answer,
                "keywords": keywords,
            })

        print(f"  完成: {len(questions)} 道题")

        return {
            "category": CATEGORY_NAMES.get(category_key, category_key),
            "category_key": category_key,
            "url": url,
            "count": len(questions),
            "questions": questions,
        }

    except Exception as e:
        print(f"  错误: {e}")
        return {
            "category": CATEGORY_NAMES.get(category_key, category_key),
            "category_key": category_key,
            "url": url,
            "count": 0,
            "questions": [],
            "error": str(e),
        }


def main():
    """主函数"""
    output_dir = os.path.join(os.path.dirname(__file__), "..", "data", "java")
    os.makedirs(output_dir, exist_ok=True)

    all_data = []

    for category_key, url in CATEGORY_URLS.items():
        data = crawl_category(category_key, url)
        all_data.append(data)

        output_file = os.path.join(output_dir, f"{category_key}.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        time.sleep(0.5)

    summary_file = os.path.join(output_dir, "summary.json")
    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump({
            "total_categories": len(all_data),
            "total_questions": sum(d["count"] for d in all_data),
            "categories": [(d["category"], d["count"]) for d in all_data],
        }, f, ensure_ascii=False, indent=2)

    print(f"\n完成！共 {len(all_data)} 个分类，{sum(d['count'] for d in all_data)} 道题")
    print(f"数据保存在: {output_dir}")


if __name__ == "__main__":
    main()