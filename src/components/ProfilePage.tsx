import { useState } from 'react'
import { useFavorites } from '../hooks/useFavorites'
import { loadCategory } from '../utils/dataLoader'
import { splitQuestion } from './InterviewPage'
import { AnswerContent } from './AnswerContent'
import './InterviewPage.css'
import './ProfilePage.css'

interface ProfilePageProps {
  userId: string
  userEmail: string
  onBack: () => void
  onChangePassword: (oldPassword: string, newPassword: string) => Promise<{ success: boolean; error?: string }>
}

type ProfileView = 'main' | 'favorites' | 'password'

export function ProfilePage({ userId, userEmail, onBack, onChangePassword }: ProfilePageProps) {
  const [view, setView] = useState<ProfileView>('main')

  if (view === 'favorites') {
    return <FavoritesView userId={userId} onBack={() => setView('main')} />
  }

  if (view === 'password') {
    return <PasswordView onChangePassword={onChangePassword} onBack={() => setView('main')} />
  }

  return (
    <div className="profile-page">
      <header className="profile-header">
        <div className="profile-header-top">
          <button className="profile-back-btn" onClick={onBack}>← 首页</button>
          <h1>个人中心</h1>
          <span className="profile-user">{userEmail}</span>
        </div>
      </header>

      <main className="profile-main">
        <div className="profile-menu">
          <button className="profile-menu-btn" onClick={() => setView('favorites')}>
            <span className="profile-menu-icon">⭐</span>
            <span className="profile-menu-text">
              <span className="profile-menu-title">我的收藏</span>
              <span className="profile-menu-desc">查看所有收藏的面试题目</span>
            </span>
            <span className="profile-menu-arrow">→</span>
          </button>

          <button className="profile-menu-btn" onClick={() => setView('password')}>
            <span className="profile-menu-icon">🔒</span>
            <span className="profile-menu-text">
              <span className="profile-menu-title">修改密码</span>
              <span className="profile-menu-desc">更新账户登录密码</span>
            </span>
            <span className="profile-menu-arrow">→</span>
          </button>
        </div>
      </main>
    </div>
  )
}

const ROLE_PATHS: Record<string, { path: string; names: Record<string, string> }> = {
  java: {
    path: '/data/java',
    names: {
      'javase': 'Java基础', 'collection': 'Java集合框架', 'javathread': 'Java并发编程',
      'jvm': 'JVM', 'mysql': 'MySQL', 'redis': 'Redis', 'spring': 'Spring',
      'network': '计算机网络', 'fenbushi': '分布式', 'weifuwu': '微服务',
      'rocketmq': 'RocketMQ', 'mybatis': 'MyBatis',
    }
  },
  go: {
    path: '/data/go',
    names: {
      'go-basics': 'Go基础', 'go-slice': 'Slice', 'go-map': 'Map',
      'go-channel': 'Channel', 'go-sync': 'Sync', 'go-context': 'Context',
      'go-interface': 'Interface', 'go-reflect': '反射', 'go-gmp': 'GMP',
      'go-memory': '内存管理', 'go-gc': '垃圾回收', 'go-code': 'Go代码',
    }
  },
  leetcode: {
    path: '/data/leetcode',
    names: {
      'leetcode-hot100': 'LeetCode Hot 100',
      'leetcode-other': 'LeetCode非hot100',
    }
  },
  devops: {
    path: '/data/devops',
    names: {
      'kubernetes': 'Kubernetes',
      'k8s-tencent': 'K8s高频面试题(腾讯云)',
    }
  }
}

const roleMap: Record<string, string> = {
  java: 'Java工程师',
  go: 'Go工程师',
  leetcode: 'LeetCode',
  devops: 'DevOps工程师',
}

function guessRole(categoryKey: string): string {
  if (categoryKey.startsWith('go-') || categoryKey === 'go-basics') return 'go'
  if (categoryKey.startsWith('leetcode-')) return 'leetcode'
  if (categoryKey === 'kubernetes' || categoryKey === 'k8s-tencent') return 'devops'
  return 'java'
}

