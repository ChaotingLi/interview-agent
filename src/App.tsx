import { useState } from 'react'
import { InterviewPage } from './components/InterviewPage'
import { LoginPage } from './components/LoginPage'
import { HomePage } from './components/HomePage'
import { ProfilePage } from './components/ProfilePage'
import { useAuth } from './hooks/useAuth'
import './App.css'

type Page = 'home' | 'interview' | 'profile'

function App() {
  const { user, isLoggedIn, loading, login, register, logout, changePassword } = useAuth()
  const [page, setPage] = useState<Page>('home')
  const [interviewMode, setInterviewMode] = useState<'interview' | 'learning'>('interview')

  if (!isLoggedIn) {
    return <LoginPage login={login} register={register} loading={loading} />
  }

  const handleEnter = (mode: 'interview' | 'learning') => {
    setInterviewMode(mode)
    setPage('interview')
  }

  return (
    <>
      {page === 'home' && (
        <HomePage
          userEmail={user!.email!}
          onLogout={logout}
          onEnter={handleEnter}
          onProfile={() => setPage('profile')}
        />
      )}
      {page === 'interview' && (
        <InterviewPage
          userId={user!.id}
          defaultMode={interviewMode}
          onBack={() => setPage('home')}
        />
      )}
      {page === 'profile' && (
        <ProfilePage
          userId={user!.id}
          userEmail={user!.email!}
          onBack={() => setPage('home')}
          onChangePassword={(oldPw, newPw) => changePassword(oldPw, newPw)}
        />
      )}
    </>
  )
}

export default App
