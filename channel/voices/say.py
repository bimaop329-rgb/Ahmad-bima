#!/usr/bin/env python3
"""The narrator "energetic" reads any text (Qwen3-TTS Base, Apache 2.0, free; made-up voice, no real person). About 7 s of work for 1 s of voice.
    say.py <parts.json> [a b c]        run in the video's folder; writes audio/takes/<part><seed>.wav and its word times, then names the best take
parts.json: {"a": "First part of the script.", "b": "..."}     2 to 4 sentences a part, "..." before the big word, "!" for energy
Once per container:  python3 -m venv <scratch>/qw && <scratch>/qw/bin/pip install qwen-tts ; models: QWEN=<folder with Base/> (huggingface.co, Qwen/Qwen3-TTS-12Hz-1.7B-Base)
SEEDS=0,2 chooses other takes. Run it with that venv's python."""
import difflib, json, os, re, subprocess, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
H = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(H, '../../animation-skills/kit'); torch.set_num_threads(4)
REF = ("London built a footbridge that couldn't handle feet! Thousands of people step on, and the whole bridge starts to swing. Left... right... left... right. "
       "People grab the rails. They waddle like penguins. Too crowded, thinks the engineer. So the next day, he lets fewer people on... and it swings again!")
C = json.load(open(sys.argv[1])); os.makedirs('audio/takes', exist_ok=True); norm = lambda s: re.sub(r"[^a-z0-9' ]", ' ', s.lower()).split()
m = Qwen3TTSModel.from_pretrained(os.path.join(os.environ.get('QWEN', 'm'), 'Base'), device_map='cpu', dtype=torch.float32, attn_implementation='sdpa')
p = m.create_voice_clone_prompt(ref_audio=os.path.join(H, 'energetic-reference.mp3'), ref_text=REF)
for k in sys.argv[2:] or C:
    best = (0, '')
    for seed in os.environ.get('SEEDS', '0,2').split(','):
        f = f'audio/takes/{k}{seed}.wav'; t = time.time(); torch.manual_seed(int(seed)); w, sr = m.generate_voice_clone(text=C[k], language='English', voice_clone_prompt=p); sf.write(f, w[0], sr)
        subprocess.run([os.path.join(KIT, '.venv/bin/python'), os.path.join(KIT, 'words.py'), f], check=True, stdout=subprocess.DEVNULL); heard = [a['w'] for a in json.load(open(f[:-4] + '.words.json'))]
        r = difflib.SequenceMatcher(None, norm(C[k]), norm(' '.join(heard))).ratio(); best = max(best, (r, k + seed)); print(f'{k}{seed}: {len(w[0]) / sr:.1f} s of voice in {time.time() - t:.0f} s, words right {r:.0%}', flush=True)
    print(f'part {k}: take {best[1]}' + ('' if best[0] > .97 else '   CHECK THE WORDS, maybe other SEEDS'))
