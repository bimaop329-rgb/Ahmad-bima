# People who laugh: seven ready-made ElevenLabs voices (speech model v3, which can laugh) -> audio/l_*.wav. The key may only speak, not make other effects.
import sys, os; from concurrent.futures import ThreadPoolExecutor; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H + '/../../engine'); from eleven import say
V = dict(will='bIHbv24MWmeRgasZH58o', charlie='IKne3meq5aSn9XLyUdCD', chris='iP95p4xoKVk53GoZ742B', liam='TX3LPaxmHKxFdv7VOQHJ', sarah='EXAVITQu4vr4xnSDxMaL', laura='FGY2WhTYpPnrIDTdsKH5', jessica='cgSgspJ2msm6clMCkdW9')
W = ['[laughing hard] Hahahaha! Ahahaha, haha! [laughs] Hahaha!', '[bursts out laughing] Ahahahaha! [laughing] Hahaha, hahaha!']
def go(q): i, (n, v) = q; say(v, f'{H}/audio/l_{n}.wav', W[i % 2], model='eleven_v3', stability=0.0, style=0, speed=1.0); print(n, 'ok')
with ThreadPoolExecutor(2) as p: list(p.map(go, [q for q in enumerate(V.items()) if len(sys.argv) < 2 or q[1][0] in sys.argv[1:]]))
