# The narrator of the long videos: our own made-up voice (channel/voices/long-1-clean.flac, no real person), spoken with Qwen3-TTS (Apache-2.0, offline) and left alone afterwards.
# Why not voice.py any more (measured 2 Jan 2027, the owner: "it echoes too much like a radio"): Chatterbox leaves 10 dB more dirt between the tones, stretching it (rubberband), the made-up air and the lifted word ends made it hollow.
# Here: no stretching, no compressor, no made-up noise. Only the real height above 9 kHz that the 24 kHz program lacks (LavaSR v2, Apache-2.0) and a soft tone curve of 3 dB at most.
# QW=<folder with m/Base> LAVA=<pytorch_model.bin> $QW/v/bin/python narrator.py <takes> [line ids] -> audio/<id>.q<take>.wav
import sys, os, re, time, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)) + '/'; A = H + 'audio/'; SR = 48000
REF = ("Your whole school is laughing at you, and not one of them knows what it does. Every laugh makes you stronger. So strong, that the floor breaks open. You fall, and you land in a place you have never seen. An arena. That was a mistake.")
def lines():
    sc, n, out = 0, 0, []
    for l in open(H + 'film.txt'):
        l = l.strip()
        if l.startswith('## '): sc, n = int(l[3:]), 0; continue
        m = re.match(r'(@\d+ )?([A-Z]): (.+)', l)
        if m: n += 1; out.append((f'{sc:02d}_{n:02d}', m[2], re.sub(r'\s+', ' ', re.sub(r'@\d+', ' ', m[3])).strip()))
    src = open(H + 'voice.py').read(); import ast; ex = ast.literal_eval(re.search(r'^EXTRA = (\[.*?\])$', src, re.S | re.M)[1]); return out + [tuple(e) for e in ex]   # and the lines inside the finished pieces (tests/opening, tests/fight)
_v = None
def height(x, s=24000, cut=9000):   # everything below the cut stays as it was spoken; above it the missing height is added at the level it has in the model's own version
    global _v
    import torch
    if _v is None:
        from unittest.mock import MagicMock
        for m in ('encodec', 'pytorch_lightning'): sys.modules.setdefault(m, MagicMock())
        from vocos.models import VocosBackbone; from vocos.heads import ISTFTHead; from vocos.feature_extractors import MelSpectrogramFeatures
        class V(torch.nn.Module):
            def __init__(q): super().__init__(); q.feature_extractor = MelSpectrogramFeatures(sample_rate=44100, n_fft=2048, hop_length=512, n_mels=80, padding='same'); q.backbone = VocosBackbone(input_channels=80, dim=512, intermediate_dim=1536, num_layers=8); q.head = ISTFTHead(dim=512, n_fft=2048, hop_length=512, padding='same')
        _v = V(); _v.load_state_dict(torch.load(os.environ['LAVA'], map_location='cpu', weights_only=True)); _v.eval()
    y = sg.resample_poly(x, SR, s).astype(np.float32); p = np.abs(y).max() + 1e-9
    with torch.inference_mode(): z = _v.head(_v.backbone(_v.feature_extractor(torch.tensor(y / p)[None])))[0].numpy() * p
    n = min(len(y), len(z)); y, z = y[:n], z[:n]; lo = sg.butter(6, cut, 'lp', fs=SR, output='sos'); hi = sg.butter(6, cut, 'hp', fs=SR, output='sos'); mid = sg.butter(4, [5000, 8500], 'bp', fs=SR, output='sos')
    g = np.sqrt((sg.sosfiltfilt(mid, y) ** 2).mean() / ((sg.sosfiltfilt(mid, z) ** 2).mean() + 1e-12)); return sg.sosfiltfilt(lo, y) + sg.sosfiltfilt(hi, z) * min(1.5, g)
def tone(x, most=6.):   # a soft curve towards a close microphone: a little less at 300 Hz, clearer from 1.5 kHz up
    f = np.fft.rfftfreq(2048, 1 / SR); g = np.interp(np.log(np.maximum(f, 30)), np.log([30, 60, 120, 300, 800, 1600, 3000, 6000, 10000, 16000, 24000]), np.array([-20, -3, 0, -1.5, 0, 2, 4.5, 6, 6, 5, 0]) * most / 6); h = np.fft.fftshift(np.fft.irfft(10 ** (g / 20))) * np.hanning(2048); return sg.fftconvolve(x, h, 'same')
def ends(x, sr=24000):   # quiet at both ends cut, the rest untouched
    e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(480) / 480, 'same').clip(0)); on = np.where(e > .01 * e.max())[0]; a, b = max(0, on[0] - 900), min(len(x), on[-1] + 2900); x = x[a:b].copy(); x[:200] *= np.linspace(0, 1, 200); x[-1400:] *= np.linspace(1, 0, 1400); return x
if __name__ == '__main__':
    import torch; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(4); Q = os.environ['QW']; m = Qwen3TTSModel.from_pretrained(Q + '/m/Base', device_map='cpu', dtype=torch.float32, attn_implementation='sdpa'); p = m.create_voice_clone_prompt(ref_audio=H + '../../../channel/voices/long-1-clean.flac', ref_text=REF); want = sys.argv[2:]
    for take in range(int(sys.argv[1])):
        for id, who, text in lines():
            f = f'{A}{id}.q{take}.wav'
            if who != 'N' or want and id not in want and id[:2] not in want or os.path.exists(f): continue
            t = time.time(); torch.manual_seed(4 + 17 * take); w, sr = m.generate_voice_clone(text=text, language='English', voice_clone_prompt=p, max_new_tokens=int(60 + len(text) * 1.4)); x = tone(height(ends(w[0].astype(np.float32), sr), sr)); x = x / np.abs(x).max() * .8; sf.write(f, x.astype(np.float32), SR); print(id, take, f'{len(x) / SR:.2f} s, took {time.time() - t:.0f}', flush=True)
