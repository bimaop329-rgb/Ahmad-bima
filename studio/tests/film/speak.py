"""The voices, made on this computer (the paid voice service has no credits left). Chatterbox Turbo (Resemble AI, MIT licence) reads with feeling, in the tone of ready-made Kokoro voices (synthetic, no real person is copied).
Needs the model files in $CBT (huggingface.co/ResembleAI/chatterbox-turbo-ONNX, onnx/*.onnx + onnx_data + tokenizer.json) and kit/.venv with kokoro-onnx, onnxruntime, tokenizers.   see voice.py"""
import os, sys, numpy as np, onnxruntime as ort, soundfile as sf
CBT = os.environ['CBT']; KIT = os.path.realpath(os.path.dirname(os.path.abspath(__file__)) + '/../../../animation-skills/kit'); SR = 24000
REF = ("You know what's funny? I had a whole plan for today. Wake up early, eat something healthy, be a better person. And then, out of nowhere, everything went wrong. So, here is what really happened.")
class Talk:
    def __init__(s, threads=2):
        o = ort.SessionOptions(); o.intra_op_num_threads = threads; o.log_severity_level = 3; m = lambda n: ort.InferenceSession(f'{CBT}/{n}.onnx', o)
        from tokenizers import Tokenizer
        s.tok = Tokenizer.from_file(CBT + '/tokenizer.json'); s.emb, s.lm, s.dec, s.enc = m('embed_tokens'), m('language_model'), m('conditional_decoder'), m('speech_encoder'); s.refs = {}; s.kv = [i for i in s.lm.get_inputs() if 'past_key_values' in i.name]; s.kok = None
    def kokoro(s, voice, text, speed=1.0):
        if s.kok is None: from kokoro_onnx import Kokoro; s.kok = Kokoro(KIT + '/models/kokoro-v1.0.onnx', KIT + '/models/voices-v1.0.bin')
        v = voice if '+' not in voice else sum(s.kok.get_voice_style(a) for a in voice.split('+')) / len(voice.split('+')); a, r = s.kok.create(text, voice=v, speed=speed, lang='en-gb' if voice[0] == 'b' else 'en-us'); return a.astype(np.float32)
    def ref(s, voice, speed=1.0, shift=0):
        k = (voice, speed, shift)
        if k not in s.refs:
            if voice.endswith('.mp3'):   # the channel's own narrator (made up, see channel/voices/README.md)
                import subprocess; a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', voice, '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True, check=True).stdout, np.float32)
            else: a = s.kokoro(voice, REF, speed)
            if shift: a = np.interp(np.arange(0, len(a) - 1, 2 ** (shift / 12)), np.arange(len(a)), a).astype(np.float32)
            s.refs[k] = s.enc.run(None, {'audio_values': a[None]})
        return s.refs[k]
    def say(s, text, voice, seed=1, temp=.8, top_p=.95, top_k=1000, rep=1.2, speed=1.0, shift=0, limit=900):
        g = np.random.default_rng(seed); cond, prompt, spk, feat = s.ref(voice, speed, shift); ids = np.array([s.tok.encode(text).ids], dtype=np.int64); e = np.concatenate([cond, s.emb.run(None, {'input_ids': ids})[0]], 1)
        past = {i.name: np.zeros([1, 16, 0, 64], dtype=np.float32) for i in s.kv}; n = e.shape[1]; mask = np.ones((1, n), dtype=np.int64); pos = np.arange(n, dtype=np.int64)[None]; out = [6561]
        for i in range(limit):
            r = s.lm.run(None, dict(inputs_embeds=e, attention_mask=mask, position_ids=pos, **past)); l = r[0][0, -1].astype(np.float64); u = np.unique(out); l[u] = np.where(l[u] < 0, l[u] * rep, l[u] / rep); l /= temp
            o = np.argsort(-l)[:top_k]; p = np.exp(l[o] - l[o[0]]); p /= p.sum(); c = np.cumsum(p); k = int(np.searchsorted(c, top_p)) + 1; p = p[:k] / p[:k].sum(); t = int(o[g.choice(k, p=p)]); out.append(t)
            if t == 6562: break
            e = s.emb.run(None, {'input_ids': np.array([[t]], dtype=np.int64)})[0]; mask = np.concatenate([mask, np.ones((1, 1), dtype=np.int64)], 1); pos = pos[:, -1:] + 1; past = {q.name: v for q, v in zip(s.kv, r[1:])}
        sp = [t for t in out[1:] if t < 6561]; w = s.dec.run(None, dict(speech_tokens=np.concatenate([prompt, np.array([sp + [4299] * 3], dtype=np.int64)], 1), speaker_embeddings=spk, speaker_features=feat))[0].squeeze(); return w.astype(np.float32)
