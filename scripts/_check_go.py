import json
with open('data/go/go-basics.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for q in data['questions']:
    if 'rune' in q['question'].lower():
        print('Q:', q['question'])
        print('A:')
        print(q['answer'])
        break
