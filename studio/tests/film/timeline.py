# film.txt + audio/*.json -> timeline.json: when every picture and every line begins (seconds in the film).   python timeline.py
import re, json, os
H = os.path.dirname(os.path.abspath(__file__)); FPS = 30; t = .0; shots, lines, clips = [], [], []; sc = n = 0; cur = None; gap0 = .30
r = lambda x: round(round(x * FPS) / FPS, 4)
def begin(k, at):
    at = r(at); shots and shots[-1].setdefault('e', at); shots.append(dict(n=k, s=at))
def stop(at):
    if shots and 'e' not in shots[-1]: shots[-1]['e'] = r(at)
guess = 0
def heard(f, text):   # a line that is not spoken yet gets guessed times, so pictures can be tried before the voices are ready
    global guess; T = [w for w in text.split() if w[0] != '@']
    if os.path.exists(f):
        j = json.load(open(f))
        if j['text'].split() == T: return j['words']
    guess += 1; W, a = [], .02
    for w in T: d = .09 + .045 * len(w); W.append(dict(w=w, s=round(a, 3), e=round(a + d, 3))); a += d + (.36 if w[-1] in '.?!' else .16 if w[-1] == ',' else 0)
    return W
prev = None; marks = {}
MIN = 2.05   # no picture with words is shorter (the owner, 2 Jan 2027: "the camera just cuts too fast"): when the next line has an own picture, this one waits
ALL = [q.strip() for q in open(H + '/film.txt') if q.strip() and not (q.strip()[0] == '#' and not q.startswith('## '))]; own = lambda i: i + 1 >= len(ALL) or ALL[i + 1][0] in '@%#='; idx = -1
for l in open(H + '/film.txt'):
    l = l.strip()
    if not l or l[0] == '#' and not l.startswith('## '): continue
    idx += 1
    if l.startswith('## '): sc, n = int(l[3:]), 0; marks[sc] = r(t); prev = None; continue
    if l[0] == '=': t += float(l[1:]); continue
    if l[0] == '%': _, f, a, b = l.split(); stop(t); t = r(t); d = float(b) - float(a); clips.append(dict(clip=f, a=float(a), b=float(b), s=t, e=r(t + d))); shots.append(dict(n=0, s=t, e=r(t + d), clip=f, a=float(a))); t = r(t + d); prev = None; continue
    m = re.match(r'@(\d+) ([\d.]+)$', l)
    if m: begin(int(m[1]), t); t += float(m[2]); prev = None; continue
    m = re.match(r'(@\d+ )?([A-Z]): (.+)', l); n += 1; W = heard(f'{H}/audio/{sc:02d}_{n:02d}.json', m[3]); first = re.match(r'@(\d+)', l)
    lead = .12 if first else .30   # a new picture first, then the voice
    if first: begin(int(first[1]), t)
    t0 = t + lead - W[0]['s']; i = 0
    for tok in re.findall(r'@\d+|\S+', m[3]):
        if tok[0] == '@': begin(int(tok[1:]), t0 + W[i]['s'] - .07)
        else: i += 1
    assert i == len(W), (sc, n, i, len(W))
    lines.append(dict(id=f'{sc:02d}_{n:02d}', who=m[2], s=round(t0 + W[0]['s'], 3), e=round(t0 + W[-1]['e'], 3), t0=round(t0, 3), words=[dict(w=w['w'], s=round(t0 + w['s'], 3), e=round(t0 + w['e'], 3)) for w in W])); t = t0 + W[-1]['e'] + (.34 if m[2] == 'N' else .42); prev = m[2]
    if own(idx) and sc != 13: t = max(t, shots[-1]['s'] + MIN)
stop(t); json.dump(dict(end=r(t), scenes=marks, shots=shots, lines=lines, clips=clips), open(H + '/timeline.json', 'w'))
print(f'{t:.1f} s = {int(t // 60)}:{t % 60:04.1f}', len(shots), 'shots', marks); L = [s for s in shots if not s.get('clip')]; print('longest', sorted([(round(s['e'] - s['s'], 1), s['n']) for s in L])[-12:])

if guess: print(guess, 'lines are still guessed')
