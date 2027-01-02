# the fight as one clip (scenes 13, 14 and 16) with the film's own sound, loud and clear. Pieces ft_* in $S/ren, times in $S/ftcut.json
S=/tmp/claude-0/s/738666624199/scratchpad; cd $S; W=/home/user/Ahmad-bima/studio/tests/film/audio/film.wav; rm -f fc.txt
N=$(python3 -c "import json; print(json.load(open('ftcut.json'))['n'])"); for ((i=0;i<N;i++)); do n=$(printf ft_%02d $i); [ -f ren/$n.mp4 ] || { echo "missing $n"; exit 1; }; echo "file '$S/ren/$n.mp4'" >> fc.txt; done
read A LA B LB <<< $(python3 -c "import json; d=json.load(open('ftcut.json')); a,b=d['a'],d['b']; print(a[0], round(a[1]-a[0],4), b[0], round(b[1]-b[0],4))")
ffmpeg -v error -y -f concat -safe 0 -i fc.txt -an -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 fc_v.mp4
ffmpeg -v error -y -ss $A -t $LA -i $W -ss $B -t $LB -i $W -filter_complex "[0:a]afade=t=in:d=0.1,afade=t=out:st=$(python3 -c "print($LA-.3)"):d=0.29[a];[1:a]afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print($LB-.6)"):d=0.59[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[o]" fc_a.wav
I=$(ffmpeg -hide_banner -i fc_a.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -oE "\-?[0-9.]+"); G=$(python3 -c "print(round(-11.4-($I),2))")
ffmpeg -v error -y -i fc_v.mp4 -i fc_a.wav -af "highpass=f=28,volume=${G}dB,acompressor=threshold=-14dB:ratio=2:attack=12:release=180:knee=6,aresample=192000,alimiter=limit=0.72:attack=4:release=60:level=disabled,aresample=48000,lowpass=f=19000" -c:v copy -c:a aac -b:a 256k -movflags +faststart laughed-at-fight.mp4
ffprobe -v error -show_entries stream=codec_type,duration:format=size -of csv laughed-at-fight.mp4; ffmpeg -hide_banner -i laughed-at-fight.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
