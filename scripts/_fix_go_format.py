import json, re, os

def fix_inline_code(text):
    """合并被拆分成多行的内联代码"""
    lines = text.split('\n')
    # 只处理非代码块的行（不在 ``` 之间的行）
    in_code_block = False
    merged = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            merged.append(line)
            i += 1
            continue

        if in_code_block:
            merged.append(line)
            i += 1
            continue

        # 如果当前行是一个单独的 `xxx` 形式的内联代码
        stripped = line.strip()
        if re.match(r'^`\w+`$', stripped) and i < len(lines) - 1:
            prev = merged[-1] if merged else ''
            next_line = lines[i + 1].strip()
            # 向前合并：前一行有内容
            if prev and not prev.strip().startswith('```'):
                merged[-1] = prev.rstrip() + ' ' + stripped
                i += 1
                continue
            # 向后合并：后一行是普通文本
            if next_line and not next_line.startswith('```') and not re.match(r'^`\w+`$', next_line):
                merged.append(stripped + ' ' + next_line)
                i += 2
                continue

        merged.append(line)
        i += 1

    result = '\n'.join(merged)

    # 第二遍：合并被拆散的短行（非代码块区域）
    lines2 = result.split('\n')
    merged2 = []
    in_code_block2 = False
    j = 0
    while j < len(lines2):
        line = lines2[j]
        if line.strip().startswith('```'):
            in_code_block2 = not in_code_block2
            merged2.append(line)
            j += 1
            continue
        if in_code_block2:
            merged2.append(line)
            j += 1
            continue
        # 如果当前行很短且不包含代码块标记，且下一行存在，合并
        if (len(line.strip()) < 30 and not line.strip().startswith('`')
            and j + 1 < len(lines2) and not lines2[j+1].strip().startswith('```')
            and len(lines2[j+1].strip()) < 80):
            merged2.append(line.rstrip() + ' ' + lines2[j+1].strip())
            j += 2
        else:
            merged2.append(line)
            j += 1

    return '\n'.join(merged2)

def main():
    data_dir = 'data/go'
    for fname in sorted(os.listdir(data_dir)):
        if not fname.endswith('.json') or fname == 'summary.json':
            continue
        fpath = os.path.join(data_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        fixed = 0
        for q in data['questions']:
            old = q['answer']
            new = fix_inline_code(old)
            if old != new:
                q['answer'] = new
                fixed += 1

        if fixed:
            with open(fpath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            pub_path = fpath.replace('data/go', 'public/data/go')
            with open(pub_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f'{fname}: fixed {fixed} answers')

    # Remove stray go-.json
    for d in ['data/go', 'public/data/go']:
        stray = os.path.join(d, 'go-.json')
        if os.path.exists(stray):
            os.remove(stray)
            print(f'Removed {stray}')

    print('Done')

if __name__ == '__main__':
    main()
