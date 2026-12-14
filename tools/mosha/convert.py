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
"""Convert archived sqlblog.com pages of Mosha Pasumansky's blog to one
Markdown file.

Usage: convert.py [--fix] RAW_DIR IMAGE_DIR OUT_MD

This converter lives only on the 'mosha' branch; main has its output,
src/pasumansky2009mdx.md and src/pasumansky2009mdx.orig.md.

RAW_DIR holds one archived page per post, named YYYY_MM_DD_slug.aspx.
To fetch them, list the post URLs with the Wayback Machine's CDX API,
  https://web.archive.org/cdx/search/cdx?url=sqlblog.com/blogs/mosha/archive/*
take one URL per slug (118 posts, Nov 2004 to Dec 2009), and download
each raw snapshot from
  https://web.archive.org/web/<timestamp>id_/<url>
The 2004-2006 posts were first published at sqljunkies.com/WebLog/mosha;
SQLJUNKIES below maps those old URLs to posts.

IMAGE_DIR, src/pasumansky2009mdx, holds the posts' images, each named
as the last part of its URL, from
  https://web.archive.org/web/2010id_/<url>
or, if that is not an image, from a capture that the CDX API lists.
The Markdown refers to an image there as pasumansky2009mdx/<name>; an
image that is not there, because the Wayback Machine did not archive
it, becomes a link to its URL.

Without --fix, the output is faithful to the pages, mistakes and all
(pasumansky2009mdx.orig.md). With --fix, apply_fixes corrects mistakes
in the original (pasumansky2009mdx.md).

Needs beautifulsoup4 and html5lib. To check the output against the
pages, run fidelity.py (words) and structure.py (bold, italics, links,
lists), each with RAW_DIR, the Markdown file and generate.py.
"""
import os
import re
import sys
import urllib.parse
from collections import Counter, OrderedDict
from datetime import datetime

from bs4 import BeautifulSoup, NavigableString, Tag, Comment

BLOG = 'http://sqlblog.com'
POST_RE = re.compile(
    r'^(?:https?://(?:www\.)?sqlblog\.com(?::80)?)?'
    r'/blogs/mosha/archive/(\d{4})/(\d{2})/(\d{2})/([^/?#]+)\.aspx'
    r'(#.*)?$', re.I)
# Numeric post-id URLs that duplicate slugged ones.
NUMERIC = {
    '8715': 'drillthrough-on-calculated-measures',
    '4093': 'mdx-and-partitioning',
    '9283': 'the-big-news-from-ms-bi-conference-are-out',
    '9115': 'displaying-duration-values-mdx-expressions-in-format-string',
    '9296': 'so-what-is-exactly-project-gemini',
    '9604': 'optimizing-mdx-aggregation-functions',
    '20342': 'good-bye-bi',
    '10881': 'deep-dive-to-mdx-presentation-slides',
}
# Before sqlblog.com the blog was at sqljunkies.com/WebLog/mosha, and
# older posts link to their addresses there. Matched by the titles of
# the archived sqljunkies pages.
SQLJUNKIES_RE = re.compile(
    r'^https?://(?:www\.)?sqljunkies\.com/weblog/mosha/archive/'
    r'(\d{4}/\d{2}/\d{2}/[^/?#]+)\.aspx(#.*)?$', re.I)
SQLJUNKIES = {
    '2004/11/09/5033':
        'comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations',
    '2005/01/30/7031': 'analysis-services-2000-vs-2005',
    '2005/02/13/7784':
        'performance-of-aggregating-data-from-lower-levels-in-mdx',
    '2005/03/31/9920': 'random-sampling-of-mdx-set-using-stored-procedures'
                       '-with-server-adomd-net',
    '2005/06/30/mdx_is_empty': 'how-to-check-if-cell-is-empty-in-mdx',
    '2005/11/18/multiselect_friendly_mdx':
        'writing-multiselect-friendly-mdx-calculations',
    '2005/12/31/cube_init':
        'default-members-mdx-scripts-security-kpis-and-perspectives',
    '2006/03/14/mdx_ranking': 'ranking-in-mdx',
    '2006/11/05/non_empty_behavior': 'budget-variance-a-study-of-mdx'
                                     '-optimizations-evaluation-modes-and'
                                     '-non-empty-behavior',
    '2006/11/17/rsum_performance':
        'performance-of-running-sum-calculations-in-sp2',
    '2007/01/13/multiselect_parallelperiod':
        'multiselect-friendly-mdx-for-calculations-looking-at-current'
        '-coordinate',
    '2007/01/28/iif_performance': 'performance-of-iif-function-in-mdx',
    '2007/04/19/stored_procs_best_practices':
        'best-practices-for-server-adomd-net-stored-procedures',
    '2007/05/23/how_to_make_mdx_multiselect_work':
        'i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx',
    '2007/05/27/counting_days_mdx': 'counting-days-in-mdx',
    '2007/06/09/mdx_is_like_chess':
        'mdx-is-like-chess-are-you-ready-to-play-against-grandmaster',
}
stats = Counter()
# The directory of archived images; see main.
IMAGES = None


