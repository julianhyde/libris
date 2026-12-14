#!/usr/bin/env python3
#
# Copyright 2017-2026 Julian Hyde
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
import importlib.util, os, re, sys
from collections import Counter
from bs4 import BeautifulSoup, Tag
sys.path.insert(0, os.path.dirname(__file__))
import convert
raw, md, gen = sys.argv[1:4]
spec = importlib.util.spec_from_file_location('g', gen)
g = importlib.util.module_from_spec(spec); sys.argv = ['x']; spec.loader.exec_module(g)
page = BeautifulSoup(g.markdown_page(open(md).read(), 't'), 'html.parser')
posts, cur = {}, None
for el in page.body.children:
    if getattr(el, 'name', None) == 'h2':
        cur = el.get_text(); posts[cur] = []
    elif cur and isinstance(el, Tag):
        posts[cur].append(el)
def has_text(t):
    return bool(t.get_text().strip())
def count_orig(c):
    k = Counter()
    for t in c.find_all(True):
        if not has_text(t) and t.name not in ('img', 'br'):
            continue
        n = t.name
        if n in ('b', 'strong') and not t.find_parent(['b', 'strong']):
            k['bold'] += 1
        elif n in ('i', 'em') and not t.find_parent(['i', 'em']):
            k['ital'] += 1
        elif n == 'a' and t.get('href'):
            k['link'] += 1
        elif n == 'img' and t.get('src'):
            k['img'] += 1
        elif n == 'li':
            k['li'] += 1
        elif n in ('sub', 'sup'):
            k[n] += 1
        elif n in ('strike', 's', 'del'):
            k['del'] += 1
    return k
def count_new(els):
    k = Counter()
    for e in els:
        for t in [e] + e.find_all(True):
            n = t.name
            if n == 'strong' and not t.find_parent('strong'):
                k['bold'] += 1
            elif n == 'em' and not t.find_parent('em'):
                k['ital'] += 1
            elif n == 'img' or (n == 'a' and t.get_text().startswith(
                    'Image not archived: ')):
                k['img'] += 1
            elif n == 'a':
                k['link'] += 1
            elif n == 'li':
                k['li'] += 1
            elif n in ('sub', 'sup', 'del'):
                k[n] += 1
    return k
bad = 0
for f in sorted(os.listdir(raw)):
    p = convert.parse(os.path.join(raw, f))
    a = count_orig(p['content']); b = count_new(posts[p['title']][1:])
    diff = {k: (a[k], b[k]) for k in set(a) | set(b) if a[k] != b[k]}
    if diff:
        bad += 1; print(f[:55], diff)
print('posts with structural differences:', bad)

# Detail: formatted texts in the original that are not formatted in the
# rendered post.
def norm(t):
    return re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()
for f in sorted(os.listdir(raw)):
    p = convert.parse(os.path.join(raw, f))
    els = posts[p['title']][1:]
    for kind, onames, nname in [('bold', ['b', 'strong'], 'strong'), ('ital', ['i', 'em'], 'em'), ('link', ['a'], 'a')]:
        have = ' | '.join(norm(t.get_text()) for e in els for t in [e] + e.find_all(nname) if t.name == nname)
        for t in p['content'].find_all(onames):
            x = norm(t.get_text())
            if x and x not in have and not t.find_parent('pre') and not any(convert.is_mono(a) for a in t.parents if isinstance(a, Tag)) and not any(convert.is_mono(a) for a in t.find_all(True)):
                print('LOST', kind, f[:40], repr(x[:80]))
