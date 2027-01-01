# The finished pieces (tests/opening, tests/fight) get the film's own voices and real recorded people: same length as the lines they replace, so the picture still fits.
# CBT python not needed: uses audio/op_*.wav, fi_*.wav, s_*.wav from voice.py and sounds/real.   kit python clipvoice.py, then ../opening/sound.py and ../fight/sound.py
import os, json, subprocess, sys, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.realpath(H + '/../../sounds/real') + '/'; A = H + '/audio/'; OLD = sys.argv[1]   # folder with the first version's audio (only its lengths are read)
def ff(src, dst, af): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, '-ar', '48000', '-ac', '1', dst], check=True)
for pre, d in (('op_', 'opening'), ('fi_', 'fight')):
    D = os.path.realpath(f'{H}/../{d}/audio') + '/'
    for f in sorted(os.listdir(A)):
        if not f.startswith(pre) or not f.endswith('.json'): continue
        n = f[3:-5]; new = sf.info(A + pre + n + '.wav').duration; old = sf.info(f'{OLD}/{d}/{n}t.wav').duration; k = min(1.28, max(.86, new / old)); ff(A + pre + n + '.wav', D + n + 't.wav', f'rubberband=tempo={k}:pitchq=quality:formant=preserved')
        W = json.load(open(A + f))['words']; json.dump([dict(w=w['w'], s=round(w['s'] / k, 3), e=round(w['e'] / k, 3)) for w in W], open(D + n + 't.words.json', 'w')); print(d, n, f'{new:.2f} -> {new / k:.2f} (was {old:.2f})')
D = os.path.realpath(H + '/../opening/audio') + '/'; NAMES = ('will', 'charlie', 'chris', 'liam', 'sarah', 'laura', 'jessica', 'brian')
from voice import TONES
for i, n in enumerate(NAMES):
    ff(A + f's_{TONES[i]}.wav', D + f's_{n}t.wav', 'anull'); l = ('aud5', 'aud7', 'aud9', 'aud10', 'kids2', 'aud6', 'aud8', 'small_laugh')[i]; w = ('cheer1', 'cheer2', 'cheer3', 'cheer6', 'cheer7', 'cheer1', 'cheer2', 'cheer6')[i]
    ff(R + l + '.mp3', D + f'l_{n}.wav', 'highpass=f=120'); ff(R + w + '.mp3', D + f'w_{n}t.wav', 'highpass=f=120' + (',atrim=7' if i in (5, 6) else '')); ff(R + w + '.mp3', D + f'w_{n}.wav', 'highpass=f=120')
