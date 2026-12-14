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
"""Compare each post's words in the original HTML with the words in the
HTML that generate.py renders from the Markdown."""
import difflib, importlib.util, os, re, sys
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(__file__))
import convert
raw, md, gen = sys.argv[1:4]
spec = importlib.util.spec_from_file_location('g', gen)
g = importlib.util.module_from_spec(spec); sys.argv = ['x']; spec.loader.exec_module(g)
page = BeautifulSoup(g.markdown_page(open(md).read(), 't'), 'html.parser')
for a in page.find_all('a'):
    if a.get_text().startswith('Image not archived: '):
        a.decompose()
# split rendered page into posts by h2
rendered = {}
cur = None
for el in page.body.children:
    if getattr(el, 'name', None) == 'h2':
        cur = el.get_text(); rendered[cur] = []
    elif cur and getattr(el, 'name', None):
        rendered[cur].append(el.get_text(' '))
def words(t):
    t = t.replace('\xa0', ' ')
    return re.findall(r'\w+|[^\w\s]', t)
bad = 0
for f in sorted(os.listdir(raw)):
    p = convert.parse(os.path.join(raw, f))
    orig = words(p['content'].get_text(' '))
    body = rendered.get(p['title'])
    if body is None:
        print('MISSING', p['title']); bad += 1; continue
    text = ' '.join(body[1:])  # skip the metadata
    new = words(text)
    sm = difflib.SequenceMatcher(None, orig, new, autojunk=False)
    diffs = [(op, ' '.join(orig[a:b])[:80], ' '.join(new[c:d])[:80])
             for op, a, b, c, d in sm.get_opcodes() if op != 'equal']
    if diffs:
        bad += 1
        print(f'== {f[:60]} ({len(diffs)} diffs)')
        for d in diffs[:6]:
            print('  ', d)
print('posts with differences:', bad)
