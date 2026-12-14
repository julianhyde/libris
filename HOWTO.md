<!--
Copyright 2017-2026 Julian Hyde

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
# Libris HOWTO

How Libris works, and how to add and maintain papers. For an overview,
see [README.md](README.md). The comment at the top of `generate.py` is
the reference for the record fields and command-line options.

## Layout

| Path | What it is | In git? | Served? |
| --- | --- | --- | --- |
| `site/index.html` | The generated page | yes | yes |
| `site/cache/` | The PDFs, named `<id>.pdf`, and pages rendered from sources | **no** | yes |
| `src/` | Sources: works kept as Markdown, named `<id>.md`, and their images, in `<id>/` | yes | no |
| `generate.py` | The database (the `records` list) and the page generator | yes | no |
| `.claude/skills/add-paper/` | Claude skill that adds a paper | yes | no |
| `hooks/pre-commit` | Runs `./generate.py --check` | yes | no |
| `verify` | Verifies the project; CI runs it | yes | no |
| `.github/workflows/verify.yml` | The CI job that runs `./verify` | yes | no |
| `README.md`, `HOWTO.md` | Documentation | yes | no |
| `LICENSE`, `NOTICE` | Apache License 2.0 and the notice | yes | no |

Only `site/` is served. Nothing but `index.html` and `cache/` may go
in it: `./generate.py --check`, and so the pre-commit hook, fails if
anything else is there. That way scripts, local edits and other
private files are never served.

The PDFs are not in git because most of them are copyrighted by
their publishers. Each record keeps an `externalUrl` saying where the
paper came from.

## Sources

Some works are not papers with a PDF but text that we keep as
Markdown, such as a blog recovered from the Wayback Machine
(`pasumansky2009mdx`). The source is `src/<id>.md`, and its record
has `"file": "html"`. Whenever `./generate.py` writes the page, it also
renders each source to `site/cache/<id>.html`, a standalone page, because
the web server does not serve Markdown. Edit the `.md`, never the
`.html`.

A source's images and other files go in `src/<id>/`, and the Markdown
refers to them relatively, as `![alt](<id>/name.png)`. `./generate.py`
copies them to `site/cache/<id>/`, so the links work both in the
rendered page and when browsing `src/` on GitHub.

A source may also have a faithful copy, `src/<id>.orig.md`, that
reproduces the original exactly, mistakes and all; `src/<id>.md` is
then that copy with the mistakes corrected, and is what is rendered.
`diff src/<id>.orig.md src/<id>.md` shows the corrections. For
`pasumansky2009mdx`, they join code that the blog's formatter split
into one block per line, and remove the formatter's stylesheet and
"Copy Code" labels, which the blog showed as text.

Unlike the PDFs, the sources are in git. They are still their authors'
work, not covered by this project's license, so they need no license
header.

The renderer, in `generate.py`, handles only the Markdown that
sources use: headings (which get GitHub-style ids, so links such as
`[x](#some-heading)` work), paragraphs, hard line breaks, fenced code,
block quotes, lists, tables, rules, links, images, code spans, `**bold**`,
`_italics_` (`*italics*` inside a word), `~~strikethrough~~`, `<sub>`,
`<sup>`, `<br>` and backslash escapes. Escape a literal `*`, `_`, `` ` ``,
`~` or `<` in prose with a backslash.

## Ids

Every paper has a short, unique id in the style of a Google Scholar
BibTeX key: first author's surname, year, and a word that identifies the
paper, e.g. `codd1970relational`, `selinger1979access`,
`meijer1991bananas`. It names the PDF (`cache/codd1970relational.pdf`)
and the paper's anchor on the page (`index.html#codd1970relational`).
Commands that take a paper accept its id.

The script suggests an id from the first significant word of the title
(`./generate.py --id JSON`); when that word says little, the add-paper
skill proposes a better one, and you can override it. Once an id is
published, don't change it: it is in URLs. Before then,
`./generate.py --rename OLD NEW` changes it and renames the PDF.

## Adding a paper with Claude

In the sandbox, start Claude Code and give the skill a URL, DOI, arXiv
id or title:

```
/add-paper https://arxiv.org/abs/2203.16684
```

The skill:

1. works out the title, authors, year and venue (from arXiv, Crossref,
   DBLP or the PDF itself), and checks that the paper is not already in
   the library;
2. proposes an id and lets you override it;
3. finds and downloads the PDF to `site/cache/`, trying arXiv and the
   open-access copies that OpenAlex and Semantic Scholar know of, and
   checking that the PDF contains the paper's title;
4. adds the record to `generate.py`, regenerates `site/index.html`, and
   runs `./generate.py --check`;
5. commits `generate.py` and `site/index.html`, with a message that
   names the papers (`Add paper "Provenance Semirings" (PODS 2007)`)
   and lists each one's id, authors, title and venue. It does not push.

If those two files already had uncommitted changes, it leaves the
commit to you.

