import { useState, useEffect } from 'react';
import type { Question, CategorySummary, ScoreResult, InterviewState } from '../types';
import { getRandomQuestion, loadCategories, loadCategory } from '../utils/dataLoader';
import { useSpeechRecognition } from '../hooks/useSpeechRecognition';
import { useAIScoring } from '../hooks/useAIScoring';
import { useLearningProgress } from '../hooks/useLearningProgress';
import { useFavorites } from '../hooks/useFavorites';
import { AnswerContent } from './AnswerContent';
import './InterviewPage.css';

// 职业选项
const JOB_ROLES = [
  { id: 'java', name: 'Java 工程师', icon: '☕', description: 'Java 基础、集合、并发、JVM等', available: true },
  { id: 'python', name: 'Python 工程师', icon: '🐍', description: 'Python 基础、Django、爬虫等', available: false },
  { id: 'go', name: 'Go 工程师', icon: '🐹', description: 'Go 基础、并发、GMP、GC等', available: true },
  { id: 'leetcode', name: 'LeetCode', icon: '💻', description: 'Hot 100 + 其他高频算法题', available: true },
  { id: 'devops', name: 'DevOps工程师', icon: '🛠️', description: 'Docker、Kubernetes等', available: true },
  { id: 'frontend', name: '前端工程师', icon: '🎨', description: 'HTML、CSS、Vue、React等', available: false },
  { id: 'backend', name: '后端工程师', icon: '⚙️', description: '数据库、缓存、微服务等', available: false },
  { id: 'ops', name: '运维工程师', icon: '🖥️', description: 'Linux、Docker、K8s等', available: false },
];

// 过滤掉答案中的帮助内容
function filterAnswer(answer: string): string {
  return answer.replace(/---[\s\S]*?---/g, '').trim();
}

// 拆分题目标题和描述
export function splitQuestion(question: string): { title: string; description: string } {
  const idx = question.indexOf('\n\n');
  if (idx === -1) {
    return { title: question, description: '' };
  }
  return {
    title: question.substring(0, idx),
    description: question.substring(idx + 2),
  };
}

interface InterviewPageProps {
  userId: string;
  defaultMode: 'interview' | 'learning';
  onBack: () => void;
}

