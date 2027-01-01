# Voices of the whole film out of film.txt, made on this computer with speak.py, with the time of every word.  CBT=<model folder> ../../../animation-skills/kit/.venv/bin/python voice.py <part> <parts>
# -> audio/<scene>_<line>.wav + .json (words). Each take is heard again by a speech recogniser: wrong words = a new take. A line that exists is not spoken again
import sys, os, re, json, hashlib, difflib, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); A = H + '/audio/'; os.makedirs(A, exist_ok=True); KIT = os.path.realpath(H + '/../../../animation-skills/kit'); sys.path += [H, KIT]
# tone, loudness of feeling, pace, pitch of the tone (half steps)
V = dict(N=('am_fenrir', .78, 1.04, 0), Y=('am_puck', .85, 1.0, 1.2), M=('am_michael', .9, 1.03, 0), A=('af_heart', .75, .97, 0), H=('bm_george', .95, 1.02, 0), B=('am_eric', .9, 1.0, 0), F=('am_liam', .95, 1.04, .6), G=('am_onyx', .8, .92, -3), C=('af_sky', .8, .96, 3.2), L=('af_nova', .95, 1.0, 0))
def lines():
    sc, n, out = 0, 0, []
    for l in open(H + '/film.txt'):
        l = l.strip()
        if l.startswith('## '): sc, n = int(l[3:]), 0; continue
        m = re.match(r'(@\d+ )?([A-Z]): (.+)', l)
        if m: n += 1; out.append(dict(id=f'{sc:02d}_{n:02d}', who=m[2], text=re.sub(r'\s+', ' ', re.sub(r'@\d+', ' ', m[3])).strip()))
    return out
# lines of the finished pieces (tests/opening, tests/fight) in the new voices, and the sounds of people
EXTRA = [('op_n1', 'N', 'Your whole school is laughing at you.'), ('op_n2', 'N', 'But every laugh makes you stronger. So strong... the floor breaks open.'), ('op_n3', 'N', 'And then... there is nothing.'), ('op_h1', 'H', 'Ladies and gentlemen... we have a challenger!'), ('op_h2', 'H', 'Choose... your fighter!'), ('op_h3', 'H', 'Boulder! Viper! Mammoth! Spark! Hammer!'), ('op_n4', 'N', 'Five of them want to break you. The last one... is asleep.'), ('op_t1', 'Y', 'I choose... Grave.'), ('op_n5', 'N', 'Wrong one.'), ('op_h4', 'H', 'Nobody... ever chooses Grave.'), ('op_n6', 'N', 'The only man in here... who never laughs.'), ('op_n7', 'N', 'And you... need people to laugh.'),
    ('fi_b1', 'B', "That's the challenger? He's too weak!"), ('fi_f5', 'N', 'They are laughing at the weakest man who ever stood in here. And nobody tells them... what that does.'), ('fi_f1', 'N', 'His strike is too fast to see.'), ('fi_f2', 'N', 'Or is it? Before every strike... his left shoulder drops.'), ('fi_f3', 'Y', 'Oh.'), ('fi_f4', 'N', 'The best fighter in the world is giving you lessons.')]