def md_escape(s):
    """Escapes characters in prose that Markdown would take as markup."""
    s = s.replace('\\', '\\\\')
    s = re.sub(r'([*`<~])', r'\\\1', s)
    s = re.sub(r'(?<!\w)_|_(?!\w)', r'\\_', s)
    return re.sub(r'\](?=\()', r'\\]', s)


CS_OPEN, CS_CLOSE = '\x01', '\x02'
EM_OPEN, EM_CLOSE = '\x03', '\x04'
MONO = re.compile(r'courier|lucida console|consolas|monospace', re.I)


def is_mono(t):
    return bool(MONO.search(t.get('face') or '')
                or MONO.search(t.get('style') or '') and
                'font-family' in (t.get('style') or '').lower())


def flow_text(node):
    """The text of a non-pre element as a browser lays it out: runs of
    whitespace collapse, <br> and block elements break lines, and
    non-breaking spaces survive (they are how such code is indented)."""
    parts = []

    def walk(n):
        for c in n.children:
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                parts.append(re.sub(r'[ \t\r\n]+', ' ', str(c)))
            elif isinstance(c, Tag):
                if c.name == 'br':
                    parts.append('\n')
                elif c.name in ('p', 'div', 'li', 'tr', 'pre'):
                    parts.append('\n')
                    walk(c)
                    parts.append('\n')
                else:
                    walk(c)
    walk(node)
    lines = [l.strip(' ') for l in ''.join(parts).split('\n')]
    return '\n'.join(lines).replace('\xa0', ' ')


def block_escape(line):
    """Escapes what, at the start of a line of a paragraph, Markdown
    would take as a list item, heading, quote or rule."""
    line = re.sub(r'^(\d+)([.)])(?= |$)', r'\1\\\2', line)
    return re.sub(r'^([-+#>=])', r'\\\1', line)


def finish_code_spans(s):
    """Turns the code-span markers into backticks, merging adjacent
    spans (such as two fonts in a row) into one."""
    s = re.sub(CS_CLOSE + '( *)' + CS_OPEN, r'\1', s)

    def span(m):
        t = m.group(1)
        if not t.strip():
            return t
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        t = t.strip()
        if '`' in t:
            return f'{lead}`` {t} ``{trail}'
        return f'{lead}`{t}`{trail}'
    s = re.sub(CS_OPEN + '(.*?)' + CS_CLOSE, span, s, flags=re.S)
    # Italics are _x_, or *x* inside a word, where _ does not work.
    s = re.sub(EM_CLOSE + '( *)' + EM_OPEN, r'\1', s)
    while EM_OPEN in s:
        def em(m):
            before = s[m.start() - 1:m.start()]
            after = s[m.end():m.end() + 1]
            mark = '*' if re.match(r'\w', before + ' ') or \
                re.match(r'\w', after + ' ') else '_'
            return mark + m.group(1) + mark
        s = re.sub(EM_OPEN + '([^' + EM_OPEN + EM_CLOSE + ']*)' + EM_CLOSE,
                   em, s)
    # Adjacent runs of bold or strikethrough.
    s = re.sub(r'(?<![\\*])\*\*\*\*(?!\*)', '', s)
    return re.sub(r'(?<![\\~])~~~~(?!~)', '', s)


FORMAT = ('b', 'strong', 'i', 'em', 'strike', 's', 'del', 'u', 'font', 'span')
BLOCK_TAGS = {'p', 'div', 'pre', 'ul', 'ol', 'li', 'table', 'blockquote',
              'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'hr', 'dl', 'dt', 'dd',
              'tr', 'td', 'th', 'tbody', 'thead'}


