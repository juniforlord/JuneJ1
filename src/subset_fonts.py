# 앱에 쓰는 글자만 담은 글꼴(../fonts/*.woff2)을 다시 만든다.
# 새 단어 뜻에 처음 쓰는 한글이 생겼을 때만 실행하면 돼요.
# 준비: pip install fonttools brotli  (인터넷에서 Google Fonts 원본 TTF를 내려받아요)
import os, subprocess, urllib.request
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..'); tmp = os.path.join(here, '.fonts')
os.makedirs(tmp, exist_ok=True)
src = {'jua': 'ofl/jua/Jua-Regular.ttf', 'gowun': 'ofl/gowundodum/GowunDodum-Regular.ttf', 'nunito': 'ofl/nunito/Nunito%5Bwght%5D.ttf'}
for k, p in src.items():
    f = os.path.join(tmp, k + '.ttf')
    if not os.path.exists(f): urllib.request.urlretrieve('https://raw.githubusercontent.com/google/fonts/main/' + p, f)
s = open(os.path.join(here, 'index.html'), encoding='utf-8').read() + open(os.path.join(root, 'words.json'), encoding='utf-8').read()
chars = sorted(c for c in set(s) if 0xAC00 <= ord(c) <= 0xD7A3)
text = ''.join(chars) + ''.join(chr(i) for i in range(32, 127)) + '·…“”‘’→←↑↓⬆︎%~★☆'
open(os.path.join(tmp, 'chars.txt'), 'w', encoding='utf-8').write(text)
for k in ('jua', 'gowun'):
    subprocess.run(['pyftsubset', os.path.join(tmp, k + '.ttf'), '--text-file=' + os.path.join(tmp, 'chars.txt'), '--flavor=woff2', '--output-file=' + os.path.join(root, 'fonts', k + '.woff2')], check=True)
subprocess.run(['pyftsubset', os.path.join(tmp, 'nunito.ttf'), '--unicodes=U+0020-007E,U+00A0-00FF,U+2019,U+201C,U+201D', '--flavor=woff2', '--output-file=' + os.path.join(root, 'fonts', 'nunito.woff2')], check=True)
print(len(chars), '개 한글로 글꼴 생성 완료')
