"""Ricostruisce course.json e i dati dentro index.html.
Uso (dalla cartella principale):  python3 sorgenti/build.py
Contenuti: base.json (titoli, frasi, errori, compiti, link), s1.py / s2.py / s3.py (parole, dialoghi,
grammatica, esercizi, roleplay, domande), videos.py (video di ogni lezione),
ripassi.py (ripasso di fine modulo, uno ogni 4 lezioni)."""
import importlib.util, json, random, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
BASE = json.load(open(os.path.join(HERE, 'base.json'), encoding='utf-8'))
U = {}
for f in ('s1', 's2', 's3'): U.update(load(f).U)
V = load('videos').V
EXM = load('extra'); EX = EXM.X
LV = {'a1': 'Livello 1 · A1', 'a2': 'Livello 2 · A2', 'b1': 'Livello 3 · A2/B1'}
out, errs = [], []
for x in BASE:
    n = x['n']; u = U[n]
    vocab = [[a.strip() for a in p.split('=', 1)] for p in u['vocab'].split(' | ')]
    dlg = [l.split(': ', 1) for l in u['dlg']]
    mcq = []
    for i, q in enumerate(u['mcq']):
        s, opts = q.split(' :: ')
        o = [a.strip() for a in opts.split(' / ')]
        ci = [k for k, a in enumerate(o) if a.startswith('*')]
        if len(ci) != 1 or '___' not in s: errs.append((n, q))
        o = [a.lstrip('*') for a in o]; good = o[ci[0]]
        random.Random(n * 100 + i).shuffle(o)
        mcq.append([s, o, o.index(good)])
    v = V[n]
    out.append(dict(n=n, lv=x['lv'], lvn=LV[x['lv']], mod=x['mod'], title=x['title'], sub=x['sub'], goal=x['goal'],
        warm=u['warm'], vocab=vocab, phrases=x['phrases'], dlg=dlg, tf=[[s, bool(b)] for s, b in u['tf']],
        gt=u['gt'], gr=u['gr'], gx=u['gx'], err=x['error'], pron=x['pron'], mcq=mcq, order=u['order'],
        ra=u['ra'], rb=u['rb'], speak=u['speak'], hw=x['hw'], bc=[[('Grammar: ' + t) if t[0].islower() and '/grammar/' in l else t, l] for t, l in x['bc']], esl=x['esl'],
        vid=dict(id=v[0], t=v[1], c=v[2], d=v[3])))
    e = EX[n]; o = out[-1]
    o['now'] = e['now']; o['sfida'] = e['sfida']; o['hww'] = e['hww']; o['hw'] = e['hw']
    if e.get('rec'): o['rec'] = e['rec']
    for k in ('now', 'sfida', 'hw'):
        if not e.get(k): errs.append((n, 'manca', k))
    if n > 1 and not e.get('rec'): errs.append((n, 'manca', 'rec'))
# parole già viste in una lezione precedente (segnate come ripasso)
first = {}
for o in out:
    rv = {}
    for w, _ in o['vocab']:
        k = w.lower()
        if k in first: rv[w] = first[k]
        else: first[k] = o['n']
    if rv: o['rv'] = rv
# ripassi di fine modulo
R = load('ripassi').R
def tagged(q):
    m = re.match(r'\[(\d+)\]\s*(.*)$', q)
    if not m: errs.append(('ripasso', q)); return 0, q
    return int(m.group(1)), m.group(2)
def pick(opts, seed):
    o = [a.strip() for a in opts.split(' / ')]
    ci = [k for k, a in enumerate(o) if a.startswith('*')]
    if len(ci) != 1: errs.append(('ripasso', opts)); ci = [0]
    o = [a.lstrip('*') for a in o]; good = o[ci[0]]
    random.Random(seed).shuffle(o)
    return o, o.index(good)
rev = []
for m in sorted(R):
    r = R[m]; units = [n for n in range(4 * m - 3, 4 * m + 1)]
    ls = [o for o in out if o['n'] in units]
    mcq, fix = [], []
    for i, q in enumerate(r['mcq']):
        n, q = tagged(q); s_, opts = q.split(' :: ')
        if '___' not in s_: errs.append(('ripasso', q))
        o, c = pick(opts, 5000 + m * 100 + i); mcq.append([s_, o, c, n])
    for i, q in enumerate(r['fix']):
        n, q = tagged(q); o, c = pick(q, 7000 + m * 100 + i); fix.append([o, c, n])
    rev.append(dict(m=m, lv=ls[0]['lv'], lvn=ls[0]['lvn'], mod=ls[0]['mod'], units=units,
        mcq=mcq, fix=fix, order=r['order'], speak=[o['speak'][1] for o in ls], task=r['task']))
    if m in EXM.CHECK: rev[-1]['check'] = EXM.CHECK[m]
# parte visiva: visual.py (foto) + grammatica.py (schemi di grammatica)
VX = load('visual').VX; GR = load('grammatica').G
FOTO = {int(k): v for k, v in load('foto').FOTO.items()}
for o in out:
    vx = dict(VX.get(o['n'], {}))
    fo = FOTO.get(o['n'], {})
    if fo.get('pics'): vx['pics'] = {**fo['pics'], **vx.get('pics', {})}
    for k in ('photo', 'credit'):
        if k in fo: vx.setdefault(k, fo[k])
    for k, v in GR.get(o['n'], {}).items(): vx.setdefault(k, v)
    for w in vx.get('pics', {}):
        if w not in [a for a, b in o['vocab']]: errs.append((o['n'], 'foto senza parola', w))
    if vx: o['vx'] = vx
if errs: raise SystemExit(f'Errori negli esercizi: {errs}')
data = ('{"help":' + json.dumps(EXM.HELP, ensure_ascii=False) + ',\n"lessons":[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n],\n"reviews":[\n'
        + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in rev) + '\n]}\n')
open(os.path.join(ROOT, 'course.json'), 'w', encoding='utf-8').write(data)
p = os.path.join(ROOT, 'index.html'); h = open(p, encoding='utf-8').read()
a = '<script type="application/json" id="course-data">\n'; i = h.index(a) + len(a); j = h.index('</script>', i)
h = h[:i] + data.replace('</', '<\\/') + h[j:]
open(p, 'w', encoding='utf-8').write(h)
print(len(out), 'lezioni e', len(rev), 'ripassi aggiornati')
