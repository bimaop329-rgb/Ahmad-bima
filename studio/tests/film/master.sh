# master.sh <out.m4a> : audio/film.wav (half level) -> loud and even: about -15.5 LUFS, peaks at -1.5 dB. No low-pass at 15 kHz (D: the voice got dull)
cd "$(dirname "$0")"; I=$(ffmpeg -hide_banner -i audio/film.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -oE "\-?[0-9.]+"); G=$(python3 -c "print(round(-12.1-($I),2))"); echo "was $I LUFS, gain $G dB"
ffmpeg -v error -y -i audio/film.wav -af "highpass=f=28,volume=${G}dB,acompressor=threshold=-14dB:ratio=2:attack=12:release=180:knee=6,aresample=192000,alimiter=limit=0.72:attack=4:release=60:level=disabled,aresample=48000,lowpass=f=19000" -c:a aac -b:a 256k "$1"
ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -4
