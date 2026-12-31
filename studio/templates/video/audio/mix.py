import json
from soundkit import *
D = json.load(open('audio/timings.json'))['duration'] + 1
m = Mix(D); m.vo('audio/vo.wav')
m.music(pad((45, 52, 57, 60), D), 0, .3)
for at, k in [(.3, 69), (1.4, 72), (2.8, 76), (4.2, 72)]:
    if at < D: m.music(piano(k), at)
m.fx(wind(D), 0, .4)
m.save('audio/mix.wav')
