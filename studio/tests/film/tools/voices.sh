cd /home/user/Ahmad-bima/studio/tests/film; export CBT=/tmp/claude-0/s/738666624199/scratchpad/cbt
for p in 0 1; do nice -n 2 ../../../animation-skills/kit/.venv/bin/python voice.py $p 2 > /tmp/claude-0/s/738666624199/scratchpad/voice$p.log 2>&1 & done; wait; tail -n1 /tmp/claude-0/s/738666624199/scratchpad/voice?.log
