# 하루 10단어 — 초등 영어 단어 앱

매일 10개씩 배우는 초등 영어 단어 3,093개 (Lv1 첫걸음 ~ Lv4 도전).
그림 카드, 발음 듣기·따라 말하기, 4가지 유형 평가, 간격 반복 복습, 오답 노트, 학습 기록.

- 휴대폰·아이패드 홈 화면에 설치하는 웹 앱(PWA), 설치 후 오프라인 사용 가능
- 설치 방법은 `설치방법.txt` 참고

## 주소 열기 (GitHub Pages)
Settings → Pages → Branch: `main`, 폴더: `/ (root)` → Save
→ `https://juniforlord.github.io/JuneJ1/`

## 폴더 구성
| 위치 | 내용 |
|---|---|
| `index.html`, `words.json`, `sw.js`, `manifest.webmanifest`, `icons/`, `fonts/` | **설치형 앱** (Pages로 나가는 파일, `src/`에서 만들어짐) |
| `src/index.html` | **원본**. claude.ai 웹 버전과 같은 파일 (Google Fonts 사용, Claude 목소리·계정 저장 지원) |
| `src/data/l1~l5.txt` | 단어 원본: 한 줄에 `영어|뜻|그림 이모지` |
| `src/data/ex1~ex5.txt` | 예문 원본: 한 줄에 `영어|예문|예문 해석` (단어마다 1개) |
| `src/build_words.py` | 단어 원본 → `words.json` |
| `src/make_app.py` | `src/index.html` → 설치형 앱 `index.html` |
| `audio/*.mp3` | 단어 3,093개 녹음 발음 (설치형 앱에서 사용, 약 13MB) |
| `audio/ex/*.mp3` | 예문 3,093개 녹음 (약 25MB) |
| `src/make_audio.py` | 단어·예문 발음 mp3 만들기 (새 단어나 예문을 추가했을 때) |
| `src/subset_fonts.py` | 앱 안 글꼴 다시 만들기 (새 한글 글자가 생겼을 때만) |

claude.ai 웹 버전: https://claude.ai/artifact/4SW1vRrNGg3ySqQe1g35wM

## 고치는 순서
1. 화면·기능은 `src/index.html`, 단어는 `src/data/*.txt`를 고친다
   - 단어는 **파일 끝에 추가**하고 기존 줄 순서는 바꾸지 않기 (바꾸면 이미 배운 기록이 다른 단어를 가리킴)
2. `python3 src/build_words.py` (단어나 예문을 고쳤을 때)
3. `python3 src/make_app.py`
4. (단어를 추가했다면) `python3 src/make_audio.py <목소리 파일>` — 없는 단어·예문 발음만 만들어요 (예문을 고쳤다면 `audio/ex/`의 그 파일을 지우고 실행)
5. (새 한글 글자가 생겼다면) `python3 src/subset_fonts.py`
6. `sw.js`의 `VERSION`을 올린다 (예: `voca10-v1` → `voca10-v2`) — 이래야 설치된 기기가 새 버전을 받아요
7. 커밋·푸시 → 1~2분 뒤 Pages에 반영, 설치된 앱은 인터넷 연결 상태로 **두 번째로 열 때** 새 화면
8. claude.ai 웹 버전도 바꾸려면 `src/index.html`과 `words.json`을 위 주소의 아티팩트에 다시 올린다

학습 기록은 각 기기 안에 저장돼서 업데이트해도 지워지지 않아요.

발음: 설치형 앱은 `audio/` 녹음 파일로 읽고, 파일이 없을 때만 기기 목소리를 써요. 녹음은 Piper 음성 합성(en-US Lessac 목소리)으로 만들었고, 이 목소리 데이터는 비상업적 용도로 쓰는 것을 전제로 해요.

글꼴: Jua, Gowun Dodum, Nunito (SIL Open Font License)
