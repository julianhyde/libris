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
# Libris: Julian Hyde's personal library of papers.
#
# This file is the database. The list of records between the BEGIN
# RECORDS and END RECORDS markers below is rewritten by this script,
# in canonical form and sorted by year and id, whenever a paper is
# added; keep it in that form if you edit it by hand.
#
# Usage (KEY is a record's id, exact title, or externalUrl):
#   ./generate.py              Regenerate site/index.html.
#   ./generate.py --check      Validate the records, check that they
#                              are in canonical form, that
#                              site/index.html is up to date and
#                              well-formed (its tags balance, its ids
#                              are unique, and its links within the
#                              page resolve) and that site/ holds
#                              nothing else, report files missing from
#                              the cache, and count the papers and the
#                              wanted and unavailable PDFs, all time and
#                              among those added in the 12 months up to
#                              the latest addition. Needs no files in
#                              the cache.
#   ./generate.py --check --repo
#                              As --check, and also check the git
#                              checkout: nothing under site/ but
#                              site/index.html is committed, no build
#                              or download debris is, every
#                              committed file that should have a
#                              license header has one, and none of the
#                              last 10 commits has a "Co-Authored-By:
#                              Claude" line. ./verify, which CI runs,
#                              runs this.
#   ./generate.py --add JSON [--download URL]
#                              Add a record (a JSON object), giving it
#                              an id unless it has one, rewrite this
#                              file and regenerate site/index.html.
#                              Unless the record says "file":
#                              "unavailable", first look for its PDF
#                              (see "Finding PDFs" below), trying URL
#                              first if given. If one is found, it goes
#                              in site/cache/<id>.pdf; if not, the
#                              record gets "file": "wanted". A failed
#                              download never stops the paper being
#                              added.
#   ./generate.py --fetch KEY [URL]
#                              Look for the PDF of record KEY, trying
#                              URL first if given, and attach it if
#                              found. Exits with 1 if none is found.
#   ./generate.py --fetch-wanted
#                              --fetch every wanted PDF.
#   ./generate.py --attach KEY PATH
#                              Copy the PDF at PATH to
#                              site/cache/<id>.pdf, set the record's
#                              "file" to having it, and regenerate
#                              site/index.html. Fails unless PATH is a
#                              PDF.
#   ./generate.py --give-up KEY [REASON]
#                              Mark the PDF of record KEY unavailable,
#                              so that it is no longer reported as
#                              wanted.
#   ./generate.py --missing    List the wanted PDFs, and
#                              the records whose file is not in
#                              site/cache/.
#   ./generate.py --id JSON    Print the id that --add would suggest for
#                              the record.
#   ./generate.py --rename OLD NEW
#                              Change a paper's id from OLD to NEW,
#                              renaming its file in site/cache/. Do this
#                              only before the id has been published:
#                              afterwards it breaks links.
#   ./generate.py --format     Rewrite the records in canonical form.
#
# Fields of a record:
#   id               str, required. Short, unique, and never changed
#                    once given; see "Ids" below.
#   year             int, required. Year of publication.
#   authors          list of str, required. Surnames, in order.
#   title            str, required.
#                    (No string may have leading, trailing or doubled
#                    spaces; --add tidies them.)
#   externalUrl      str, optional. Where the paper came from: a DOI
#                    link, arXiv, or the publisher's or author's page.
#   presentationUrl  str, optional. Slides.
#   journal          str, optional. Venue, e.g. "SIGMOD", "VLDB".
#   added            str, required. Date added, YYYY-MM-DD.
#   file             str, optional. The paper's file in site/cache/.
#                    Absent: we have it, site/cache/<id>.pdf. An
#                    extension other than "pdf", such as "html" or
#                    "ps.gz": we have it, site/cache/<id>.<extension>.
#                    "html" with a source, src/<id>.md: we render
#                    the source to site/cache/<id>.html.
#                    "wanted": we do not have it yet. "unavailable":
#                    we have given up on it.
#   fileNote         str, optional, only if "file" is "wanted" or
#                    "unavailable". Why we do not have the file, e.g.
#                    "ACM only; no open copy".
#
# Ids are in the style of BibTeX keys from Google Scholar: the first
# author's surname, the year, and the first significant word of the
# title, lower case, letters and digits only, e.g. codd1970relational.
# If that is taken, the next significant word is added
# (graefe1993volcanooptimizer); if that is taken too, a letter
# (graefe1993volcanoa). That is only a suggestion: when the first
# significant word says little (ceri1989you), a better word, such as the
# name of the system or the paper's nickname, makes a better id
# (ceri1989datalog), and --add takes an "id" if the record has one. An
# id is fixed once it has been published, even if the author, year or
# title is corrected, because it names the file and appears in URLs
# (site/cache/<id>.pdf and index.html#<id>); before that, --rename can
# change it.
#
# Finding PDFs: the candidates are, in order, the URL given, the arXiv
# PDF (if externalUrl is on arXiv), the open-access copies that OpenAlex
# and Semantic Scholar know of, and externalUrl itself. Each is
# downloaded in turn; the first that is a PDF and whose first pages
# contain the record's title is taken. Publishers that refuse scripts
# (such as ACM) are simply skipped over; this script identifies itself
# honestly and makes no attempt to get around such blocks.
#
# The PDF lifecycle: a paper is added with its PDF, or, if the PDF
# cannot be got at once, with "file": "wanted". --check, and so the
# pre-commit hook, counts them, and --missing lists them.
# --attach or --fetch resolves one; --give-up retires it as
# "unavailable".
#
# Sources: a work we keep as Markdown is src/<id>.md, which is in
# git but not served, and is not under this project's license. Writing
# the page renders each source to site/cache/<id>.html; see
# write_sources.
#
# Only site/ is served (on marmite, by Tomcat). It holds index.html,
# which is in git, and cache/, the PDFs, which is not. Nothing else
# may go in site/: --check fails if it does, so that scripts and other
# private files are never served.
#
import datetime
import filecmp
import html
import html.parser
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
import urllib.request

