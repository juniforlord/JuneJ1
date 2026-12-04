# words.json의 모든 단어 발음을 ../audio/<이름>.mp3 로 만든다 (이미 있는 파일은 건너뜀)
# 준비: pip install piper-tts lameenc
#       목소리: https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-lessac-medium.tar.gz 압축 풀기
# 실행: python3 src/make_audio.py <en-us-lessac-medium.onnx 경로>
# 파일 이름 규칙(앱의 audioName과 같아야 함): 소문자로 바꾸고 영문·숫자 외 글자는 _ 로
import io, json, os, re, sys, wave
import lameenc
from piper import PiperVoice
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..')
def audio_name(w): return re.sub(r'[^a-z0-9]+', '_', w.lower()).strip('_')
words = json.load(open(os.path.join(root, 'words.json'), encoding='utf-8'))
names = [audio_name(w[0]) for w in words]
assert len(set(names)) == len(names), '파일 이름이 겹치는 단어가 있어요'
out = os.path.join(root, 'audio'); os.makedirs(out, exist_ok=True)
voice = PiperVoice.load(sys.argv[1])
done = 0
for (w, *_), n in zip(words, names):
    path = os.path.join(out, n + '.mp3')
    if os.path.exists(path): continue
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as wf: voice.synthesize_wav(w + '.', wf)
    buf.seek(0)
    with wave.open(buf, 'rb') as wf: rate, pcm = wf.getframerate(), wf.readframes(wf.getnframes())
    enc = lameenc.Encoder(); enc.set_bit_rate(48); enc.set_in_sample_rate(rate); enc.set_channels(1); enc.set_quality(2)
    open(path, 'wb').write(enc.encode(pcm) + enc.flush())
    done += 1
    if done % 200 == 0: print(done, flush=True)
print('완료: 새로 만든 파일', done, '/ 전체', len(words))
