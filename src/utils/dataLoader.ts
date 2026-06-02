import type { Category, CategorySummary } from '../types';

const ROLE_DATA_PATHS: Record<string, string> = {
  java: '/data/java',
  go: '/data/go',
  leetcode: '/data/leetcode',
  devops: '/data/devops',
};

const ROLE_CATEGORY_KEY_MAPS: Record<string, Record<string, string>> = {
  java: {
    'Java基础': 'javase',
    'Java集合框架': 'collection',
    'Java并发编程': 'javathread',
    'JVM': 'jvm',
    'MySQL': 'mysql',
    'Redis': 'redis',
    'Spring': 'spring',
    '计算机网络': 'network',
    '分布式': 'fenbushi',
    '微服务': 'weifuwu',
    'RocketMQ': 'rocketmq',
    'MyBatis': 'mybatis',
  },
  leetcode: {
    'LeetCode Hot 100': 'leetcode-hot100',
    'LeetCode非hot100': 'leetcode-other',
  },
  devops: {
    'Kubernetes': 'kubernetes',
    'K8s高频面试题(腾讯云)': 'k8s-tencent',
  },
  go: {
    '1. Go基础面试题': 'go-basics',
    '2. Slice面试题': 'go-slice',
    '3. Map面试题': 'go-map',
    '4. Channel面试题': 'go-channel',
    '5. Sync面试题': 'go-sync',
    '6. Context面试题': 'go-context',
    '7. Interface面试题': 'go-interface',
    '8. 反射面试题': 'go-reflect',
    '9. GMP面试题': 'go-gmp',
    '10. 内存管理面试题': 'go-memory',
    '11. 垃圾回收面试题': 'go-gc',
    '12. Go代码面试题': 'go-code',
  },
};

export async function loadCategories(role: string): Promise<CategorySummary[]> {
  const dataPath = ROLE_DATA_PATHS[role] || `/data/${role}`;
  const keyMap = ROLE_CATEGORY_KEY_MAPS[role] || {};
  const response = await fetch(`${dataPath}/summary.json`);
  const data = await response.json();
  return data.categories.map(([category, count]: [string, number]) => ({
    category,
    category_key: keyMap[category] || category,
    count,
  }));
}

export async function loadCategory(role: string, categoryKey: string): Promise<Category> {
  const dataPath = ROLE_DATA_PATHS[role] || `/data/${role}`;
  const response = await fetch(`${dataPath}/${categoryKey}.json`);
  return response.json();
}

export function getRandomQuestion(questions: { question: string; answer: string; keywords: string[] }[]) {
  const index = Math.floor(Math.random() * questions.length);
  return questions[index];
}
