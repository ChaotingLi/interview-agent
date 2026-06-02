import './HomePage.css'

interface HomePageProps {
  userEmail: string
  onLogout: () => void
  onEnter: (mode: 'interview' | 'learning') => void
  onProfile: () => void
}

export function HomePage({ userEmail, onLogout, onEnter, onProfile }: HomePageProps) {
  return (
    <div className="home-page">
      <header className="home-header">
        <div className="home-header-top">
          <h1>面试了么</h1>
          <div className="home-header-actions">
            <span className="home-user">{userEmail}</span>
            <button className="home-logout-btn" onClick={onLogout}>退出</button>
          </div>
        </div>
        <p>选择你的学习方式</p>
      </header>

      <main className="home-main">
        <div className="home-cards">
          <button className="home-card interview-card" onClick={() => onEnter('interview')}>
            <span className="home-card-icon">🎯</span>
            <span className="home-card-title">我要面试</span>
            <span className="home-card-desc">模拟真实面试场景，AI 即时评分反馈</span>
          </button>

          <button className="home-card learn-card" onClick={() => onEnter('learning')}>
            <span className="home-card-icon">📚</span>
            <span className="home-card-title">我要学习</span>
            <span className="home-card-desc">浏览面试题库，查看详细答案解析</span>
          </button>
        </div>

        <button className="home-profile-btn" onClick={onProfile}>
          👤 个人中心
        </button>
      </main>
    </div>
  )
}
