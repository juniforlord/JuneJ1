# src/index.html(claude.ai 웹 버전 원본) → ../index.html(설치형 앱): 글꼴을 앱 안 파일로 바꾸고 앱 설치 태그를 넣는다
import re, os
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
s = s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
s = re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>', '''<style>
@font-face{font-family:Jua;src:url(fonts/jua.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Gowun Dodum";src:url(fonts/gowun.woff2) format("woff2");font-display:swap}
@font-face{font-family:Nunito;src:url(fonts/nunito.woff2) format("woff2");font-weight:200 1000;font-display:swap}
</style>''', s)
s = re.sub(r"\n  const warm=.*?controllerchange',warm,\{once:true\}\)", '', s, flags=re.S)
tag = '<meta name="apple-mobile-web-app-title" content="하루10단어">'
s = s.replace(tag, tag + '''
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">''')
assert 'manifest.webmanifest' in s and 'fonts.googleapis' not in s and 'warm' not in s
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(s)
print('../index.html 생성 완료')
