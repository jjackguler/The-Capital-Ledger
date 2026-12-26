# Voices the lines in a JSON list with Kokoro, a free, open voice model (Apache 2.0). No key, no credits.
# usage: voice.py todo.json model.onnx voices.bin      todo: [{"text","part","file"}]
import sys, json, re, subprocess, numpy as np
from kokoro_onnx import Kokoro
todo = json.load(open(sys.argv[1])); k = Kokoro(sys.argv[2], sys.argv[3])
HOST = {'roads': 'af_heart', 'sky': 'af_bella', 'news': 'af_bella'}
SAY = [(r'\b417\b', 'four seventeen'), (r'\b416\b', 'four sixteen'), (r'\b174\b', 'one seventy-four'), (r'\bHighway 7\b', 'Highway Seven'), (r'\bSt-', 'Saint '), (r'\bSt\. ', 'Saint '), (r'\bO-Train\b', 'Oh Train'), (r'Noëlla Leclair', 'Noella Leclair'), (r'\bplus (\d)', r'\1'), (r'°', ' degrees')]
for t in todo:
    x = t['text']
    for a, b in SAY: x = re.sub(a, b, x)
    s, sr = k.create(x, voice=HOST.get(t['part'], 'af_heart'), speed=1.03, lang='en-us')
    s = np.asarray(s, dtype=np.float32); on = np.abs(s) > .02
    if on.any(): i = np.flatnonzero(on); s = s[max(0, i[0] - int(.04 * sr)):i[-1] + int(.16 * sr)]
    s = s * (.1 / max(1e-4, float(np.sqrt(np.mean(s[np.abs(s) > .02] ** 2)))))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,equalizer=f=3400:t=q:w=1.1:g=1.5,alimiter=limit=.89', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '64k', t['file']], input=s.astype('<f4').tobytes(), check=True)
print(len(todo), 'lines voiced')
