import json

code = 'class Solution {\n    public String decodeString(String s) {\n        Deque<Integer> st1=new LinkedList<>();\n        Deque<String> st2=new LinkedList<>();\n        char[] ch=s.toCharArray();\n        int k=0;\n        String curString="";\n        for(int i=0;i<ch.length;i++){\n            char c=ch[i];\n            if(Character.isDigit(c)){\n                k=k*10+(c-\'0\');\n            }else if(c==\'[\'){\n                st1.push(k);\n                k=0;\n                st2.push(curString);\n                curString="";\n            }else if(c==\']\'){\n                int count=st1.pop();\n                StringBuilder temp=new StringBuilder(st2.pop());\n                for(int j=0;j<count;j++){\n                    temp.append(curString);\n                }\n                curString=temp.toString();\n            }else{\n                curString+=c;\n            }\n        }\n        return curString;\n    }\n}'

answer = f'难度：中等\n算法标签：栈、递归、字符串\n\n参考代码：\n```java\n{code}\n```\n\n在线做题：https://leetcode.cn/problems/decode-string/'

for path in ['data/java/leetcode-hot100.json', 'public/data/java/leetcode-hot100.json']:
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for q in data['questions']:
        if q['question'].startswith('394. '):
            q['answer'] = answer
            break
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'Fixed {path}')

# Also fix MD
with open('data/leetcode-host100.md', 'r', encoding='utf-8') as f:
    md = f.read()
md = md.replace('94. 字符串解码', '394. 字符串解码', 1)
with open('data/leetcode-host100.md', 'w', encoding='utf-8') as f:
    f.write(md)
print('Fixed MD file')
