"""Thumbnail: one giant face, four words. Makes a copy of the film with one more picture at second 100, then writes the words. thumbnail.py <work folder> (run in the top folder)"""
import sys, shutil, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D = sys.argv[1]; shutil.rmtree(D + '/film', ignore_errors=True); shutil.copytree('videos/one-bullet/film', D + '/film')
p = D + '/film/scene.js'; s = open(p).read(); i = s.index('window.CAPTION_Y = 1480')
s = s[:i] + r'''SHOTS.push({ s: 99, look: { ...DAY, thick: .0006, vig: .25, focus: 2, blur: .5 }, cam: t => [-.02, 1.15, .2, 52, .02, 1.42, -14, 0], act(t) { town.show('gang', 1.15); roll(.1, -10.2, 1.2, .1);
  gang2(t, (w, x, n) => ({ x: x * 1.0, z: -6.3, fast: 1, ...run(t, 3.6, n * 2), air: .34, face: { eyes: 'wide', mouth: w === 'boss' ? 'teeth' : 'shout', look: [0, 0], up: 1, blink: 0 }, arms: { L: [-.28, -.84, 1], R: [.28, -.84, -1] }, order: 1 }));
  cow.set([-.06, -.40, -1.32], { hem: .1, tilt: -.05, face: { eyes: 'half', mouth: 'smirk', look: [.1, 0], blink: 0 }, arms: { L: [-.2, -.43, 1], R: [.215, -.60, -1] }, hands: 'fist', prop: (c, H) => lolly(c, H.R, 1.0, .5) }, { tint: '#ffffff', order: 9 }); rolldust(t, .1, -10.2); } });
''' + s[i:]; open(p, 'w').write(s)
subprocess.run(['node', 'studio/engine/render.js', D + '/film', 'stills', '100', D + '/out'], check=True, env={**os.environ, 'FAST': '1'}, stdout=subprocess.DEVNULL)
im = Image.open(D + '/out/s_100.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS); im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.12).convert('RGBA')
F = '/root/.fonts/Poppins-Black.ttf'; F = F if os.path.exists(F) else subprocess.run(['fc-match', '-f', '%{file}', 'Poppins:weight=210'], capture_output=True, text=True).stdout
for txt, y, col in (('1 BULLET', 175, '#ffffff'), ('4 OUTLAWS', 395, '#ffd21f')):
    z = 260
    while ImageFont.truetype(F, z).getlength(txt) > 930: z -= 4
    L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L); f = ImageFont.truetype(F, z); d.text((540, y + 8), txt, font=f, anchor='mm', fill='#140e14', stroke_width=28, stroke_fill='#140e14'); d.text((540, y), txt, font=f, anchor='mm', fill=col); im.alpha_composite(L.rotate(2.5, Image.BICUBIC, center=(540, y)))
im.convert('RGB').save('videos/one-bullet/thumbnail.jpg', quality=92); print(F)
