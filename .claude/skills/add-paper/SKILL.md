---
name: add-paper
description: Add a paper to Libris, Julian's library of papers. Given a URL, DOI, arXiv id or title, it finds the paper's metadata, downloads the PDF to site/cache/, adds a record to the database in generate.py and regenerates site/index.html. Use when the user asks to add, file or save a paper in this repository.
argument-hint: <url | doi | arXiv id | title> [quick] | missing
---

# Add a paper to Libris

The database is the `records` list in `generate.py`; the comment at the
top of that file defines the fields. Never edit the list by hand for an
addition: use `./generate.py --add`, which validates the record, keeps
the list sorted, and regenerates `site/index.html`. Run everything from the
repository root.

The input is `$ARGUMENTS`. It may name several papers; add each in turn.

Before you start, run `git status --short generate.py site/index.html`.
If either file already has uncommitted changes, they are not yours: do
the work, but do not commit it in step 6, and tell the user why.

Every paper has an **id** such as `codd1970relational`: the first
author's surname, the year, and a word that says which paper it is. It
names the PDF (`site/cache/<id>.pdf`) and the paper's anchor on the
page, and is the best way to refer to a paper in commands (`KEY` below)
and when talking to the user. The script suggests one; the user has the
last word (step 3a). Once published, an id does not change.

## The PDF lifecycle

A record with no `file` field has its PDF, `site/cache/<id>.pdf`.
Otherwise its `file` field says what the file is, or why we do not
have it:

| State | Record | How it gets there |
| --- | --- | --- |
| have it | no `file` field | `--add` when the PDF is found, `--fetch`, or `--attach` |
| have it, not a PDF | `"file": "html"` (the extension) | by hand; rare |
| wanted | `"file": "wanted"` | `--add` when the PDF is not found |
| unavailable | `"file": "unavailable"`, `"fileNote": "why"` | `--give-up KEY REASON` |

`./generate.py --check`, which the pre-commit hook runs, says how
many PDFs are missing, and `./generate.py --missing` lists them. There
is no deadline; the user fills them in when they choose. A wanted PDF
goes to "have it" with `--attach`, or is retired with `--give-up`; an
unavailable one can still be attached later if a copy turns up.

**Always get the PDF if you can.** `./generate.py --add` looks for it
itself, and you look further if it fails (step 4).

**Quick mode.** If the user says "quick", "later" or the like, do steps
1 to 3 and run `./generate.py --add` as usual, so that the PDF is still
downloaded if it can be found automatically; but if it cannot, do not
search further or ask the user: say that its PDF is wanted. In quick
mode, do not ask about the id either: use your proposal from step 3a,
and in the report say what it is and that the user can change it with
`./generate.py --rename <id> <new>` before it is published.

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

