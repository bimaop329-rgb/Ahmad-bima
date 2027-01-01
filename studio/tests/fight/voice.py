# Voices of the 10 second fight clip (scene 13 of 05_SCRIPTS/laughed-at/script.txt, lines word for word; Liam and Will are stand-ins). python voice.py -> audio/<line>t.wav + .words.json with kit/words.py
import sys, os, subprocess; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H + '/../../engine'); from eleven import say
LIAM, WILL = 'TX3LPaxmHKxFdv7VOQHJ', 'bIHbv24MWmeRgasZH58o'; A = H + '/audio/'
CHRIS = 'iP95p4xoKVk53GoZ742B'   # the man in the third row (B in the script)
L = [('b1', CHRIS, "[shouting, mocking, amused] That's the challenger? He's too WEAK!", dict(model='eleven_v3', stability=0.0, style=0, speed=1.0)),
     ('f5', LIAM, 'They are laughing at the weakest man who ever stood in here. And nobody tells them... what that does.', dict(stability=.45, style=.35, speed=.98)),
     ('f1', LIAM, 'His strike is too fast to see.', dict(stability=.45, style=.35, speed=.98, before='But strong is not enough.')),
     ('f2', LIAM, 'Or is it? Before every strike... his left shoulder drops.', dict(stability=.45, style=.35, speed=.98, before='His strike is too fast to see.')),
     ('f3', WILL, 'Oh.', dict(stability=.4, style=.4, speed=.95, before='Wait. I saw it. His shoulder.')),
     ('f4', LIAM, 'The best fighter in the world is giving you lessons.', dict(stability=.45, style=.35, speed=1.0, after="He just doesn't know it."))]
L = [q for q in L if len(sys.argv) < 2 or q[0] in sys.argv[1:]]
for n, v, t, o in L: say(v, f'{A}{n}.wav', t, **o); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{A}{n}.wav', '-af', 'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse', f'{A}{n}t.wav'], check=True)