# BEGIN RECORDS
records = [
    {
        "id": "mccarthy1959lisp",
        "year": 1959,
        "authors": ["McCarthy"],
        "title": "LISP: A Programming System for Symbolic Manipulations",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/612201.612243",
        "journal": "ACM",
        "added": "2025-07-30"
    },
    {
        "id": "mccarthy1960recursive",
        "year": 1960,
        "authors": ["McCarthy"],
        "title": "Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/367177.367199",
        "journal": "ACM",
        "added": "2025-07-30"
    },
    {
        "id": "butz1970hilbert",
        "year": 1970,
        "authors": ["Butz"],
        "title": "Alternative Algorithm for Hilbert's Space-Filling Curve",
        "externalUrl": "https://dl.acm.org/doi/10.1145/3316416.3316423",
        "added": "2017-07-17"
    },
    {
        "id": "codd1970relational",
        "year": 1970,
        "authors": ["Codd"],
        "title": "A Relational Model of Data for Large Shared Data Banks",
        "added": "2019-08-03"
    },
    {
        "id": "wagner1974string",
        "year": 1974,
        "authors": ["Wagner", "Fischer"],
        "title": "The String-to-String Correction Problem",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/321796.321811",
        "journal": "ACM",
        "added": "2024-12-21"
    },
    {
        "id": "gordon1978metalanguage",
        "year": 1978,
        "authors": ["Gordon", "Milner", "Morris", "Newey", "Wadsworth"],
        "title": "A Metalanguage for Interactive Proof in LCF",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/512760.512773",
        "journal": "POPL",
        "added": "2025-10-27"
    },
    {
        "id": "milner1978polymorphism",
        "year": 1978,
        "authors": ["Milner"],
        "title": "A Theory of Type Polymorphism in Programming",
        "added": "2019-01-22"
    },
    {
        "id": "codd1979extending",
        "year": 1979,
        "authors": ["Codd"],
        "title": "Extending the Database Relational Model to Capture More Meaning",
        "added": "2019-08-03"
    },
    {
        "id": "maier1979testing",
        "year": 1979,
        "authors": ["Maier", "Mendelzon", "Sagiv"],
        "title": "Testing implications of data dependencies",
        "externalUrl": "https://dl.acm.org/doi/10.1145/320107.320115",
        "journal": "TODS",
        "added": "2025-11-27"
    },
    {
        "id": "selinger1979access",
        "year": 1979,
        "authors": ["Selinger", "Astrahan", "Chamberlin", "Lorie", "Price"],
        "title": "Access Path Selection in a Relational Database Management System",
        "externalUrl": "https://courses.cs.duke.edu/compsci516/cps216/spring03/papers/selinger-etal-1979.pdf",
        "journal": "SIGMOD",
        "added": "2023-09-16"
    },
    {
        "id": "maier1981incorporating",
        "year": 1981,
        "authors": ["Maier", "Warren"],
        "title": "Incorporating computed relations in relational databases",
        "externalUrl": "https://dl.acm.org/doi/10.1145/582318.582345",
        "journal": "SIGMOD",
        "added": "2025-11-27"
    },
    {
        "id": "damas1982principal",
        "year": 1982,
        "authors": ["Damas", "Milner"],
        "title": "Principal type-schemes for functional programs",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/582153.582176",
        "journal": "SIGPLAN",
        "added": "2025-03-26"
    },
    {
        "id": "klug1982equivalence",
        "year": 1982,
        "authors": ["Klug"],
        "title": "Equivalence of Relational Algebra and Relational Calculus Query Languages Having Aggregate Functions",
        "journal": "ACM",
        "added": "2019-08-03"
    },
    {
        "id": "turner1982recursion",
        "year": 1982,
        "authors": ["Turner"],
        "title": "Recursion Equations as a Programming Language",
        "externalUrl": "https://www.cs.kent.ac.uk/people/staff/dat/krc/recursion_equations.pdf",
        "added": "2022-03-23"
    },
    {
        "id": "hindley1983completeness",
        "year": 1983,
        "authors": ["Hindley"],
        "title": "The Completeness Theorem for Typing Lambda-Terms",
        "added": "2019-01-22"
    },
    {
        "id": "augustsson1985compiling",
        "year": 1985,
        "authors": ["Augustsson"],
        "title": "Compiling Pattern Matching",
        "journal": "LNCS",
        "added": "2022-03-14"
    },
    {
        "id": "turner1985miranda",
        "year": 1985,
        "authors": ["Turner"],
        "title": "Miranda: A non-strict functional language with polymorphic types",
        "externalUrl": "https://dl.acm.org/doi/10.1145/15042.15053",
        "added": "2024-11-16"
    },
    {
        "id": "bancilhon1986magic",
        "year": 1986,
        "authors": ["Bancilhon", "Maier", "Sagiv", "Ullman"],
        "title": "Magic sets and other strange ways to implement logic programs",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/6012.15399",
        "journal": "PODS",
        "added": "2025-12-21"
    },
    {
        "id": "bancilhon1986naive",
        "year": 1986,
        "authors": ["Bancilhon"],
        "title": "Naive Evaluation of Recursively Defined Relations",
        "externalUrl": "https://doi.org/10.1007/978-1-4612-4980-1_17",
        "journal": "On Knowledge Base Management Systems",
        "added": "2021-08-07",
        "file": "unavailable",
        "fileNote": "Springer chapter only; MCC report DB-004-85 not online"
    },
    {
        "id": "blakeley1986efficiently",
        "year": 1986,
        "authors": ["Blakeley", "Larson", "Tompa"],
        "title": "Efficiently Updating Materialized Views",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/16894.16861",
        "journal": "SIGMOD",
        "added": "2021-07-23"
    },
    {
        "id": "turner1986overview",
        "year": 1986,
        "authors": ["Turner"],
        "title": "An overview of Miranda",
        "added": "2024-11-16"
    },
    {
        "id": "agrawal1987alpha",
        "year": 1987,
        "authors": ["Agrawal"],
        "title": "Alpha: An Extension to Relational Algebra to Express a Class of Recursive Queries",
        "journal": "ICDE",
        "added": "2017-12-15"
    },
    {
        "id": "agrawal1987closure",
        "year": 1987,
        "authors": ["Agrawal", "Jagadish"],
        "title": "Direct Algorithms for Computing the Transitive Closure of Database Relations",
        "journal": "VLDB",
        "added": "2017-12-14"
    },
    {
        "id": "bird1987algorithmics",
        "year": 1987,
        "authors": ["Bird", "Meertens"],
        "title": "Two Exercises Found in a Book on Algorithmics",
        "added": "2012-04-17"
    },
    {
        "id": "dayal1987nests",
        "year": 1987,
        "authors": ["Dayal"],
        "title": "Of Nests and Trees: A Unified Approach to Processing Queries That Contain Nested Subqueries, Aggregates, and Quantifiers",
        "journal": "VLDB",
        "added": "2017-06-12"
    },
    {
        "id": "ganski1987optimization",
        "year": 1987,
        "authors": ["Ganski", "Wong"],
        "title": "Optimization of Nested SQL Queries Revisited",
        "added": "2017-03-18"
    },
    {
        "id": "ozsoyoglu1987extending",
        "year": 1987,
        "authors": ["Ozsoyoglu", "Ozsoyoglu", "Matos"],
        "title": "Extending Relational Algebra and Relational Calculus with Set-Valued Attributes and Aggregate Functions",
        "journal": "TODS",
        "added": "2019-08-03"
    },
    {
        "id": "wand1987simple",
        "year": 1987,
        "authors": ["Wand"],
        "title": "A Simple Algorithm and Proof for Type Inference",
        "added": "2019-01-22"
    },
    {
        "id": "debray1988automatic",
        "year": 1988,
        "authors": ["Debray", "Warren"],
        "title": "Automatic Mode Inference for Logic Programs",
        "externalUrl": "https://www.sciencedirect.com/science/article/pii/0743106688900106/pdf",
        "journal": "JLP",
        "added": "2025-12-21"
    },
    {
        "id": "ceri1989datalog",
        "year": 1989,
        "authors": ["Ceri", "Gottlob", "Tanca"],
        "title": "What You Always Wanted to Know About Datalog (And Never Dared to Ask)",
        "externalUrl": "https://www2.cs.sfu.ca/CourseCentral/721/jim/DatalogPaper.pdf",
        "journal": "KDE",
        "added": "2022-03-27"
    },
    {
        "id": "wand1989type",
        "year": 1989,
        "authors": ["Wand"],
        "title": "Type inference for record concatenation and multiple inheritance",
        "externalUrl": "https://www.sciencedirect.com/science/article/pii/089054019190050C",
        "journal": "Information and Computation",
        "added": "2021-09-01"
    },
    {
        "id": "ceri1990deriving",
        "year": 1990,
        "authors": ["Ceri", "Widom"],
        "title": "Deriving Production Rules for Constraint Maintenance",
        "externalUrl": "http://ilpubs.stanford.edu:8090/3/1/1990-3.pdf",
        "journal": "VLDB",
        "added": "2021-06-22"
    },
    {
        "id": "cook1990inheritance",
        "year": 1990,
        "authors": ["Cook", "Hill", "Canning"],
        "title": "Inheritance Is Not Subtyping",
        "externalUrl": "https://www.cs.utexas.edu/~wcook/papers/InheritanceSubtyping90/CookPOPL90.pdf",
        "journal": "POPL",
        "added": "2021-10-28"
    },
    {
        "id": "herlihy1990linearizability",
        "year": 1990,
        "authors": ["Herlihy", "Wing"],
        "title": "Linearizability: A Correctness Condition for Concurrent Objects",
        "journal": "POPL",
        "added": "2020-11-20"
    },
    {
        "id": "freeman1991refinement",
        "year": 1991,
        "authors": ["Freeman", "Pfenning"],
        "title": "Refinement Types for ML",
        "externalUrl": "https://www.cs.cmu.edu/~fp/papers/pldi91.pdf",
        "journal": "PLDI",
        "added": "2026-06-30"
    },
    {
        "id": "graefe1991volcano",
        "year": 1991,
        "authors": ["Graefe", "McKenna"],
        "title": "The Volcano Optimizer Generator",
        "added": "2017-06-06"
    },
    {
        "id": "meijer1991bananas",
        "year": 1991,
        "authors": ["Meijer", "Fokkinga", "Paterson"],
        "title": "Functional Programming with Bananas, Lenses, Envelopes and Barbed Wire",
        "added": "2012-04-16"
    },
    {
        "id": "kaes1992type",
        "year": 1992,
        "authors": ["Kaes"],
        "title": "Type Inference in the Presence of Overloading, Subtyping and Recursive Types",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/141471.141540",
        "journal": "LISP/FP",
        "added": "2025-03-19"
    },
    {
        "id": "pettersson1992patternmatch",
        "year": 1992,
        "authors": ["Pettersson"],
        "title": "A Term Pattern-Match Compiler Inspired by Finite Automata Theory",
        "externalUrl": "https://www.classes.cs.uchicago.edu/archive/2011/spring/22620-1/papers/pettersson92.pdf",
        "journal": "CC",
        "added": "2025-08-01"
    },
    {
        "id": "peytonjones1992imperative",
        "year": 1992,
        "authors": ["Peyton Jones", "Wadler"],
        "title": "Imperative functional programming",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/1993/01/imperative.pdf",
        "journal": "SIGPOPL",
        "added": "2021-03-21"
    },
    {
        "id": "terry1992continuous",
        "year": 1992,
        "authors": ["Terry", "Goldberg", "Nichols", "Oki"],
        "title": "Continuous Queries over Append-Only Databases",
        "journal": "SIGMOD",
        "added": "2020-12-28"
    },
    {
        "id": "wadler1992monads",
        "year": 1992,
        "authors": ["Wadler"],
        "title": "Comprehending Monads",
        "added": "2017-03-24"
    },
    {
        "id": "agrawal1993association",
        "year": 1993,
        "authors": ["Agrawal", "Imielinski", "Swami"],
        "title": "Mining Association Rules between Sets of Items in Large Databases",
        "added": "2017-03-18"
    },
    {
        "id": "cattrall1993widening",
        "year": 1993,
        "authors": ["Cattrall", "Runciman"],
        "title": "Widening the Representational Bottleneck: A Functional Implementation of Relational Programming",
        "added": "2019-08-03"
    },
    {
        "id": "codd1993olap",
        "year": 1993,
        "authors": ["Codd", "Codd", "Salley"],
        "title": "Providing OLAP to User-Analysts: An IT Mandate",
        "externalUrl": "https://www.estgv.ipv.pt/PaginasPessoais/jloureiro/ESI_AID2007_2008/fichas/codd.pdf",
        "added": "2024-04-01"
    },
    {
        "id": "graefe1993volcano",
        "year": 1993,
        "authors": ["Graefe", "McKenna"],
        "title": "Volcano Optimizer Generator: Extensibility and Efficient Search",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/Papers/Volcano-graefe.pdf",
        "added": "2013-05-16"
    },
    {
        "id": "wright1993polymorphism",
        "year": 1993,
        "authors": ["Wright"],
        "title": "Polymorphism for Imperative Languages without Imperative Types",
        "externalUrl": "https://hdl.handle.net/1911/96432",
        "added": "2019-06-25"
    },
    {
        "id": "graefe1994volcano",
        "year": 1994,
        "authors": ["Graefe"],
        "title": "Volcano - An Extensible and Parallel Query Evaluation System",
        "added": "2017-03-24"
    },
    {
        "id": "johnson1994twoq",
        "year": 1994,
        "authors": ["Johnson", "Shasha"],
        "title": "2Q: A Low Overhead High Performance Buffer Management Replacement Algorithm",
        "journal": "VLDB",
        "added": "2017-06-12"
    },
    {
        "id": "mumick1994magic",
        "year": 1994,
        "authors": ["Mumick", "Pirahesh"],
        "title": "Implementation of Magic-sets in a Relational Database System",
        "journal": "SIGMOD",
        "added": "2017-12-15"
    },
    {
        "id": "chaudhuri1995views",
        "year": 1995,
        "authors": ["Chaudhuri", "Krishnamurthy", "Potamianos", "Shim"],
        "title": "Optimizing Queries with Materialized Views",
        "journal": "IEEE",
        "added": "2013-07-09"
    },
    {
        "id": "graefe1995cascades",
        "year": 1995,
        "authors": ["Graefe"],
        "title": "The Cascades Framework for Query Optimization",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/Papers/Cascades-graefe.pdf",
        "journal": "IEEE Data Engineering Bulletin",
        "added": "2021-08-15"
    },
    {
        "id": "gupta1995aggregate",
        "year": 1995,
        "authors": ["Gupta", "Harinarayan", "Quass"],
        "title": "Aggregate-Query Processing in Data Warehousing Environments",
        "journal": "VLDB",
        "added": "2018-11-06"
    },
    {
        "id": "hillebrand1995database",
        "year": 1995,
        "authors": ["Hillebrand", "Kanellakis", "Mairson"],
        "title": "Database Query Languages Embedded in the Typed Lambda Calculus",
        "externalUrl": "https://core.ac.uk/download/pdf/82207453.pdf",
        "added": "2021-06-09"
    },
    {
        "id": "odersky1995overloading",
        "year": 1995,
        "authors": ["Odersky", "Wadler", "Wehr"],
        "title": "A Second Look at Overloading",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/224164.224195",
        "journal": "FPCA",
        "added": "2025-02-02"
    },
    {
        "id": "rajaraman1995templates",
        "year": 1995,
        "authors": ["Rajaraman", "Sagiv", "Ullman"],
        "title": "Answering Queries Using Templates with Binding Patterns",
        "externalUrl": "https://doi.org/10.1145/212433.220199",
        "journal": "PODS",
        "added": "2026-12-05"
    },
    {
        "id": "sheard1995type",
        "year": 1995,
        "authors": ["Sheard", "Nelson"],
        "title": "Type Safe Abstractions Using Program Generators",
        "externalUrl": "https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=8bf5b2a878b5c7251d08f538cd40595c812a947c",
        "added": "2024-12-07"
    },
    {
        "id": "turner1995elementary",
        "year": 1995,
        "authors": ["Turner"],
        "title": "Elementary Strong Functional Programming",
        "added": "2019-08-03"
    },
    {
        "id": "wilson1995allocation",
        "year": 1995,
        "authors": ["Wilson", "Johnstone", "Neely", "Boles"],
        "title": "Dynamic Storage Allocation: A Survey and Critical Review",
        "externalUrl": "https://jyywiki.cn/OS/manuals/malloc-survey.pdf",
        "journal": "IWMM",
        "added": "2025-07-16"
    },
    {
        "id": "yan1995eager",
        "year": 1995,
        "authors": ["Yan", "Larson"],
        "title": "Eager Aggregation and Lazy Aggregation",
        "journal": "VLDB",
        "added": "2018-11-06"
    },
    {
        "id": "chatziantoniou1996querying",
        "year": 1996,
        "authors": ["Chatziantoniou", "Ross"],
        "title": "Querying Multiple Features of Groups in Relational Databases",
        "externalUrl": "https://www.researchgate.net/publication/2446539_Querying_Multiple_Features_of_Groups_in_Relational_Databases",
        "journal": "VLDB",
        "added": "2025-11-13"
    },
    {
        "id": "chen1996tabled",
        "year": 1996,
        "authors": ["Chen", "Warren"],
        "title": "Tabled evaluation with delaying for general logic programs",
        "externalUrl": "https://dl.acm.org/doi/10.1145/227595.227597",
        "journal": "ACM",
        "added": "2022-06-17"
    },
    {
        "id": "colliat1996olap",
        "year": 1996,
        "authors": ["Colliat"],
        "title": "OLAP, Relational, and Multidimensional Database Systems",
        "externalUrl": "https://dl.acm.org/doi/10.1145/234889.234901",
        "added": "2024-04-01"
    },
    {
        "id": "gray1996cube",
        "year": 1996,
        "authors": ["Gray", "Bosworth", "Layman", "Pirahesh"],
        "title": "Data Cube: A Relational Aggregation Operator Generalizing Group-By, Cross-Tab, and Sub-Totals",
        "externalUrl": "https://web.stanford.edu/class/cs345d-01/rl/olap.pdf",
        "journal": "ICDE",
        "added": "2021-07-23"
    },
    {
        "id": "grust1996translating",
        "year": 1996,
        "authors": ["Grust", "Scholl"],
        "title": "Translating OQL into Monoid Comprehensions: Stuck with Nested Loops?",
        "externalUrl": "https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=6f0531f251802c5792cd91b129639da9c80ae272",
        "added": "2025-07-18"
    },
    {
        "id": "kamin1996standard",
        "year": 1996,
        "authors": ["Kamin"],
        "title": "Standard ML as a Meta-Programming Language",
        "externalUrl": "https://loome.cs.illinois.edu/pubs/ml-meta.pdf",
        "added": "2024-12-07"
    },
    {
        "id": "seshadri1996magic",
        "year": 1996,
        "authors": ["Seshadri", "Hellerstein", "Pirahesh", "Leung", "Ramakrishnan", "Srivastava", "Stuckey", "Sudarshan"],
        "title": "Cost-Based Optimizaton for Magic: Algebra and Implementation",
        "journal": "SIGMOD",
        "added": "2017-12-15"
    },
    {
        "id": "wong1996kleisli",
        "year": 1996,
        "authors": ["Wong"],
        "title": "The Kleisli/CPL Extensible Query Optimizer",
        "externalUrl": "http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.31.8314&rep=rep1&type=pdf",
        "added": "2017-03-24"
    },
    {
        "id": "agrawal1997modeling",
        "year": 1997,
        "authors": ["Agrawal", "Gupta", "Sarawagi"],
        "title": "Modeling multidimensional databases",
        "externalUrl": "https://infolab.usc.edu/csci599/Fall2002/paper/I3_agrawal95modeling.pdf",
        "journal": "ICDE",
        "added": "2023-02-11"
    },
    {
        "id": "agrawal1997warehouse",
        "year": 1997,
        "authors": ["Agrawal", "Abbadi", "Singh", "Yurek"],
        "title": "Efficient View Maintenance at Data Warehouses",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/253260.253355",
        "journal": "SIGMOD",
        "added": "2021-07-23"
    },
    {
        "id": "appel1997shrinking",
        "year": 1997,
        "authors": ["Appel", "Jim"],
        "title": "Shrinking Lambda Expressions in Linear Time",
        "externalUrl": "https://www.cs.princeton.edu/~appel/papers/shrink.pdf",
        "journal": "JFP",
        "added": "2024-02-13"
    },
    {
        "id": "gyssens1997foundation",
        "year": 1997,
        "authors": ["Gyssens", "Lakshmanan"],
        "title": "A Foundation for Multi-Dimensional Databases",
        "externalUrl": "https://www.vldb.org/conf/1997/P106.PDF",
        "journal": "VLDB",
        "added": "2024-05-05"
    },
    {
        "id": "hanus1997unified",
        "year": 1997,
        "authors": ["Hanus"],
        "title": "A Unified Computation Model for Functional and Logic Programming",
        "externalUrl": "https://doi.org/10.1145/263699.263710",
        "journal": "POPL",
        "added": "2025-12-23"
    },
    {
        "id": "milner1997definition",
        "year": 1997,
        "authors": ["Milner", "Tofte", "Harper", "MacQueen"],
        "title": "The Definition of Standard ML",
        "added": "2019-01-22"
    },
    {
        "id": "waldo1997distributed",
        "year": 1997,
        "authors": ["Waldo", "Wyant", "Wollrath", "Kendall"],
        "title": "A note on Distributed Computing",
        "added": "2013-07-15"
    },
    {
        "id": "appel1998ssa",
        "year": 1998,
        "authors": ["Appel"],
        "title": "SSA is Functional Programming",
        "journal": "SIGPLAN",
        "added": "2019-08-03"
    },
    {
        "id": "cabibbo1998logical",
        "year": 1998,
        "authors": ["Cabibbo", "Torleone"],
        "title": "A Logical Approach to Multidimensional Databases",
        "externalUrl": "https://www.inf.ufpr.br/carmem/ci087/a-logical-approach-to-multidimensional-dbs.pdf",
        "journal": "EDBT",
        "added": "2026-06-22"
    },
    {
        "id": "gaede1998multidimensional",
        "year": 1998,
        "authors": ["Gaede", "Gunther"],
        "title": "Multidimensional Access Methods",
        "added": "2017-12-14"
    },
    {
        "id": "huhtala1998tane",
        "year": 1998,
        "authors": ["Huhtala", "Karkkainen", "Porkka", "Toivonen"],
        "title": "Efficient Discovery of Functional and Approximate Dependencies Using Partitions",
        "added": "2017-03-18"
    },
    {
        "id": "wong1998kleisli",
        "year": 1998,
        "authors": ["Wong"],
        "title": "Kleisli, a Functional Query System",
        "externalUrl": "https://www.comp.nus.edu.sg/~wongls/psZ/wls-jfp98-3.pdf",
        "journal": "JFP",
        "added": "2022-03-23"
    },
    {
        "id": "boncz1999bottleneck",
        "year": 1999,
        "authors": ["Boncz", "Manegold", "Kersten"],
        "title": "Database architecture optimized for the new bottleneck: Memory access",
        "externalUrl": "https://ir.cwi.nl/pub/11189",
        "journal": "VLDB",
        "added": "2021-06-22"
    },
    {
        "id": "florescu1999limited",
        "year": 1999,
        "authors": ["Florescu", "Levy", "Manolescu", "Suciu"],
        "title": "Query Optimization in the Presence of Limited Access Patterns",
        "externalUrl": "https://doi.org/10.1145/304182.304210",
        "journal": "SIGMOD",
        "added": "2026-12-05"
    },
    {
        "id": "hanson1999scalable",
        "year": 1999,
        "authors": ["Hanson", "Carnes", "Luang", "Konyala", "Noronha", "Parthasarathy", "Park", "Vernon"],
        "title": "Scalable Trigger Processing",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/2002/Papers/hanson-triggers.pdf",
        "journal": "ICDE",
        "added": "2026-01-14"
    },
    {
        "id": "leijen1999domain",
        "year": 1999,
        "authors": ["Leijen", "Meijer"],
        "title": "Domain Specific Embedded Compilers",
        "externalUrl": "https://www.usenix.org/legacy/publications/library/proceedings/dsl99/full_papers/leijen/leijen.pdf",
        "journal": "DSL",
        "added": "2025-07-18"
    },
    {
        "id": "levy1999call",
        "year": 1999,
        "authors": ["Levy"],
        "title": "Call-by-Push-Value: A Subsuming Paradigm",
        "externalUrl": "https://link.springer.com/chapter/10.1007/3-540-48959-2_17",
        "presentationUrl": "http://www.ps.uni-saarland.de/~doczkal/Presentation1.pdf",
        "journal": "TLCA",
        "added": "2021-08-07"
    },
    {
        "id": "peytonjones1999imprecise",
        "year": 1999,
        "authors": ["Peyton Jones", "Reid", "Henderson", "Hoare", "Marlow"],
        "title": "A semantics for imprecise exceptions",
        "externalUrl": "https://doi.org/10.1145/301618.301637",
        "journal": "PLDI",
        "added": "2026-12-03"
    },
    {
        "id": "sulzmann1999type",
        "year": 1999,
        "authors": ["Sulzmann", "Odersky", "Wehr"],
        "title": "Type inference with constrained types",
        "externalUrl": "https://www.cs.tufts.edu/~nr/drop/tapos-final.pdf",
        "journal": "TPOS",
        "added": "2026-01-09"
    },
    {
        "id": "agrawal2000materialized",
        "year": 2000,
        "authors": ["Agrawal", "Chaudhuri", "Narasayya"],
        "title": "Automated Selection of Materialized Views and Indexes for SQL Databases",
        "journal": "SIGMOD",
        "added": "2017-03-18"
    },
    {
        "id": "avnur2000eddies",
        "year": 2000,
        "authors": ["Avnur", "Hellerstein"],
        "title": "Eddies: Continuously Adaptive Query Processing",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/342009.335420",
        "journal": "SIGMOD",
        "added": "2024-05-29"
    },
    {
        "id": "bellamkonda2000analytic",
        "year": 2000,
        "authors": ["Bellamkonda", "Bozkaya", "Ghosh", "Gupta", "Haydu", "Subramanian", "Witkowski"],
        "title": "Analytic Functions in Oracle 8i",
        "externalUrl": "http://infolab.stanford.edu/infoseminar/archive/SpringY2000/speakers/agupta/paper.pdf",
        "added": "2025-11-13"
    },
    {
        "id": "fegaras2000optimizing",
        "year": 2000,
        "authors": ["Fegaras", "Maier"],
        "title": "Optimizing Object Queries Using an Effective Calculus",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/377674.377676",
        "journal": "TODS",
        "added": "2025-06-22"
    },
    {
        "id": "lewis2000implicit",
        "year": 2000,
        "authors": ["Lewis", "Shields", "Meijer", "Launchbury"],
        "title": "Implicit Parameters: Dynamic Scoping with Static Types",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/325694.325708",
        "journal": "POPL",
        "added": "2026-06-22"
    },
    {
        "id": "roy2000multiquery",
        "year": 2000,
        "authors": ["Roy", "Seshadri", "Sudarshan", "Bhobe"],
        "title": "Efficient and Extensible Algorithms for Multi Query Optimization",
        "externalUrl": "https://arxiv.org/pdf/cs/9910021.pdf",
        "journal": "SIGMOD",
        "added": "2024-01-08"
    },
    {
        "id": "goldstein2001views",
        "year": 2001,
        "authors": ["Goldstein", "Larson"],
        "title": "Optimizing Queries using Materialized Views: A Practical, Scalable Solution",
        "journal": "SIGMOD",
        "added": "2017-04-01"
    },
    {
        "id": "halevy2001answering",
        "year": 2001,
        "authors": ["Halevy"],
        "title": "Answering queries using views: A survey",
        "externalUrl": "http://www.cs.columbia.edu/~gravano/Qual/Papers/halevy01.pdf",
        "journal": "VLDB",
        "added": "2013-07-09"
    },
    {
        "id": "madhavan2001cupid",
        "year": 2001,
        "authors": ["Madhavan", "Bernstein", "Rahm"],
        "title": "Generic Schema Matching with Cupid",
        "journal": "VLDB",
        "added": "2017-04-13"
    },
    {
        "id": "novelli2001functional",
        "year": 2001,
        "authors": ["Novelli"],
        "title": "Functional and Embedded Dependency Inference: A Data Mining Point of View",
        "added": "2017-03-18"
    },
    {
        "id": "abramov2002universal",
        "year": 2002,
        "authors": ["Abramov", "Glück"],
        "title": "The universal resolving algorithm and its correctness: inverse computation in a functional language",
        "externalUrl": "https://doi.org/10.1016/S0167-6423(02)00023-0",
        "added": "2025-12-11"
    },
    {
        "id": "cadoli2002combining",
        "year": 2002,
        "authors": ["Cadoli", "Mancini"],
        "title": "Combining Relational Algebra, SQL, Constraint Modelling, and Local Search",
        "externalUrl": "https://arxiv.org/pdf/cs/0601043",
        "journal": "TPLP",
        "added": "2025-12-14"
    },
    {
        "id": "chomicki2002querying",
        "year": 2002,
        "authors": ["Chomicki"],
        "title": "Querying with Intrinsic Preferences",
        "externalUrl": "https://cse.buffalo.edu/~chomicki/papers-edbt02.pdf",
        "journal": "EDBT",
        "added": "2020-08-03"
    },
    {
        "id": "findler2002contracts",
        "year": 2002,
        "authors": ["Findler", "Felleisen"],
        "title": "Contracts for Higher-Order Functions",
        "externalUrl": "https://www2.ccs.neu.edu/racket/pubs/icfp2002-ff.pdf",
        "journal": "ICFP",
        "added": "2026-08-11"
    },
    {
        "id": "fournet2002stack",
        "year": 2002,
        "authors": ["Fournet", "Gordon"],
        "title": "Stack Inspection: Theory and Variants",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/01/MSR-TR-2001-103.pdf",
        "journal": "POPL",
        "added": "2022-04-25"
    },
    {
        "id": "lemire2002wavelet",
        "year": 2002,
        "authors": ["Lemire"],
        "title": "Wavelet-Based Relative Prefix Sum Methods for Range Sum Queries in Data Cubes",
        "journal": "Cascon",
        "added": "2012-04-06"
    },
    {
        "id": "madden2002tag",
        "year": 2002,
        "authors": ["Madden", "Franklin", "Hellerstein"],
        "title": "TAG: a Tiny AGgregation Service for Ad-Hoc Sensor Networks",
        "externalUrl": "https://web.stanford.edu/class/cs240e/papers/madden_tag.pdf",
        "journal": "OSDI",
        "added": "2024-05-29"
    },
    {
        "id": "peytonjones2002secrets",
        "year": 2002,
        "authors": ["Peyton Jones", "Marlow"],
        "title": "Secrets of the Glasgow Haskell Compiler inliner",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/07/inline.pdf",
        "journal": "JFP",
        "added": "2021-05-18"
    },
    {
        "id": "aria2003constraint",
        "year": 2003,
        "authors": ["Aria", "Carro", "Salazar", "Marple", "Gupta"],
        "title": "Constraint Answer Set Programming without Grounding",
        "externalUrl": "https://arxiv.org/pdf/1804.11162.pdf",
        "journal": "TPLP",
        "added": "2022-08-15"
    },
    {
        "id": "chandrasekaran2003telegraphcq",
        "year": 2003,
        "authors": ["Chandrasekaran", "Cooper", "Deshpande", "Franklin", "Hellerstein", "Hong", "Krishnamurthy", "Madden", "Raman", "Reiss", "Shah"],
        "title": "TelegraphCQ: Continuous Dataflow Processing for an Uncertain World",
        "externalUrl": "https://cs.brown.edu/courses/cs227/archives/2015/papers/ss-telegraphcq.pdf",
        "journal": "CIDR",
        "added": "2024-05-29"
    },
    {
        "id": "danvy2003monadic",
        "year": 2003,
        "authors": ["Danvy"],
        "title": "A new one-pass transformation into monadic normal form",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1765931.1765939",
        "journal": "CC",
        "added": "2025-06-22"
    },
    {
        "id": "fagin2003optimal",
        "year": 2003,
        "authors": ["Fagin", "Lotem", "Naor"],
        "title": "Optimal Aggregation Algorithms for Middleware",
        "added": "2017-03-18"
    },
    {
        "id": "meijer2003unifying",
        "year": 2003,
        "authors": ["Meijer", "Schulte"],
        "title": "Unifying Tables, Objects and Documents",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2003/08/XS.pdf",
        "added": "2025-07-18"
    },
    {
        "id": "wadler2003prettier",
        "year": 2003,
        "authors": ["Wadler"],
        "title": "A Prettier Printer",
        "externalUrl": "https://homepages.inf.ed.ac.uk/wadler/papers/prettier/prettier.pdf",
        "added": "2025-06-01"
    },
    {
        "id": "witkowski2003spreadsheets",
        "year": 2003,
        "authors": ["Witkowski", "Bellamkonda", "Bozkaya", "Dorman", "Folkert", "Gupta", "Shen", "Subramian"],
        "title": "Spreadsheets in RDBMS for OLAP",
        "externalUrl": "https://dl.acm.org/doi/10.1145/872757.872767",
        "journal": "SIGMOD",
        "added": "2023-02-15"
    },
    {
        "id": "zuzarte2003winmagic",
        "year": 2003,
        "authors": ["Zuzarte", "Pirahesh", "Ma", "Cheng", "Liu", "Wong"],
        "title": "WinMagic: Subquery Elimination Using Window Aggregation",
        "externalUrl": "https://dl.acm.org/doi/10.1145/872757.872840",
        "journal": "SIGMOD",
        "added": "2017-04-20"
    },
    {
        "id": "cunningham2004pivot",
        "year": 2004,
        "authors": ["Cunningham", "Galindo-Legaria", "Graefe"],
        "title": "PIVOT and UNPIVOT: optimization and execution strategies in an RDBMS",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1316689.1316775",
        "journal": "VLDB",
        "added": "2023-02-15"
    },
    {
        "id": "ford2004parsing",
        "year": 2004,
        "authors": ["Ford"],
        "title": "Parsing Expression Grammars: A Recognition-Based Syntactic Foundation",
        "externalUrl": "https://bford.info/pub/lang/peg.pdf",
        "journal": "POPL",
        "added": "2022-08-29"
    },
    {
        "id": "horner2004additivity",
        "year": 2004,
        "authors": ["Horner", "Song", "Chen"],
        "title": "An analysis of additivity in OLAP systems",
        "externalUrl": "https://dl.acm.org/doi/10.1145/1031763.1031779",
        "journal": "DOLAP",
        "added": "2024-04-30"
    },
    {
        "id": "rizvi2004access",
        "year": 2004,
        "authors": ["Rizvi", "Mendelzon", "Sudarshan", "Roy"],
        "title": "Extending Query Rewriting Techniques for Fine-Grained Access Control",
        "externalUrl": "http://avid.cs.umass.edu/courses/645/s2006/645-paper5.pdf",
        "journal": "SIGMOD",
        "added": "2021-05-10"
    },
    {
        "id": "bruno2005automatic",
        "year": 2005,
        "authors": ["Bruno", "Chaudhuri"],
        "title": "Automatic Physical Database Tuning: A Relaxation-based Approach",
        "added": "2017-03-18"
    },
    {
        "id": "dittrich2005bridging",
        "year": 2005,
        "authors": ["Dittrich", "Kossmann", "Kreutz"],
        "title": "Bridging the gap between OLAP and SQL",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1083592.1083711",
        "journal": "VLDB",
        "added": "2023-02-15"
    },
    {
        "id": "maier2005semantics",
        "year": 2005,
        "authors": ["Maier", "Li", "Tucker", "Tufte", "Papadimos"],
        "title": "Semantics of Data Streams and Operators",
        "added": "2018-11-06"
    },
    {
        "id": "neumann2005dag",
        "year": 2005,
        "authors": ["Neumann"],
        "title": "Efficient Generation and Execution of DAG-Structured Query Graphs",
        "added": "2017-03-18"
    },
    {
        "id": "pottier2005ml",
        "year": 2005,
        "authors": ["Pottier"],
        "title": "A modern eye on ML type inference - Old techniques and recent developments",
        "journal": "APPSEM",
        "added": "2019-01-22"
    },
    {
        "id": "arasu2006cql",
        "year": 2006,
        "authors": ["Arasu", "Babu", "Widom"],
        "title": "The CQL continuous query language: semantic foundations and query execution",
        "journal": "VLDB",
        "added": "2020-12-28"
    },
    {
        "id": "cohen2006aggregates",
        "year": 2006,
        "authors": ["Cohen"],
        "title": "User-Defined Aggregate Functions: Bridging Theory and Practice",
        "journal": "SIGMOD",
        "added": "2018-11-06"
    },
    {
        "id": "srivastava2006isomer",
        "year": 2006,
        "authors": ["Srivastava", "Haas", "Markl", "Megiddo", "Kutsch", "Tran"],
        "title": "ISOMER: Consistent Histogram Construction Using Query Feedback",
        "added": "2017-03-18"
    },
    {
        "id": "coutts2007stream",
        "year": 2007,
        "authors": ["Coutts", "Leschinskiy", "Stewart"],
        "title": "Stream Fusion: From Lists to Streams to Nothing at All",
        "externalUrl": "https://www.cs.tufts.edu/~nr/cs257/archive/duncan-coutts/stream-fusion.pdf",
        "journal": "ICFP",
        "added": "2021-09-20"
    },
    {
        "id": "elhemali2007subqueries",
        "year": 2007,
        "authors": ["Elhemali", "Galindo-Legaria", "Grabs", "Joshi"],
        "title": "Execution Strategies for SQL Subqueries",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/2014/2009/Papers/subquery-proc-elhemali-sigmod07.pdf",
        "journal": "SIGMOD",
        "added": "2024-01-31"
    },
    {
        "id": "flajolet2007hyperloglog",
        "year": 2007,
        "authors": ["Flajolet", "Fusy", "Gandouet", "Meunier"],
        "title": "HyperLogLog: The analysis of a near-optimal cardinality estimation algorithm",
        "journal": "AofA",
        "added": "2017-03-18"
    },
    {
        "id": "green2007provenance",
        "year": 2007,
        "authors": ["Green", "Karvounarakis", "Tannen"],
        "title": "Provenance Semirings",
        "externalUrl": "https://doi.org/10.1145/1265530.1265535",
        "journal": "PODS",
        "added": "2024-09-10"
    },
    {
        "id": "haas2007beauty",
        "year": 2007,
        "authors": ["Haas"],
        "title": "Beauty and the Beast: The Theory and Practice of Information Integration",
        "externalUrl": "http://www.dit.unitn.it/~p2p/RelatedWork/Matching/ICDT_Haas.pdf",
        "journal": "ICDT",
        "added": "2021-01-19"
    },
    {
        "id": "jacox2007spatial",
        "year": 2007,
        "authors": ["Jacox", "Samet"],
        "title": "Spatial Join Techniques",
        "journal": "TODS",
        "added": "2017-12-14"
    },
    {
        "id": "mycroft2007programming",
        "year": 2007,
        "authors": ["Mycroft"],
        "title": "Programming Language Design and Analysis motivated by Hardware Evolution",
        "journal": "SAS",
        "added": "2012-04-23"
    },
    {
        "id": "peytonjones2007comprehensive",
        "year": 2007,
        "authors": ["Peyton Jones", "Wadler"],
        "title": "Comprehensive comprehensions",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2007/09/list-comp.pdf",
        "journal": "Haskell",
        "added": "2021-02-02"
    },
    {
        "id": "romero2007olap",
        "year": 2007,
        "authors": ["Romero", "Abelló"],
        "title": "On the Need of a Reference Algebra for OLAP",
        "externalUrl": "https://www.cs.upc.edu/~aabello/publications/07.algebras.pdf",
        "journal": "DaWaK",
        "added": "2020-08-03"
    },
    {
        "id": "stonebraker2007end",
        "year": 2007,
        "authors": ["Stonebraker", "Madden", "Abadi", "Harizopoulos", "Hachem", "Helland"],
        "title": "The End of an Architectural Era (It’s Time for a Complete Rewrite)",
        "externalUrl": "https://www.vldb.org/conf/2007/papers/industrial/p1150-stonebraker.pdf",
        "journal": "VLDB",
        "added": "2024-05-29"
    },
    {
        "id": "fan2008conditional",
        "year": 2008,
        "authors": ["Fan", "Geerts", "Jia", "Kementsietsidis"],
        "title": "Conditional Functional Dependencies for Capturing Data Inconsistencies",
        "journal": "TODS",
        "added": "2017-03-18"
    },
    {
        "id": "jain2008streaming",
        "year": 2008,
        "authors": ["Jain", "Mishra", "Srinivasan", "Gehrke", "Widom", "Balakrishnan", "Cetintemel", "Cherniak", "Tibbetts", "Zdonik"],
        "title": "Towards a Streaming SQL Standard",
        "externalUrl": "http://cs.brown.edu/~ugur/streamsql.pdf",
        "journal": "VLDB",
        "added": "2021-07-23"
    },
    {
        "id": "olston2008pig",
        "year": 2008,
        "authors": ["Olston", "Reed", "Srivastava", "Kumar", "Tomkins"],
        "title": "Pig Latin: A Not-So-Foreign Language for Data Processing",
        "presentationUrl": "2008-sigmod-pig-latin.ppt",
        "journal": "SIGMOD",
        "added": "2019-08-03"
    },
    {
        "id": "alvaro2009dedalus",
        "year": 2009,
        "authors": ["Alvaro", "Marczak", "Conway", "Hellerstein", "Maier", "Sears"],
        "title": "Dedalus: Datalog in Time and Space",
        "externalUrl": "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2009/EECS-2009-173.pdf",
        "added": "2020-08-04"
    },
    {
        "id": "chaudhuri2009query",
        "year": 2009,
        "authors": ["Chaudhuri"],
        "title": "Query Optimizers: Time to Rethink the Contract?",
        "journal": "SIGMOD",
        "added": "2020-08-03"
    },
    {
        "id": "cohen2009mad",
        "year": 2009,
        "authors": ["Cohen", "Dolan", "Dunlap", "Hellerstein", "Welton"],
        "title": "MAD Skills: New Analysis Practices for Big Data",
        "journal": "VLDB",
        "added": "2017-03-18"
    },
    {
        "id": "hoder2009comparing",
        "year": 2009,
        "authors": ["Hoder", "Voronkov"],
        "title": "Comparing Unification Algorithms in First-Order Theorem Proving",
        "externalUrl": "http://www.cs.man.ac.uk/~hoderk/ubench/unification_full.pdf",
        "presentationUrl": "http://www.cs.man.ac.uk/~hoderk/ubench/presentation.pdf",
        "journal": "KI",
        "added": "2020-05-08"
    },
    {
        "id": "kim2009sort",
        "year": 2009,
        "authors": ["Kim", "Sedlar", "Chhugani", "Kaldewey", "Nguyen", "Di Blas", "Lee", "Satish", "Dubey"],
        "title": "Sort vs. Hash Revisited: Fast Join Implementation on Modern Multi-Core CPUs",
        "journal": "VLDB",
        "added": "2017-03-24"
    },
    {
        "id": "pasumansky2009mdx",
        "year": 2009,
        "authors": ["Pasumansky"],
        "title": "Microsoft OLAP by Mosha Pasumansky",
        "externalUrl": "https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/default.aspx",
        "journal": "Blog",
        "added": "2026-12-13",
        "file": "html"
    },
    {
        "id": "perez2009sparql",
        "year": 2009,
        "authors": ["Pérez", "Arenas", "Gutierrez"],
        "title": "Semantics and Complexity of SPARQL",
        "externalUrl": "https://doi.org/10.1145/1567274.1567278",
        "journal": "TODS",
        "added": "2026-12-03"
    },
    {
        "id": "botan2010secret",
        "year": 2010,
        "authors": ["Botan", "Derakhshan", "Dindar", "Haas", "Miller", "Tatbul"],
        "title": "SECRET: A Model for Analysis of the Execution Semantics of Stream Processing Systems",
        "externalUrl": "https://www.researchgate.net/publication/220538262_SECRET_A_Model_for_Analysis_of_the_Execution_Semantics_of_Stream_Processing_Systems",
        "journal": "VLDB",
        "added": "2021-08-18"
    },
    {
        "id": "garcia2010scalaql",
        "year": 2010,
        "authors": ["Garcia", "Izmaylova", "Schupp"],
        "title": "Extending Scala with Database Query Capability",
        "journal": "JOT",
        "added": "2017-03-24"
    },
    {
        "id": "graefe2010selftuning",
        "year": 2010,
        "authors": ["Graefe", "Kuno"],
        "title": "Self-selecting, self-tuning, incrementally optimized indexes",
        "added": "2017-03-24"
    },
    {
        "id": "melnik2010dremel",
        "year": 2010,
        "authors": ["Melnik", "Gubarev", "Long", "Romer", "Shivakumar", "Tolton", "Vassilakis"],
        "title": "Dremel: Interactive Analysis of Web-Scale Datasets",
        "journal": "VLDB",
        "added": "2012-09-18"
    },
    {
        "id": "ogc2010simplefeatures",
        "year": 2010,
        "authors": ["Open Geospatial Consortium", "Herring"],
        "title": "OpenGIS Implementation Standard for Geographic Information - Simple feature access - Part 2: SQL Option",
        "added": "2017-06-27"
    },
    {
        "id": "peng2010percolator",
        "year": 2010,
        "authors": ["Peng", "Dabek"],
        "title": "Large-scale Incremental Processing Using Distributed Transactions and Notifications",
        "journal": "USENIX",
        "added": "2017-06-06"
    },
    {
        "id": "re2010cardinality",
        "year": 2010,
        "authors": ["Ré", "Suciu"],
        "title": "Understanding Cardinality Estimation using Entropy Maximization",
        "journal": "PODS",
        "added": "2017-03-18"
    },
    {
        "id": "tarkoma2010bloom",
        "year": 2010,
        "authors": ["Tarkoma", "Rothenberg", "Lagerspetz"],
        "title": "Theory and Practice of Bloom Filters in Distributed Systems",
        "journal": "CIEEE",
        "added": "2012-07-20"
    },
    {
        "id": "alvaro2011bloom",
        "year": 2011,
        "authors": ["Alvaro", "Conway", "Hellerstein", "Marczak"],
        "title": "Consistency Analysis in Bloom: a CALM and Collected Approach",
        "externalUrl": "https://dsf.berkeley.edu/papers/cidr11-bloom.pdf",
        "journal": "CIDR",
        "added": "2020-08-04"
    },
    {
        "id": "graefe2011join",
        "year": 2011,
        "authors": ["Graefe"],
        "title": "New algorithms for join and grouping operations",
        "added": "2017-03-24"
    },
    {
        "id": "iso2011sql",
        "year": 2011,
        "authors": ["ISO"],
        "title": "SQL",
        "externalUrl": "https://drive.google.com/file/d/1DNQdcwgf34_aurM9YhQj-n6X62iWrygw/view",
        "added": "2021-08-20"
    },
    {
        "id": "kulkarni2011temporal",
        "year": 2011,
        "authors": ["Kulkarni", "Michels"],
        "title": "Temporal features in SQL:2011",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2380776.2380786",
        "journal": "sql",
        "added": "2021-01-21"
    },
    {
        "id": "lee2011ysmart",
        "year": 2011,
        "authors": ["Lee", "Luo", "Huai", "Wang", "He", "Zhang"],
        "title": "YSmart: Yet Another SQL-to-MapReduce Translator",
        "journal": "ICDCS",
        "added": "2017-03-24"
    },
    {
        "id": "meijer2011corelational",
        "year": 2011,
        "authors": ["Meijer", "Bierman"],
        "title": "A co-Relational Model of Data for Large Shared Data Banks",
        "externalUrl": "https://dl.acm.org/doi/10.1145/1952746.1961297",
        "journal": "Queue",
        "added": "2024-05-10"
    },
    {
        "id": "odersky2011scala",
        "year": 2011,
        "authors": ["Odersky"],
        "title": "Scala by Example",
        "added": "2012-04-22"
    },
    {
        "id": "ohori2011sml",
        "year": 2011,
        "authors": ["Ohori", "Ueno"],
        "title": "Making standard ML a practical database programming language",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2034773.2034815",
        "journal": "ICFP",
        "added": "2021-12-31"
    },
    {
        "id": "shapiro2011crdt",
        "year": 2011,
        "authors": ["Shapiro", "Preguiça", "Baquero", "Zawirski"],
        "title": "Conflict-free Replicated Data Types",
        "externalUrl": "https://hal.inria.fr/hal-00932836/file/CRDTs_SSS-2011.pdf",
        "journal": "SSS",
        "added": "2014-05-13"
    },
    {
        "id": "bailis2012causal",
        "year": 2012,
        "authors": ["Bailis", "Fekete", "Ghodsi", "Hellerstein", "Stoica"],
        "title": "The Potential Dangers of Causal Consistency and an Explicit Solution",
        "journal": "SOCC",
        "added": "2012-10-12"
    },
    {
        "id": "corbett2012spanner",
        "year": 2012,
        "authors": ["Corbett", "Dean", "Epstein", "Fikes", "Frost", "Furman", "Ghemawat", "Gubarev", "Heiser", "Hochschild", "Hsieh", "Kanthak", "Kogan", "Li", "Lloyd", "Melnik", "Mwaura", "Nagle", "Quinlan", "Rao", "Rolig", "Saito", "Szymaniak", "Taylor", "Wang", "Woodford"],
        "title": "Spanner: Google's Globally-Distributed Database",
        "journal": "OSDI",
        "added": "2012-09-17"
    },
    {
        "id": "diallo2012discovering",
        "year": 2012,
        "authors": ["Diallo", "Novelli", "Petit"],
        "title": "Discovering (frequent) constant conditional functional dependencies",
        "added": "2017-03-18"
    },
    {
        "id": "garnockjones2012type",
        "year": 2012,
        "authors": ["Garnock-Jones"],
        "title": "Type Inference for ML",
        "externalUrl": "https://www.ccs.neu.edu/home/amal/course/7480-s12/inference-notes.pdf",
        "added": "2020-08-23"
    },
    {
        "id": "henglein2012discrimination",
        "year": 2012,
        "authors": ["Henglein"],
        "title": "Generic top-down discrimination for sorting and partitioning in linear time",
        "externalUrl": "https://www.cs.ox.ac.uk/projects/utgp/school/henglein2012c.pdf",
        "journal": "JFP",
        "added": "2026-09-06"
    },
    {
        "id": "hueske2012opening",
        "year": 2012,
        "authors": ["Hueske", "Peters", "Sax", "Rheinländer", "Bergmann", "Krettek", "Tzoumas"],
        "title": "Opening the Black Boxes in Data Flow Optimization",
        "journal": "VLDB",
        "added": "2017-03-18"
    },
    {
        "id": "marcel2012leveraging",
        "year": 2012,
        "authors": ["Marcel"],
        "title": "Leveraging query logs for user-centric OLAP",
        "externalUrl": "https://hal.archives-ouvertes.fr/tel-01170937/document",
        "added": "2020-08-03"
    },
    {
        "id": "morton2012dynamic",
        "year": 2012,
        "authors": ["Morton", "Bunker", "Mackinlay", "Morton", "Stolte"],
        "title": "Dynamic Workload Driven Data Integration in Tableau",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2213836.2213961",
        "journal": "SIGMOD",
        "added": "2024-04-01"
    },
    {
        "id": "ngo2012worstcase",
        "year": 2012,
        "authors": ["Ngo", "Porat", "Re", "Rudra"],
        "title": "Worst-case Optimal Join Algorithms",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3180143",
        "journal": "PODS",
        "added": "2024-06-15"
    },
    {
        "id": "szlichta2012order",
        "year": 2012,
        "authors": ["Szlichta", "Godfrey", "Gryz"],
        "title": "Fundamentals of Order Dependencies",
        "externalUrl": "https://doi.org/10.14778/2350229.2350241",
        "journal": "VLDB",
        "added": "2026-12-05"
    },
    {
        "id": "eriksen2013server",
        "year": 2013,
        "authors": ["Eriksen"],
        "title": "Your Server as a Function",
        "externalUrl": "https://monkey.org/~marius/funsrv.pdf",
        "added": "2022-05-02"
    },
    {
        "id": "martin2013supporting",
        "year": 2013,
        "authors": ["Martin"],
        "title": "Supporting Efficient Aggregation in a Task-Based STM",
        "added": "2013-09-12"
    },
    {
        "id": "mcsherry2013differential",
        "year": 2013,
        "authors": ["McSherry", "Murray", "Isaacs", "Isard"],
        "title": "Differential dataflow",
        "externalUrl": "http://research.microsoft.com/pubs/176693/differentialdataflow.pdf",
        "journal": "CIDR",
        "added": "2021-08-07"
    },
    {
        "id": "moerkotte2013enumeration",
        "year": 2013,
        "authors": ["Moerkotte", "Fender", "Eich"],
        "title": "On the Correct and Complete Enumeration of the Core Search Space",
        "externalUrl": "https://dl.acm.org/doi/abs/10.1145/2463676.2465314",
        "journal": "SIGMOD",
        "added": "2021-03-17"
    },
    {
        "id": "murray2013naiad",
        "year": 2013,
        "authors": ["Murray", "McSherry", "Isaacs", "Isard", "Barham", "Abadi"],
        "title": "Naiad: A Timely Dataflow System",
        "journal": "SOSP",
        "added": "2019-02-03"
    },
    {
        "id": "armbrust2014functional",
        "year": 2014,
        "authors": ["Armbrust"],
        "title": "Functional Query Optimization with Spark SQL",
        "journal": "ScalaDays",
        "added": "2014-06-19"
    },
    {
        "id": "cai2014changes",
        "year": 2014,
        "authors": ["Cai", "Giarusso", "Rendel", "Ostermmann"],
        "title": "A theory of changes for higher-order languages: incrementalizing λ-calculi by static differentiation",
        "externalUrl": "https://arxiv.org/pdf/1312.0658.pdf",
        "journal": "PLDI",
        "added": "2021-11-14"
    },
    {
        "id": "ileana2014reformulations",
        "year": 2014,
        "authors": ["Ileana", "Cautis", "Deutsch", "Katsis"],
        "title": "Complete yet practical search for minimal query reformulations under constraints",
        "externalUrl": "http://cseweb.ucsd.edu/~ikatsis/publications/sigmod14.pdf",
        "journal": "SIGMOD",
        "added": "2021-03-17"
    },
    {
        "id": "rheinlander2014sofa",
        "year": 2014,
        "authors": ["Rheinländer", "Heise", "Hueske", "Leser", "Naumann"],
        "title": "SOFA: An Extensible Logical Optimizer for UDF-heavy Dataflows",
        "journal": "SIGMOD",
        "added": "2017-03-18"
    },
    {
        "id": "simhadri2014decorrelation",
        "year": 2014,
        "authors": ["Simhadri", "Ramachandra", "Chaitanya", "Guravannavar", "Sudarshan"],
        "title": "Decorrelation of User Defined Function Invocations in Queries",
        "externalUrl": "https://www.cse.iitb.ac.in/~sudarsha/Pubs-dir/uudf.pdf",
        "journal": "ICDE",
        "added": "2024-01-31"
    },
    {
        "id": "zhang2014general",
        "year": 2014,
        "authors": ["Zhang", "Myers"],
        "title": "Toward General Diagnosis of Static Errors",
        "externalUrl": "https://www.cs.cornell.edu/andru/papers/diagnostic/popl14.pdf",
        "journal": "POPL",
        "added": "2022-07-27"
    },
    {
        "id": "zhang2014painless",
        "year": 2014,
        "authors": ["Zhang"],
        "title": "Towards a Painless Index for Spatial Objects",
        "journal": "TODS",
        "added": "2017-07-17"
    },
    {
        "id": "akidau2015dataflow",
        "year": 2015,
        "authors": ["Akidau", "Bradshaw", "Chambers", "Chernyak", "Fernandez-Moctezuma", "Lax", "McVeety", "Mills", "Perry", "Schmidt", "Whittle"],
        "title": "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing",
        "externalUrl": "https://storage.googleapis.com/pub-tools-public-publication-data/pdf/43864.pdf",
        "journal": "VLDB",
        "added": "2021-08-07"
    },
    {
        "id": "alexandrov2015implicit",
        "year": 2015,
        "authors": ["Alexandrov", "Kunft", "Katsifodimos", "Schüler", "Thamsen", "Kao", "Herb", "Markl"],
        "title": "Implicit Parallelism through Deep Language Embedding",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2723372.2750543",
        "journal": "SIGMOD",
        "added": "2021-08-16"
    },
    {
        "id": "alhelw2015cte",
        "year": 2015,
        "authors": ["Al-Helw", "Raghavan", "Soliman", "Caragea", "Gu", "Petropoulos"],
        "title": "Optimization of Common Table Expressions in MPP Database Systems",
        "externalUrl": "http://www.vldb.org/pvldb/vol8/p1704-elhelw.pdf",
        "journal": "VLDB",
        "added": "2021-05-18"
    },
    {
        "id": "aref2015logicblox",
        "year": 2015,
        "authors": ["Aref", "Cate", "Green", "Kimelfeld", "Olteanu", "Pasalic", "Veldhuizen", "Washburn"],
        "title": "Design and Implementation of the LogicBlox System",
        "externalUrl": "https://www.cs.ox.ac.uk/dan.olteanu/papers/logicblox-sigmod15.pdf",
        "journal": "SIGMOD",
        "added": "2024-12-01"
    },
    {
        "id": "gomes2015beta",
        "year": 2015,
        "authors": ["Gomes", "Amann", "Santanche"],
        "title": "Beta Algebra Towards a Relational Algebra for Graph Analysis",
        "journal": "EDBT",
        "added": "2017-12-14"
    },
    {
        "id": "green2015live",
        "year": 2015,
        "authors": ["Green", "Olteanu", "Washburn"],
        "title": "Live Programming in the LogicBlox System: A MetaLogiQL Approach",
        "externalUrl": "https://vldb.org/pvldb/vol8/p1782-green.pdf",
        "journal": "VLDB",
        "added": "2024-09-10"
    },
    {
        "id": "heise2015meteor",
        "year": 2015,
        "authors": ["Heise", "Rheinländer", "Leich", "Leser", "Naumann"],
        "title": "Meteor/Sopremo: An Extensible Query Language and Operator Model",
        "added": "2017-03-18"
    },
    {
        "id": "kleppmann2015kafka",
        "year": 2015,
        "authors": ["Kleppmann", "Kreps"],
        "title": "Kafka, Samza and the UNIX Philosophy of Distributed Data",
        "added": "2017-03-18"
    },
    {
        "id": "leis2015good",
        "year": 2015,
        "authors": ["Leis", "Boncz", "Gubichev", "Kemper", "Mirchev", "Neumann"],
        "title": "How Good Are Query Optimizers, Really?",
        "externalUrl": "https://15721.courses.cs.cmu.edu/spring2019/papers/24-costmodels/p204-leis.pdf",
        "journal": "VLDB",
        "added": "2020-08-19"
    },
    {
        "id": "nguyen2015join",
        "year": 2015,
        "authors": ["Nguyen", "Aref", "Bravenboer", "Kollias", "Ngo", "Re", "Rudra"],
        "title": "Join Processing for Graph Patterns: An Old Dog with New Tricks",
        "externalUrl": "https://arxiv.org/pdf/1503.04169",
        "added": "2024-12-01"
    },
    {
        "id": "scheibli2015qe3d",
        "year": 2015,
        "authors": ["Scheibli", "Dinse", "Boehm"],
        "title": "QE3D: Interactive Visualization and Exploration of Complex, Distributed Query Plans",
        "added": "2017-03-24"
    },
    {
        "id": "xu2015knobs",
        "year": 2015,
        "authors": ["Xu", "Jin", "Fan", "Zhou", "Pasupathy", "Talwadker"],
        "title": "Hey, you have given me too many knobs!",
        "journal": "FSE",
        "added": "2017-03-18"
    },
    {
        "id": "aberger2016emptyheaded",
        "year": 2016,
        "authors": ["Aberger", "Tu", "Olukotun", "Re"],
        "title": "EmptyHeaded: A Relational Engine for Graph Processing",
        "externalUrl": "https://arxiv.org/pdf/1503.02368",
        "journal": "SIGMOD",
        "added": "2024-12-01"
    },
    {
        "id": "arntzenius2016datafun",
        "year": 2016,
        "authors": ["Arntzenius", "Krishnaswami"],
        "title": "Datafun: a functional Datalog",
        "externalUrl": "https://www.cl.cam.ac.uk/~nk480/datafun.pdf",
        "journal": "ICFP",
        "added": "2021-11-28"
    },
    {
        "id": "bakke2016expressive",
        "year": 2016,
        "authors": ["Bakke", "Karger"],
        "title": "Expressive Query Construction through Direct Manipulation of Nested Relational Results",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2882903.2915210",
        "journal": "SIGMOD",
        "added": "2024-06-26"
    },
    {
        "id": "camacho2016pigreuse",
        "year": 2016,
        "authors": ["Camacho-Rodríguez", "Colazzo", "Herschel", "Manolescu", "Chowdury"],
        "title": "PigReuse: A Reuse-based Optimizer for Pig Latin",
        "externalUrl": "https://inria.hal.science/hal-01353891/document",
        "journal": "CIKM",
        "added": "2024-01-08"
    },
    {
        "id": "kuijpers2016olap",
        "year": 2016,
        "authors": ["Kuijpers", "Vaisman"],
        "title": "A formal algebra for OLAP",
        "added": "2020-08-03"
    },
    {
        "id": "madsen2016flix",
        "year": 2016,
        "authors": ["Madsen", "Yee", "Lhoták"],
        "title": "From Datalog to FLIX: A Declarative Language for Fixed Points on Lattices",
        "externalUrl": "https://flix.dev/paper/pldi2016.pdf",
        "journal": "PLDI",
        "added": "2021-12-17"
    },
    {
        "id": "moustafa2016datalography",
        "year": 2016,
        "authors": ["Moustafa", "Papavasileiou", "Yocum", "Deutsch"],
        "title": "Datalography: Scaling Datalog Graph Analytics on Graph Processing Systems",
        "journal": "ICBD",
        "added": "2017-12-14"
    },
    {
        "id": "pathirage2016distributed",
        "year": 2016,
        "authors": ["Pathirage", "Plale"],
        "title": "Distributed Streaming SQL",
        "added": "2017-03-18"
    },
    {
        "id": "shaikhha2016push",
        "year": 2016,
        "authors": ["Shaikhha", "Dashti", "Koch"],
        "title": "Push vs. Pull-Based Loop Fusion in Query Engines",
        "externalUrl": "https://arxiv.org/pdf/1610.09166",
        "added": "2026-09-16"
    },
    {
        "id": "trummer2016parametric",
        "year": 2016,
        "authors": ["Trummer", "Koch"],
        "title": "Multi-Objective Parametric Query Optimization",
        "journal": "SIGMOD",
        "added": "2020-01-25"
    },
    {
        "id": "wongsuphasawat2016compassql",
        "year": 2016,
        "authors": ["Wongsuphasawat", "Moritz", "Anand", "Mackinlay", "Howe", "Heer"],
        "title": "Towards A General-Purpose Query Language for Visualization Recommendation",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2939502.2939506",
        "journal": "HILDA",
        "added": "2024-04-01"
    },
    {
        "id": "akidau2017foundations",
        "year": 2017,
        "authors": ["Akidau"],
        "title": "Foundations of Streaming SQL",
        "journal": "QConSF",
        "added": "2018-02-18"
    },
    {
        "id": "chu2017cosette",
        "year": 2017,
        "authors": ["Chu", "Wang", "Weitz", "Cheung"],
        "title": "Cosette: An Automated Prover for SQL",
        "journal": "CIDR",
        "added": "2017-08-28"
    },
    {
        "id": "dhamdhere2017analyza",
        "year": 2017,
        "authors": ["Dhamdhere", "McCurley", "Nahmias", "Sundarajan", "Yan"],
        "title": "Analyza: Exploring Data with Conversation",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3025171.3025227",
        "journal": "IUI",
        "added": "2023-01-25"
    },
    {
        "id": "ertl2017hyperloglog",
        "year": 2017,
        "authors": ["Ertl"],
        "title": "New cardinality estimation algorithms for HyperLogLog sketches",
        "added": "2017-03-18"
    },
    {
        "id": "hellerstein2017ground",
        "year": 2017,
        "authors": ["Hellerstein", "Sreekanti", "Gonzalez", "Dalton", "Dey", "Nag", "Ramachandran", "Arora", "Bhattacharyya", "Das", "Donsky", "Fierro", "She", "Steinbach", "Subramanian", "Sun"],
        "title": "Ground: A Data Context Service",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "id": "mavlyutov2017dependency",
        "year": 2017,
        "authors": ["Mavlyutov", "Curino", "Asipov", "Cudre-Mauroux"],
        "title": "Dependency-Driven Analytics: a Compass for Uncharted Data Oceans",
        "journal": "CIDR",
        "added": "2017-04-01"
    },
    {
        "id": "neumann2017joins",
        "year": 2017,
        "authors": ["Neumann", "Leis", "Kemper"],
        "title": "The Complete Story of Joins (in HyPer)",
        "externalUrl": "http://btw2017.informatik.uni-stuttgart.de/slidesandpapers/F1-10-37/paper_web.pdf",
        "added": "2024-04-15"
    },
    {
        "id": "palkar2017weld",
        "year": 2017,
        "authors": ["Palkar", "Thomas", "Sanbhag", "Narayanan", "Pirk", "Schwarzkopf", "Amarasinghe", "Zaharia"],
        "title": "Weld: A Common Runtime for High Performance Data Analytics",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "id": "passing2017sql",
        "year": 2017,
        "authors": ["Passing", "Then", "Hubig", "Lang", "Schreier", "Gunnemann", "Kemper", "Neumann"],
        "title": "SQL- and Operator-centric Data Analytics in Relational Main-Memory Databases",
        "externalUrl": "https://openproceedings.org/2017/conf/edbt/paper-36.pdf",
        "journal": "EDBT",
        "added": "2024-05-03"
    },
    {
        "id": "pavlo2017selfdriving",
        "year": 2017,
        "authors": ["Pavlo", "Angulo", "Arulraj", "Lin", "Lin", "Ma", "Menon", "Mowry", "Perron", "Quah", "Santurkar", "Tomasic", "Toor", "Van Aken", "Wang", "Wu", "Xian", "Zhang"],
        "title": "Self-Driving Database Management Systems",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "id": "ramachandra2017froid",
        "year": 2017,
        "authors": ["Ramachandra", "Park", "Emani", "Halverson", "Galindo-Legaria", "Cunningham"],
        "title": "Froid: Optimization of Imperative Programs in a Relational Database",
        "externalUrl": "https://www.vldb.org/pvldb/vol11/p432-ramachandra.pdf",
        "journal": "VLDB",
        "added": "2020-10-09"
    },
    {
        "id": "shaikh2017streamingcube",
        "year": 2017,
        "authors": ["Shaikh", "Kitagawa"],
        "title": "StreamingCube: A Unified Framework for Stream Processing and OLAP Analysis",
        "added": "2018-01-21"
    },
    {
        "id": "aberger2018levelheaded",
        "year": 2018,
        "authors": ["Aberger", "Lamb", "Olukotun", "Ré"],
        "title": "LevelHeaded: A Unified Engine for Business Intelligence and Linear Algebra Querying",
        "externalUrl": "https://dawn.cs.stanford.edu/pubs/aberger-icde2018.pdf",
        "journal": "ICDE",
        "added": "2020-08-03"
    },
    {
        "id": "begoli2018calcite",
        "year": 2018,
        "authors": ["Begoli", "Camacho", "Hyde", "Mior", "Lemire"],
        "title": "Apache Calcite: A Foundational Framework for Optimized Query Processing Over Heterogeneous Data Sources",
        "journal": "SIGMOD",
        "added": "2018-03-01"
    },
    {
        "id": "bellomarini2018vadalog",
        "year": 2018,
        "authors": ["Bellomarini", "Sallinger", "Gottlob"],
        "title": "The Vadalog System: Datalog-based Reasoning for Knowledge Graphs",
        "externalUrl": "https://doi.org/10.14778/3213880.3213888",
        "journal": "VLDB",
        "added": "2026-11-30"
    },
    {
        "id": "herbst2018sequences",
        "year": 2018,
        "authors": ["Herbst"],
        "title": "Sequences yet functions: The dual nature of data stream processing",
        "added": "2018-11-06"
    },
    {
        "id": "parreaux2018comprehending",
        "year": 2018,
        "authors": ["Parreaux"],
        "title": "Comprehending Monoids with Class",
        "externalUrl": "https://lptk.github.io/programming/2018/10/04/comprehending-monoids-with-class.html",
        "journal": "ICFP",
        "added": "2021-09-16",
        "file": "html"
    },
    {
        "id": "sakanashi2018transformation",
        "year": 2018,
        "authors": ["Sakanashi", "Sakai"],
        "title": "Transformation of Combinatorial Optimization Problems Written in Extended SQL into Constraint Problems",
        "externalUrl": "https://www.trs.css.i.nagoya-u.ac.jp/~sakai/papers/PPDP2018.pdf",
        "journal": "PPDP",
        "added": "2025-12-14"
    },
    {
        "id": "sax2018streams",
        "year": 2018,
        "authors": ["Sax", "Wang", "Weidlich", "Freytag"],
        "title": "Streams and Tables: Two Sides of the Same Coin",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3242153.3242155",
        "journal": "BIRTE",
        "added": "2021-01-21"
    },
    {
        "id": "alvarezpicallo2019fixing",
        "year": 2019,
        "authors": ["Alvarez Picallo", "Eyers-Taylor", "Peyton Jones", "Ong"],
        "title": "Fixing incremental computation",
        "externalUrl": "https://arxiv.org/pdf/1811.06069.pdf",
        "journal": "ESOP",
        "added": "2021-08-07"
    },
    {
        "id": "begoli2019onesql",
        "year": 2019,
        "authors": ["Begoli", "Akidau", "Hueske", "Hyde", "Knight", "Knowles"],
        "title": "One SQL to Rule Them All - an Efficient and Syntactically Idiomatic Approach to Management of Streams and Tables",
        "presentationUrl": "https://s.apache.org/streaming-sql-apachecon-na-2019",
        "journal": "SIGMOD",
        "added": "2019-07-19"
    },
    {
        "id": "hellerstein2019serverless",
        "year": 2019,
        "authors": ["Hellerstein", "Faleiro", "Gonzalez", "Schleier-Smith", "Sreekanti", "Tumanov", "Wu"],
        "title": "Serverless Computing: One Step Forward, Two Steps Back",
        "journal": "CIDR",
        "added": "2019-01-22"
    },
    {
        "id": "idreos2019design",
        "year": 2019,
        "authors": ["Idreos", "Dayan", "Qin", "Akmanalp", "Hilgard", "Ross", "Lennon", "Jain", "Gupta", "Zhu"],
        "title": "Design Continuums and the Path Toward Self-Designing Key-Value Stores that Know and Learn",
        "externalUrl": "http://cidrdb.org/cidr2019/papers/p143-idreos-cidr19.pdf",
        "journal": "CIDR",
        "added": "2021-05-18"
    },
    {
        "id": "tang2019intermittent",
        "year": 2019,
        "authors": ["Tang"],
        "title": "Intermittent Query Processing",
        "journal": "VLDB",
        "added": "2020-01-25"
    },
    {
        "id": "arntzenius2020seminaive",
        "year": 2020,
        "authors": ["Arntzenius", "Krishnaswami"],
        "title": "Seminaïve Evaluation for a Higher-Order Functional Language",
        "externalUrl": "https://www.cl.cam.ac.uk/~nk480/seminaive-datafun.pdf",
        "journal": "POPL",
        "added": "2021-08-19"
    },
    {
        "id": "bittmann2020twizzler",
        "year": 2020,
        "authors": ["Bittmann", "Alvaro", "Mehra", "Long", "Miller"],
        "title": "Twizzler: a Data-Centric OS for Non-Volatile Memory",
        "externalUrl": "https://www.ssrc.ucsc.edu/media/pubs/290fdd42d433318fb376ae0381db4e7bc6ed1ae5.pdf",
        "journal": "USENIX ATC",
        "added": "2023-06-22"
    },
    {
        "id": "do2020sort",
        "year": 2020,
        "authors": ["Do", "Graefe"],
        "title": "Sort-based grouping and aggregation",
        "externalUrl": "https://arxiv.org/pdf/2010.00152.pdf",
        "journal": "VLDB",
        "added": "2021-01-19"
    },
    {
        "id": "duta2020compiling",
        "year": 2020,
        "authors": ["Duta", "Hirn", "Grust"],
        "title": "Compiling PL/SQL Away",
        "externalUrl": "http://cidrdb.org/cidr2020/papers/p1-duta-cidr20.pdf",
        "journal": "CIDR",
        "added": "2020-10-09"
    },
    {
        "id": "hilprecht2020deepdb",
        "year": 2020,
        "authors": ["Hilprecht", "Molina", "Schmidt", "Kersting", "Kulessa", "Binnig"],
        "title": "DeepDB: Learn from Data, not Queries!",
        "externalUrl": "http://www.vldb.org/pvldb/vol13/p992-hilprecht.pdf",
        "journal": "VLDB",
        "added": "2021-08-18"
    },
    {
        "id": "rowling2020ickabog",
        "year": 2020,
        "authors": ["Rowling"],
        "title": "The Ickabog",
        "added": "2020-08-03",
        "file": "html"
    },
    {
        "id": "valdron2020constraint",
        "year": 2020,
        "authors": ["Valdron", "Pu"],
        "title": "Data Driven Relational Constraint Programming",
        "externalUrl": "https://kenpu.ca/static/pdfs/Data_Constraint_Programming.pdf",
        "journal": "IRI",
        "added": "2025-11-27"
    },
    {
        "id": "voropai2020hybrid",
        "year": 2020,
        "authors": ["Voropai"],
        "title": "Hybrid Ontology-Oriented Programming for Semi-Structured Data Processing",
        "externalUrl": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3555711",
        "added": "2025-12-23"
    },
    {
        "id": "akidau2021watermarks",
        "year": 2021,
        "authors": ["Akidau", "Begoli", "Chernyak", "Hueske", "Knight", "Knowles", "Mills", "Sotolongo"],
        "title": "Watermarks in Stream Processing Systems: Semantics and Comparative Analysis of Apache Flink and Google Cloud Dataflow",
        "externalUrl": "https://vldb.org/pvldb/vol14/p3135-begoli.pdf",
        "journal": "VLDB",
        "added": "2019-08-22"
    },
    {
        "id": "grandi2021temporal",
        "year": 2021,
        "authors": ["Grandi", "Mandreoli", "Matoglia", "Penzo"],
        "title": "Unleashing the power of querying streaming data in a temporal database world: A relational algebra approach",
        "externalUrl": "https://doi.org/10.1016/j.is.2021.101872",
        "journal": "Information Systems",
        "added": "2021-09-21"
    },
    {
        "id": "kohn2021lolepops",
        "year": 2021,
        "authors": ["Kohn", "Leis", "Neumann"],
        "title": "Building Advanced SQL Analytics From Low-Level Plan Operators",
        "externalUrl": "http://db.in.tum.de/~kohn/papers/lolepops-sigmod21.pdf",
        "journal": "SIGMOD",
        "added": "2021-08-10"
    },
    {
        "id": "schiavio2021language",
        "year": 2021,
        "authors": ["Schiavio", "Bonetta", "Binder"],
        "title": "Language-Agnostic Integrated Queries in a Managed Polyglot Runtime",
        "externalUrl": "http://www.vldb.org/pvldb/vol14/p1414-schiavio.pdf",
        "journal": "VLDB",
        "added": "2021-05-18"
    },
    {
        "id": "wang2021tempura",
        "year": 2021,
        "authors": ["Wang", "Zeng", "Huang", "Chen", "Cui", "Wang", "Liu", "Fan", "Qu", "Hou", "Guan", "Li", "Zhou"],
        "title": "Tempura: A General Cost-Based Optimizer Framework for Incremental Data Processing",
        "externalUrl": "https://kai-zeng.github.io/papers/tempura-vldb2021.pdf",
        "journal": "VLDB",
        "added": "2020-12-28"
    },
    {
        "id": "abokhamis2022convergence",
        "year": 2022,
        "authors": ["Abo Khamis", "Ngo", "Pichler", "Suciu", "Wang"],
        "title": "Convergence of Datalog over (Pre-) Semirings",
        "externalUrl": "https://arxiv.org/pdf/2105.14435.pdf",
        "journal": "PODS",
        "added": "2023-03-12"
    },
    {
        "id": "budiu2022dbsp",
        "year": 2022,
        "authors": ["Budiu", "McSherry", "Ryzhyk", "Tannen"],
        "title": "DBSP: Automatic Incremental View Maintenance for Rich Query Languages",
        "externalUrl": "https://arxiv.org/abs/2203.16684",
        "added": "2023-02-07"
    },
    {
        "id": "gilray2022slog",
        "year": 2022,
        "authors": ["Gilray", "Sahebolamri", "Kumar", "Micinski"],
        "title": "Higher-Order, Data-Parallel Structured Deduction",
        "externalUrl": "https://arxiv.org/abs/2211.11573",
        "added": "2026-11-29"
    },
    {
        "id": "hanus2022logic",
        "year": 2022,
        "authors": ["Hanus"],
        "title": "From Logic to Functional Logic Programs",
        "externalUrl": "https://arxiv.org/pdf/2205.06841",
        "journal": "TPLP",
        "added": "2025-12-11"
    },
    {
        "id": "kraft2022actors",
        "year": 2022,
        "authors": ["Kraft", "Kazhamiaka", "Bailis", "Zaharia"],
        "title": "Data-Parallel Actors: A Programming Model for Scalable Query Serving Systems",
        "externalUrl": "https://www.usenix.org/system/files/nsdi22-paper-kraft.pdf",
        "journal": "NSDI",
        "added": "2022-09-08"
    },
    {
        "id": "pacak2022functional",
        "year": 2022,
        "authors": ["Pacak", "Erdweg"],
        "title": "Functional Programming with Datalog",
        "externalUrl": "https://drops.dagstuhl.de/storage/00lipics/lipics-vol222-ecoop2022/LIPIcs.ECOOP.2022.7/LIPIcs.ECOOP.2022.7.pdf",
        "journal": "ECOOP",
        "added": "2024-12-01"
    },
    {
        "id": "stanford2022safe",
        "year": 2022,
        "authors": ["Stanford"],
        "title": "Safe Programming over Distributed Streams",
        "externalUrl": "https://www.cis.upenn.edu/~castan/doc/2022/dissertation.pdf",
        "journal": "Dissertation",
        "added": "2022-09-24"
    },
    {
        "id": "zhang2022relational",
        "year": 2022,
        "authors": ["Zhang", "Wang", "Willsey", "Tatlock"],
        "title": "Relational E-matching",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3498696",
        "journal": "POPL",
        "added": "2024-06-18"
    },
    {
        "id": "akidau2023difference",
        "year": 2023,
        "authors": ["Akidau", "Barbier", "Cseri", "Hueske", "Jones", "Lionheart", "Mills", "Pauliukevich", "Probst", "Semmler", "Sotolongo", "Zhang"],
        "title": "What’s the Difference? Incremental Processing with Change Queries in Snowflake",
        "externalUrl": "https://liuyehcf.github.io/resources/paper/Incremental-Processing-with-Change-Queries-in-Snowflake.pdf",
        "journal": "SIGMOD",
        "added": "2023-08-22"
    },
    {
        "id": "bhanuka2023flow",
        "year": 2023,
        "authors": ["Bhanuka", "Parreaux", "Binder", "Brachthäuser"],
        "title": "Getting into the Flow: Towards Better Type Error Messages for Constraint-Based Type Inference",
        "externalUrl": "https://doi.org/10.1145/3622812",
        "journal": "OOPSLA",
        "added": "2025-07-22"
    },
    {
        "id": "fent2023asymptotically",
        "year": 2023,
        "authors": ["Fent", "Moerkotte", "Neumann"],
        "title": "Asymptotically Better Query Optimization Using Indexed Algebra",
        "externalUrl": "http://131.159.16.103/~fent/papers/p2755-fent.pdf",
        "journal": "VLDB",
        "added": "2023-08-08"
    },
    {
        "id": "hellerstein2023compiler",
        "year": 2023,
        "authors": ["Hellerstein", "Laddad", "Milano", "Power", "Samuel"],
        "title": "Invited Paper: Initial Steps Toward a Compiler for Distributed Programs",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3584684.3597272",
        "journal": "ApPLIED",
        "added": "2024-09-16"
    },
    {
        "id": "kuschewski2023btrblocks",
        "year": 2023,
        "authors": ["Kuschewski", "Alhomssi", "Sauerwein", "Leis"],
        "title": "BtrBlocks: Efficient Columnar Compression for Data Lakes",
        "externalUrl": "https://www.cs.cit.tum.de/fileadmin/w00cfj/dis/papers/btrblocks.pdf",
        "journal": "SIGMOD",
        "added": "2024-05-15"
    },
    {
        "id": "libkin2023sql",
        "year": 2023,
        "authors": ["Libkin", "Peterfreund"],
        "title": "SQL Nulls and Two-Valued Logic",
        "externalUrl": "https://www.pure.ed.ac.uk/ws/portalfiles/portal/341639713/SQL_Nulls_LIBKIN_DOA03092022_AFV_CC_BY.pdf",
        "journal": "PODS",
        "added": "2024-04-15"
    },
    {
        "id": "madsen2023unification",
        "year": 2023,
        "authors": ["Madsen", "van de Pol", "Henriksen"],
        "title": "Fast and Efficient Boolean Unification for Hindley-Milner-Style Type and Effect Systems",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3622816",
        "journal": "OOPSLA2",
        "added": "2025-03-23"
    },
    {
        "id": "sanca2023analytical",
        "year": 2023,
        "authors": ["Sanca", "Ailamaki"],
        "title": "Analytical Engines With Context-Rich Processing: Towards Efficient Next-Generation Analytics",
        "externalUrl": "https://arxiv.org/pdf/2212.07517.pdf",
        "journal": "ICDE",
        "added": "2023-07-31"
    },
    {
        "id": "verwiebe2023windows",
        "year": 2023,
        "authors": ["Verwiebe", "Grulich", "Traub", "Markl"],
        "title": "Survey of window types for aggregation in stream processing systems",
        "externalUrl": "https://link.springer.com/article/10.1007/s00778-022-00778-6",
        "journal": "VLDB",
        "added": "2023-02-21"
    },
    {
        "id": "zhang2023egglog",
        "year": 2023,
        "authors": ["Zhang", "Wang", "Flatt", "Cao", "Zucker", "Rosenthal", "Tatlock", "Willsey"],
        "title": "Better Together: Unifying Datalog and Equality Saturation",
        "externalUrl": "https://arxiv.org/abs/2304.04332",
        "journal": "PLDI",
        "added": "2024-02-13"
    },
    {
        "id": "huang2024aggregation",
        "year": 2024,
        "authors": ["Huang", "Damalapati", "Wu"],
        "title": "Aggregation Consistency Errors in Semantic Layers and How to Avoid Them",
        "externalUrl": "https://arxiv.org/pdf/2307.00417",
        "added": "2024-06-23"
    },
    {
        "id": "huang2024lightweight",
        "year": 2024,
        "authors": ["Huang", "Wu"],
        "title": "Lightweight Materialization for Fast Dashboards Over Joins",
        "externalUrl": "https://arxiv.org/pdf/2308.12480",
        "journal": "SIGMOD",
        "added": "2024-06-23"
    },
    {
        "id": "hyde2024measures",
        "year": 2024,
        "authors": ["Hyde", "Fremlin"],
        "title": "Measures in SQL",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3626246.3653374",
        "journal": "SIGMOD",
        "added": "2024-06-18"
    },
    {
        "id": "kiselyov2024metaocaml",
        "year": 2024,
        "authors": ["Kiselyov"],
        "title": "MetaOCaml: Ten Years Later",
        "externalUrl": "https://okmij.org/ftp/meta-programming/design-10.pdf",
        "journal": "FLOPS",
        "added": "2025-11-28"
    },
    {
        "id": "laddad2024suki",
        "year": 2024,
        "authors": ["Laddad", "Cheung", "Hellerstein"],
        "title": "Suki: Choreographed Distributed Dataflow in Rust",
        "externalUrl": "https://arxiv.org/pdf/2406.14733v1",
        "added": "2024-06-27"
    },
    {
        "id": "liu2024udf",
        "year": 2024,
        "authors": ["Liu", "Arulaj", "Orso"],
        "title": "A Framework For Inferring Properties of User-Defined Functions",
        "externalUrl": "https://dl.acm.org/doi/10.1145/3597503.3639147",
        "journal": "ICSE",
        "added": "2024-06-28"
    },
    {
        "id": "neumann2024critique",
        "year": 2024,
        "authors": ["Neumann", "Leis"],
        "title": "A Critique of Modern SQL And A Proposal Towards A Simple and Expressive Query Language",
        "externalUrl": "https://www.cidrdb.org/cidr2024/papers/p48-neumann.pdf",
        "journal": "CIDR",
        "added": "2024-04-15"
    },
    {
        "id": "ngom2024mallet",
        "year": 2024,
        "authors": ["Ngom", "Kraska"],
        "title": "Mallet: SQL Dialect Translation with LLM Rule Generation",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3663742.3663973",
        "journal": "SIGMOD",
        "added": "2024-06-17"
    },
    {
        "id": "patel2024lotus",
        "year": 2024,
        "authors": ["Patel", "Guestrin", "Jha", "Zaharia"],
        "title": "LOTUS: Enabling Semantic Queries with LLMs Over Tables of Unstructured and Structured Data",
        "externalUrl": "https://arxiv.org/pdf/2407.11418v1",
        "added": "2024-11-04"
    },
    {
        "id": "power2024wrapping",
        "year": 2024,
        "authors": ["Power", "Achalla", "Cottone", "Macasaet", "Hellerstein"],
        "title": "Wrapping Rings in Lattices: An Algebraic Symbiosis of Incremental View Maintenance and Eventual Consistency",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3642976.3653031",
        "journal": "PaPoC",
        "added": "2024-06-15"
    },
    {
        "id": "rajan2024welding",
        "year": 2024,
        "authors": ["Rajan", "Rastogi", "Lal"],
        "title": "Welding Natural Language Queries to Analytics IRs with LLMs",
        "externalUrl": "https://www.cidrdb.org/cidr2024/papers/p79-rajan.pdf",
        "journal": "CIDR",
        "added": "2024-02-09"
    },
    {
        "id": "segeljakt2024aqualang",
        "year": 2024,
        "authors": ["Segeljakt", "Haridi", "Carbone"],
        "title": "AquaLang: A Dataflow Programming Language",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3629104.3666030",
        "journal": "DEBS",
        "added": "2024-09-13"
    },
    {
        "id": "shute2024pipe",
        "year": 2024,
        "authors": ["Shute", "Bales", "Brown", "Browne", "Dolphin", "Kudtarkar", "Litvinov", "Ma", "Morcos", "Shen", "Wilhite", "Wu", "Yu"],
        "title": "SQL Has Problems. We Can Fix Them: Pipe Syntax In SQL",
        "externalUrl": "https://www.vldb.org/pvldb/vol17/p4051-shute.pdf",
        "journal": "VLDB",
        "added": "2024-09-16"
    },
    {
        "id": "zeng2024columnar",
        "year": 2024,
        "authors": ["Zeng", "Hui", "Shen", "Pavlo", "McKinney", "Zhang"],
        "title": "An Empirical Evaluation of Columnar Storage Formats",
        "externalUrl": "https://www.vldb.org/pvldb/vol17/p148-zeng.pdf",
        "journal": "VLDB",
        "added": "2024-05-15"
    },
    {
        "id": "he2025ivm",
        "year": 2025,
        "authors": ["He"],
        "title": "Bridging the gap between Incremental View Maintenance and Query Plan",
        "externalUrl": "https://qiyanghe1998.github.io/static/files/ivm-report.pdf",
        "added": "2025-05-05"
    },
    {
        "id": "power2025free",
        "year": 2025,
        "authors": ["Power", "Koutris", "Hellerstein"],
        "title": "The Free Termination Property of Queries Over Time",
        "externalUrl": "https://arxiv.org/pdf/2502.00222",
        "added": "2025-02-06"
    },
    {
        "id": "zhao2025flowlog",
        "year": 2025,
        "authors": ["Zhao", "Yu", "Rao", "Frisk", "Fan", "Koutris"],
        "title": "FlowLog: Efficient and Extensible Datalog via Incrementality",
        "externalUrl": "https://arxiv.org/pdf/2511.00865",
        "added": "2025-11-17"
    },
    {
        "id": "zhao2025polygon",
        "year": 2025,
        "authors": ["Zhao", "Wang", "Wang"],
        "title": "Polygon: Symbolic Reasoning for SQL using Conflict-Driven Under-Approximation Search",
        "externalUrl": "https://doi.org/10.1145/3729303",
        "journal": "PLDI",
        "added": "2026-11-29"
    },
    {
        "id": "aref2026rel",
        "year": 2026,
        "authors": ["Aref", "Guagliardo", "Kastrinis", "Libkin", "Marsault", "Martens", "McGrath", "Murlak", "Nystrom", "Peterfreund", "Rogers", "Sirangelo", "Vrgoč", "Zhao", "Zreika"],
        "title": "Rel: A Programming Language for Relational Data",
        "externalUrl": "https://arxiv.org/pdf/2504.10323v2",
        "added": "2026-09-11"
    },
    {
        "id": "brucato2026deql",
        "year": 2026,
        "authors": ["Brucato", "Kholodkov", "Little", "Mayer", "Nguyen"],
        "title": "DeQL: A Decision Query Language for Prescriptive Analytics over Relational Data",
        "externalUrl": "https://arxiv.org/pdf/2606.19751",
        "added": "2026-11-12"
    },
    {
        "id": "ding2026uexpressions",
        "year": 2026,
        "authors": ["Ding", "Wang", "Jiang", "Chen", "Li", "Piskac"],
        "title": "Bound to be Complete: Efficient Verification for SQL Equivalence via U-Expressions",
        "externalUrl": "https://arxiv.org/abs/2611.28516",
        "added": "2026-11-29"
    },
    {
        "id": "lindner2026window",
        "year": 2026,
        "authors": ["Lindner", "Naumann", "Lerner"],
        "title": "Window Function Optimization: Co-Evaluation and Other Techniques",
        "externalUrl": "https://doi.org/10.14778/3836663.3836706",
        "journal": "VLDB",
        "added": "2026-12-04"
    },
    {
        "id": "shute2026semantic",
        "year": 2026,
        "authors": ["Shute", "Zheng", "Kudtarkar"],
        "title": "Semantic Data Modeling, Graph Query, and SQL, Together at Last?",
        "externalUrl": "https://vldb.org/cidrdb/papers/2026/p11-shute.pdf",
        "journal": "CIDR",
        "added": "2025-12-21"
    },
]
# END RECORDS