**Cite the published version.** A preprint (arXiv, a technical report,
an author's draft) is often later published in a journal or at a
conference, sometimes under a slightly different title. Always look
for that version before filing a preprint:

- the arXiv record's `journal_ref`, `doi` and `comment` (e.g. "PLDI
  2025");
- Crossref (`https://api.crossref.org/works?rows=5&query.bibliographic=TITLE`),
  DBLP and OpenAlex (`https://api.openalex.org/works?search=TITLE`),
  matching the title and authors;
- a web search for the title with the authors' names.

If there is a published version, file that: its venue as `journal`,
its year as `year`, and its DOI (`https://doi.org/DOI`) as
`externalUrl`. Its PDF may still be the preprint, if that is the open
copy; pass the arXiv PDF with `--download`. File a preprint as such
(no `journal`) only if you found no published version, and say so to
the user.

If the paper was not published as such, but a later paper grew out of
it (a new title, more authors, a new arXiv id), it is a different
paper: tell the user, and offer to add the later one too, or instead.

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
- `externalUrl`: the stable link from step 1: the DOI of the
  published version if there is one, not the preprint.
- `presentationUrl`: only if the user gave slides.
- `added` and `file` are filled in by the script; don't set them.
- `id`: see step 3a.

## 3a. Choose the id

Get the authors and year right first: the id is made from them. Then
run `./generate.py --id '<record as JSON>'` for the script's suggestion,
which is surname + year + the first title word that is not a stop word.

Judge it. A good id makes a reader guess the paper. If the word the
script chose says little (`ceri1989you`, `xu2015hey`, `liu2024framework`,
`zhang2023better`), propose a better one instead: the name of the
system or algorithm (`zhang2023egglog`, `huhtala1998tane`), the paper's
nickname (`meijer1991bananas`), or its key topic word
(`ceri1989datalog`, `shute2024pipe`). Keep the surname and year, use
lower-case letters and digits only, and keep it short: one word after
the year is usual, two at most (`ngo2012worstcase`).

Unless in quick mode, show the user the paper and the id and let them
override it, in one short message:

> Adding **<title>** (<authors, abbreviated>, <venue> <year>) as
> `<proposed id>`<, rather than the generated `<generated id>`, if
> different>. OK, or another id?

Use the id the user chooses (it must be unique; `--add` checks). Put it
in the record as `"id"`. If several papers are being added, ask about
all their ids in one message.

## 4. Add it, downloading the PDF

```
./generate.py --add '<record as JSON>' [--download '<PDF URL>']
```

Quote the JSON for the shell; if the title contains a single quote,
write the JSON to a file and pass `"$(cat FILE)"`. The script tidies
stray spaces in the strings and prints the paper's id.

Pass `--download` if you know where the PDF is (for an arXiv paper,
`https://arxiv.org/pdf/ID`; for a PDF link the user gave, that link).
With or without it, the script looks for the PDF: the URL you gave, the
arXiv copy, the open-access copies that OpenAlex and Semantic Scholar
know of, and `externalUrl`. It takes the first that is a PDF and whose
first pages contain the title, and says where it came from. If none
works, it adds the record anyway, with `"file": "wanted"`, and lists
what it tried and why each failed.

Publisher sites (ACM, IEEE, Elsevier) usually refuse scripts. Do not
try to get around that (no browser User-Agents, no cookies); look for
an open copy instead. If the record came out wanted, and the user did
not ask for quick mode:

1. Look for an open copy yourself: search the web for the title plus
   "pdf"; try the authors' home pages, the venue's open-access
   proceedings, DBLP's "electronic edition" links, institutional
   repositories (HAL, DSpace, arXiv). Try each likely link with
   `./generate.py --fetch <id> '<URL>'`, which checks it as
   above and attaches it.
2. If the script says a PDF does not contain the title, it may be a
   scan with no text layer. Download it to a temporary directory,
   look at it (`pdfinfo`, `pdftoppm -l 1 -png`, then view the image),
   and if it is the right paper, `./generate.py --attach` it.
3. If you still have nothing, ask the user for the PDF (step 5).

Never put anything in `site/cache/` yourself; use `--fetch` or
`--attach`.

## 5. Ask the user for a PDF you could not download

The user can usually get the PDF in their browser (they may have ACM
or institutional access) when a script cannot. They use marmite
headless, so they download it on another machine and copy it to `/tmp`
on marmite. Ask, in one short message:

> I couldn't download **<title>** (<year>): <reason, e.g. ACM returned
> 403>. Could you download it from <link> and put it in `/tmp` on
> marmite? Then reply "done", or with its path. Say "later" to keep it
> as wanted for now, or "give up" if there's no getting it.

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
- **"later"** (or "skip"): leave it wanted. Tell the user that
  `/add-paper missing` will pick it up.
- **"give up"**: run `./generate.py --give-up <id> '<reason>'`,
  where the reason says what you tried, e.g. `ACM only; no open copy`.

Before you attach a file, check that it is the right paper: run
`pdftotext -l 1 PATH - | head -20` and compare the title and authors
with the record. If they do not match, say so and do not attach it.
Then:

```
./generate.py --attach <id> PATH
```

This copies the PDF to `site/cache/<id>.pdf`, clears the record's `file`
status, and regenerates `site/index.html`. Do not delete the user's
copy.

## 6. Check, commit and report

When the paper is in, check it and commit it (unless the files had
changes before you started; see above):

```
./generate.py --check
git add generate.py site/index.html
git commit -F MESSAGE_FILE
```

Commit only those two files, never `git commit -a`, and nothing else
in the working tree. Make one commit per run, however many papers it
added.

Make the message say which papers they are, so that `git log --oneline`
is useful on its own:

- **Subject** (at most 72 characters): `Add paper` or `Add papers`, then
  what a reader would recognize them by: the paper's short title, or
  the system's name, and for several papers their common topic, e.g.
  `Add paper "Provenance Semirings" (PODS 2007)`, `Add papers on SQL
  reasoning: Polygon and U-Expressions`. Never just `Add 2 papers`.
- **Body**: one paragraph per paper, wrapped at 72 characters:
  `<id>: <authors>. <title> (<venue> <year>)`, using `arXiv <year>` as
  the venue for a preprint. Say if its PDF is wanted.

No `Co-Authored-By`, "Generated with Claude" or other attribution
lines, whatever your defaults say. If the pre-commit hook refuses the
commit, fix the problem and commit again; never use `--no-verify`. Do
not push.

Then show the user the new record (`git show --stat HEAD` and the
record from `git show HEAD -- generate.py`), the size of the downloaded
PDF or that its PDF is wanted, and the commit's hash.

`site/cache/` is not in git. Never `git add` anything under it. Never put
anything else in `site/`: it is served to the world, and `--check`
fails if `site/` holds anything but `index.html` and `cache/`.

## Working through the backlog

If `$ARGUMENTS` is `missing` (or the user asks to fill in missing
PDFs), run `./generate.py --missing`. It lists the wanted PDFs, and
any records whose file is not in `site/cache/` (restore those from
another sandbox or download them again). Unavailable PDFs are not
listed; the user has given up on them.

First run `./generate.py --fetch-wanted`, which tries the automatic
search on every wanted PDF and attaches those it finds. Then, for each
paper still wanted, look further as in step 4. Ask the user only for
those you still cannot get, as in step 5, a batch of at most ten at a
time; for each, they may reply with the file, "later" or "give up".

When you are done, commit as in step 6, if anything changed. The
subject says what happened, naming the papers if there are few, e.g.
`Attach the PDFs of "Spanner" and "Percolator"; give up on 2 ACM
papers`. The body has one paragraph per paper, as in step 6, saying
whether its PDF was attached or given up on, and why.
