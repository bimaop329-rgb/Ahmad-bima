#!/usr/bin/env python3
"""The channel's narrators. Every voice ever liked stays here, so it can always be used again.

    voices.py <name> <script.json> <out.wav>      script.json: [["line", pause after, pace], ...]   pace 1 = this voice's normal
Run with animation-skills/kit/.venv/bin/python. Kokoro comes with kit/setup.sh --voice. Supertonic 3 (MIT code, OpenRAIL-M model):
https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2, unpacked in kit/models.
"""
import json, os, subprocess, sys, numpy as np, soundfile as sf
M = os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../animation-skills/kit/models/')
# engine, voice, speed, deeper by n semitones, warm sound (ffmpeg filters)
WARM = 'highpass=f=60,bass=g={b}:f=170:w=.7,equalizer=f=1100:t=o:w=1.6:g={m},equalizer=f=6800:t=o:w=1:g=-2,acompressor=threshold=-22dB:ratio=2.6:attack=12:release=140:makeup=2'
VOICES = {
    'current': ('kokoro', 'am_fenrir', 1.14, 0, None),                     # the narrator of every Short so far. Do not change.
    'current-deeper': ('kokoro', 'am_fenrir', 1.09, 1.9, WARM.format(b=3, m=-3)),
    'storyteller': ('supertonic', 8, 1.14, 0, WARM.format(b=0, m=-1).replace('f=6800:t=o:w=1:g=-2', 'f=4200:t=o:w=1.6:g=4')),
    'confident': ('supertonic', 5, 1.07, 1.9, WARM.format(b=4, m=-3)),
    'young': ('kokoro', 'am_liam', 1.2, 0, WARM.format(b=1, m=-3)),
}
def engine(kind, voice):
    if kind == 'kokoro':
        import espeakng_loader
        from kokoro_onnx import Kokoro, EspeakConfig
        k = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin', espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path()))
        return lambda t, sp: k.create(t, voice=voice, speed=sp, lang='en-us')
    import sherpa_onnx as S
    d = M + 'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
    t = S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(num_threads=2, supertonic=S.OfflineTtsSupertonicModelConfig(
        duration_predictor=d + 'duration_predictor.int8.onnx', text_encoder=d + 'text_encoder.int8.onnx', vector_estimator=d + 'vector_estimator.int8.onnx',
        vocoder=d + 'vocoder.int8.onnx', tts_json=d + 'tts.json', unicode_indexer=d + 'unicode_indexer.bin', voice_style=d + 'voice.bin'))))
    def say(x, sp):
        q = S.GenerationConfig(); q.sid = voice; q.num_steps = 12; q.speed = sp; q.extra['lang'] = 'en'; a = t.generate(x, q); return np.array(a.samples), a.sample_rate
    return say
def narrate(name, lines, out):
    kind, voice, speed, deep, fx = VOICES[name]; say = engine(kind, voice); k = 2 ** (-deep / 12); o = []
    for text, gap, pace in lines:      # deeper: spoken faster, then played slower, so the pace stays and no effect is heard
        x, sr = say(text, speed * pace / k); x = np.asarray(x, np.float32)
        i = np.where(np.abs(x) > .006 * np.abs(x).max())[0]; x = x[max(0, i[0] - int(.03 * sr)):i[-1] + int(.07 * sr)]; n = int(.01 * sr); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
        x = x * (.09 / np.sqrt(np.mean(x ** 2))) ** .8; o += [x, np.zeros(int(gap * k * sr), np.float32)]
    x = np.concatenate(o); sf.write(out + '.raw.wav', x / np.abs(x).max() * .8, int(round(sr * k)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.raw.wav', '-af', (fx + ',' if fx else '') + 'aresample=48000', '-ac', '1', out], check=True); os.remove(out + '.raw.wav')
if __name__ == '__main__': narrate(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