def push_down_formatting(soup, content):
    """Moves inline formatting that wraps blocks, such as <b><p>x</p></b>,
    into them: <p><b>x</b></p>. That is how a browser shows it, and what
    Markdown can express."""
    def blocky(t):
        return isinstance(t, Tag) and (t.name in BLOCK_TAGS or t.find(
            lambda d: d.name in BLOCK_TAGS) is not None)

    def clone(t):
        return soup.new_tag(t.name, attrs=dict(t.attrs))

    changed = True
    while changed:
        changed = False
        for t in content.find_all(FORMAT):
            if not any(blocky(c) for c in t.children):
                continue
            changed = True
            run = None
            for c in list(t.children):
                if blocky(c):
                    run = None
                    if c.name in ('ul', 'ol', 'table', 'tbody', 'thead',
                                  'tr', 'dl'):
                        targets = [x for x in c.children
                                   if isinstance(x, Tag)]
                    else:
                        targets = [c]
                    for x in targets:
                        w = clone(t)
                        for k in list(x.children):
                            w.append(k.extract())
                        x.append(w)
                    t.insert_before(c.extract())
                else:
                    if run is None:
                        run = clone(t)
                        t.insert_before(run)
                    run.append(c.extract())
            t.decompose()
            break


def apply_fixes(content):
    """Corrects mistakes in the original pages (for the fixed version)."""
    # CopySourceAsHtml put each line of code in its own <pre>, relying on
    # its stylesheet, which the blog software stripped, to join them.
    for div in content.find_all('div', class_='csharpcode'):
        pres = div.find_all('pre')
        if len(pres) > 1:
            text = '\n'.join(Converter.pre_text(None, p).strip('\r\n')
                             for p in pres)
            pres[0].clear()
            pres[0].append(NavigableString(text))
            for p in pres[1:]:
                p.decompose()
            stats['fix: merged csharpcode'] += 1
    # ... and that stylesheet, without its <style> tag, shows as text.
    for t in content.find_all(string=re.compile(r'\.csharpcode, \.csharpcode pre')):
        s = str(t)
        i = s.index('.csharpcode, .csharpcode pre')
        end = '.csharpcode .lnum { color: #606060; }'
        j = s.index(end, i) + len(end)
        t.replace_with(NavigableString(s[:i] + s[j:]))
        stats['fix: removed css'] += 1
    # "Copy Code" buttons pasted from MSDN.
    for t in content.find_all(class_='copyCode'):
        t.decompose()
        stats['fix: removed copy code'] += 1


def gh_anchor(title):
    """GitHub-style heading anchor."""
    a = title.strip().lower()
    a = re.sub(r'[^\w\- ]', '', a)
    return a.replace(' ', '-')


def clean_url(href):
    href = href.strip()
    # Wayback-rewritten links
    m = re.match(r'^(?:https?://web\.archive\.org)?/web/\d+[a-z_]*/(.*)$',
                 href)
    if m:
        href = m.group(1)
    # Community Server redirector
    m = re.match(r'^(?:https?://[^/]*sqlblog\.com(?::80)?)?'
                 r'/utility/Redirect\.aspx\?U=(.*)$', href, re.I)
    if m:
        href = urllib.parse.unquote(m.group(1))
    if href.startswith('/'):
        href = BLOG + href
    return href


