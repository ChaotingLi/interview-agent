# 面试了么

AI 驱动的模拟面试练习平台，支持多岗位、多分类的面试题库，提供语音答题、AI 评分、学习进度追踪、题目收藏等功能。

## 功能特性

- **多岗位支持**：Java 工程师、Go 工程师、LeetCode 算法、DevOps 工程师
- **面试模式**：随机抽题 + 语音输入 + AI 即时评分反馈
- **学习模式**：浏览题库，查看参考答案与解题思路
- **进度追踪**：记录已学题目，支持按分类查看学习百分比
- **题目收藏**：收藏题目统一管理，跨设备同步
- **用户系统**：邮箱注册登录，Supabase 云端持久化
- **液态玻璃主题**：可切换的现代化 UI 主题
- **代码高亮**：Java、Go 代码块语法着色，等宽字体展示

## 题库概览

| 岗位 | 分类数 | 题目数 |
|------|--------|--------|
| Java 工程师 | 12 | 560+ |
| Go 工程师 | 12 | 113 |
| LeetCode | 2 | 119 |
| DevOps 工程师 | 2 | 117 |

涵盖 Java 基础、JVM、并发编程、MySQL、Redis、Spring、微服务、Go 并发、GMP 调度、Docker、Kubernetes、LeetCode Hot 100 等高频考点。

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端框架 | React 19 + TypeScript |
| 构建工具 | Vite 8 |
| 桌面端 | Tauri 2（可选） |
| 后端服务 | Supabase（认证 + 数据持久化） |
| 语音识别 | Web Speech API |
| 样式 | CSS（无框架）+ 液态玻璃主题 |

## 快速开始

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 预览生产版本
npm run preview
```

### 环境变量

创建 `.env` 文件，配置 Supabase：

```
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your-anon-key
```

### Supabase 数据库

需要创建以下表：

```sql
-- 学习进度
CREATE TABLE learning_progress (
  id SERIAL PRIMARY KEY,
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  category_key TEXT NOT NULL,
  question_index INTEGER NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(user_id, category_key, question_index)
);

-- 题目收藏
CREATE TABLE favorites (
  id SERIAL PRIMARY KEY,
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  category_key TEXT NOT NULL,
  question_index INTEGER NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(user_id, category_key, question_index)
);

-- 启用行级安全
ALTER TABLE learning_progress ENABLE ROW LEVEL SECURITY;
ALTER TABLE favorites ENABLE ROW LEVEL SECURITY;

-- 用户数据隔离策略
CREATE POLICY "Users own progress" ON learning_progress FOR ALL USING (auth.uid() = user_id);
CREATE POLICY "Users own favorites" ON favorites FOR ALL USING (auth.uid() = user_id);
```

## 部署

### 静态部署（推荐）

```bash
npm run build
# 将 dist/ 目录部署到任意静态服务器
# 注意：需要配置 SPA 回退规则，所有路由指向 index.html
```

### Nginx 配置

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /var/www/interview-agent/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

### pm2 部署

```bash
npm run build
pm2 start "npx vite preview --host 0.0.0.0 --port 80" --name interview-agent
pm2 save
pm2 startup
```

## 项目结构

```
src/
  components/    # 页面组件（HomePage、InterviewPage、ProfilePage、LoginPage）
  hooks/         # 自定义 Hook（useAuth、useFavorites、useLearningProgress）
  lib/           # Supabase 客户端
  themes/        # 液态玻璃主题
  types/         # TypeScript 类型定义
  utils/         # 数据加载器
public/
  data/          # 题库 JSON 数据
scripts/         # 数据爬取脚本
data/            # 题库源数据
```

## License

MIT
