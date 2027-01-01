# Voices of the opening scene (ElevenLabs ready-made voices; Liam stands in for the narrator, the owner has not chosen one). python voice.py [line ...] -> audio/<line>t.wav (silence cut off), then word times with kit/words.py
import sys, os, subprocess; from concurrent.futures import ThreadPoolExecutor; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H + '/../../engine'); from eleven import say
LIAM, BRIAN, WILL = 'TX3LPaxmHKxFdv7VOQHJ', 'nPczCjzI2devNBz1zQrb', 'bIHbv24MWmeRgasZH58o'; A = H + '/audio/'; os.makedirs(A, exist_ok=True)
ALL = dict(will=WILL, charlie='IKne3meq5aSn9XLyUdCD', chris='iP95p4xoKVk53GoZ742B', liam=LIAM, sarah='EXAVITQu4vr4xnSDxMaL', laura='FGY2WhTYpPnrIDTdsKH5', jessica='cgSgspJ2msm6clMCkdW9', brian=BRIAN)
L = [('n1', LIAM, 'Your whole school is laughing at you.', dict(stability=.42, style=.3, speed=1.06, after='But every laugh makes you stronger.')),
     ('n2', LIAM, 'But every laugh makes you stronger. So strong... the floor breaks open.', dict(stability=.42, style=.3, speed=1.08, before='Your whole school is laughing at you.')),
     ('n3', LIAM, 'And then... there is nothing.', dict(stability=.5, style=.25, speed=.96, before='The floor breaks open.')),
     ('h1', BRIAN, 'Ladies and gentlemen... we have a challenger!', dict(stability=.25, style=.7, speed=1.06)),
     ('h2', BRIAN, 'Choose... your fighter!', dict(stability=.25, style=.7, speed=1.0, before='Ladies and gentlemen... we have a challenger!')),
     ('h3', BRIAN, 'Boulder! Viper! Mammoth! Spark! Hammer!', dict(stability=.28, style=.7, speed=1.02, before='Choose your fighter!')),
     ('n4', LIAM, 'Five of them want to break you. The last one... is asleep.', dict(stability=.42, style=.35, speed=1.08)),
     ('t1', WILL, 'I choose... Grave.', dict(stability=.45, style=.35, speed=1.0, before='Hm. The one who is asleep.')),
     ('n5', LIAM, 'Wrong one.', dict(stability=.5, style=.3, speed=.95, before='You say: I choose Grave.')),
     ('h4', BRIAN, 'Nobody... ever chooses Grave.', dict(stability=.45, style=.5, speed=.92, before='He whispers, and his voice shakes:')),
     ('n6', LIAM, 'The only man in here... who never laughs.', dict(stability=.5, style=.3, speed=1.0, before='He chose the wrong one.')),
     ('n7', LIAM, 'And you... need people to laugh.', dict(stability=.5, style=.35, speed=1.0, before='The only man in here who never laughs.'))]
# the hall: every voice shouts the name alone, cheers and gasps; sound.py makes thousands of them
for n, v in ALL.items(): L += [('s_' + n, v, '[shouting] GRAVE! GRAVE! GRAVE!', dict(model='eleven_v3', stability=0.0, style=0, speed=1.0)), ('w_' + n, v, '[cheering loudly, shouting] Woooooo! Yeaaaaah! Woooohoooo! Yeaaaah!', dict(model='eleven_v3', stability=0.0, style=0, speed=1.0))]
def go(q):
    n, v, t, o = q; say(v, f'{A}{n}.wav', t, **o); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{A}{n}.wav', '-af', 'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse', f'{A}{n}t.wav'], check=True)
if __name__ == '__main__':
    with ThreadPoolExecutor(2) as p: list(p.map(go, [q for q in L if (q[0] in sys.argv[1:] or (q[0][:2] in sys.argv[1:]))]))
