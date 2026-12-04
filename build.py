import glob, json, re, sys, unicodedata, collections

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    s = re.sub(r'[.,!?;:"“”‘’()]', '', s)
    return re.sub(r'\s+', ' ', s).strip()

POS = {'noun', 'verb', 'adj', 'adv', 'expr', 'conj', 'prep', 'pron', 'num'}
bands = collections.OrderedDict((k, []) for k in ['B1', 'B2', 'C1', 'C2', 'N'])
seen, problems = {}, []
for path in sorted(glob.glob('src/*.txt')):
    lines = open(path, encoding='utf-8').read().split('\n')
    band = None
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        if line.startswith('#'):
            band = line.lstrip('#').strip()
            if band not in bands: problems.append(f'{path}:{n}: bad header {line!r}'); band = None
            continue
        if band is None:
            problems.append(f'{path}:{n}: line before a level header'); continue
        f = [x.strip() for x in line.split('|')]
        where = f'{path}:{n}'
        if len(f) != 6:
            problems.append(f'{where}: {len(f)} fields: {line}'); continue
        w, art, pos, en, nl, ent = f
        if art not in ('', 'de', 'het', 'de/het'): problems.append(f'{where}: article {art!r}')
        if pos not in POS: problems.append(f'{where}: pos {pos!r}')
        if pos == 'noun' and not art: problems.append(f'{where}: noun without article: {w}')
        if nl.count('[') != 1 or nl.count(']') != 1: problems.append(f'{where}: brackets: {nl}')
        if not en or not ent: problems.append(f'{where}: empty gloss/translation')
        key = norm(w).replace(' ', '_')
        if key in seen:
            problems.append(f'{where}: duplicate "{w}" (first at {seen[key]})'); continue
        seen[key] = where
        bands[band].append(line.strip())

for p in problems:
    print(p)
print({k: len(v) for k, v in bands.items()}, 'total', sum(len(v) for v in bands.values()))
if '--write' in sys.argv:
    with open('words.js', 'w', encoding='utf-8') as out:
        for k, v in bands.items():
            out.write('window.WORDS.push(%s);\n' % json.dumps([k, '\n'.join(v)], ensure_ascii=False).replace('</', '<\\/'))
    print('wrote words.js')
