import json
with open('data/java/leetcode-hot100.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
for q in data['questions']:
    if q['question'].startswith('394. '):
        ans = q['answer']
        has_code = '```java' in ans
        print(f'Has code block: {has_code}')
        print(f'Answer length: {len(ans)}')
        print(f'Answer:\n{ans[:800]}')
        break
