# data/l1~l5.txt(단어|뜻|그림) + data/ex1~ex5.txt(단어|예문|해석) → ../words.json (앱이 읽는 단어 목록)
# 한 단어 = [단어, 뜻, 그림, 레벨, 예문, 예문 해석]
# 레벨: l1=Lv1, l2+l5=Lv2, l3=Lv3, l4=Lv4. Lv2~4는 정해진 순서로 섞어 하루 단어가 골고루 나오게 한다.
# 주의: 순서가 바뀌면 이미 배운 기록(단어 번호)이 다른 단어를 가리키게 되므로,
#       새 단어는 파일 끝에 추가하고 기존 줄의 순서는 바꾸지 마세요.
import json, random, os
here = os.path.dirname(os.path.abspath(__file__))
def load(f):
    out = []
    for line in open(os.path.join(here, 'data', f), encoding='utf-8'):
        line = line.strip()
        if not line: continue
        p = line.split('|')
        out.append([p[0].strip(), p[1].strip(), p[2].strip() if len(p) > 2 else ''])
    return out
l1 = load('l1.txt'); l2 = load('l2.txt') + load('l5.txt'); l3 = load('l3.txt'); l4 = load('l4.txt')
ex = {}
for i in range(1, 6):
    for line in open(os.path.join(here, 'data', f'ex{i}.txt'), encoding='utf-8'):
        p = line.rstrip('\n').split('|')
        if len(p) == 3: ex.setdefault(p[0].strip().lower(), (p[1].strip(), p[2].strip()))
rng = random.Random(2026)
for l in (l2, l3, l4): rng.shuffle(l)
seen = set(); words = []
for lv, lst in enumerate((l1, l2, l3, l4), 1):
    for w, m, e in lst:
        if w.lower() in seen: continue
        seen.add(w.lower()); s_, k_ = ex.get(w.lower(), ('', ''))
        words.append([w, m, e, lv, s_, k_])
json.dump(words, open(os.path.join(here, '..', 'words.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(words), '단어 → words.json, 예문 없는 단어:', [x[0] for x in words if not x[4]])
