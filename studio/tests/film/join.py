# join.py <folder of drawn pieces> <jobs.txt> <out.mp4> : puts every drawn piece in its place in the film (timeline.json), exact to the frame, and adds the finished sound (film.m4a beside the pieces' folder).
import json, sys, subprocess, os
D, J, OUT = sys.argv[1:4]; AUD = sys.argv[4]; TL = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/timeline.json')); fr = lambda t: round(t * 30)
pieces = [(n, d.split('/')[-1], fr(float(a)), fr(float(b))) for n, d, a, b in (l.split() for l in open(J) if l.strip())]; plan = []
def take(folder, a, b):   # frames a..b of this folder, from as many pieces as needed
    while a < b:
        p = next((p for p in sorted(pieces, key=lambda p: '_p' not in p[0]) if p[1] == folder and p[2] <= a < p[3]), None)   # name_p0: a patch, drawn later, goes before the long piece
        if not p: sys.exit(f'no piece for {folder} frame {a} ({a / 30:.2f} s)')
        e = min([b, p[3]] + [q[2] for q in pieces if '_p' in q[0] and q[1] == folder and q[2] > a]); plan.append((p[0], a - p[2], e - p[2])); a = e
P0, P1 = 0, TL['end']   # PART="11 17": only these scenes, complete and in order, as a preview
if os.environ.get('PART'): p, q = os.environ['PART'].split(); P0, P1 = TL['scenes'][p], TL['scenes'].get(str(int(q) + 1), TL['end'])
for s in TL['shots']:
    if s['s'] < P0 - .01 or s['s'] >= P1 - .01: continue
    a, b = fr(s['s']), fr(s['e'])
    take(s['clip'], fr(s['a']), fr(s['a']) + b - a) if s.get('clip') else take('film', 300000 + a, 300000 + b)
M = []
for p in plan:   # neighbours in the same piece become one cut
    if M and M[-1][0] == p[0] and M[-1][2] == p[1]: M[-1] = (p[0], M[-1][1], p[2])
    else: M.append(p)
lost = sorted({p[0] for p in M if not os.path.exists(f'{D}/{p[0]}.mp4')})
if lost: sys.exit('not drawn yet: ' + ' '.join(lost))
total = sum(b - a for _, a, b in M); print(len(M), 'cuts', total, 'frames', round(total / 30, 2), 's; plan', fr(P1) - fr(P0)); W, H = 1920, 1080
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(P0), '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', os.environ.get('CRF', '18'), '-pix_fmt', 'yuv420p', *(['-c:a', 'aac', '-b:a', '256k'] if P0 else ['-c:a', 'copy']), '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE); size = W * H * 3 // 2
for n, a, b in M:
    d = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{D}/{n}.mp4', '-vf', f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE); k = 0; last = None
    while (x := d.stdout.read(size)) and len(x) == size: enc.stdin.write(x); k += 1; last = x
    if k != b - a: print('SHORT', n, a, b, 'has', k); [enc.stdin.write(last) for _ in range(b - a - k)]
enc.stdin.close(); enc.wait()
