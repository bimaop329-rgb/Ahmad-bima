"""Cuts one take into pieces at words, so that every piece gets its own pause in voice-plan.json: cut.py <take> <first word number of piece 2> <of piece 3> ..."""
import sys, json, numpy as np, soundfile as sf
n, *c = sys.argv[1:]; w = json.load(open(f'audio/takes/{n}.words.json')); x, sr = sf.read(f'audio/takes/{n}.wav'); b = [0] + [int(i) for i in c] + [len(w)]; h = int(.01 * sr); E = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x), h)])
def quiet(i):                           # the quietest place between two words
    if i == 0: return 0
    if i == len(w): return len(x)
    a, z = w[i - 1]['s'] + .10, w[i]['s'] + .10; a = max(a, w[i - 1]['e'] - .25); k = int(a * 100); return (k + int(np.argmin(np.convolve(E[k:int(z * 100) + 1], np.ones(3) / 3, 'same')))) * h
for k, (i, j) in enumerate(zip(b, b[1:])):
    p, q = quiet(i), quiet(j); sf.write(f'audio/takes/{n}_{k + 1}.wav', x[p:q], sr); json.dump([{**a, 's': max(0, a['s'] - p / sr), 'e': a['e'] - p / sr} for a in w[i:j]], open(f'audio/takes/{n}_{k + 1}.words.json', 'w')); print(f'{n}_{k + 1}', ' '.join(a['w'] for a in w[i:j]), round((q - p) / sr, 2))
