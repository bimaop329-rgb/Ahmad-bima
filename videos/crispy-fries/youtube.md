# Upload text

**Title:** Why Your Fries Come Out Soggy (Blame a King) 🍟👑

**Description:**
Same potato. So why are the ones you order so crunchy? It might go back to a very late king in 1837. (The king story is a legend. The trick is real.)

Fry once, gently (about 150°C / 300°F). Let them cool. Fry again, hotter (about 190°C / 375°F). Hot oil burns, so kids, get an adult.

Have you ever tried frying them twice? 👇

#shorts #fries #cooking #foodfacts #history

**Tags:** crispy fries, why are my fries soggy, double fried fries, how to make crispy fries, french fries history, pommes soufflées, food facts, cooking science, animated story

**Pinned comment:** Be honest: do you like them soggy or crunchy? 🍟

# Facts checked
- Frying twice (gentle, cool, hot) makes crisp fries: NPR 2016-03-24, Popular Science.
- 1837 king and chef Collinet: a popular legend about pommes soufflées, disputed (Wikipedia "Pommes soufflées"). The script says "legend says" and "historians aren't sure".
- A raw potato is about 80% water (USDA: 79%).

# Final sound chain
`ffmpeg -i audio/mix.wav -af "volume=14.8dB,aresample=192000,alimiter=limit=.72:attack=5:release=80:level=false,lowpass=f=15000,aresample=48000,alimiter=limit=.72:attack=3:release=50:level=false" -c:a aac -b:a 256k out.m4a`
