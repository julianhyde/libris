# Libris

Julian Hyde's personal library of papers: relational theory, query
optimization, incremental and stream processing, and functional
programming and type theory.

Served at <http://www.hydromatic.net/libris/>.

## Layout

| Path | What it is | In git? |
| --- | --- | --- |
| `generate.py` | The database (the `records` list) and the page generator | yes |
| `index.html` | The generated page | yes |
| `cache/` | The PDFs, one per record that has a `file` | **no** |
| `.claude/skills/add-paper/` | Claude skill that adds a paper | yes |
| `hooks/pre-commit` | Runs `./generate.py --check` | yes |

The PDFs are not in git because most of them are copyrighted by
their publishers. Each record keeps an `externalUrl` saying where the
paper came from.

## Adding a paper

In this directory, start Claude Code and ask it to add a paper, giving
a URL or DOI, for example:

```
/add-paper https://arxiv.org/abs/2203.16684
```

The skill works out the title, authors, year and venue, downloads the
PDF to `cache/`, adds the record to `generate.py`, regenerates
`index.html`, and runs `./generate.py --check`. Review the diff and
commit it.

If it cannot download the PDF (ACM, for one, refuses scripts), it asks
you to download it in your browser and copy it to `/tmp` on marmite
(for example `scp paper.pdf marmite.hydromatic.net:/tmp/`), then reply
"done". It checks that the file is the right paper and attaches it with
`./generate.py --attach`.

`./generate.py --missing` lists the papers that have no PDF yet;
`/add-paper missing` works through them.

To do it by hand:

```
./generate.py --add '{"year": 2022, "authors": ["Budiu", "McSherry"],
  "title": "...", "file": "2022-vldb-budiu-dbsp.pdf",
  "externalUrl": "https://arxiv.org/abs/2203.16684", "journal": "VLDB"}' \
  --download https://arxiv.org/pdf/2203.16684
```

See the comment at the top of `generate.py` for the fields and the
other options.

## Setting up a sandbox

```
git clone <repo> libris
cd libris
git config core.hooksPath hooks
```

The pre-commit hook refuses a commit if a record is invalid, the
records are out of order, or `index.html` is stale.

## Serving on marmite

The sandbox `/home/jhyde/dev/libris` on marmite is served directly,
cache included, by Tomcat. It needs a context in
`/etc/tomcat10/server.xml`, inside `<Host>`:

```xml
<Context path="/libris" docBase="/home/jhyde/dev/libris"/>
```

The Tomcat user must be able to read the sandbox. Because papers are
added in that sandbox, the page is live as soon as the skill has run.
Any other sandbox needs only `git pull`, but its `cache/` must be
copied separately, for example with `rsync`.
