#!/usr/bin/env python3
"""The tracker of both chats. Data: system/board.json. Commands are explained in system/PIPELINE.md.
  status | new short <name> "Title" | new long VID_001 <name> "Title" | approve <id> <gate> "the owner's own words"
  move <id> <step> ["what is next"] | wait <id> ["what for"] | hold <id> ["why"] | work <id> ["what is next"] | dashboard [out.html] | check"""
import base64, datetime, glob, html, json, os, re, shutil, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); F = 'system/board.json'; B = json.load(open(F, encoding='utf8')); ST, GA = B['stages'], B['gates']; A = sys.argv[1:] or ['status']; today = datetime.date.today().isoformat()
STATE = {'working': 'being made', 'waiting': 'waits for you', 'on_hold': 'on hold', 'done': 'finished'}
def stop(m): print(m); sys.exit(1)
def save(): open(F, 'w', encoding='utf8').write(dump(B) + '\n')
def dump(b):
    j = lambda x: json.dumps(x, ensure_ascii=False); g = ',\n'.join(f'  {j(k)}: {j(v)}' for k, v in b['gates'].items())
    def one(p): q = {k: v for k, v in p.items() if k != 'approvals'}; return '  ' + j(q)[:-1] + ',\n   "approvals": ' + j(p['approvals']) + '}'
    return '{\n "stages": ' + j(b['stages']) + ',\n "gates": {\n' + g + '\n },\n "productions": [\n' + ',\n'.join(one(p) for p in b['productions']) + '\n ]\n}'
def get(i): return next((p for p in B['productions'] if p['id'] == i), None) or stop(f'no video called {i}. There are: ' + ', '.join(p['id'] for p in B['productions']))
def need(p, upto): return [g for g in GA[p['format']] if ST.index(g) < ST.index(upto) and g not in p['approvals']]       # gates that must be open before this step
def status():
    for s in ('waiting', 'working', 'on_hold', 'done'):
        L = [p for p in B['productions'] if p['state'] == s]
        if L: print(f'\n{STATE[s].upper()}')
        for p in L: print(f"  {p['id']:<16} {p['format']:<5} step {ST.index(p['stage']) + 1:>2}/12 {p['stage']:<10} {p['title'][:60]}\n{'':<19}next: {p['next']}")
def new(fmt, *a):
    if fmt == 'short':
        if len(a) != 2 or not re.fullmatch(r'[a-z0-9-]+', a[0]): stop('use: new short short-name "Title"')
        i, t = a; d = f'videos/{i}'
        if os.path.exists(d) or any(p['id'] == i for p in B['productions']): stop(f'{i} exists already')
        shutil.copytree('system/templates/short', d)
    elif fmt == 'long':
        if len(a) != 3: stop('use: new long VID_001 short-name "Title"')
        v, i, t = a; d = f'videos/{v}_{i}'
        if any(p['id'] == i for p in B['productions']): stop(f'{i} exists already')
        subprocess.run(['studio/new_video.sh', v, i], check=True)
    else: stop('short or long?')
    for n in ('handover.md', 'review.md'): open(f'{d}/{n}', 'w', encoding='utf8').write(open(f'system/templates/{n}', encoding='utf8').read().replace('TITLE', t, 1).replace('DATE', today))
    for r, _, n in os.walk(d):
        for f in n:
            if f in ('scene.js', 'post.md'): q = open(f'{r}/{f}', encoding='utf8').read(); open(f'{r}/{f}', 'w', encoding='utf8').write(q.replace('TITLE', t, 1))
    B['productions'].insert(0, {'id': i, 'format': fmt, 'title': t, 'folder': d, 'stage': 'idea', 'state': 'working', 'next': 'the idea', 'approvals': {}}); save(); print('made', d)
def check():
    E = []; seen = set()
    for p in B['productions']:
        n = p['id']; E += [f'{n}: twice on the board'] * (n in seen); seen.add(n)
        if p['stage'] not in ST: E.append(f"{n}: unknown step {p['stage']}"); continue
        if p['state'] not in STATE: E.append(f"{n}: unknown state {p['state']}")
        if not os.path.isdir(p['folder']): E.append(f"{n}: folder missing: {p['folder']}")
        E += [f'{n}: unknown gate {g}' for g in p['approvals'] if g not in GA[p['format']]] + [f'{n}: approval of {g} without words' for g, w in p['approvals'].items() if not (len(w) == 2 and w[0].strip())]
        if p['state'] in ('working', 'waiting') and need(p, p['stage']): E.append(f"{n}: is at {p['stage']} without the owner's yes for {', '.join(need(p, p['stage']))}")
    ag = glob.glob('.claude/agents/*.md'); docs = glob.glob('system/*.md') + ag + ['CLAUDE.md']
    for f in ag:
        s = open(f, encoding='utf8').read(); m = re.match(r'---\nname: (\S+)\ndescription: .+\ntools: .+\n---\n', s)
        if not m or m[1] != os.path.basename(f)[:-3]: E.append(f'{f}: the head of the file is wrong')
    if len(ag) != 9: E.append(f'{len(ag)} agents, there should be 9')
    for d in docs:
        for p in re.findall(r'`((?:studio|system|channel|videos|animation-skills|\.claude)/[\w./-]+)`', open(d, encoding='utf8').read()):
            if not os.path.exists(p): E.append(f'{d}: points to a missing file: {p}')
    ru = open('system/RULES.md', encoding='utf8').read(); ids = re.findall(r'^- ([ASLT]\d+)\.', ru, re.M); E += [f'RULES.md: {i} is there twice' for i in {i for i in ids if ids.count(i) > 1}]
    for d in docs: E += [f'{d}: rule {x} does not exist' for x in set(re.findall(r'\b([ASLT]\d{1,2})\b', open(d, encoding='utf8').read())) - set(ids)]
    print('\n'.join(E) or f'OK: {len(B["productions"])} videos, {len(ag)} agents, {len(ids)} rules, {len(docs)} documents'); sys.exit(bool(E))