DIR = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(DIR, 'site')
CACHE = os.path.join(SITE, 'cache')
# Works kept as Markdown, rendered to site/cache/<id>.html.
SRC = os.path.join(DIR, 'src')
INDEX = os.path.join(SITE, 'index.html')
# The only entries allowed in site/.
SITE_ENTRIES = {'index.html', 'cache'}
SELF = os.path.abspath(__file__)
# The markers around the records list in this file.
BEGIN_RECORDS = '# BEGIN RECORDS\n'
END_RECORDS = '# END RECORDS\n'
# Committed files that need no license header: legal texts, a file
# with no comment syntax, a generated page, Claude Code skills, which
# must begin with their front matter, and sources, which are their
# authors' work and not under our license.
LICENSE_EXEMPT = ['LICENSE', 'NOTICE', '.gitignore', 'site/index.html']
LICENSE_EXEMPT_DIRS = ['.claude/', 'src/']
LICENSE_TEXT = 'Licensed under the Apache License, Version 2.0'
# Commits must not credit Claude as a co-author. --repo checks this
# many of the most recent commits.
CLAUDE_TRAILER = re.compile(r'^co-authored-by:\s*claude', re.I | re.M)
RECENT_COMMITS = 10
# Files that must never be committed: build and download debris.
NEVER_COMMIT = [r'(^|/)__pycache__/', r'\.pyc$', r'\.part$', r'~$']
REPO_URL = 'https://github.com/julianhyde/libris'

