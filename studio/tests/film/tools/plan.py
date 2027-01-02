# which pieces have to be drawn? plan.py <old jobs> <first scene> <last scene> [shot,shot,...]   prints a job list for the time line as it is now.
# A piece that was drawn before is used again under its new time when all its shots are still as long as they were and none of them is in the list of changed shots. OLD=<old timeline.json>
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(H + '/../timeline.json')); O = json.load(open(os.environ['OLD'])); fr = lambda t: round(t * 30); A, B = int(sys.argv[2]), int(sys.argv[3]); new = set(sys.argv[4].split(',')) if len(sys.argv) > 4 else set(); old = {}
for l in open(sys.argv[1]):
    n, d, a, b = l.split()
    if d.endswith('/film'): a, b = fr(float(a) - 1e4), fr(float(b) - 1e4); q = [(s['n'], fr(s['s']), fr(s['e'])) for s in O['shots'] if s.get('n') and a <= fr(s['s']) and fr(s['e']) <= b]; q and sum(e - s for _, s, e in q) == b - a and old.setdefault(q[0][0], []).append((n, q))
S = [s for s in N['shots'] if A <= (s.get('n') or 0) // 100 <= B]; i = 0; out = []; left = 0
while i < len(S):
    use = None
    for n, q in old.get(S[i]['n'], []):
        k = S[i:i + len(q)]
        if [s['n'] for s in k] == [x[0] for x in q] and all(fr(s['e']) - fr(s['s']) == x[2] - x[1] for s, x in zip(k, q)) and not any(str(s['n']) in new or str(s['n'])[:2] + '*' in new for s in k): use = (n, q)
    if use: a, b = fr(S[i]['s']), fr(S[i + len(use[1]) - 1]['e']); out.append((use[0], a, b, 0)); i += len(use[1]); continue
    a, b = fr(S[i]['s']), fr(S[i]['e']); m = f"n{S[i]['n']}"; i += 1
    out.append((m, a, b, 1)); left += b - a
for n, a, b, _ in out: print(n, 'studio/tests/film', round(1e4 + a / 30, 6), round(1e4 + b / 30, 6))
print('to draw:', round(left / 30, 1), 's of', round(sum(b - a for _, a, b, _ in out) / 30, 1), file=sys.stderr)
