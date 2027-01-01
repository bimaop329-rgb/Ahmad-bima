# Table read of script.txt with our stock voices: python read.py [folder] -> table-read.mp3 and times.json (start of every line)
# In script.txt: "# scene", "* picture", "= seconds of quiet", "N/Y/M/A/H/B/G/C: words" (Narrator, You, Max, Mom, Host, man in the crowd, Grave, Child)
import json, os, re, sys, subprocess, numpy as np, soundfile as sf, espeakng_loader
from kokoro_onnx import Kokoro, EspeakConfig
D = os.path.dirname(os.path.realpath(__file__)); O = sys.argv[1] if len(sys.argv) > 1 else D; sys.path.insert(0, D + '/../../engine'); from voice_chain import polish
KIT = os.path.realpath(D + '/../../../animation-skills/kit')
k = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
mix = lambda q: sum(k.get_voice_style(v) * w for v, w in q.items())
V = {'N': (mix({'am_fenrir': .6, 'am_liam': .4}), 'en-us', 1.05, 1.2, {}), 'Y': (mix({'am_liam': .55, 'am_puck': .45}), 'en-us', 1.12, 1.1, dict(body=0)),
     **{q: (mix({'am_onyx': .7, 'bm_george': .3}), 'en-us', .92, 1.12, dict(pres=4, body=3)) for q in 'HBG'},
     'M': (mix({'am_michael': .6, 'am_puck': .4}), 'en-us', 1.0, 1.1, {}), 'K': (mix({'am_onyx': .7, 'bm_george': .3}), 'en-us', .86, 1.12, dict(pres=4, body=3)), 'A': (mix({'af_heart': .7, 'af_nicole': .3}), 'en-us', 1.0, 1.0, dict(body=0)), 'C': (mix({'af_bella': .5, 'af_sky': .5}), 'en-us', 1.28, 1.0, dict(body=0))}
T, parts, times, scene, last = 0.0, [], [], '', ''
def gap(s):
    global T; parts.append(np.zeros(int(s * 48000))); T += len(parts[-1]) / 48000
for l in open(D + '/script.txt').read().split('\n'):
    if l.startswith('#'): scene = l[2:]; gap(1.0 if T else .2); times.append(dict(t=round(T, 2), scene=scene)); last = ''
    elif l.startswith('='): gap(float(l[2:]))
    elif re.match('[NYMKCAHBG]:', l):
        who, s = l[0], l[3:]; st, lang, r, sp, o = V[who]; gap(.12 if last == who else .28); last = who
        x, sr = k.create(s, voice=st, speed=sp / 1.0, lang=lang); i = np.where(np.abs(x) > .024 * np.abs(x).max())[0]; x = x[max(0, i[0] - 200): i[-1] + 1200]
        x = np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x); x, sr = polish(x, sr, **o); f = 288; x[:f] *= np.linspace(0, 1, f); x[-4 * f:] *= np.linspace(1, 0, 4 * f)
        times.append(dict(t=round(T, 2), len=round(len(x) / sr, 2), who=who, text=s)); parts.append(x); T += len(x) / sr
x = np.concatenate(parts); sf.write(O + '/read.wav', x / np.abs(x).max() * .9, 48000); json.dump(times, open(O + '/times.json', 'w'), indent=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', O + '/read.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', '-b:a', '128k', O + '/table-read.mp3'], check=True)
print('length', int(T // 60), 'min', round(T % 60, 1), 's'); [print(int(q['t'] // 60), str(int(q['t'] % 60)).zfill(2), q['scene']) for q in times if 'scene' in q]