If it cannot download the PDF (ACM, for one, refuses scripts), it looks
further for an open copy, and failing that asks you to download it in
your browser and copy it to `/tmp` on marmite (for example
`scp paper.pdf marmite.hydromatic.net:/tmp/`), then reply "done". It
checks that the file is the right paper and attaches it. You can also
reply "later" to keep the PDF wanted, or "give up".

To add a paper fast, say so: `/add-paper <url> quick`. The PDF is
still downloaded if it can be found automatically; if not, the record
gets `"file": "wanted"`, without further searching or questions. The
skill uses its proposed id without asking, and tells you what it is.

## Adding a paper by hand

```
./generate.py --add '{"year": 2022, "authors": ["Budiu", "McSherry"],
  "title": "...", "externalUrl": "https://arxiv.org/abs/2203.16684",
  "journal": "VLDB"}'
```

`--add` suggests an id unless the record has one, looks for the PDF
(trying `--download URL` first, if given), and adds the record whether
or not it finds one.

## The PDF lifecycle

A record's `file` field says whether we have its file:

| `file` | Meaning |
| --- | --- |
| absent | We have the PDF, `site/cache/<id>.pdf` |
| an extension, e.g. `"html"`, `"ps.gz"` | We have the file, `site/cache/<id>.<extension>`, which is not a PDF |
| `"wanted"` | Still to be found |
| `"unavailable"` | Given up, with a `fileNote` saying why |

* `./generate.py --check`, and so the pre-commit hook, says how many
  papers there are and how many PDFs are wanted and unavailable, all
  time and among the papers added in the 12 months up to the latest
  addition; the page's footer shows the same counts.
  `./generate.py --missing` lists the missing PDFs; `/add-paper missing` works through them.
* `./generate.py --fetch KEY [URL]` looks for a wanted PDF again, and
  `./generate.py --fetch-wanted` does so for all of them.
* `./generate.py --attach KEY PATH` attaches a PDF and clears the
  status; `./generate.py --give-up KEY REASON` marks it unavailable.

## Commands

`KEY` is a paper's id (or its exact title, or its `externalUrl`).

| Command | What it does |
| --- | --- |
| `./generate.py` | Regenerate `site/index.html` |
| `./generate.py --check` | Validate everything; count papers and wanted and unavailable PDFs, all time and last 12 months |
| `./generate.py --check --repo` | As `--check`, and check what git tracks and the license headers |
| `./verify` | `--check --repo`, then lint `generate.py`; what CI runs |
| `./generate.py --add JSON [--download URL]` | Add a paper, downloading its PDF if it can |
| `./generate.py --id JSON` | Show the id `--add` would suggest |
| `./generate.py --rename OLD NEW` | Change an id (before it is published) |
| `./generate.py --fetch KEY [URL]` | Look again for a paper's PDF |
| `./generate.py --fetch-wanted` | Look again for every wanted PDF |
| `./generate.py --attach KEY PATH` | Attach a PDF you downloaded |
| `./generate.py --give-up KEY [REASON]` | Mark a PDF unavailable |
| `./generate.py --missing` | List the wanted PDFs |
| `./generate.py --format` | Rewrite the records in canonical form |

## The commit hook

The pre-commit hook (enable it as [README.md](README.md) says)
refuses a commit if a record is invalid, the records are out of order
or not in canonical form, `site/index.html` is stale or malformed, or
`site/` holds anything it should not. It checks the staged files, not
the working tree, so what it passes is what is committed.

## Verifying, and CI

`./verify` checks everything the hook does, and also:

* what git tracks: nothing under `site/` but `site/index.html`, and no
  debris (`__pycache__`, `*.pyc`, `*.part`, `*~`);
* that every committed file has a license header, except `LICENSE`,
  `NOTICE`, `.gitignore`, the generated page, the Claude skills and
  the sources;
* that none of the last 10 commits has a `Co-Authored-By: Claude`
  line;
* `generate.py` with pyflakes and pycodestyle. Long lines are allowed
  only inside the records list.

It needs no PDFs and no network, so it runs the same in CI, where the
cache is empty. The GitHub Actions workflow
`.github/workflows/verify.yml` runs it on every push and pull request,
on Python 3.14 with pinned versions of the linters.

Locally, a linter that is not installed is skipped with a warning; in
CI it is an error. To install them, run `pip install pyflakes
pycodestyle`, or on Ubuntu `sudo apt install python3-pyflakes
python3-pycodestyle`.

## Serving on marmite

Tomcat serves the `site/` directory of the sandbox
`/home/jhyde/dev/libris` on marmite. It needs a context in
`/etc/tomcat10/server.xml`, inside `<Host>`:

```xml
<Context path="/libris" docBase="/home/jhyde/dev/libris/site"/>
```

The Tomcat user must be able to read `site/`. Because papers are added
in that sandbox, the page is live as soon as the skill has run. Any
other sandbox needs only `git pull`, but its `site/cache/` must be
copied separately, for example with `rsync`.