FIELDS = ['id', 'year', 'authors', 'title', 'externalUrl',
          'presentationUrl', 'journal', 'added', 'file', 'fileNote']
REQUIRED = ['id', 'year', 'authors', 'title', 'added']
STRING_FIELDS = ['id', 'title', 'externalUrl', 'presentationUrl',
                 'journal', 'added', 'file', 'fileNote']
# Values of "file" that say we do not have the file.
FILE_STATES = ['wanted', 'unavailable']
FILE_STATES_TEXT = ' or '.join(f'"{x}"' for x in FILE_STATES)
# Largest file that will be downloaded.
MAX_DOWNLOAD_BYTES = 200 * 1024 * 1024

# Title words that are skipped when making an id.
ID_STOP_WORDS = {
    'a', 'about', 'an', 'and', 'are', 'as', 'at', 'be', 'beyond', 'by',
    'can', 'do', 'does', 'for', 'from', 'how', 'i', 'in', 'into', 'is',
    'it', 'its', 'new', 'not', 'of', 'on', 'or', 'over', 'part', 'really',
    'the', 'to', 'toward', 'towards', 'using', 'versus', 'via', 'vs', 'we',
    'what', 'when', 'why', 'with', 'yet'}
ID_PATTERN = r'[a-z][a-z0-9]{0,39}'