export function InterviewPage({ userId, defaultMode, onBack }: InterviewPageProps) {
  const [categories, setCategories] = useState<CategorySummary[]>([]);
  const [selectedRole, setSelectedRole] = useState<string>('');
  const [selectedCategoryKey, setSelectedCategoryKey] = useState<string>('');
  const [currentQuestion, setCurrentQuestion] = useState<Question | null>(null);
  const [userAnswer, setUserAnswer] = useState('');
  const [interviewState, setInterviewState] = useState<InterviewState>('role');
  const [scoreResult, setScoreResult] = useState<ScoreResult | null>(null);
  const [showAnswer, setShowAnswer] = useState(false);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState<number | null>(null);
  const [allLearned, setAllLearned] = useState(false);

  const { scoreAnswer } = useAIScoring();
  const progress = useLearningProgress(userId);
  const favorites = useFavorites(userId);

  const handleSpeechResult = (text: string) => {
    setUserAnswer(prev => prev + text);
  };

  const { isListening, isSupported, toggleListening } = useSpeechRecognition({
    onResult: handleSpeechResult,
    onError: (error) => console.error('Speech error:', error),
  });

  useEffect(() => {
    if (selectedRole) {
      loadCategories(selectedRole).then(data => setCategories(data as CategorySummary[]));
    }
  }, [selectedRole]);

  const selectRole = (roleId: string) => {
    setSelectedRole(roleId);
    setSelectedCategoryKey('');
    setCategories([]);
    setInterviewState('category');
  };

  // 开始问答
  const startInterview = async (categoryKey?: string) => {
    const cat = categoryKey || selectedCategoryKey;
    if (!cat) {
      alert('请选择一个分类');
      return;
    }
    const data = await loadCategory(selectedRole, cat);
    const question = getRandomQuestion(data.questions);
    const qIndex = data.questions.indexOf(question);
    setCurrentQuestion(question);
    setCurrentQuestionIndex(qIndex >= 0 ? qIndex : null);
    setUserAnswer('');
    setScoreResult(null);
    setInterviewState('answering');
  };

  // 开始学习
  const startLearning = async (categoryKey?: string) => {
    const cat = categoryKey || selectedCategoryKey;
    if (!cat) {
      alert('请选择一个分类');
      return;
    }
    const data = await loadCategory(selectedRole, cat);
    const unlearned = progress.getUnlearnedIndices(cat, data.questions.length);
    if (unlearned.length === 0) {
      setAllLearned(true);
      setInterviewState('learning');
      return;
    }
    const randomIndex = unlearned[Math.floor(Math.random() * unlearned.length)];
    setCurrentQuestion(data.questions[randomIndex]);
    setCurrentQuestionIndex(randomIndex);
    setShowAnswer(false);
    setAllLearned(false);
    setInterviewState('learning');
  };

  const submitAnswer = async () => {
    if (!userAnswer.trim() || !currentQuestion) return;

    setInterviewState('scoring');
    const result = await scoreAnswer(
      currentQuestion.question,
      userAnswer,
      currentQuestion.keywords
    );
    setScoreResult(result);
    setInterviewState('scored');
  };

  const nextQuestion = () => {
    if (interviewState === 'scored') {
      startInterview(selectedCategoryKey);
    } else if (interviewState === 'learning') {
      startLearning(selectedCategoryKey);
    }
  };

  const goBack = () => {
    if (interviewState === 'category') {
      setInterviewState('role');
      setSelectedRole('');
      setSelectedCategoryKey('');
    } else if (interviewState === 'answering' || interviewState === 'scored' || interviewState === 'learning') {
      setInterviewState('category');
      setCurrentQuestion(null);
      setCurrentQuestionIndex(null);
      setUserAnswer('');
      setScoreResult(null);
      setShowAnswer(false);
      setAllLearned(false);
    }
  };

  const skipQuestion = () => {
    startInterview(selectedCategoryKey);
  };

  return (
    <div className="interview-page">
      <header className="header">
        <div className="header-top">
          <button className="back-btn" onClick={onBack}>← 首页</button>
          <h1>面试了么</h1>
          <div className="header-actions">
            <button className="header-reset-btn" onClick={async () => {
              if (confirm('确定重置所有分类的学习进度？')) {
                await progress.resetAllProgress();
              }
            }}>重置进度</button>
          </div>
        </div>
        <p>{defaultMode === 'interview' ? 'AI 模拟面试官' : '面试题库学习'}</p>
      </header>

      <main className="main-content">
        {/* 职业选择 */}
        {interviewState === 'role' && (
          <div className="start-panel">
            <div className="category-select">
              <h3>选择你的职位</h3>
              <p className="subtitle">选择一个职位开始面试练习</p>
              <div className="category-grid role-grid">
                {JOB_ROLES.map(role => (
                  <button
                    key={role.id}
                    className={`role-btn ${selectedRole === role.id ? 'selected' : ''} ${!role.available ? 'disabled' : ''}`}
                    onClick={() => role.available && selectRole(role.id)}
                    disabled={!role.available}
                  >
                    <span className="role-icon">{role.icon}</span>
                    <span className="role-name">{role.name}</span>
                    <span className="role-desc">{role.available ? role.description : '即将上线'}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* 分类选择 */}
        {interviewState === 'category' && (
          <div className="start-panel">
            <div className="category-select">
              <h3>选择面试分类</h3>
              <p className="subtitle">共计 {categories.reduce((sum, c) => sum + c.count, 0)} 道面试题</p>

              <div className="category-grid">
                {categories.map(cat => {
                  const cp = progress.getCategoryProgress(cat.category_key, cat.count);
                  return (
                  <button
                    key={cat.category_key}
                    className="category-btn"
                    onClick={async () => {
                      setSelectedCategoryKey(cat.category_key);
                      if (defaultMode === 'interview') {
                        await startInterview(cat.category_key);
                      } else {
                        await startLearning(cat.category_key);
                      }
                    }}
                  >
                    <span className="cat-name">{cat.category}</span>
                    <span className="cat-count">{cat.count} 题</span>
                    <div className="cat-progress">
                      <div className="cat-progress-bar" style={{ width: `${cp.percentage}%` }} />
                    </div>
                    <span className="cat-progress-text">{cp.learned}/{cp.total}</span>
                    {cp.learned > 0 && (
                      <span className="cat-reset" onClick={async (e) => {
                        e.stopPropagation();
                        if (confirm(`确定重置「${cat.category}」的学习进度？`)) {
                          await progress.resetCategoryProgress(cat.category_key);
                        }
                      }}>↺</span>
                    )}
                  </button>
                  );
                })}
              </div>
            </div>

            <div className="btn-group">
              <button className="back-btn" onClick={goBack}>← 返回</button>
            </div>
          </div>
        )}

        {/* 问答模式 - 答题 */}
        {interviewState === 'answering' && currentQuestion && (
          <div className="answering-panel">
            <div className="action-bar">
              <button className="back-btn" onClick={goBack}>← 返回</button>
              <button className="skip-btn" onClick={skipQuestion}>换一题 →</button>
            </div>
            <div className="question-card">
              <div className="question-label">面试题</div>
              <h2 className="question-text">{splitQuestion(currentQuestion.question).title}</h2>
              {splitQuestion(currentQuestion.question).description && (
                <p className="question-desc">{splitQuestion(currentQuestion.question).description}</p>
              )}
              <div className="keywords-hint">
                知识点：{currentQuestion.keywords.join('、')}
              </div>
              <span className={`fav-btn ${currentQuestionIndex !== null && favorites.isFavorite(selectedCategoryKey, currentQuestionIndex) ? 'faved' : ''}`}
                onClick={() => {
                  if (currentQuestionIndex !== null) {
                    favorites.toggleFavorite(selectedCategoryKey, currentQuestionIndex);
                  }
                }}>
                {currentQuestionIndex !== null && favorites.isFavorite(selectedCategoryKey, currentQuestionIndex) ? '⭐' : '☆'}
              </span>
            </div>

            <div className="answer-section">
              <div className="answer-label">请回答（语音或打字）</div>

              <textarea
                className="answer-input"
                value={userAnswer}
                onChange={(e) => setUserAnswer(e.target.value)}
                placeholder="点击麦克风开始语音输入，或直接打字..."
              />

              <div className="answer-actions">
                {isSupported ? (
                  <button
                    className={`mic-btn ${isListening ? 'listening' : ''}`}
                    onClick={toggleListening}
                  >
                    {isListening ? '🔴 录音中...' : '🎤 开始语音'}
                  </button>
                ) : (
                  <span className="no-mic">您的浏览器不支持语音识别</span>
                )}

                <button
                  className="submit-btn"
                  onClick={submitAnswer}
                  disabled={!userAnswer.trim()}
                >
                  提交回答
                </button>
              </div>
            </div>
          </div>
        )}

        {/* 全部学完 */}
        {interviewState === 'learning' && allLearned && (
          <div className="all-learned-panel">
            <div className="all-learned-icon">🎉</div>
            <h2>恭喜！该分类下的所有题目你都学完了</h2>
            <p>你已经掌握了全部知识点，可以换个分类继续学习</p>
            <div className="all-learned-actions">
              <button className="all-learned-reset-btn" onClick={async () => {
                await progress.resetCategoryProgress(selectedCategoryKey);
                setAllLearned(false);
              }}>重置本分类，重新学习</button>
              <button className="all-learned-back-btn" onClick={goBack}>返回分类选择</button>
            </div>
          </div>
        )}

        {/* 学习模式 */}
        {interviewState === 'learning' && currentQuestion && !allLearned && (
          <div className="answering-panel">
            <div className="action-bar">
              <button className="back-btn" onClick={goBack}>← 返回</button>
              <button className="skip-btn" onClick={() => startLearning()}>下一题 →</button>
            </div>
            <div className="question-card">
              <div className="question-label">面试题</div>
              <h2 className="question-text">{splitQuestion(currentQuestion.question).title}</h2>
              {splitQuestion(currentQuestion.question).description && (
                <p className="question-desc">{splitQuestion(currentQuestion.question).description}</p>
              )}
              <div className="keywords-hint">
                知识点：{currentQuestion.keywords.join('、')}
              </div>
              <span className={`fav-btn ${currentQuestionIndex !== null && favorites.isFavorite(selectedCategoryKey, currentQuestionIndex) ? 'faved' : ''}`}
                onClick={() => {
                  if (currentQuestionIndex !== null) {
                    favorites.toggleFavorite(selectedCategoryKey, currentQuestionIndex);
                  }
                }}>
                {currentQuestionIndex !== null && favorites.isFavorite(selectedCategoryKey, currentQuestionIndex) ? '⭐' : '☆'}
              </span>
            </div>

            <div className="learn-section">
              {!showAnswer ? (
                <button className="show-answer-btn" onClick={() => {
                  setShowAnswer(true);
                  if (currentQuestionIndex !== null) {
                    progress.markLearned(selectedCategoryKey, currentQuestionIndex);
                  }
                }}>
                  查看答案
                </button>
              ) : (
                <div className="answer-card">
                  <div className="answer-label">参考答案</div>
                  <AnswerContent text={filterAnswer(currentQuestion.answer)} />
                </div>
              )}
            </div>
          </div>
        )}

        {/* 评分中 */}
        {interviewState === 'scoring' && (
          <div className="scoring-panel">
            <div className="loading">AI 评分中...</div>
          </div>
        )}

        {/* 结果展示 */}
        {interviewState === 'scored' && scoreResult && (
          <div className="result-panel">
            <div className="score-card">
              <h2>评分结果</h2>
              <div className="total-score">{scoreResult.totalScore}</div>
              <div className="score-details">
                <div className="score-item">
                  <span>准确性</span>
                  <div className="score-bar">
                    <div className="score-fill" style={{ width: `${scoreResult.accuracy}%` }} />
                  </div>
                  <span>{scoreResult.accuracy}</span>
                </div>
                <div className="score-item">
                  <span>完整性</span>
                  <div className="score-bar">
                    <div className="score-fill" style={{ width: `${scoreResult.completeness}%` }} />
                  </div>
                  <span>{scoreResult.completeness}</span>
                </div>
                <div className="score-item">
                  <span>逻辑性</span>
                  <div className="score-bar">
                    <div className="score-fill" style={{ width: `${scoreResult.logic}%` }} />
                  </div>
                  <span>{scoreResult.logic}</span>
                </div>
                <div className="score-item">
                  <span>深度</span>
                  <div className="score-bar">
                    <div className="score-fill" style={{ width: `${scoreResult.depth}%` }} />
                  </div>
                  <span>{scoreResult.depth}</span>
                </div>
              </div>
              <div className="feedback">{scoreResult.feedback}</div>
            </div>

            <div className="your-answer">
              <h3>你的回答</h3>
              <p>{userAnswer}</p>
            </div>

            <div className="reference-answer">
              <h3>参考答案</h3>
              {currentQuestion ? <AnswerContent text={filterAnswer(currentQuestion.answer)} /> : ''}
            </div>

            <div className="result-actions">
              <button className="back-btn" onClick={goBack}>← 返回选择</button>
              <button className="next-btn" onClick={nextQuestion}>下一题 →</button>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}