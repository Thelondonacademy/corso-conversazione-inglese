"""Ricostruisce course.json e i dati dentro index.html.
Uso (dalla cartella principale):  python3 sorgenti/build.py
Contenuti: base.json (titoli, frasi, errori, compiti, link), s1.py / s2.py / s3.py (parole, dialoghi,
grammatica, esercizi, roleplay, domande), videos.py (video di ogni lezione)."""
import importlib.util, json, random, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
BASE = json.load(open(os.path.join(HERE, 'base.json'), encoding='utf-8'))
U = {}
for f in ('s1', 's2', 's3'): U.update(load(f).U)
V = load('videos').V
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
        ra=u['ra'], rb=u['rb'], speak=u['speak'], hw=x['hw'], bc=x['bc'], esl=x['esl'],
        vid=dict(id=v[0], t=v[1], c=v[2], d=v[3])))
if errs: raise SystemExit(f'Errori negli esercizi: {errs}')
data = '[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n]\n'
open(os.path.join(ROOT, 'course.json'), 'w', encoding='utf-8').write(data)
p = os.path.join(ROOT, 'index.html'); h = open(p, encoding='utf-8').read()
a = '<script type="application/json" id="course-data">\n'; i = h.index(a) + len(a); j = h.index('</script>', i)
h = h[:i] + data.replace('</', '<\\/') + h[j:]
open(p, 'w', encoding='utf-8').write(h)
print(len(out), 'lezioni aggiornate')
