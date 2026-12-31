#!/usr/bin/env python3
"""Add cards to docs/cards.json, or check the file.

  python3 tools/add_cards.py new.json   merge new cards, check everything, save
  python3 tools/add_cards.py            check only

new.json is a list of cards. id and added are filled in here, so leave them out.
"""
import json, re, sys, datetime, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'docs' / 'cards.json'
PREFIX = dict(astro='a', elec='e', psych='p', demon='d', myth='m', ocean='o', sound='s', myst='u',
              anc='h', belief='b', phys='y', ozh='z', ozp='v', dino='r', tech='t', ai='i', wild='w', dil='c')

def problems(cards):
    out, ids, titles = [], set(), set()
    for c in cards:
        n = c.get('id', '?')
        def bad(m): out.append(f'{n}: {m}')
        for k in ('id', 'topic', 'title', 'body', 'tip'):
            if not isinstance(c.get(k), str) or not c[k].strip(): bad(f'missing {k}')
        if out and out[-1].startswith(n + ': missing'): continue
        if n in ids: bad('id used twice')
        t = re.sub(r'\W+', ' ', c['title'].lower()).strip()
        if t in titles: bad('title used twice')
        ids.add(n); titles.add(t)
        if c['topic'] not in PREFIX: bad('unknown topic ' + c['topic'])
        if (c['topic'] == 'wild') != bool(c.get('label')): bad('wild cards need a label, other topics must not have one')
        if len(c.get('label') or '') > 24: bad('label over 24 characters')
        ch = c.get('choices')
        if (c['topic'] == 'dil') != bool(ch): bad('dilemmas need choices, other topics must not have them')
        if ch:
            if len(ch) != 2 or any(len(x) != 2 for x in ch): bad('needs exactly 2 choices, each [label, case]')
            else:
                for x in ch:
                    if len(x[0]) > 30: bad('choice label over the 30 character limit')
                    if len(x[1]) > 150: bad(f"case is {len(x[1])} characters, limit 150")
                if max(len(x[1]) for x in ch) > 1.6 * min(len(x[1]) for x in ch): bad('give both sides about the same space')
            if len(c['body']) > 215: bad('dilemma body over the 215 character limit')
        if len(c['title']) > 55: bad('title over 55 characters')
        if len(c['body']) > 265: bad(f"body is {len(c['body'])} characters, limit 265")
        if len(c['tip']) > 130: bad(f"tip is {len(c['tip'])} characters, limit 130")
        if re.search(r'<[a-zA-Z/]', json.dumps(c)): bad('contains HTML')
        links = [c['src']] if c.get('src') else []
        if c.get('added') and not links: bad('new cards need a src')
        if c.get('deep'):
            d = c['deep']; links += d['l']
            if not 3 <= len(d['s']) <= 4: bad('deep dive needs 3 or 4 sections')
            if len(d['l']) < 2: bad('deep dive needs at least 2 sources')
        for l in links:
            if len(l) != 2 or not l[1].startswith('https://'): bad('bad source link')
    return out

def main():
    cards = json.loads(P.read_text())['cards']; before = [c['id'] for c in cards]
    if len(sys.argv) > 1:
        new = json.loads(pathlib.Path(sys.argv[1]).read_text())
        today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10))).date().isoformat()
        for c in new:
            x = PREFIX.get(c.get('topic'), 'x')
            nums = [int(k['id'][len(x):]) for k in cards if re.fullmatch(x + r'\d+', k['id'])]
            c = {k: v for k, v in c.items() if k not in ('id', 'added')}
            cards.append({'id': f'{x}{max(nums, default=0) + 1}', **c, 'added': today})
    bad = [m for m in problems(cards) if len(sys.argv) > 1 or 'limit' not in m]
    old = set(before)
    bad = [m for m in bad if not (m.split(':')[0] in old and ('limit' in m or 'over 55' in m))]
    if bad: print('\n'.join(bad)); print('NOT SAVED'); sys.exit(1)
    if len(sys.argv) > 1:
        P.write_text('{"cards":[\n' + ',\n'.join(json.dumps(c, ensure_ascii=False, separators=(',', ':')) for c in cards) + '\n]}\n')
    print(f'OK: {len(cards)} cards, {len(cards) - len(before)} added')
main()
