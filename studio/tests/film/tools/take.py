# the new narrator's takes (audio/<id>.q<n>.wav, from narrator.py) -> the best one becomes audio/<id>.n.wav, and its words with their times go into audio/<id>.json, where timeline.py reads them.
#   kit/.venv/bin/python tools/take.py [ids or scene numbers]      a line marked BAD needs another take: narrator.py 2 <id>, then again
import sys, glob, os, json, re, difflib, subprocess, shutil, tempfile, numpy as np, soundfile as sf, scipy.signal as sg
NUM = {'1': 'one', '2': 'two', '3': 'three', '5': 'five', '30': 'thirty', '100': 'hundred'}; H = os.path.dirname(os.path.abspath(__file__)); A = os.path.realpath(H + '/../audio') + '/'; KIT = os.path.realpath(H + '/../../../../animation-skills/kit'); want = sys.argv[1:]; bare = lambda t: [NUM.get(w, w) for w in re.sub(r'[^a-z0-9 ]', '', t.lower().replace('-', ' ')).split()]; T = tempfile.mkdtemp() + '/'
def narrator_pitch(x, s):
    y = sg.resample_poly(x.astype(float), 1, 3) if s == 48000 else x; n, F = 640, []
    for i in range(0, len(y) - n, n):
        w = y[i:i + n] - y[i:i + n].mean()
        if np.sqrt((w ** 2).mean()) < .03: continue
        a = np.correlate(w, w, 'full')[n - 1:]; j = 53 + a[53:267].argmax(); a[j] > .5 * a[0] and F.append(16000 / j)
    return float(np.median(F)) if F else 0
def words(f, text=None):
    t = T + 'x.wav'; shutil.copy(f, t); a = [sys.executable, KIT + '/words.py', t]
    if text: open(T + 'x.txt', 'w').write(text); a.append(T + 'x.txt')
    w = T + 'x.words.json'; os.path.exists(w) and os.remove(w); subprocess.run(a, capture_output=True); return json.load(open(w)) if os.path.exists(w) else []
for id in sorted({os.path.basename(f).split('.')[0] for f in glob.glob(A + '*.q?.wav')}):
    if want and id not in want and id[:2] not in want: continue
    j = json.load(open(A + id + '.json')); sys.path.insert(0, H + '/..'); import narrator; text = dict((q[0], q[2]) for q in narrator.lines()).get(id, j['text']); best = None
    for f in sorted(glob.glob(A + id + '.q?.wav')):
        x, s = sf.read(f); W = words(f); r = difflib.SequenceMatcher(None, bare(text), [b for q in W for b in bare(q['w'])]).ratio(); hz = narrator_pitch(x, s); rate = len(x) / s / max(1, len(text))
        ok = r - .06 * max(0, abs(12 * np.log2(max(50, hz) / 114)) - 2) - 3 * max(0, rate - .095) - 3 * max(0, .045 - rate)
        if best is None or ok > best[0]: best = (ok, f, r, hz, len(x) / s, ' '.join(q['w'] for q in W))
    ok, f, r, hz, d, said = best; shutil.copy(f, A + id + '.n.wav'); W = words(f, text); n = len(text.split())
    if id[:2] not in ('13', '14'): json.dump(dict(key='narrator', who='N', text=text, heard=round(r, 2), words=W), open(A + id + '.json', 'w'))   # scenes 13 and 14: the fight is built on the old times, the line only begins at the same moment
    print(id, os.path.basename(f), 'heard', round(r, 2), f'{hz:.0f} Hz {d:.1f} s', 'BAD ' + said if ok < .9 or len(W) != n else '', flush=True)
