import { useState } from 'react';
import './LoginPage.css';

interface LoginPageProps {
  login: (email: string, password: string) => Promise<{ success: boolean; error?: string }>;
  register: (email: string, password: string) => Promise<{ success: boolean; error?: string }>;
  loading: boolean;
}

export function LoginPage({ login, register, loading }: LoginPageProps) {
  const [mode, setMode] = useState<'login' | 'register'>('login');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async () => {
    const e = email.trim();
    const p = password.trim();
    if (!e || !p) {
      setError('请输入邮箱和密码');
      return;
    }
    setSubmitting(true);
    setError('');
    const result = mode === 'login'
      ? await login(e, p)
      : await register(e, p);
    setSubmitting(false);
    if (!result.success) {
      setError(result.error || '操作失败');
    }
  };

  const switchMode = () => {
    setMode(mode === 'login' ? 'register' : 'login');
    setError('');
    setEmail('');
    setPassword('');
  };

  if (loading) {
    return (
      <div className="login-page">
        <div className="login-container">
          <div className="login-header">
            <h1>面试了么</h1>
            <p>加载中...</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="login-page">
      <div className="login-container">
        <div className="login-header">
          <h1>面试了么</h1>
          <p>{mode === 'login' ? '欢迎回来' : '创建新账号'}</p>
        </div>

        <div className="login-form">
          <input
            className="login-input"
            type="email"
            placeholder="邮箱"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            autoComplete="email"
          />
          <input
            className="login-input"
            type="password"
            placeholder="密码"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            autoComplete={mode === 'login' ? 'current-password' : 'new-password'}
          />
          {error && <div className="login-error">{error}</div>}

          <button className="login-btn" onClick={handleSubmit} disabled={submitting}>
            {submitting ? '请稍候...' : (mode === 'login' ? '登 录' : '注 册')}
          </button>

          <div className="login-toggle" onClick={switchMode}>
            {mode === 'login' ? '没有账号？注册' : '已有账号？登录'}
          </div>
        </div>
      </div>
    </div>
  );
}