function getFriendlyName(categoryKey: string): string {
  for (const role of Object.values(ROLE_PATHS)) {
    if (role.names[categoryKey]) return role.names[categoryKey]
  }
  return categoryKey
}

function FavoritesView({ userId, onBack }: { userId: string; onBack: () => void }) {
  const favorites = useFavorites(userId)
  const [selectedCat, setSelectedCat] = useState<string | null>(null)
  const [questions, setQuestions] = useState<any[] | null>(null)
  const [viewingQ, setViewingQ] = useState<any | null>(null)

  const grouped: Record<string, number> = {}
  for (const fav of favorites.favoriteList) {
    grouped[fav.categoryKey] = (grouped[fav.categoryKey] || 0) + 1
  }

  const handleSelectCat = async (categoryKey: string) => {
    setSelectedCat(categoryKey)
    // 加载该分类下所有收藏题目
    const favs = favorites.favoriteList.filter(f => f.categoryKey === categoryKey)
    const role = guessRole(categoryKey)
    const data = await loadCategory(role, categoryKey)
    const qs: any[] = []
    if (data && data.questions) {
      for (const fav of favs) {
        if (data.questions[fav.questionIndex]) {
          qs.push({
            ...data.questions[fav.questionIndex],
            _favIndex: fav.questionIndex,
            _favCategory: categoryKey,
          })
        }
      }
    }
    setQuestions(qs)
  }

  const handleBack = async () => {
    if (viewingQ) {
      setViewingQ(null)
      // 回到列表时刷新，移除已取消收藏的题目
      if (selectedCat) {
        const favs = favorites.favoriteList.filter(f => f.categoryKey === selectedCat)
        const role = selectedCat.startsWith('go-') || selectedCat === 'go-basics' ? 'go' : 'java'
        const data = await loadCategory(role, selectedCat)
        const qs: any[] = []
        if (data && data.questions) {
          for (const fav of favs) {
            if (data.questions[fav.questionIndex]) {
              qs.push({
                ...data.questions[fav.questionIndex],
                _favIndex: fav.questionIndex,
                _favCategory: selectedCat,
              })
            }
          }
        }
        setQuestions(qs)
      }
      return
    }
    if (selectedCat) { setSelectedCat(null); setQuestions(null); return }
    onBack()
  }

  // 查看题目详情
  if (viewingQ) {
    return (
      <div className="profile-page">
        <header className="profile-header">
          <div className="profile-header-top">
            <button className="profile-back-btn" onClick={handleBack}>← 返回</button>
            <h1>{getFriendlyName(viewingQ._favCategory)}</h1>
          </div>
        </header>
        <main className="profile-main">
          <div className="answering-panel">
            <div className="question-card">
              <div className="question-label">面试题</div>
              <h2 className="question-text">{splitQuestion(viewingQ.question).title}</h2>
              {splitQuestion(viewingQ.question).description && (
                <p className="question-desc">{splitQuestion(viewingQ.question).description}</p>
              )}
              <div className="keywords-hint">
                知识点：{viewingQ.keywords?.join('、')}
              </div>
              <span className={`fav-btn ${favorites.isFavorite(viewingQ._favCategory, viewingQ._favIndex) ? 'faved' : ''}`}
                onClick={() => favorites.toggleFavorite(viewingQ._favCategory, viewingQ._favIndex)}>
                {favorites.isFavorite(viewingQ._favCategory, viewingQ._favIndex) ? '⭐' : '☆'}
              </span>
            </div>
            <div className="answer-card">
              <div className="answer-label">参考答案</div>
              <AnswerContent text={viewingQ.answer?.replace(/---[\s\S]*?---/g, '').trim() || ''} />
            </div>
          </div>
        </main>
      </div>
    )
  }

  // 查看分类下的题目列表
  if (selectedCat && questions) {
    return (
      <div className="profile-page">
        <header className="profile-header">
          <div className="profile-header-top">
            <button className="profile-back-btn" onClick={handleBack}>← 返回</button>
            <h1>{getFriendlyName(selectedCat)}</h1>
          </div>
        </header>
        <main className="profile-main">
          <div className="profile-section">
            {questions.map((q: any, idx: number) => (
              <button key={idx} className="fav-question-btn" onClick={() => setViewingQ(q)}>
                <span className="fav-q-title">{splitQuestion(q.question).title}</span>
                <span className="fav-q-tags">{q.keywords?.slice(0, 4).join(' · ')}</span>
              </button>
            ))}
          </div>
        </main>
      </div>
    )
  }

  return (
    <div className="profile-page">
      <header className="profile-header">
        <div className="profile-header-top">
          <button className="profile-back-btn" onClick={onBack}>← 返回</button>
          <h1>我的收藏</h1>
        </div>
      </header>
      <main className="profile-main">
        {Object.keys(grouped).length === 0 ? (
          <div className="profile-section">
            <p className="profile-empty">暂无收藏题目</p>
          </div>
        ) : (
          Object.entries(
            // 按角色分组
            Object.entries(grouped).reduce((acc, [key, count]) => {
              const role = guessRole(key)
              if (!acc[role]) acc[role] = []
              acc[role].push([key, count])
              return acc
            }, {} as Record<string, [string, number][]>)
          ).map(([role, items]) => (
            <div key={role} className="profile-section">
              <h2 className="profile-role-title">{roleMap[role] || role}</h2>
              <div className="profile-fav-list">
                {items.map(([key, count]) => (
                  <button key={key} className="profile-fav-group" onClick={() => handleSelectCat(key)}>
                    <span className="profile-fav-cat">{getFriendlyName(key)}</span>
                    <span className="profile-fav-count">{count} 题 →</span>
                  </button>
                ))}
              </div>
            </div>
          ))
        )}
      </main>
    </div>
  )
}

