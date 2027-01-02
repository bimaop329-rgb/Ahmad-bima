# pieces of the film (names in $S/jobs.txt) as one clip with the film's own sound, short black between them where the story jumps:  kit python jobclip.py <scratch> <out.mp4> ex_0 ex_1 , ...   ("+name" = follows on without black)
import sys, os, subprocess, re
S, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]; W = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../audio/film.wav'); J = {l.split()[0]: l.split() for l in open(S + '/jobs.txt')}; G = .35
run = lambda c: subprocess.run(c, check=True); cmd, vf, af, k = ['ffmpeg', '-v', 'error', '-y'], [], [], 0
for i, n in enumerate(names):
    join = n[0] == '+'; n = n.lstrip('+'); a, b = float(J[n][2]) - 10000, float(J[n][3]) - 10000; d = b - a; last = i + 1 == len(names); nj = not last and names[i + 1][0] == '+'; pad = 0 if last or nj else G
    cmd += ['-i', f'{S}/ren/{n}.mp4', '-ss', str(a), '-t', str(d), '-i', W]; vf.append(f'[{2 * i}:v]fps=30,setpts=PTS-STARTPTS,tpad=stop_duration={pad}:color=black[v{i}]'); af.append(f'[{2 * i + 1}:a]' + ('' if join else 'afade=t=in:d=0.12,') + ('anull' if nj else f'afade=t=out:st={d - .2}:d=0.2') + f',apad=pad_dur={pad}[a{i}]')
N = len(names); fc = ';'.join(vf + af) + ';' + ''.join(f'[v{i}][a{i}]' for i in range(N)) + f'concat=n={N}:v=1:a=1[v][a]'
run(cmd + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', out + '.mkv'])
I = float(re.findall(r'I:\s+(-?[\d.]+)', subprocess.run(['ffmpeg', '-hide_banner', '-i', out + '.mkv', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.mkv', '-c:v', 'copy', '-af', f'highpass=f=28,volume={-14.5 - I}dB,aresample=192000,alimiter=limit=.72:attack=4:release=60:level=disabled,aresample=48000,lowpass=f=19000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out]); os.remove(out + '.mkv'); print(out, 'was', I)
