# Draws the Oopsbolt logos (a bent bolt with an "oops" face).   python3 make_logo.py   -> logo-*.svg
I = '#140e14'
def bolt(metal, dark, light, mouth):
    body = 'M285 360 L715 360 L715 690 C715 790 690 850 640 900 L360 900 C310 850 285 790 285 690 Z'
    return f'''<g transform="rotate(-9 500 520)" stroke-linejoin="round" stroke-linecap="round">
<g id="s"><path d="{body}"/><path d="M165 205 L255 130 L745 130 L835 205 L835 330 L755 390 L245 390 L165 330 Z"/></g></g>''', f'''
<g transform="rotate(-9 500 520)" stroke="{I}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
<clipPath id="c"><path d="{body}"/></clipPath>
<path d="{body}" fill="{metal}"/>
<g clip-path="url(#c)"><path d="M640 350 H730 V920 H590 C640 830 645 760 640 690 Z" fill="{dark}" stroke="none"/><path d="M270 745 Q500 825 730 745 M290 825 Q500 900 710 825" fill="none" stroke-width="20"/></g>
<path d="{body}" fill="none"/>
<path d="M165 205 L255 130 L745 130 L835 205 L835 330 L755 390 L245 390 L165 330 Z" fill="{metal}"/>
<path d="M680 142 L738 142 L823 212 L823 323 L750 378 L680 378 Z" fill="{dark}" stroke="none"/><path d="M210 232 L270 178 L310 178" fill="none" stroke="{light}" stroke-width="26"/>
<path d="M345 135 V385 M675 135 V385" fill="none" stroke-width="18"/>
<path d="M510 135 L482 195 L530 235 L497 295" fill="none" stroke-width="16"/>
<circle cx="398" cy="515" r="98" fill="#fff"/><circle cx="606" cy="515" r="98" fill="#fff"/><g stroke="none" fill="{I}"><circle cx="424" cy="538" r="41"/><circle cx="580" cy="538" r="41"/></g><g stroke="none" fill="#fff"><circle cx="438" cy="523" r="14"/><circle cx="594" cy="523" r="14"/></g>
{mouth}</g>'''
TEETH = f'<rect x="408" y="640" width="188" height="76" rx="26" fill="#fff" stroke-width="18"/><path d="M455 645 V711 M502 645 V711 M549 645 V711 M413 678 H591" stroke-width="10" fill="none"/>'
OO = '<ellipse cx="502" cy="672" rx="42" ry="48" fill="#8d1f2c" stroke-width="18"/>'
def logo(n, bg, ray, colors, mouth):
    a, b = bolt(*colors, mouth); import math
    rays = ''.join(f'<path d="M500 500 L{500 + 900 * math.cos(t):.0f} {500 + 900 * math.sin(t):.0f} L{500 + 900 * math.cos(t + .262):.0f} {500 + 900 * math.sin(t + .262):.0f} Z"/>' for t in [i * math.tau / 12 for i in range(12)])
    open(f'logo-{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><rect width="1000" height="1000" fill="{bg}"/><g fill="{ray}">{rays}</g><g fill="#fff" stroke="#fff" stroke-width="74">{a}</g>{b}</svg>')
logo('a', '#1389d8', '#2a9be6', ('#ffd21f', '#f0a30f', '#fff3b0'), TEETH)
logo('b', '#ff5a2c', '#ff7040', ('#d5deea', '#9fb0c6', '#ffffff'), OO)
