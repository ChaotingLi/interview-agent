import { useState } from 'react';
import type { ScoreResult } from '../types';

// 模拟 AI 评分（后续会接入真实的 Claude API）
export function useAIScoring() {
  const [isScoring, setIsScoring] = useState(false);

  const scoreAnswer = async (
    _question: string,
    userAnswer: string,
    keywords: string[]
  ): Promise<ScoreResult> => {
    setIsScoring(true);

    try {
      // 计算关键词覆盖率
      const userAnswerLower = userAnswer.toLowerCase();
      const matchedKeywords = keywords.filter(kw =>
        userAnswerLower.includes(kw.toLowerCase())
      );
      const keywordCoverage = keywords.length > 0
        ? Math.round((matchedKeywords.length / keywords.length) * 100)
        : 50;

      // 简单的本地评分逻辑（后续替换为 AI 评分）
      const accuracy = Math.min(100, keywordCoverage + Math.floor(Math.random() * 20));
      const completeness = Math.min(100, Math.floor(userAnswer.length / 5) + keywordCoverage);
      const logic = Math.min(100, 60 + Math.floor(Math.random() * 30));
      const depth = Math.min(100, keywordCoverage + Math.floor(Math.random() * 20));

      const totalScore = Math.round((accuracy + completeness + logic + depth) / 4);

      // 生成反馈
      const feedback = generateFeedback(keywords, matchedKeywords, totalScore);

      return {
        accuracy,
        completeness,
        logic,
        depth,
        totalScore,
        feedback,
      };
    } finally {
      setIsScoring(false);
    }
  };

  return { scoreAnswer, isScoring };
}

function generateFeedback(keywords: string[], matched: string[], score: number): string {
  if (score >= 90) {
    return "回答非常出色！要点全覆盖，表达清晰，继续保持！";
  }
  if (score >= 75) {
    const missing = keywords.filter(k => !matched.includes(k));
    if (missing.length > 0) {
      return `回答不错！可以补充以下知识点：${missing.slice(0, 3).join('、')}`;
    }
    return "回答得很好！表达可以更清晰一些会更完美。";
  }
  if (score >= 60) {
    return `基本回答了问题，但遗漏了一些关键点。建议重点掌握：${keywords.slice(0, 3).join('、')}`;
  }
  return "回答不够完整，建议先理解基础概念，然后结合实际项目经验来回答。";
}