function PasswordView({ onChangePassword, onBack }: {
  onChangePassword: (oldPassword: string, newPassword: string) => Promise<{ success: boolean; error?: string }>
  onBack: () => void
}) {
  const [oldPw, setOldPw] = useState('')
  const [newPw, setNewPw] = useState('')
  const [confirmPw, setConfirmPw] = useState('')
  const [msg, setMsg] = useState<{ type: 'success' | 'error'; text: string } | null>(null)

  const handleSubmit = async () => {
    setMsg(null)
    if (!oldPw || !newPw || !confirmPw) { setMsg({ type: 'error', text: '请填写所有字段' }); return }
    if (newPw !== confirmPw) { setMsg({ type: 'error', text: '两次输入的新密码不一致' }); return }
    if (newPw.length < 6) { setMsg({ type: 'error', text: '新密码至少 6 位' }); return }
    const result = await onChangePassword(oldPw, newPw)
    if (result.success) {
      setMsg({ type: 'success', text: '密码修改成功' })
      setOldPw(''); setNewPw(''); setConfirmPw('')
    } else {
      setMsg({ type: 'error', text: result.error || '修改失败' })
    }
  }

  return (
    <div className="profile-page">
      <header className="profile-header">
        <div className="profile-header-top">
          <button className="profile-back-btn" onClick={onBack}>← 返回</button>
          <h1>修改密码</h1>
        </div>
      </header>
      <main className="profile-main">
        <div className="profile-section">
          <div className="profile-pw-form">
            <input className="profile-input" type="password" placeholder="原密码" value={oldPw} onChange={e => setOldPw(e.target.value)} />
            <input className="profile-input" type="password" placeholder="新密码" value={newPw} onChange={e => setNewPw(e.target.value)} />
            <input className="profile-input" type="password" placeholder="确认新密码" value={confirmPw} onChange={e => setConfirmPw(e.target.value)} />
            {msg && <div className={`profile-pw-msg ${msg.type}`}>{msg.text}</div>}
            <button className="profile-pw-btn" onClick={handleSubmit}>修改密码</button>
          </div>
        </div>
      </main>
    </div>
  )
}
