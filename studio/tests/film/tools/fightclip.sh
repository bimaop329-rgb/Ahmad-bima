# the fight as one clip with the film's own sound, loud and clear
S=/tmp/claude-0/s/738666624199/scratchpad; cd $S; W=/home/user/Ahmad-bima/studio/tests/film/audio/film.wav; rm -f fc.txt
for n in fr_00 fr_01 fq_02 fq_03 fq_04 fr_05 fq_06 fq_07 fq_08 fr_09 fq_10 fr_11a fs_11b fq_12 fq_13 fr_14a fs_14b fq_15 fq_16 fq_17; do [ -f ren/$n.mp4 ] || { echo "missing $n"; exit 1; }; echo "file '$S/ren/$n.mp4'" >> fc.txt; done
ffmpeg -v error -y -f concat -safe 0 -i fc.txt -an -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 fc_v.mp4
ffmpeg -v error -y -ss 529.33333 -t 80.73333 -i $W -ss 673.4 -t 21.5 -i $W -filter_complex "[0:a]afade=t=in:d=0.1,afade=t=out:st=80.45:d=0.28[a];[1:a]afade=t=in:d=0.15,afade=t=out:st=20.9:d=0.6[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[o]" fc_a.wav
I=$(ffmpeg -hide_banner -i fc_a.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -oE "\-?[0-9.]+"); G=$(python3 -c "print(round(-11.4-($I),2))")
ffmpeg -v error -y -i fc_v.mp4 -i fc_a.wav -af "highpass=f=28,volume=${G}dB,acompressor=threshold=-14dB:ratio=2:attack=12:release=180:knee=6,aresample=192000,alimiter=limit=0.72:attack=4:release=60:level=disabled,aresample=48000,lowpass=f=19000" -c:v copy -c:a aac -b:a 256k -movflags +faststart laughed-at-fight.mp4
ffprobe -v error -show_entries stream=codec_type,duration:format=size -of csv laughed-at-fight.mp4; ffmpeg -hide_banner -i laughed-at-fight.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
