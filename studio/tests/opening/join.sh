# Parts are made with: node studio/engine/render.js studio/tests/opening clip n/<first frame>.mp4 <start s> <end s>
# joins scene 1, second version: new parts n/<first frame>.mp4, and pieces of the first version (frame numbers of the old film) where nothing changed
cd /tmp/claude-0/s/738666624199/scratchpad/op; OLD=Laughed-At-scene-1.mp4
I="-i $OLD"; F=""; L=""; k=1; n=0; end=0
new() { I="$I -i n/$1.mp4"; [ $end = $1 ] || echo "GAP before $1: $end"; F="$F[$k:v]trim=end_frame=$(($2-$1)),setpts=PTS-STARTPTS[v$n];"; L="$L[v$n]"; k=$((k+1)); n=$((n+1)); end=$2; }
old() { [ $end = $1 ] || echo "GAP before $1: $end"; F="$F[0:v]trim=start_frame=$(($1-$3)):end_frame=$(($2-$3)),setpts=PTS-STARTPTS[v$n];"; L="$L[v$n]"; n=$((n+1)); end=$2; }
new 0 71; new 71 111; new 111 139; new 139 189; new 189 287; new 287 365; new 365 456; new 456 549; new 549 614; old 614 721 120; new 721 769; old 769 834 120; new 834 892; old 892 934 120; new 934 1020; new 1020 1125; old 1125 1298 120; new 1298 1346; new 1346 1481; old 1481 1520 168; new 1520 1578
mkdir -p send; ffmpeg -v error -y $I -i /home/user/Ahmad-bima/studio/tests/opening/audio/mix.wav -filter_complex "$F$L""concat=n=$n:v=1:a=0,fps=30[v]" -map "[v]" -map $k:a -c:v libx264 -preset veryfast -b:v 8M -maxrate 12M -bufsize 20M -pix_fmt yuv420p -af "volume=3dB,aresample=192000,alimiter=limit=0.84:level=false,lowpass=f=15000,aresample=48000" -c:a aac -b:a 192k -movflags +faststart send/Laughed-At-scene-1-v2.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration -of csv=p=0 send/Laughed-At-scene-1-v2.mp4; ls -la send
