"""qc.py <final.mp4> <timings.json> <contact sheet.jpg>   Automatic checks. A person still has to watch the video and look at the sheet."""
import difflib, glob, json, os, re, subprocess as sp, sys, tempfile, soundfile as sf, sherpa_onnx
f, tj, sheet = sys.argv[1:4]; T = json.load(open(tj)); bad = 0
def say(ok, m):
    global bad; bad += not ok; print('PASS' if ok else 'FAIL', m)
ff = lambda *a: sp.run(['ffmpeg', '-hide_banner', '-y', *a], capture_output=True, text=True).stderr
P = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', f], capture_output=True, text=True).stdout)['streams']; v = next(s for s in P if s['codec_type'] == 'video'); a = next(s for s in P if s['codec_type'] == 'audio')
say((v['width'], v['height'], v['r_frame_rate']) == (1920, 1080, '30/1'), f"{v['width']}x{v['height']} at {v['r_frame_rate']}"); d = float(v['duration']); say(abs(d - float(a['duration'])) < .15, f"picture {d:.2f} s, sound {float(a['duration']):.2f} s"); say(d >= T['lines'][-1]['end'], 'the last line is not cut off')
e = ff('-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'); I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); say(-15.2 <= I <= -12.8, f'loudness {I} LUFS'); say(pk <= -.8, f'true peak {pk} dBFS')
e = ff('-i', f, '-an', '-vf', 'blackdetect=d=1:pix_th=.04,freezedetect=n=-60dB:d=1.5', '-f', 'null', '-'); b = re.findall(r'black_start:([\d.]+)', e); z = re.findall(r'freeze_start: ([\d.]+)', e); say(not b, f'black longer than 1 s: {b or "none"}'); say(not z, f'frozen picture longer than 1.5 s: {z or "none"}')
m = [x for x in glob.glob(os.path.dirname(os.path.realpath(__file__)) + '/../../animation-skills/kit/models/sherpa-onnx-nemo-parakeet*') if os.path.isdir(x)][0]; rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=m + '/encoder.int8.onnx', decoder=m + '/decoder.int8.onnx', joiner=m + '/joiner.int8.onnx', tokens=m + '/tokens.txt', model_type='nemo_transducer')
norm = lambda s: re.sub(r"[^a-z0-9' ]", ' ', s.lower()).split()
with tempfile.TemporaryDirectory() as td:
    ff('-i', f, '-ar', '16000', '-ac', '1', td + '/a.wav'); x, sr = sf.read(td + '/a.wav', dtype='float32')
    for l in T['lines']:
        s = rec.create_stream(); s.accept_waveform(sr, x[max(0, int((l['start'] - .25) * sr)):int((l['end'] + .3) * sr)]); rec.decode_stream(s); h = s.result.text; q = difflib.SequenceMatcher(None, norm(l['text']), norm(h)).ratio(); say(q >= .8, f"{l['id']} heard: {h}")
ff('-i', f, '-vf', f'fps=24/{d:.3f},scale=480:-1,tile=4x6', '-frames:v', '1', sheet); print('contact sheet:', sheet); print('ALL PASS' if not bad else f'{bad} FAILED'); sys.exit(bool(bad))