def dashboard(out='system/dashboard.html'):
    e = html.escape; op = open('system/OPEN.md', encoding='utf8').read(); Q = re.findall(r'^\| (O-\d+) \| (.+?) \| (.+?) \|$', op, re.M); LE = re.findall(r'^\| (\d+ \w+) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$', open('system/LESSONS.md', encoding='utf8').read(), re.M)[-6:][::-1]; b = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'`(.+?)`', r'\1', e(s)))
    def card(p): k = ST.index(p['stage']); done = p['state'] == 'done'; G = GA[p['format']]; seg = ''.join(f'<i class="{"on" if j < k or done else "now" if j == k else ""}{" gate" if s in G else ""}" title="{s}"></i>' for j, s in enumerate(ST)); return f'<article class="{p["state"]}"><p class="k"><span>{"Short" if p["format"] == "short" else "Long video"}</span><em>{STATE[p["state"]]}</em></p><h3>{e(p["title"])}</h3><div class="bar" role="img" aria-label="step {k + 1} of 12, {p["stage"]}">{seg}</div><p class="s">{"All 12 steps" if done else f"Step {k + 1} of 12: {p["stage"]}"}</p><p>{e(p["next"])}</p></article>'
    sec = lambda t, s: (f'<section><h2>{t}</h2><div class="g">' + ''.join(card(p) for p in B['productions'] if p['state'] == s) + '</div></section>') if any(p['state'] == s for p in B['productions']) else ''
    page = open('system/templates/dashboard.html', encoding='utf8').read().replace('{{DATE}}', today).replace('{{BANNER}}', 'data:image/jpeg;base64,' + base64.b64encode(open('system/templates/banner-strip.jpg', 'rb').read()).decode()).replace('{{VIDEOS}}', sec('Waits for you', 'waiting') + sec('Being made', 'working') + sec('On hold', 'on_hold') + sec('Finished', 'done'))
    page = page.replace('{{QUESTIONS}}', ''.join(f'<li><p>{b(q)}</p><small>Until you answer: {b(u)}</small></li>' for _, q, u in Q)).replace('{{LESSONS}}', ''.join(f'<li><p>{b(w)}</p><small>{b(v)}. Now: {b(x)}</small></li>' for _, v, w, x, _ in LE)); open(out, 'w', encoding='utf8').write(page); print('wrote', out)
c, a = A[0], A[1:]
if c == 'status': status()
elif c == 'new': new(*a) if a else stop('short or long?')
elif c == 'approve':
    if len(a) != 3 or not a[2].strip(): stop('use: approve <id> <gate> "the owner\'s own words"')
    p = get(a[0]); a[1] in GA[p['format']] or stop('gates: ' + ', '.join(GA[p['format']])); p['approvals'][a[1]] = [a[2], today]; save(); print(f'{a[0]}: {a[1]} approved')
elif c == 'move':
    if len(a) < 2 or a[1] not in ST: stop('steps: ' + ', '.join(ST))
    p = get(a[0]); m = need(p, a[1])
    if m: stop('STOP. First the owner\'s yes for: ' + '; '.join(f"{g} ({GA[p['format']][g]})" for g in m))
    p['stage'] = a[1]; p['state'] = 'working'; p['next'] = a[2] if len(a) > 2 else p['next']; save(); print(f'{a[0]} is at {a[1]}')
elif c in ('wait', 'hold', 'work'):
    a or stop(f'use: {c} <id> ["text"]'); p = get(a[0]); p['state'] = {'wait': 'waiting', 'hold': 'on_hold', 'work': 'working'}[c]; p['next'] = a[1] if len(a) > 1 else p['next']; save(); print(f"{a[0]}: {STATE[p['state']]}")
elif c == 'dashboard': dashboard(*a)
elif c == 'check': check()
else: stop(__doc__)
