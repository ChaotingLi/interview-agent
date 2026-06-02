import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import './themes/glass.css'  // 液态玻璃主题 — 注释本行即回滚 GitHub 风格
import App from './App.tsx'

// 启用液态玻璃主题 class
document.body.classList.add('glass')

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