class Converter:
    def __init__(self, slug_to_anchor):
        self.slug_to_anchor = slug_to_anchor

    def link(self, href):
        url = clean_url(href)
        m = SQLJUNKIES_RE.match(url)
        if m:
            slug = SQLJUNKIES.get(m.group(1).lower())
            if slug in self.slug_to_anchor:
                stats['internal links (sqljunkies)'] += 1
                return '#' + self.slug_to_anchor[slug]
            stats['unresolved sqljunkies links'] += 1
            print('unresolved:', url, file=sys.stderr)
            return url.replace(' ', '%20')
        m = POST_RE.match(url)
        if m:
            slug = m.group(4).lower()
            slug = NUMERIC.get(slug, slug)
            if slug in self.slug_to_anchor:
                stats['internal links'] += 1
                return '#' + self.slug_to_anchor[slug]
            stats['unresolved mosha links'] += 1
            print('unresolved:', url, file=sys.stderr)
        elif 'sqlblog.com/blogs/mosha' in url:
            stats['other mosha links'] += 1
        else:
            stats['external links'] += 1
        return url.replace(' ', '%20')

    # -- inline -----------------------------------------------------------
    def inline(self, node):
        out = []
        for c in node.children:
            out.append(self.inline_node(c))
        return ''.join(out)

    def inline_node(self, c):
        if isinstance(c, Comment):
            return ''
        if isinstance(c, NavigableString):
            return md_escape(re.sub(r'\s+', ' ', str(c)))
        if not isinstance(c, Tag):
            return ''
        n = c.name
        if n == 'br':
            return '  \n'
        if n == 'a':
            text = self.inline(c).strip()
            href = c.get('href')
            if not href or not text:
                return text
            if text.startswith('[Image not archived'):
                # Markdown links cannot nest
                return f'{text} ([link]({self.link(href)}))'
            return f'[{text}]({self.link(href)})'
        if n == 'img':
            src = c.get('src')
            if not src:
                return ''
            url = clean_url(src).replace(' ', '%20')
            alt = md_escape((c.get('alt') or c.get('title') or '').strip())
            name = urllib.parse.unquote(url.rsplit('/', 1)[-1])
            if IMAGES and os.path.isfile(os.path.join(IMAGES, name)):
                stats['images'] += 1
                local = urllib.parse.quote(
                    f'{os.path.basename(IMAGES)}/{name}')
                return f'![{alt}]({local})'
            stats['images not archived'] += 1
            return f'[Image not archived: {alt or "image"}]({url})'
        if n in ('b', 'strong'):
            return self.wrap(c, '**')
        if n in ('i', 'em'):
            return self.wrap(c, EM_OPEN, EM_CLOSE)
        if n in ('sub', 'sup'):
            return f'<{n}>{self.inline(c).strip()}</{n}>'
        if n in ('strike', 's', 'del'):
            return self.wrap(c, '~~')
        if (n in ('code', 'tt', 'kbd') or is_mono(c)) and not (
                self.is_block(c) or c.find(['a', 'img', 'sub', 'sup'])):
            if c.find('br'):
                return '\n\n' + self.fence(flow_text(c)) + '\n\n'
            t = re.sub(r'[ \t\r\n]+', ' ', c.get_text()).replace('\xa0', ' ')
            if not t.strip():
                return t
            lead = t[:len(t) - len(t.lstrip())]
            trail = t[len(t.rstrip()):]
            return lead + CS_OPEN + t.strip() + CS_CLOSE + trail
        if n in ('script', 'style', 'iframe', 'object', 'embed', 'input'):
            return ''
        if self.is_block(c):
            return '\n\n' + self.block(c) + '\n\n'
        return self.inline(c)

    def wrap(self, c, mark, close=None):
        t = self.inline(c)
        if not t.strip():
            return t
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        return f'{lead}{mark}{t.strip()}{close or mark}{trail}'

    BLOCKS = {'p', 'div', 'pre', 'ul', 'ol', 'li', 'table', 'blockquote',
              'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'hr', 'dl', 'dt', 'dd'}

    def is_block(self, c):
        return isinstance(c, Tag) and (
            c.name in self.BLOCKS or
            any(isinstance(d, Tag) and d.name in self.BLOCKS
                for d in c.descendants))

    # -- block ------------------------------------------------------------
    def fence(self, text):
        text = text.replace('\r', '').replace('\xa0', ' ')
        lines = [l.rstrip() for l in text.split('\n')]
        while lines and not lines[0]:
            lines.pop(0)
        while lines and not lines[-1]:
            lines.pop()
        stats['code blocks'] += 1
        mark = '````' if any(l.startswith('```') for l in lines) else '```'
        return mark + '\n' + '\n'.join(lines) + '\n' + mark

    def pre_text(self, c):
        parts = []
        for d in c.descendants:
            if isinstance(d, NavigableString) and not isinstance(d, Comment):
                parts.append(str(d))
            elif isinstance(d, Tag) and d.name == 'br':
                parts.append('\n')
        return ''.join(parts)

    def block(self, node):
        """Render a block-level element's children as markdown."""
        n = node.name
        if n == 'pre':
            return self.fence(self.pre_text(node))
        if n == 'hr':
            return '---'
        if n in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            t = self.squash(self.inline(node))
            level = {'h1': 3, 'h2': 3, 'h3': 4, 'h4': 5}.get(n, 6)
            return '#' * level + ' ' + t if t else ''
        if n in ('ul', 'ol'):
            items = []  # [marker, body]
            for c in node.children:
                if not isinstance(c, Tag):
                    continue
                if c.name == 'li':
                    marker = f'{len(items) + 1}. ' if n == 'ol' else '- '
                    items.append([marker, self.children(c).strip()])
                elif c.name in ('ul', 'ol'):
                    # a list directly inside a list (invalid, but browsers
                    # show it nested under the previous item)
                    sub = self.block(c)
                    if items:
                        items[-1][1] += '\n' + sub
                    else:
                        items.append(['- ', sub])
            out = []
            for marker, body in items:
                pad = ' ' * len(marker)
                body = body.replace('\n', '\n' + pad)
                body = re.sub(r'\n +\n', '\n\n', body)
                out.append(marker + body)
            return '\n'.join(out)
        if n == 'blockquote':
            body = self.children(node).strip()
            return '\n'.join('> ' + l if l else '>'
                             for l in body.split('\n'))
        if n == 'table':
            return self.table(node)
        return self.children(node)

    def children(self, node):
        """Mixed content: group inline runs into paragraphs."""
        chunks = []
        run = []

        def flush():
            t = self.squash(''.join(run))
            if t:
                chunks.append(t)
            run.clear()

        for c in node.children:
            if isinstance(c, Tag) and c.name in ('script', 'style', 'iframe'):
                continue
            if isinstance(c, Tag) and self.is_block(c):
                flush()
                b = self.block(c).strip('\n')
                if b.strip():
                    chunks.append(b)
            else:
                run.append(self.inline_node(c))
        flush()
        return '\n\n'.join(chunks)

    def squash(self, t):
        """Normalize whitespace in a paragraph, keeping hard breaks and
        any fenced blocks that came from inline code."""
        if '```' in t:
            return t.strip()
        lines = t.split('  \n')
        lines = [re.sub(r'[ \t\n]+', ' ', l).strip() for l in lines]
        lines = [block_escape(l) for l in lines]
        while lines and not lines[0]:
            lines.pop(0)
        while lines and not lines[-1]:
            lines.pop()
        return '  \n'.join(lines)

    def table(self, node):
        rows = []
        for tr in node.find_all('tr'):
            if tr.find_parent('table') is not node:
                continue
            cells = []
            for td in tr.find_all(['td', 'th'], recursive=False):
                cells.append(self.cell(td).replace('|', '\\|'))
            if cells:
                rows.append(cells)
        if not rows:
            return ''
        # one-cell tables are used as boxes around code or output
        if len(rows) == 1 and len(rows[0]) == 1:
            td = node.find(['td', 'th'])
            if td.find('pre'):
                return self.children(td)
            texts = [x for x in td.find_all(string=True) if x.strip()]
            if texts and all(any(is_mono(a) for a in x.parents
                                 if isinstance(a, Tag))
                             for x in texts):
                stats['boxed code'] += 1
                return self.fence(flow_text(td))
            # a box around prose, e.g. a quotation
            stats['boxed prose'] += 1
            body = self.children(td).strip()
            return '\n'.join('> ' + l if l else '>' for l in body.split('\n'))
        # nested tables or layout tables with block content: fall back
        if node.find('table') or node.find('pre'):
            return self.children_of_cells(node)
        stats['tables'] += 1
        w = max(len(r) for r in rows)
        rows = [r + [''] * (w - len(r)) for r in rows]
        out = ['| ' + ' | '.join(rows[0]) + ' |',
               '|' + '---|' * w]
        out += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
        return '\n'.join(out)

    def cell(self, td):
        """A table cell on one line; its line breaks, paragraphs and list
        items are separated by <br>, list items marked with bullets."""
        parts, run = [], []

        def flush():
            t = self.squash(''.join(run))
            if t:
                parts.append(t)
            run.clear()
        for c in td.children:
            if isinstance(c, Tag) and c.name in ('ul', 'ol'):
                flush()
                k = 0
                for li in c.find_all('li'):
                    k += 1
                    m = '• ' if c.name == 'ul' else f'{k}. '
                    t = self.squash(''.join(self.inline_node(x)
                                            for x in li.children
                                            if not (isinstance(x, Tag) and
                                                    x.name in ('ul', 'ol'))))
                    parts.append(m + t)
            elif isinstance(c, Tag) and c.name in ('p', 'div'):
                flush()
                run.append(self.inline(c))
                flush()
            else:
                run.append(self.inline_node(c))
        flush()
        return '<br>'.join(p.replace('  \n', '<br>').replace('\n', ' ')
                           for p in parts)

    def children_of_cells(self, node):
        out = []
        for td in node.find_all(['td', 'th']):
            if td.find_parent('table') is not node:
                continue
            b = self.children(td).strip()
            if b:
                out.append(b)
        return '\n\n'.join(out)


def strip_junk(content):
    for t in content.find_all(['script', 'style', 'iframe', 'noscript']):
        t.decompose()
    for t in content.find_all(class_=re.compile('shareblock')):
        t.decompose()
    for c in content.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    # empty "vspaste" links after code
    for a in content.find_all('a'):
        href = a.get('href') or ''
        if '11011.net/software/vspaste' in href and not a.get_text().strip():
            a.decompose()
    # digg / technorati etc.
    for a in content.find_all('a'):
        href = a.get('href') or ''
        if re.search(r'digg\.com|technorati|dotnetkicks|del\.icio\.us',
                     href):
            a.decompose()


def parse(path):
    with open(path, 'rb') as f:
        soup = BeautifulSoup(f.read(), 'html5lib')
    area = soup.find('div', class_='BlogPostArea')
    title = area.find(class_='BlogPostHeader').get_text(' ', strip=True)
    content = area.find('div', class_='BlogPostContent')
    footer = area.find('div', class_='BlogPostFooter')
    ftext = footer.get_text(' ', strip=True)
    m = re.search(r'Published \w+, (\w+ \d+, \d{4}) (\d+:\d+(?: [AP]M)?)',
                  ftext)
    date = datetime.strptime(m.group(1), '%B %d, %Y')
    tm = m.group(2)
    if ' ' in tm:
        tm = datetime.strptime(tm, '%I:%M %p').strftime('%H:%M')
    tags = [a.get_text(strip=True) for a in footer.find_all('a', rel='tag')]
    strip_junk(content)
    push_down_formatting(soup, content)
    base = os.path.basename(path)[:-len('.aspx')]
    y, mo, d, slug = base.split('_', 3)
    url = f'{BLOG}/blogs/mosha/archive/{y}/{mo}/{d}/{slug}.aspx'
    return dict(title=title, date=date, time=tm, tags=tags, content=content,
                slug=slug.lower(), url=url)


def main():
    global IMAGES
    fix = '--fix' in sys.argv
    raw, IMAGES, out = [a for a in sys.argv[1:] if a != '--fix']
    IMAGES = os.path.normpath(IMAGES)
    posts = [parse(os.path.join(raw, f))
             for f in sorted(os.listdir(raw)) if f.endswith('.aspx')]
    posts.sort(key=lambda p: (p['date'], p['time']))
    anchors = {}
    seen = Counter()
    for p in posts:
        a = gh_anchor(p['title'])
        seen[a] += 1
        if seen[a] > 1:
            a = f'{a}-{seen[a] - 1}'
        p['anchor'] = a
        anchors[p['slug']] = a
    conv = Converter(anchors)

    lines = ['# Microsoft OLAP by Mosha Pasumansky', '',
             f'All {len(posts)} posts from Mosha Pasumansky\'s blog '
             '<http://sqlblog.com/blogs/mosha/>, '
             f'{posts[0]["date"]:%B %Y} to {posts[-1]["date"]:%B %Y}, '
             'recovered from the Internet Archive\'s Wayback Machine. '
             'Comments are not included. Links between posts point to '
             'sections of this file; other links are as in the original '
             'and many are now dead. Images are copies from the Wayback '
             'Machine; those it did not archive are links to where they '
             'were.'
             + (' This version corrects mistakes in the original pages; '
                'pasumansky2009mdx.orig.md is faithful to them.'
                if fix else ''), '',
             '## Contents', '']
    year = None
    for p in posts:
        if p['date'].year != year:
            year = p['date'].year
            lines += ([''] if lines[-1] else []) + [f'### {year}', '']
        lines.append(f'- {p["date"]:%Y-%m-%d} '
                     f'[{md_escape(p["title"])}](#{p["anchor"]})')
    lines.append('')
    for p in posts:
        if fix:
            apply_fixes(p['content'])
        body = finish_code_spans(conv.children(p['content']).strip())
        body = re.sub(r'\n{3,}', '\n\n', body)
        wb = f'https://web.archive.org/web/2010/{p["url"]}'
        meta = f'Published {p["date"]:%Y-%m-%d} {p["time"]}'
        if p['tags']:
            meta += ' · Tags: ' + ', '.join(p['tags'])
        lines += ['---', '', f'## {md_escape(p["title"])}', '',
                  f'_{meta}_  ', f'_Original: <{p["url"]}> '
                  f'([archived]({wb}))_', '', body, '']
    with open(out, 'w') as f:
        f.write('\n'.join(lines))
    print(len(posts), 'posts', dict(stats), file=sys.stderr)


if __name__ == '__main__':
    main()
