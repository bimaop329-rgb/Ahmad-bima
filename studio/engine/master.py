"""master.py <silent video> <mix.wav> <final.mp4>   Final sound level and export (about -14 LUFS, safe peaks after AAC)."""
import re, subprocess as sp, sys
v, a, o = sys.argv[1:4]; run = lambda c: sp.run(c, capture_output=True, text=True, check=True).stderr
lufs = lambda f, af='': float(re.findall(r'I:\s+(-?[\d.]+) LUFS', run(['ffmpeg', '-hide_banner', '-i', f, '-vn', '-af', af + 'ebur128', '-f', 'null', '-']))[-1])
chain = lambda g: f'volume={g:.2f}dB,aresample=192000,alimiter=limit=.72:attack=5:release=80:level=false,lowpass=f=19000,aresample=48000,alimiter=limit=.72:attack=3:release=50:level=false'
g = -14 - lufs(a)
for _ in range(3): g += min(3, -14 - lufs(a, chain(g) + ','))   # the limiter takes some level away, so close in on it
run(['ffmpeg', '-hide_banner', '-y', '-i', v, '-i', a, '-af', chain(g), '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', o]); print(f'gain {g:.1f} dB')
