# fin3.sh <folder with the parts> <output>: joins the parts of scene 1 in time order, adds the sound
D=$1; O=$2; cd $(dirname $0); ls $D/*.mp4 | xargs -n1 basename | sort -n | sed "s|^|file '$D/|; s|$|'|" > $D/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -i /home/user/Ahmad-bima/studio/tests/opening/audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 8M -maxrate 12M -bufsize 20M -pix_fmt yuv420p -r 30 -af "volume=3dB,aresample=192000,alimiter=limit=0.84:level=false,lowpass=f=15000,aresample=48000" -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv=p=0 $O; ls -la $O
