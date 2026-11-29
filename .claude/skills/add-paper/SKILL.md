---
name: add-paper
description: Add a paper to Libris, Julian's library of papers. Given a URL, DOI, arXiv id or title, it finds the paper's metadata, downloads the PDF to site/cache/, adds a record to the database in generate.py and regenerates site/index.html. Use when the user asks to add, file or save a paper in this repository.
argument-hint: <url | doi | arXiv id | title> [notes]
---

# Add a paper to Libris

The database is the `records` list in `generate.py`; the comment at the
top of that file defines the fields. Never edit the list by hand for an
addition: use `./generate.py --add`, which validates the record, keeps
the list sorted, and regenerates `site/index.html`. Run everything from the
repository root.

The input is `$ARGUMENTS`. It may name several papers; add each in turn.

## 1. Find the paper

Work out a stable source for it:

- **arXiv** (`arxiv.org/abs/ID`, `arxiv.org/pdf/ID`, or a bare id): get
  the metadata from `https://export.arxiv.org/api/query?id_list=ID`. The
  PDF is `https://arxiv.org/pdf/ID`. Use the latest version unless the
  user named one.
- **DOI** (`10.…`, `doi.org/…`, `dl.acm.org/doi/…`, `link.springer.com/…`,
  `ieeexplore`, `sciencedirect` …): get the metadata from
  `https://api.crossref.org/works/DOI`. Set `externalUrl` to
  `https://doi.org/DOI` unless the user gave a more useful link.
- **A direct PDF link**: download it first (step 3) and read the first
  page with `pdftotext -l 1 FILE -` and `pdfinfo FILE`. Look the title
  up on DBLP (`https://dblp.org/search/publ/api?q=TITLE&format=json`) or
  Crossref to confirm the venue and year.
- **A title only**: search DBLP, then find an openly available PDF
  (arXiv, the authors' pages, the venue's open-access proceedings).

If what you find is ambiguous (several papers or versions match), ask the
user which they mean rather than guess.

## 2. Check that it is not already there

```
grep -n -i "<distinctive words of the title>" generate.py
```

Also search for the arXiv id or DOI. If the paper is already in the
library, tell the user, and offer to update the existing record (say,
to add a missing PDF or venue) instead of adding a new one.

## 3. Build the record

- `year`: year of publication of the version you are filing; for a
  conference or journal paper, the year of the venue, not the preprint.
- `authors`: surnames only, in the paper's order, as the paper spells
  them (`"Peyton Jones"`, `"Glück"`). List all of them.
- `title`: as printed on the paper, in its capitalization.
- `journal`: short venue name, as used in the existing records: `SIGMOD`,
  `VLDB`, `PVLDB`, `ICDE`, `CIDR`, `PODS`, `TODS`, `POPL`, `PLDI`, `ICFP`,
  `JFP`, `TPLP`, `CACM` … Look at existing records to match. Omit it for
  an unpublished preprint.
- `externalUrl`: the stable link from step 1.
- `presentationUrl`: only if the user gave slides.
- `file`: `YYYY-venue-firstauthor-short-slug.pdf`, lower case, words
  joined with hyphens; leave out the venue if there is none. Examples
  from the library: `1991-graefe-mckenna-volcano-optimizer-generator.pdf`,
  `1995-vldb-yan-larson-eager-and-lazy-aggregation.pdf`.
- `added` is filled in with today's date; don't set it.

## 4. Add it, downloading the PDF

```
./generate.py --add '<record as JSON>' --download '<PDF URL>'
```

Quote the JSON for the shell; if the title contains a single quote,
write the JSON to a file and pass `"$(cat FILE)"`.

The script refuses the download unless the response is a PDF. Publisher
sites (ACM, IEEE, Elsevier) often refuse scripted downloads or return a
login page. Then:

1. Look for an open copy of the same paper: arXiv, the authors' home
   pages, the venue's open-access proceedings, DBLP's "electronic
   edition" links. Use it for `--download` but keep the DOI as
   `externalUrl`.
2. If there is none, add the record without `file` and without
   `--download`, then ask the user for the PDF (step 5).

Never add a `file` whose PDF is not in `site/cache/`.

## 5. Ask the user for a PDF you could not download

The user can usually get the PDF in their browser (they may have ACM
or institutional access) when a script cannot. They use marmite
headless, so they download it on another machine and copy it to `/tmp`
on marmite. Ask, in one short message:

> I couldn't download **<title>** (<year>): <reason, e.g. ACM returned
> 403>. Could you download it from <link> and put it in `/tmp` on
> marmite? Then reply "done", or with its path. Say "skip" to leave it
> without a PDF for now.

Give the most useful link: the publisher's PDF link if there is one
(for ACM, `https://dl.acm.org/doi/pdf/DOI`), otherwise `externalUrl`.
If several papers in this run need a PDF, ask for them all in one
message, as a numbered list.

When the user replies:

- **A path**: use it.
- **"done"** without a path: look for the PDFs that arrived in `/tmp`
  since you asked (`find /tmp -maxdepth 1 -name '*.pdf' -mmin -120
  -printf '%T@ %p\n' | sort -rn`; the file name may be the publisher's,
  such as `3629104.3666030.pdf`), and use the one whose first page
  matches. If several papers are outstanding, match each file to its
  paper by its first page. If none match, ask for the path.
- **"skip"**: leave the record without a PDF. `./generate.py --missing`
  will list it later.

Before you attach a file, check that it is the right paper: run
`pdftotext -l 1 PATH - | head -20` and compare the title and authors
with the record. If they do not match, say so and do not attach it.
Then:

```
./generate.py --attach '<exact title>' PATH
```

This copies the PDF into `site/cache/`, names it by the convention if the
record has no `file` yet, and regenerates `site/index.html`. Do not delete
the user's copy.

## 6. Check and report

```
./generate.py --check
git diff --stat
```

Show the user the new record (from `git diff generate.py`) and the
size of the downloaded PDF. Do not commit unless the user asks; when
they do, a message like `Add paper "<title>"` is the convention.

`site/cache/` is not in git. Never `git add` anything under it. Never put
anything else in `site/`: it is served to the world, and `--check`
fails if `site/` holds anything but `index.html` and `cache/`.

## Working through the backlog

If `$ARGUMENTS` is `missing` (or the user asks to fill in missing
PDFs), run `./generate.py --missing`. For each paper it lists, first try
again to download it as in step 4 (look for an open copy), using
`./generate.py --attach` on the file you downloaded to a temporary
directory. Ask the user only for those you still cannot get, as in
step 5, a batch of at most ten at a time.
