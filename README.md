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
# Libris

Julian Hyde's personal library of papers: relational theory, query
optimization, incremental and stream processing, and functional
programming and type theory.

Served at <http://www.hydromatic.net/libris/>.

## Layout

| Path | What it is | In git? | Served? |
| --- | --- | --- | --- |
| `site/index.html` | The generated page | yes | yes |
| `site/cache/` | The PDFs, named `<id>.pdf` | **no** | yes |
| `generate.py` | The database (the `records` list) and the page generator | yes | no |
| `.claude/skills/add-paper/` | Claude skill that adds a paper | yes | no |
| `hooks/pre-commit` | Runs `./generate.py --check` | yes | no |
| `LICENSE`, `NOTICE` | Apache License 2.0 and the notice | yes | no |

Only `site/` is served. Nothing but `index.html` and `cache/` may go
in it: `./generate.py --check`, and so the pre-commit hook, fails if
anything else is there. That way scripts, local edits and other
private files are never served.

The PDFs are not in git because most of them are copyrighted by
their publishers. Each record keeps an `externalUrl` saying where the
paper came from.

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

## Adding a paper

In this directory, start Claude Code and ask it to add a paper, giving
a URL or DOI, for example:

```
/add-paper https://arxiv.org/abs/2203.16684
```

The skill works out the title, authors, year and venue, finds and
downloads the PDF to `site/cache/` (trying arXiv and the open-access
copies that OpenAlex and Semantic Scholar know of, and checking that the
PDF contains the paper's title), adds the record to `generate.py`, regenerates
`site/index.html`, and runs `./generate.py --check`. Review the diff
and commit it.

If it cannot download the PDF (ACM, for one, refuses scripts), it asks
you to download it in your browser and copy it to `/tmp` on marmite
(for example `scp paper.pdf marmite.hydromatic.net:/tmp/`), then reply
"done". It checks that the file is the right paper and attaches it with
`./generate.py --attach`.

To add a paper fast, say so: `/add-paper <url> quick`. The PDF is
still downloaded if it can be found automatically; if not, the record
gets `"pdf": "wanted"`, without further searching or questions.

To do it by hand:

```
./generate.py --add '{"year": 2022, "authors": ["Budiu", "McSherry"],
  "title": "...", "externalUrl": "https://arxiv.org/abs/2203.16684",
  "journal": "VLDB"}'
```

See the comment at the top of `generate.py` for the fields and the
other options.

### The PDF lifecycle

A record either has its PDF (`site/cache/<id>.pdf`), or a `pdf`
status of `wanted` (still to be found) or `unavailable` (given up, with a
`pdfNote` saying why).

* A wanted PDF is **overdue** 14 days after the paper was added. The
  pre-commit hook (`./generate.py --check`) reminds you of overdue PDFs
  on every commit.
* `./generate.py --missing` lists the wanted PDFs, oldest first, with
  their age; `/add-paper missing` works through them.
* `KEY` is a paper's id (or its exact title, or its `externalUrl`).
* `./generate.py --fetch KEY [URL]` looks for a wanted PDF again, and
  `./generate.py --fetch-wanted` does so for all of them.
* `./generate.py --attach KEY PATH` attaches a PDF and clears the
  status; `./generate.py --give-up KEY REASON` marks it unavailable.

## Setting up a sandbox

```
git clone <repo> libris
cd libris
git config core.hooksPath hooks
```

The pre-commit hook refuses a commit if a record is invalid, the
records are out of order, `site/index.html` is stale, or `site/`
holds anything it should not.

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

## License

The code and the catalog (the records in `generate.py`, and the
generated page) are licensed under the [Apache License, Version
2.0](LICENSE). See [NOTICE](NOTICE).

The papers themselves are not part of this repository and are not
covered by that license. Each remains the property of its authors or
publisher.
