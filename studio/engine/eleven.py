#!/usr/bin/env python3
"""ElevenLabs voices (D-028). The key is never in a file: it is saved in the cloud environment as a network secret for api.elevenlabs.io (header xi-api-key)
and the proxy puts it into the request. The key works since 1 Jan 2027 (speech only: it lacks voices_read, so 'voices' fails; at most 2 requests at once). Ready-made voices tried: Liam TX3LPaxmHKxFdv7VOQHJ, Will bIHbv24MWmeRgasZH58o, Charlie IKne3meq5aSn9XLyUdCD, Chris iP95p4xoKVk53GoZ742B, Brian nPczCjzI2devNBz1zQrb.
  eleven.py voices                                  the voices this account can use, with a link to a free sample
  eleven.py say VOICE_ID out.wav "the words"        one line, 48 kHz mono      [--model eleven_multilingual_v2] [--stability .4] [--style .35] [--speed 1.05]
  eleven.py count 05_SCRIPTS/<name>/script.txt      how many characters the script costs"""
import argparse, json, re, subprocess, sys, urllib.request, urllib.error
API = 'https://api.elevenlabs.io'
def call(path, body=None):
    q = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None, headers={'xi-api-key': 'set-by-proxy', 'content-type': 'application/json'})
    try: return urllib.request.urlopen(q, timeout=90).read()
    except urllib.error.HTTPError as e: sys.exit(f'ElevenLabs answered {e.code}: {e.read()[:400].decode(errors="replace")}')
def say(voice, out, text, model='eleven_multilingual_v2', stability=.4, style=.35, speed=1.05, before='', after=''):
    b = {'text': text, 'model_id': model, 'voice_settings': {'stability': stability, 'similarity_boost': .8, 'style': style, 'use_speaker_boost': True, 'speed': speed}}
    if before: b['previous_text'] = before
    if after: b['next_text'] = after     # the line knows what comes before and after it, so the tone runs on
    mp3 = call(f'/v1/text-to-speech/{voice}?output_format=mp3_44100_128', b); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '-', '-ar', '48000', '-ac', '1', out], input=mp3, check=True)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('what', choices=['voices', 'say', 'count']); p.add_argument('rest', nargs='*'); p.add_argument('--model', default='eleven_multilingual_v2')
    for n, d in (('stability', .4), ('style', .35), ('speed', 1.05)): p.add_argument('--' + n, type=float, default=d)
    a = p.parse_args()
    if a.what == 'voices':
        for v in json.loads(call('/v1/voices'))['voices']: print(v['voice_id'], v['name'], {k: x for k, x in (v.get('labels') or {}).items()}, v.get('preview_url'))
    elif a.what == 'say': say(a.rest[0], a.rest[1], a.rest[2], a.model, a.stability, a.style, a.speed)
    else: n = sum(len(m[1]) + 1 for l in open(a.rest[0]) if (m := re.match(r'[NYMKCA]: *(.+)', l))); print(n, 'characters, about', n, 'credits for one full take with the best model')
