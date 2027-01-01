#!/usr/bin/env python3
"""Automatic check of a finished Short. A person still has to watch it with system/QUALITY.md.
    animation-skills/kit/.venv/bin/python system/check_short.py <final.mp4> [words.json or script.json] [contact.jpg]"""
import difflib, json, os, re, subprocess as sp, sys, tempfile, numpy as np, soundfile as sf
f = sys.argv[1]; W = next((a for a in sys.argv[2:] if a.endswith('.json')), None); sheet = next((a for a in sys.argv[2:] if a.endswith('.jpg')), None); bad = 0
def say(ok, m, soft=False):
    global bad; bad += not ok and not soft; print('PASS' if ok else 'LOOK' if soft else 'FAIL', m)
ff = lambda *a: sp.run(['ffmpeg', '-hide_banner', '-y', *a], capture_output=True, text=True).stderr
P = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', f], capture_output=True, text=True, check=True).stdout)['streams']; v = next(s for s in P if s['codec_type'] == 'video'); a = next(s for s in P if s['codec_type'] == 'audio'); d = float(v['duration'])
say((v['width'], v['height'], v['r_frame_rate']) == (1080, 1920, '30/1'), f"{v['width']}x{v['height']} at {v['r_frame_rate']}"); say(40 <= d <= 65, f'length {d:.1f} s (40 to 65)', True); say(abs(d - float(a['duration'])) < .15, f"picture {d:.2f} s, sound {float(a['duration']):.2f} s")
e = ff('-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'); I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); say(-15.2 <= I <= -12.8, f'loudness {I} LUFS'); say(pk <= -1, f'peak {pk} dBFS')
e = ff('-i', f, '-an', '-vf', 'scale=270:-1,blackdetect=d=.2:pix_th=.04,freezedetect=n=-60dB:d=1', '-f', 'null', '-'); b = re.findall(r'black_start:([\d.]+)', e); z = re.findall(r'freeze_start: ([\d.]+)', e); say(not b, f'black picture: {b or "none"}'); say(not z, f'frozen picture longer than 1 s: {z or "none"}')
with tempfile.TemporaryDirectory() as td:
    ff('-i', f, '-ac', '1', '-ar', '48000', td + '/a.wav'); x, sr = sf.read(td + '/a.wav'); say(np.abs(x[:int(.35 * sr)]).max() > .05, 'the voice starts at once')
    n = 4096; fr = np.abs(np.fft.rfft(x[:len(x) // n * n].reshape(-1, n) * np.hanning(n))) ** 2; q = np.fft.rfftfreq(n, 1 / sr); band = lambda lo, hi: 10 * np.log10(fr[:, (q >= lo) & (q < hi)].mean() + 1e-12); hi = band(12000, 15500) - band(1000, 4000)
    say(hi > -30, f'highest sounds {hi:.0f} dB against the middle (the clear bridge voice: -18, the old "radio" one: -41)')
    if W:
        kit = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../animation-skills/kit'); sp.run([sys.executable, kit + '/words.py', td + '/a.wav'], check=True, stdout=sp.DEVNULL); H = [w['w'] for w in json.load(open(td + '/a.words.json'))]; J = json.load(open(W)); T = [w['w'] if isinstance(w, dict) else w for w in J]
        norm = lambda l: re.sub(r"[^a-z0-9' ]", ' ', ' '.join(l).lower()).split(); r = difflib.SequenceMatcher(None, norm(T), norm(H)); miss = [' '.join(norm(T)[i:j]) for o, i, j, *_ in r.get_opcodes() if o in ('delete', 'replace')]; say(r.ratio() > .95, f'words understood {r.ratio():.0%}; not heard: {miss or "none"}')
if sheet: ff('-i', f, '-vf', f'fps=40/{d:.3f},scale=216:-1,tile=10x4', '-frames:v', '1', sheet); print('contact sheet:', sheet)
print('ALL PASS' if not bad else f'{bad} FAILED'); sys.exit(bool(bad))
