# The pictures were timed to an older recording. This makes the table that moves them to the new one: film2/warp.json = picture time for every 1/50 s of the new voice.
import json, numpy as np
from scipy.interpolate import PchipInterpolator
a = json.load(open('audio/vo-old-voice.words.json')); b = json.load(open('audio/vo.words.json')); assert [x['w'] for x in a] == [x['w'] for x in b], 'words differ'
o, n = [0.], [0.]; first = lambda i: i == 0 or a[i - 1]['w'][-1] in '.!?'
for i in range(1, len(a)):
    s, t = a[i]['s'], b[i]['s']; nxt = next((a[j]['s'] for j in range(i + 1, len(a)) if first(j)), 99)
    if first(i) or (s - o[-1] > .9 and nxt - s > .7): o.append(s); n.append(t)
D = b[-1]['e'] + .75; o.append(o[-1] + (D - n[-1])); n.append(D)
k = np.diff(o) / np.diff(n); print('film speed', k.min().round(2), 'to', k.max().round(2), 'length', round(D, 2)); print([(round(x, 1), round(y, 2)) for x, y in zip(n, k) if not .75 < y < 1.3])
t = np.arange(0, D + 1, .02); w = PchipInterpolator(n, o, extrapolate=False)(np.minimum(t, D)); json.dump([round(float(x), 4) for x in w], open('film2/warp.json', 'w'))
