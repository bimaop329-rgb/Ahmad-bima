#!/usr/bin/env python3
"""Turns the photo textures into flat drawn ones.python3 textures.py <assets> <out>"""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw, ImageFilter
A, O = sys.argv[1:3]; T = A + '/textures/'; os.makedirs(O, exist_ok=True); spec = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/people.json')); want = sys.argv[3:]; cat = json.load(open(A + '/catalog.json')); M = lambda k, i: next(x['material'] for x in cat[k] if x['id'] == i)
def flat(src, dst, k=7, size=1024):
    im = Image.open(T + src).convert('RGB').resize((size, size), Image.LANCZOS).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MedianFilter(7)); q = im.quantize(k, method=Image.MEDIANCUT, dither=0).convert('RGB').filter(ImageFilter.ModeFilter(9)); q.quantize(16, dither=0).save(O + '/' + dst, optimize=True)
def hair(src, dst):
    im = Image.open(T + src).convert('RGBA').resize((1024, 1024), Image.LANCZOS); a = np.asarray(im).astype('f4'); l = a[..., :3].mean(2); al = a[..., 3]; ok = al > 128; blur = np.asarray(Image.fromarray(np.where(ok, l, l[ok].mean()).astype('u1')).filter(ImageFilter.GaussianBlur(26))).astype('f4'); fine = np.asarray(Image.fromarray(l.astype('u1')).filter(ImageFilter.GaussianBlur(2.2))).astype('f4'); d = (fine - blur) / (np.std((fine - blur)[ok]) + 1e-3); tone = np.where(d > .7, 255, np.where(d > -.75, 222, np.where(d > -1.7, 160, 96))).astype('u1')
    Image.merge('LA', [Image.fromarray(tone).filter(ImageFilter.ModeFilter(5)), Image.fromarray(al.astype('u1'))]).save(O + '/' + dst)
if __name__ == '__main__':
    for n, p in spec.items():
        w = p['wear']
        if w.get('hair') and not os.path.exists(f"{O}/hair_{w['hair']}.png"): m = M('hair', w['hair']); hair(m.get('dye') or m['diffuse'], f"hair_{w['hair']}.png")
        for k, c in (('outfit', 'outfits'), ('shoes', 'shoes')):
            if w.get(k) and not os.path.exists(f'{O}/{w[k]}.png'): m = M(c, w[k]); flat(m['diffuse'], w[k] + '.png'); 
    for n, p in spec.items():
        for k, c in (('outfit', 'outfits'), ('shoes', 'shoes')):
            i = p['wear'].get(k)
            if i and M(c, i).get('normal') and not os.path.exists(f'{O}/{i}_n.jpg'): Image.open(T + M(c, i)['normal']).convert('RGB').resize((1024, 1024), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)).save(f'{O}/{i}_n.jpg', quality=88)