def sort_key(r):
    """Records are sorted by year, then id. The id is unique and does not
    change, so a record does not move when its title is corrected."""
    return (r['year'], r['id'])


def normalize_title(t):
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


def ascii_words(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.findall(r'[a-z0-9]+', s.lower())


def make_id(r, taken):
    """Returns a new id for r, not in taken; see "Ids" above."""
    surname = r['authors'][0].split(',')[0]
    base = ''.join(ascii_words(surname)) + str(r['year'])
    words = ([w for w in ascii_words(r['title']) if w not in ID_STOP_WORDS]
             or ['paper'])
    first = base + words[0]
    candidates = [first]
    if len(words) > 1:
        candidates.append(first + words[1])
    candidates += [first + c for c in 'abcdefghijklmnopqrstuvwxyz']
    for c in candidates:
        if c not in taken and re.fullmatch(ID_PATTERN, c):
            return c
    die([f'cannot make an id for "{r["title"]}"; give one'])


def file_name(r):
    """The name of r's file in site/cache/."""
    return f'{r["id"]}.{file_extension(r)}'


def file_extension(r):
    """The extension of r's file in site/cache/, if we have it."""
    return r.get('file', 'pdf')


def file_expected(r):
    """Whether r says that we have its file ("file" is not a state)."""
    return r.get('file') not in FILE_STATES


def file_present(r):
    """Whether r's file is expected and actually is in site/cache/."""
    return (file_expected(r)
            and os.path.exists(os.path.join(CACHE, file_name(r))))


def wanted(recs):
    """Returns the records whose PDF is wanted."""
    return [r for r in recs if r.get('file') == 'wanted']


def recent(recs):
    """The records added in the 12 months up to the latest addition.

    The window ends at the latest 'added' date, not today, so that the
    page depends only on the records and does not go stale."""
    if not recs:
        return []
    latest = datetime.date.fromisoformat(max(r['added'] for r in recs))
    start = (latest - datetime.timedelta(days=365)).isoformat()
    return [r for r in recs if r['added'] > start]


def stats(recs):
    """Counts of papers, wanted PDFs and unavailable PDFs, as text."""
    n = len(recs)
    wanted_ = sum(r.get('file') == 'wanted' for r in recs)
    unavailable = sum(r.get('file') == 'unavailable' for r in recs)
    return (f'{n} paper{"" if n == 1 else "s"}, '
            f'{wanted_} wanted, {unavailable} unavailable PDFs')


def find_record(recs, key):
    """Returns the record whose id, title or externalUrl is key."""
    found = [r for r in recs if r['id'] == key]
    if not found:
        k = normalize_title(key)
        found = [r for r in recs
                 if key == r.get('externalUrl')
                 or normalize_title(r['title']) == k]
    if len(found) != 1:
        die([f'{len(found)} records match "{key}"; give the id, exact '
             f'title or externalUrl'])
    return found[0]


def tidy(r):
    """Removes leading, trailing and doubled spaces from r's strings."""
    def t(v):
        return re.sub(r'\s+', ' ', v).strip() if isinstance(v, str) else v
    for k, v in r.items():
        r[k] = [t(x) for x in v] if isinstance(v, list) else t(v)


def is_date(v):
    """Whether v is a valid date string, YYYY-MM-DD."""
    if not (isinstance(v, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', v)):
        return False
    try:
        datetime.date.fromisoformat(v)
        return True
    except ValueError:
        return False


def validate(recs):
    """Returns a list of error messages."""
    errors = []
    ids = {}
    titles = {}
    urls = {}
    for r in recs:
        name = r.get('id') or r.get('title') or repr(r)
        for k in REQUIRED:
            if k not in r:
                errors.append(f'{name}: missing "{k}"')
        for k in r:
            if k not in FIELDS:
                errors.append(f'{name}: unknown field "{k}"')
        if not isinstance(r.get('year'), int):
            errors.append(f'{name}: year must be an int')
        a = r.get('authors')
        if (not isinstance(a, list) or not a
                or not all(isinstance(x, str) and x for x in a)):
            errors.append(f'{name}: authors must be a non-empty list '
                          f'of non-empty strings')
        for k in STRING_FIELDS:
            if k in r and not (isinstance(r[k], str) and r[k]):
                errors.append(f'{name}: {k} must be a non-empty string '
                              f'(omit it if unknown)')
        for k, v in r.items():
            for x in (v if isinstance(v, list) else [v]):
                if isinstance(x, str) and re.sub(r'\s+', ' ', x).strip() != x:
                    errors.append(f'{name}: {k} has leading, trailing or '
                                  f'doubled spaces: {x!r}')
        i = r.get('id')
        if isinstance(i, str):
            if not re.fullmatch(ID_PATTERN, i):
                errors.append(f'{name}: id must be lower-case letters and '
                              f'digits, starting with a letter, at most '
                              f'40 characters')
            if i in ids:
                errors.append(f'{name}: id is also used by "{ids[i]}"')
            ids[i] = r.get('title')
        if not is_date(r.get('added')):
            errors.append(f'{name}: added must be a date, YYYY-MM-DD')
        if 'file' in r and r['file'] not in FILE_STATES and (
                not re.fullmatch(r'[a-z0-9]+(\.[a-z0-9]+)?', str(r['file']))
                or r['file'] == 'pdf'):
            errors.append(f'{name}: file must be '
                          f'{FILE_STATES_TEXT}, '
                          f'or an extension other than "pdf", e.g. "ps.gz"')
        if 'fileNote' in r and file_expected(r):
            errors.append(f'{name}: fileNote is only allowed if file is '
                          f'{FILE_STATES_TEXT}')
        t = normalize_title(r.get('title', ''))
        if t in titles:
            errors.append(f'{name}: duplicate title (see {titles[t]})')
        titles[t] = name
        u = r.get('externalUrl')
        if u:
            if u in urls:
                errors.append(f'{name}: externalUrl is also used by '
                              f'{urls[u]}')
            urls[u] = name
    return errors


def format_records(recs):
    """Returns the Python source of the records list."""
    lines = ['records = [']
    for r in sorted(recs, key=sort_key):
        lines.append('    {')
        keys = [k for k in FIELDS if k in r]
        for i, k in enumerate(keys):
            v = json.dumps(r[k], ensure_ascii=False)
            comma = ',' if i < len(keys) - 1 else ''
            lines.append(f'        "{k}": {v}{comma}')
        lines.append('    },')
    lines.append(']')
    return '\n'.join(lines) + '\n'


def write_records(recs):
    src = read_self()
    i = src.index(BEGIN_RECORDS) + len(BEGIN_RECORDS)
    j = src.index(END_RECORDS)
    src = src[:i] + format_records(recs) + src[j:]
    with open(SELF, 'w', encoding='utf-8') as f:
        f.write(src)


def read_self():
    with open(SELF, encoding='utf-8') as f:
        return f.read()


def check_source(recs):
    """Returns errors if the records list in this file is not exactly
    what format_records would write: sorted, and in canonical form."""
    if recs != sorted(recs, key=sort_key):
        return ['records are not sorted; run ./generate.py --format']
    src = read_self()
    i = src.index(BEGIN_RECORDS) + len(BEGIN_RECORDS)
    j = src.index(END_RECORDS)
    if src[i:j] != format_records(recs):
        return ['records are not in canonical form; run '
                './generate.py --format']
    return []


class PageChecker(html.parser.HTMLParser):
    """Checks that a page's tags balance, that its ids are unique, and
    that its links within the page (href="#...") resolve."""
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'source', 'track', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = set()
        self.links = []
        self.errors = []

    def error_at(self, msg):
        self.errors.append(f'site/index.html:{self.getpos()[0]}: {msg}')

    def note(self, attrs):
        a = dict(attrs)
        i = a.get('id')
        if i is not None:
            if i in self.ids:
                self.error_at(f'duplicate id "{i}"')
            self.ids.add(i)
        h = a.get('href')
        if h and h.startswith('#'):
            self.links.append((self.getpos()[0], h[1:]))

    def handle_starttag(self, tag, attrs):
        self.note(attrs)
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.note(attrs)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            self.error_at(f'end tag for void element <{tag}>')
        elif self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            top = f'<{self.stack[-1]}>' if self.stack else 'nothing'
            self.error_at(f'</{tag}> closes {top}')
            if tag in self.stack:
                while self.stack.pop() != tag:
                    pass

    def check(self, text):
        """Returns the errors in the page text."""
        self.feed(text)
        self.close()
        if self.stack:
            self.error_at(f'unclosed <{">, <".join(self.stack)}>')
        for line, target in self.links:
            if target not in self.ids:
                self.errors.append(f'site/index.html:{line}: link to '
                                   f'"#{target}", which is not on the page')
        return self.errors


def check_repo():
    """Returns errors in what git tracks: files under site/ other than
    index.html, debris, and files without a license header."""
    try:
        out = subprocess.run(['git', 'ls-files', '-z'], cwd=DIR,
                             capture_output=True, text=True,
                             check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        return [f'--repo needs a git checkout: {e}']
    errors = []
    for f in sorted(x for x in out.split('\0') if x):
        if f.startswith('site/') and f != 'site/index.html':
            errors.append(f'{f}: only site/index.html may be committed '
                          f'under site/')
        elif any(re.search(p, f) for p in NEVER_COMMIT):
            errors.append(f'{f}: must not be committed')
        elif not (f in LICENSE_EXEMPT
                  or f.startswith(tuple(LICENSE_EXEMPT_DIRS))
                  or has_license_header(f)):
            errors.append(f'{f}: no license header')
    return errors


def check_commits():
    """Returns errors for recent commits that credit Claude as a
    co-author."""
    try:
        out = subprocess.run(['git', 'log', f'-{RECENT_COMMITS}',
                              '--format=%h %s%x00%B%x01'], cwd=DIR,
                             capture_output=True, text=True,
                             check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        return [f'--repo needs a git checkout: {e}']
    errors = []
    for c in out.split('\x01'):
        if '\x00' in c:
            subject, body = c.strip('\n').split('\x00', 1)
            if CLAUDE_TRAILER.search(body):
                errors.append(f'commit {subject}: has a "Co-Authored-By: '
                              f'Claude" line')
    return errors


def has_license_header(f):
    """Whether the committed file f has a license header near its
    start. A file deleted in the working tree passes; git reports it."""
    try:
        with open(os.path.join(DIR, f), encoding='utf-8',
                  errors='replace') as fh:
            return LICENSE_TEXT in fh.read(4000)
    except OSError:
        return True


def render(recs):
    e = html.escape
    out = []
    w = out.append
    w('<!DOCTYPE html>\n')
    w('<html lang="en">\n')
    w('<head>\n')
    w('<meta charset="UTF-8">\n')
    w('<meta name="viewport" content="width=device-width, initial-scale=1">\n')
    w('<title>Libris</title>\n')
    w('<style>\n')
    w('body { font-family: Georgia, serif; max-width: 52em; margin: 2em auto;'
      ' padding: 0 1em; line-height: 1.4; }\n')
    w('h2 { margin-top: 1.5em; border-bottom: 1px solid #ccc; }\n')
    w('li { margin: 0.3em 0; }\n')
    w('li:target { background: #ffc; }\n')
    w('.title { font-style: italic; }\n')
    w('.id { color: #888; font-size: 0.85em; text-decoration: none; }\n')
    w('h3 { margin: 1em 0 0.3em; }\n')
    w('.added a { margin-right: 0.6em; text-decoration: none; }\n')
    w('footer { margin-top: 3em; border-top: 1px solid #ccc; color: #666;'
      ' font-size: 0.9em; }\n')
    w('</style>\n')
    w('</head>\n')
    w('<body>\n')
    w('<h1>Libris</h1>\n')
    w('<p>Julian Hyde\'s library of papers, by year of publication, and '
      '<a href="#added">by date added</a>.</p>\n')
    year = None
    for r in sorted(recs, key=sort_key, reverse=True):
        if r['year'] != year:
            if year is not None:
                w('</ul>\n')
            year = r['year']
            w(f'<h2 id="y{year}">{year}</h2>\n<ul>\n')
        links = []
        if file_expected(r):
            label = file_extension(r)
            links.append(f'<a href="cache/{e(file_name(r))}">{e(label)}</a>')
        if r.get('externalUrl'):
            links.append(f'<a href="{e(r["externalUrl"])}">ext</a>')
        if r.get('presentationUrl'):
            links.append(f'<a href="{e(r["presentationUrl"])}">slides</a>')
        venue = f'{e(r["journal"])} ' if r.get('journal') else ''
        i = e(r['id'])
        w(f'<li id="{i}">{e(", ".join(r["authors"]))}. '
          f'<span class="title">{e(r["title"])}</span> '
          f'({venue}{r["year"]}'
          f'{", " if links else ""}{", ".join(links)}) '
          f'<a class="id" href="#{i}">{i}</a></li>\n')
    if year is not None:
        w('</ul>\n')

    # Papers by date added: newest year first, and within a year in the
    # order they were added. Each shows only its id; the rest is in its
    # tooltip.
    w('<h2 id="added">By date added</h2>\n')
    by_added = sorted(recs, key=lambda r: (r['added'], sort_key(r)))
    added_years = sorted({r['added'][:4] for r in recs}, reverse=True)
    for y in added_years:
        w(f'<h3 id="a{y}">Added in {y}</h3>\n<p class="added">\n')
        for r in by_added:
            if r['added'][:4] == y:
                i = e(r['id'])
                w(f'<a href="#{i}" title="{e(describe(r))}">{i}</a>\n')
        w('</p>\n')

    w('<footer>\n')
    w(f'<p>The source of this page is <a href="{REPO_URL}">{REPO_URL}</a>; '
      f'see <a href="{REPO_URL}/blob/main/HOWTO.md">how the library is '
      'maintained</a>. Generated by <code>generate.py</code>; do not '
      'edit.</p>\n')
    # The counts change with every paper, so merges of page changes
    # conflict here; resolve them by running ./generate.py.
    latest = max((r['added'] for r in recs), default='')
    w(f'<p>All time: {stats(recs)}. In the 12 months to {latest}: '
      f'{stats(recent(recs))}.</p>\n')
    w('</footer>\n')
    w('</body>\n')
    w('</html>\n')
    return ''.join(out)


def describe(r):
    """A one-line plain-text description of r, for a tooltip."""
    venue = f'{r["journal"]} ' if r.get('journal') else ''
    return (f'{", ".join(r["authors"])}. {r["title"]} ({venue}{r["year"]}). '
            f'Added {r["added"]}.')


def write_index(recs):
    with open(INDEX, 'w', encoding='utf-8') as f:
        f.write(render(recs))
    write_sources(recs)


# Sources: a work we keep as Markdown, such as a blog, is
# src/<id>.md, and is served as site/cache/<id>.html, which
# write_sources renders from it. Unlike the PDFs, the sources are in
# git. A source's other files, such as images, are in src/<id>/, and
# write_sources copies them to site/cache/<id>/, so that the same
# relative links, such as "![x](<id>/x.png)", work in both places.
# The renderer handles the subset of Markdown that the sources use:
# ATX headings, paragraphs, hard line breaks, fenced code, block
# quotes, lists, tables, rules, links, images, autolinks, code spans,
# bold (**x**), italics (_x_, or *x* inside a word), strikethrough
# (~~x~~), <sub>, <sup> and <br>, and backslash escapes. Headings get
# GitHub-style ids, so that "[x](#some-heading)" works.


def source_ids():
    """The ids of the sources in src/. A variant of a source, such
    as src/<id>.orig.md, the faithful copy that src/<id>.md
    corrects, is not rendered, nor is src/README.md."""
    if not os.path.isdir(SRC):
        return []
    return sorted(f[:-3] for f in os.listdir(SRC)
                  if f.endswith('.md') and '.' not in f[:-3]
                  and f != 'README.md')


def write_sources(recs):
    """Renders src/<id>.md to site/cache/<id>.html, and copies the
    files in src/<id>/ to site/cache/<id>/, for each record whose file
    is html and that has a source."""
    for i in source_ids():
        r = next((r for r in recs if r['id'] == i), None)
        if r is None or r.get('file') != 'html':
            print(f'warning: src/{i}.md has no record with "file": '
                  f'"html"; not rendering it', file=sys.stderr)
            continue
        with open(os.path.join(SRC, f'{i}.md'), encoding='utf-8') as f:
            page = markdown_page(f.read(), r['title'])
        os.makedirs(CACHE, exist_ok=True)
        path = os.path.join(CACHE, f'{i}.html')
        old = None
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                old = f.read()
        if page != old:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(page)
            print(f'Wrote site/cache/{i}.html')
        copy_source_files(i)


def rename_source(old, new):
    """Renames src/<old>.md, src/<old>.orig.md and src/<old>/, and the
    links in the Markdown to files in src/<old>/."""
    for ext in ['', '.md', '.orig.md']:
        path = os.path.join(SRC, old + ext)
        if not os.path.exists(path):
            continue
        os.rename(path, os.path.join(SRC, new + ext))
        if ext:
            path = os.path.join(SRC, new + ext)
            with open(path, encoding='utf-8') as f:
                text = f.read()
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text.replace(f']({old}/', f']({new}/'))


def copy_source_files(i):
    """Copies the files in src/<i>/ to site/cache/<i>/, if they differ."""
    src = os.path.join(SRC, i)
    if not os.path.isdir(src):
        return
    dest = os.path.join(CACHE, i)
    os.makedirs(dest, exist_ok=True)
    n = 0
    for name in sorted(os.listdir(src)):
        a, b = os.path.join(src, name), os.path.join(dest, name)
        if os.path.isfile(a) and not (os.path.exists(b)
                                      and filecmp.cmp(a, b, shallow=False)):
            shutil.copyfile(a, b)
            n += 1
    if n:
        print(f'Copied {n} files to site/cache/{i}/')


def heading_anchor(text):
    """The id GitHub gives a heading."""
    a = re.sub(r'[^\w\- ]', '', text.strip().lower())
    return a.replace(' ', '-')


def markdown_page(text, title):
    """Renders a Markdown text as a standalone HTML page."""
    body = MarkdownRenderer().blocks(text.split('\n'))
    e = html.escape
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" '
            'content="width=device-width, initial-scale=1">\n'
            f'<title>{e(title)}</title>\n<style>\n'
            'body { font-family: sans-serif; max-width: 52em;'
            ' margin: 2em auto; padding: 0 1em; line-height: 1.45; }\n'
            'pre { background: #f6f6f6; padding: 0.6em;'
            ' overflow-x: auto; line-height: 1.25; }\n'
            'code { font-size: 0.92em; }\n'
            'blockquote { border-left: 3px solid #ccc; margin-left: 0;'
            ' padding-left: 1em; color: #444; }\n'
            'table { border-collapse: collapse; }\n'
            'th, td { border: 1px solid #ccc; padding: 0.2em 0.5em; }\n'
            'hr { margin: 2.5em 0; }\n'
            'img { max-width: 100%; }\n'
            '</style>\n</head>\n<body>\n'
            f'{body}</body>\n</html>\n')


class MarkdownRenderer:
    """Renders the subset of Markdown described above to HTML."""
    LIST_ITEM = re.compile(r'(- |\d+\. )')
    TABLE_RULE = re.compile(r'\|(\s*:?-+:?\s*\|)+\s*$')

    def __init__(self):
        self.anchors = set()

    def anchor(self, text):
        a = base = heading_anchor(text)
        n = 0
        while a in self.anchors:
            n += 1
            a = f'{base}-{n}'
        self.anchors.add(a)
        return a

    def blocks(self, lines):
        out = []
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
            elif line.startswith('```'):
                j = i + 1
                while j < n and lines[j].rstrip() != '```':
                    j += 1
                code = html.escape('\n'.join(lines[i + 1:j]), quote=False)
                out.append(f'<pre><code>{code}</code></pre>\n')
                i = j + 1
            elif m := re.match(r'(#{1,6}) (.*)$', line):
                level, t = len(m.group(1)), m.group(2).strip()
                out.append(f'<h{level} id="{self.anchor(t)}">'
                           f'{self.inline(t)}</h{level}>\n')
                i += 1
            elif line.strip() == '---':
                out.append('<hr>\n')
                i += 1
            elif line.startswith('>'):
                j = i
                while j < n and lines[j].startswith('>'):
                    j += 1
                inner = [re.sub(r'^> ?', '', x) for x in lines[i:j]]
                out.append(f'<blockquote>\n{self.blocks(inner)}'
                           '</blockquote>\n')
                i = j
            elif (line.startswith('|') and i + 1 < n
                  and self.TABLE_RULE.match(lines[i + 1])):
                j = i + 2
                while j < n and lines[j].startswith('|'):
                    j += 1
                out.append(self.table(lines[i], lines[i + 2:j]))
                i = j
            elif self.LIST_ITEM.match(line):
                i = self.list(lines, i, out)
            else:
                j = i + 1
                while (j < n and lines[j].strip()
                       and not lines[j].startswith('```')
                       and not self.LIST_ITEM.match(lines[j])):
                    j += 1
                out.append(f'<p>{self.inline(chr(10).join(lines[i:j]))}'
                           '</p>\n')
                i = j
        return ''.join(out)

    def list(self, lines, i, out):
        """Renders the list starting at lines[i]; returns the index of
        the line after it."""
        ordered = lines[i][0].isdigit()
        tag = 'ol' if ordered else 'ul'
        first = int(lines[i].split('.')[0]) if ordered else 1
        items = []
        n = len(lines)
        while i < n:
            m = self.LIST_ITEM.match(lines[i])
            if not m or m.group(1)[0].isdigit() != ordered:
                break
            pad = len(m.group(1))
            body = [lines[i][pad:]]
            i += 1
            while i < n:
                if lines[i].startswith(' '):
                    body.append(lines[i][pad:]
                                if lines[i][:pad].isspace()
                                else lines[i].lstrip())
                elif not lines[i].strip():
                    k = i
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and lines[k].startswith(' '):
                        body.extend([''] * (k - i))
                        i = k
                        continue
                    break
                else:
                    break
                i += 1
            if all(x.strip() for x in body) and not any(
                    x.startswith(('```', '>', '|'))
                    or self.LIST_ITEM.match(x) for x in body):
                items.append(self.inline('\n'.join(body)))
            else:
                items.append(self.blocks(body))
            # A blank line between items does not end the list.
            k = i
            while k < n and not lines[k].strip():
                k += 1
            if (k < n and k > i
                    and (mm := self.LIST_ITEM.match(lines[k]))
                    and mm.group(1)[0].isdigit() == ordered):
                i = k
        start = '' if first == 1 else f' start="{first}"'
        out.append(f'<{tag}{start}>\n'
                   + ''.join(f'<li>{x}</li>\n' for x in items)
                   + f'</{tag}>\n')
        return i

    @staticmethod
    def cells(row):
        row = row.strip()
        if row.startswith('|'):
            row = row[1:]
        if row.endswith('|') and not row.endswith('\\|'):
            row = row[:-1]
        return [c.strip() for c in re.split(r'(?<!\\)\|', row)]

    def table(self, head, rows):
        def tr(row, cell):
            return ('<tr>' + ''.join(f'<{cell}>{self.inline(c)}</{cell}>'
                                     for c in self.cells(row))
                    + '</tr>\n')
        return ('<table>\n' + tr(head, 'th')
                + ''.join(tr(r, 'td') for r in rows) + '</table>\n')

    def inline(self, text):
        """Renders inline Markdown: code spans, images, links,
        autolinks, escapes, bold, italics and hard breaks."""
        saved = []

        def save(s):
            saved.append(s)
            return f'\x00{len(saved) - 1}\x00'

        out = []
        i, n = 0, len(text)
        while i < n:
            c = text[i]
            if c == '\\' and i + 1 < n and text[i + 1] in MD_PUNCTUATION:
                out.append(save(html.escape(text[i + 1])))
                i += 2
            elif c == '`':
                run = re.match(r'`+', text[i:]).group()
                j = text.find(run, i + len(run))
                while j >= 0 and text[j + len(run):j + len(run) + 1] == '`':
                    j = text.find(run, j + len(run) + 1)
                if j < 0:
                    out.append(run)
                    i += len(run)
                else:
                    code = text[i + len(run):j]
                    if (len(code) > 1 and code[0] == ' '
                            and code[-1] == ' ' and code.strip()):
                        code = code[1:-1]
                    code = html.escape(code, quote=False)
                    out.append(save(f'<code>{code}</code>'))
                    i = j + len(run)
            elif c == '<' and (m := re.match(r'</?su[bp]>|<br>', text[i:])):
                out.append(save(m.group()))
                i += m.end()
            elif c == '<' and (m := re.match(r'<(https?://[^>\s]+)>',
                                             text[i:])):
                u = html.escape(m.group(1))
                out.append(save(f'<a href="{u}">{u}</a>'))
                i += m.end()
            elif (c == '!' and text[i + 1:i + 2] == '['
                    and (link := self.link(text, i + 1))):
                alt, url, i = link
                out.append(save(f'<img src="{html.escape(url)}" '
                                f'alt="{html.escape(alt)}">'))
            elif c == '[' and (link := self.link(text, i)):
                label, url, i = link
                out.append(save(f'<a href="{html.escape(url)}">'
                                f'{self.inline(label)}</a>'))
            else:
                out.append(c)
                i += 1
        s = html.escape(''.join(out), quote=False)
        s = re.sub(r'\*\*(\S(?:.*?\S)??)\*\*', r'<strong>\1</strong>', s,
                   flags=re.S)
        s = re.sub(r'(?<!\w)_(\S(?:.*?\S)??)_(?!\w)', r'<em>\1</em>', s,
                   flags=re.S)
        s = re.sub(r'(?<!\*)\*([^\s*](?:[^*]*?[^\s*])??)\*(?!\*)',
                   r'<em>\1</em>', s)
        s = re.sub(r'~~(\S(?:.*?\S)??)~~', r'<del>\1</del>', s, flags=re.S)
        s = s.replace('  \n', '<br>\n')
        while '\x00' in s:
            s = re.sub('\x00(\\d+)\x00', lambda m: saved[int(m.group(1))], s)
        return s

    @staticmethod
    def link(text, i):
        """If text[i:] starts with "[label](url)", returns label, url and
        the index after it; brackets and parentheses may nest."""
        depth, j, n = 0, i, len(text)
        while j < n:
            if text[j] == '\\':
                j += 2
                continue
            if text[j] == '[':
                depth += 1
            elif text[j] == ']':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j >= n or j + 1 >= n or text[j + 1] != '(':
            return None
        depth, k = 0, j + 1
        while k < n:
            if text[k] == '(':
                depth += 1
            elif text[k] == ')':
                depth -= 1
                if depth == 0:
                    break
            elif text[k].isspace():
                return None
            k += 1
        if k >= n:
            return None
        return text[i + 1:j], text[j + 2:k], k + 1


MD_PUNCTUATION = set('\\`*_{}[]()#+-.!|<>~=')


USER_AGENT = 'libris/1.0 (a personal library of papers)'


class HttpOnlyRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Follows redirects only to http and https URLs."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_scheme(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_scheme(url):
    """Fails unless url is http or https; never read file:, ftp: etc."""
    if urllib.parse.urlsplit(url).scheme.lower() not in ('http', 'https'):
        raise ValueError(f'not an http or https URL: {url[:60]}')


OPENER = urllib.request.build_opener(HttpOnlyRedirectHandler)


def http_get(url, accept='*/*', timeout=60):
    """Returns the body at url, which must be http or https and at most
    MAX_DOWNLOAD_BYTES long."""
    check_scheme(url)
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT,
                                               'Accept': accept})
    with OPENER.open(req, timeout=timeout) as resp:
        data = resp.read(MAX_DOWNLOAD_BYTES + 1)
    if len(data) > MAX_DOWNLOAD_BYTES:
        raise ValueError(f'larger than {MAX_DOWNLOAD_BYTES} bytes')
    return data


def get_json(url):
    return json.loads(http_get(url, 'application/json', timeout=30))


def download(url, path):
    """Downloads url to path; fails unless it is a PDF."""
    data = http_get(url, 'application/pdf,*/*')
    if not data.startswith(b'%PDF'):
        raise ValueError(f'not a PDF (got {data[:20]!r}...)')
    tmp = path + '.part'
    with open(tmp, 'wb') as f:
        f.write(data)
    os.replace(tmp, path)
    return len(data)


def doi_of(r):
    m = re.search(r'(10\.\d{4,9}/[^\s?#]+)', r.get('externalUrl', ''))
    return m.group(1).rstrip('.') if m else None


def arxiv_of(r):
    m = re.search(r'arxiv\.org/(?:abs|pdf)/([a-z-]*/?\d+\.?\d*(?:v\d+)?)',
                  r.get('externalUrl', ''))
    return m.group(1) if m else None


def similar_title(a, b):
    a, b = normalize_title(a), normalize_title(b)
    return a == b or a.startswith(b) or b.startswith(a)


def candidate_urls(r, given=None):
    """Returns the URLs at which r's PDF might be, best first."""
    urls = [given] if given else []
    a = arxiv_of(r)
    if a:
        urls.append(f'https://arxiv.org/pdf/{a}')
    d = doi_of(r)
    try:
        if d:
            w = get_json('https://api.openalex.org/works/doi:'
                         + urllib.parse.quote(d))
        else:
            w = get_json('https://api.openalex.org/works?per-page=1&search='
                         + urllib.parse.quote(r['title']))['results'][0]
        if similar_title(w.get('title') or '', r['title']):
            locs = [w.get('best_oa_location') or {}] + w.get('locations', [])
            urls += [loc['pdf_url'] for loc in locs if loc.get('pdf_url')]
    except Exception:
        pass
    try:
        key = f'DOI:{d}' if d else f'ARXIV:{a}' if a else None
        if key:
            p = get_json('https://api.semanticscholar.org/graph/v1/paper/'
                         + urllib.parse.quote(key)
                         + '?fields=title,openAccessPdf,externalIds')
            if (p.get('openAccessPdf') or {}).get('url'):
                urls.append(p['openAccessPdf']['url'])
            x = (p.get('externalIds') or {}).get('ArXiv')
            if x:
                urls.append(f'https://arxiv.org/pdf/{x}')
    except Exception:
        pass
    if r.get('externalUrl'):
        urls.append(r['externalUrl'])
    seen = set()
    return [u for u in urls if not (u in seen or seen.add(u))]


def pdf_has_title(path, title):
    """Whether the first pages of the PDF at path contain title."""
    try:
        text = subprocess.run(['pdftotext', '-l', '2', path, '-'],
                              capture_output=True, text=True,
                              timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return False
    text = normalize_title(text)
    words = [w for w in normalize_title(title).split() if len(w) > 3]
    return bool(words) and sum(w in text for w in words) >= 0.7 * len(words)


def mark_have_pdf(r):
    for k in ['file', 'fileNote']:
        r.pop(k, None)


def fetch_pdf(r, given=None):
    """Looks for r's PDF; if found, puts it in site/cache/<id>.pdf and
    clears r's "file" status. Returns (url, size) or (None, reasons)."""
    reasons = []
    os.makedirs(CACHE, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'paper.pdf')
        for url in candidate_urls(r, given):
            try:
                n = download(url, path)
            except Exception as e:
                reasons.append(f'{url}: {str(e)[:80]}')
                continue
            if not pdf_has_title(path, r['title']):
                reasons.append(f'{url}: a PDF, but its first pages do not '
                               f'contain the title (scanned, or the wrong '
                               f'paper?)')
                continue
            shutil.move(path, os.path.join(CACHE, f'{r["id"]}.pdf'))
            mark_have_pdf(r)
            return url, n
    return None, reasons or ['no candidate URLs']


def die(errors):
    for m in errors:
        print(f'error: {m}', file=sys.stderr)
    sys.exit(1)


def save(recs):
    errors = validate(recs)
    if errors:
        die(errors)
    write_records(recs)
    write_index(recs)


def print_tried(reasons):
    for m in reasons:
        print(f'  {m}', file=sys.stderr)


def main(args):
    if not args:
        errors = validate(records)
        if errors:
            die(errors)
        write_index(records)
        print(f'Wrote site/index.html ({len(records)} papers)')
    elif args in (['--check'], ['--check', '--repo']):
        errors = validate(records)
        if not errors:
            errors += check_source(records)
        try:
            with open(INDEX, encoding='utf-8') as f:
                current = f.read()
        except FileNotFoundError:
            current = None
        if not errors and current != render(records):
            errors.append('site/index.html is out of date; run '
                          './generate.py')
        if not errors:
            errors += PageChecker().check(current)
        extra = sorted(set(os.listdir(SITE)) - SITE_ENTRIES)
        if extra:
            errors.append(f'site/ is served, so it may hold only '
                          f'index.html and cache/; remove '
                          f'{", ".join(extra)}')
        if '--repo' in args:
            errors += check_repo() + check_commits()
        if errors:
            die(errors)
        if os.path.isdir(CACHE):
            missing = [file_name(r) for r in records
                       if file_expected(r) and not file_present(r)]
            for m in missing[:5]:
                print(f'warning: site/cache/{m} is missing', file=sys.stderr)
            if len(missing) > 5:
                print(f'warning: ... and {len(missing) - 5} more files '
                      f'missing from site/cache/', file=sys.stderr)
        print('OK')
        for label, recs in [('all time', records),
                            ('last year', recent(records))]:
            print(f'  {label + ":":10} {stats(recs)}')
        if wanted(records):
            print('See ./generate.py --missing.')
    elif args == ['--format']:
        write_records(records)
    elif args == ['--missing']:
        w = wanted(records)
        for r in w:
            note = f'  ({r["fileNote"]})' if r.get('fileNote') else ''
            print(f'{r["id"]}  {r["title"]} ({r["year"]}){note}')
            print(f'      {r.get("externalUrl", "(no externalUrl)")}')
        lost = [r for r in records if file_expected(r) and not file_present(r)]
        for r in lost:
            print(f'not in cache: site/cache/{file_name(r)}  {r["title"]}')
        given_up = sum(r.get('file') == 'unavailable' for r in records)
        print(f'{len(w)} wanted, {len(lost)} not in '
              f'cache, {given_up} unavailable, of {len(records)} papers',
              file=sys.stderr)
    elif args and args[0] == '--id' and len(args) == 2:
        r = json.loads(args[1])
        print(r.get('id') or make_id(r, {x['id'] for x in records}))
    elif args and args[0] == '--rename' and len(args) == 3:
        r = find_record(records, args[1])
        old, new = r['id'], args[2]
        old_file = file_name(r)
        r['id'] = new
        errors = validate(records)
        if errors:
            die(errors)
        old_path = os.path.join(CACHE, old_file)
        new_path = os.path.join(CACHE, file_name(r))
        if os.path.exists(new_path):
            die([f'site/cache/{file_name(r)} already exists'])
        if os.path.exists(old_path):
            os.rename(old_path, new_path)
        rename_source(old, new)
        save(records)
        print(f'Renamed {old} to {new}')
    elif args and args[0] == '--give-up' and len(args) in (2, 3):
        r = find_record(records, args[1])
        if file_expected(r):
            die([f'{r["id"]} already has its file, {file_name(r)}'])
        r['file'] = 'unavailable'
        if len(args) == 3:
            r['fileNote'] = args[2]
        save(records)
        print(f'Gave up on the PDF of {r["id"]}, "{r["title"]}"')
    elif args and args[0] == '--attach' and len(args) == 3:
        r = find_record(records, args[1])
        path = os.path.expanduser(args[2])
        with open(path, 'rb') as f:
            data = f.read()
        if not data.startswith(b'%PDF'):
            die([f'{path} is not a PDF'])
        mark_have_pdf(r)
        errors = validate(records)
        if errors:
            die(errors)
        os.makedirs(CACHE, exist_ok=True)
        dest = os.path.join(CACHE, file_name(r))
        with open(dest + '.part', 'wb') as f:
            f.write(data)
        os.replace(dest + '.part', dest)
        save(records)
        print(f'Attached site/cache/{file_name(r)} ({len(data)} bytes) to '
              f'"{r["title"]}"; wrote site/index.html')
    elif args and args[0] == '--add' and len(args) in (2, 4):
        if len(args) == 4 and args[2] != '--download':
            die(['usage: --add JSON [--download URL]'])
        r = json.loads(args[1])
        tidy(r)
        r.setdefault('added', datetime.date.today().isoformat())
        if 'authors' in r and 'title' in r and 'year' in r:
            r.setdefault('id', make_id(r, {x['id'] for x in records}))
        if r.get('file') != 'unavailable':
            r['file'] = 'wanted'
        errors = validate(records + [r])
        if errors:
            die(errors)
        if r['file'] == 'wanted':
            url, info = fetch_pdf(r, args[3] if len(args) == 4 else None)
            if url:
                print(f'Downloaded site/cache/{file_name(r)} ({info} bytes) '
                      f'from {url}')
            else:
                print('No PDF found; the PDF is wanted. Tried:',
                      file=sys.stderr)
                print_tried(info)
        save(records + [r])
        print(f'Added {r["id"]}, "{r["title"]}"; wrote site/index.html '
              f'({len(records) + 1} papers)')
    elif args and args[0] == '--fetch' and len(args) in (2, 3):
        r = find_record(records, args[1])
        if file_present(r):
            die([f'{r["id"]} already has its file, {file_name(r)}'])
        url, info = fetch_pdf(r, args[2] if len(args) == 3 else None)
        if not url:
            print(f'No PDF found for {r["id"]}, "{r["title"]}". Tried:',
                  file=sys.stderr)
            print_tried(info)
            sys.exit(1)
        save(records)
        print(f'Attached site/cache/{file_name(r)} ({info} bytes) from {url}')
    elif args == ['--fetch-wanted']:
        w = wanted(records)
        found = 0
        for r in w:
            url, info = fetch_pdf(r)
            if url:
                found += 1
                # Save at once, so that an interrupted run loses nothing.
                save(records)
                print(f'found      {r["id"]}\n           {url}')
            else:
                print(f'not found  {r["id"]}')
        print(f'Found {found} of {len(w)} wanted PDFs', file=sys.stderr)
    else:
        print('usage: ./generate.py [--check [--repo] | --format | '
              '--missing | --id JSON | --rename OLD NEW | '
              '--add JSON [--download URL] | '
              '--fetch KEY [URL] | --fetch-wanted | --attach KEY PATH | '
              '--give-up KEY [REASON]]\n'
              'See the comment at the top of generate.py.',
              file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main(sys.argv[1:])

# End generate.py
