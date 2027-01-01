# Voices of the first ten seconds (ElevenLabs ready-made voices; the owner has not chosen the narrator yet). python voice.py [line ...] -> audio/*.wav, then word times with kit/words.py
import sys, os, subprocess; from concurrent.futures import ThreadPoolExecutor; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H + '/../../engine'); from eleven import say
LIAM, BRIAN = 'TX3LPaxmHKxFdv7VOQHJ', 'nPczCjzI2devNBz1zQrb'; A = H + '/audio/'; os.makedirs(A, exist_ok=True)
L = [('n1', LIAM, 'Your whole school is laughing at you.', dict(stability=.42, style=.3, speed=1.06, after='But every laugh makes you stronger.')),
     ('n2', LIAM, 'But every laugh makes you stronger. So strong... the floor breaks open.', dict(stability=.42, style=.3, speed=1.08, before='Your whole school is laughing at you.')),
     ('c1', BRIAN, 'Welcome, stranger! Choose... your fighter!', dict(stability=.28, style=.65, speed=1.04)),
     ('n3', LIAM, 'You choose the wrong one.', dict(stability=.45, style=.3, speed=1.0, before='The man with the microphone says: choose your fighter!')),
     ('n4', LIAM, 'The only man in here... who never laughs.', dict(stability=.5, style=.3, speed=1.0, before='You choose the wrong one.'))]
def go(q):
    n, v, t, o = q; say(v, f'{A}{n}.wav', t, **o); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{A}{n}.wav', '-af', 'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse', f'{A}{n}t.wav'], check=True)
with ThreadPoolExecutor(2) as p: list(p.map(go, [q for q in L if len(sys.argv) < 2 or q[0] in sys.argv[1:]]))