TONES = ['am_michael', 'af_bella', 'am_puck', 'af_nova', 'am_eric', 'af_sky', 'bm_lewis', 'bf_emma', 'am_liam', 'af_sarah']
FREE = [(f'l_{v}', v, '[laugh] Ha ha ha ha! [laugh] Ha ha ha ha ha! [laugh]', 40 + i) for i, v in enumerate(TONES)] + [(f's_{v}', v, 'Grave! Grave! Grave! Grave!', 60 + i) for i, v in enumerate(TONES[:8])] + [(f't_{v}', v, 'Tobi! Tobi! Tobi! Tobi!', 80 + i) for i, v in enumerate(TONES[:8])] + [(f'y_{v}', v, 'Woo! Yeah! Yes! Woohoo!', 100 + i) for i, v in enumerate(TONES[:8])] + [('l_mom', 'af_heart', '[laugh] Ha ha ha! Oh my god! [laugh] Ha ha ha ha! [laugh]', 7), ('l_max', 'am_michael', '[laugh] Ha ha ha ha! [laugh]', 8), ('l_mom2', 'af_heart', '[laugh] [chuckle] Ha ha ha ha ha! [laugh]', 17)]
bare = lambda t: re.sub(r'[^a-z0-9 ]', '', t.lower().replace('-', ' ')).split()
def tidy(x, sr=24000, most=.46):   # cut the silence at the ends, make long gaps shorter
    e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(480) / 480, 'same').clip(0)); on = np.where(e > .012 * e.max())[0]
    if not len(on): return x
    x, e = x[max(0, on[0] - 700):on[-1] + 2400], e[max(0, on[0] - 700):on[-1] + 2400]; q = e < .016 * e.max(); out, i = [], 0
    while i < len(x):
        j = i
        while j < len(x) and q[j] == q[i]: j += 1
        s = x[i:j]; m = int(most * sr)
        if q[i] and len(s) > m: h = m // 2; f = np.linspace(1, 0, 200); a, b = s[:h].copy(), s[-h:].copy(); a[-200:] *= f; b[:200] *= f[::-1]; s = np.concatenate([a, b])
        out.append(s); i = j
    return np.concatenate(out)
def save(x, f, pace):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '24000', '-ac', '1', '-i', '-', '-af', f'atempo={pace},highpass=f=70', '-ar', '48000', f], input=x.astype(np.float32).tobytes(), check=True)
if __name__ == '__main__':
    part, parts = int(sys.argv[1]), int(sys.argv[2]); J = [(q['id'], q['who'], q['text']) for q in lines()] + EXTRA; J = J[part::parts]; from speak import Talk; import words as WD; T = Talk(2); ear = WD.recognizer()
    for id, w, text in J:
        key = hashlib.md5((str(V[w]) + text).encode()).hexdigest(); f = A + id
        if os.path.exists(f + '.json') and json.load(open(f + '.json'))['key'] == key: continue
        best = None
        for take in range(4):
            tone, temp, pace, shift = V[w]; x = tidy(T.say(text, tone, seed=int(key[:6], 16) % 9999 + take * 31, temp=temp - .1 * (take > 1), shift=shift)); save(x, f + '.wav', pace); subprocess.run([sys.executable, KIT + '/words.py', f + '.wav'], capture_output=True); W = json.load(open(f + '.words.json')) if os.path.exists(f + '.words.json') else []
            r = difflib.SequenceMatcher(None, bare(text), [b for q in W for b in bare(q['w'])]).ratio(); d = len(x) / 24000 / pace; slow = d / max(1, len(text)); ok = r - max(0, slow - .095) * 4
            if best is None or ok > best[0]: best = (ok, x, r, take)
            if r > .93 and slow < .1: break
        x = best[1]; save(x, f + '.wav', pace); open(f + '.txt', 'w').write(text); subprocess.run([sys.executable, KIT + '/words.py', f + '.wav', f + '.txt'], capture_output=True); W = json.load(open(f + '.words.json')); os.remove(f + '.txt'); os.remove(f + '.words.json')
        json.dump(dict(key=key, who=w, text=text, heard=round(best[2], 2), words=W), open(f + '.json', 'w')); print(id, w, f'{len(x) / 24000 / pace:.1f} s heard {best[2]:.2f} takes {take + 1}', flush=True)
    for id, tone, text, seed in FREE[part::parts]:
        if os.path.exists(A + id + '.wav'): continue
        x = tidy(T.say(text, tone, seed=seed, temp=.95, limit=260), most=.25); save(x, A + id + '.wav', 1.0); print(id, f'{len(x) / 24000:.1f} s', flush=True)
