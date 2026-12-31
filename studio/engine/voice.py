"""Voices for one video.   voice.py <video folder>
Reads  audio/lines.json : [{"id":"L001","who":"NARRATOR","text":"...","speed":0.94,"pause":0.5}, ...]
Writes audio/vo.wav and audio/timings.json (real start, end and loudness per frame of every line: the source of truth for shot timing).
Voices per character are in voices.json next to this file. Stock voices only, never a clone of a real person."""
import json, os, sys, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
HERE = os.path.dirname(os.path.realpath(__file__)); KIT = os.path.realpath(HERE + '/../../animation-skills/kit'); D = sys.argv[1] + '/audio/'
V = json.load(open(HERE + '/voices.json'))
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
out, T, at, lead = [], [], 0.0, .5
sr = 24000; out.append(np.zeros(int(lead * sr))); at = lead
for l in json.load(open(D + 'lines.json')):
    x, sr2 = k.create(l['text'], voice=V[l['who']]['voice'], speed=l.get('speed', V[l['who']]['speed']), lang='en-us'); assert sr2 == sr
    i = np.where(np.abs(x) > .01)[0]; x = x[max(0, i[0] - int(.02 * sr)): i[-1] + int(.05 * sr)]
    x = x * (.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)) ** .8
    n = sr // 30; e = np.array([np.sqrt(np.mean(x[j:j + n] ** 2)) for j in range(0, len(x), n)]); e = np.clip(e / (np.percentile(e, 95) + 1e-9), 0, 1)
    T.append(dict(id=l['id'], who=l['who'], text=l['text'], start=round(at, 3), end=round(at + len(x) / sr, 3), env=[round(float(q), 2) for q in e]))
    gap = np.zeros(int(l.get('pause', .4) * sr)); out += [x, gap]; at += (len(x) + len(gap)) / sr
x = np.concatenate(out); x = x / np.abs(x).max() * .9; sf.write(D + 'vo.wav', x, sr); json.dump(dict(duration=round(at, 3), lines=T), open(D + 'timings.json', 'w'), indent=1)
for l in T: print(f"{l['id']} {l['start']:7.2f} {l['end']:7.2f}  {l['text']}")
print(f'{at:.1f} s, {sum(len(l["text"].split()) for l in T)} words')
