# Sound of this Short: voice in front, a quiet real room, only the sounds the story needs.   <kit python> sound.py <seconds>   (run in this folder)
import json, subprocess, sys, numpy as np
sys.path.insert(0, '../../studio/engine')
from soundkit import SR, Mix
D = float(sys.argv[1]); REAL = '../../studio/sounds/real/'
def fade(x, a=.03, b=.2): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def real(f, a=0, b=9, hp=60):        # a piece of a real recording, all at one loudness
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f, '-af', f'highpass=f={hp}', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float); return fade(x / np.sqrt(np.mean(x ** 2)) * .1)
m = Mix(D); m.vo('audio/vo.wav')
# m.fx(real(REAL + 'thud1.mp3', 0, 1), 2.45, .5)        # what, when (seconds, from the scene), how loud
m.save('audio/mix.wav')
