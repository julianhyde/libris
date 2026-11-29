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
# in canonical form and sorted, whenever a paper is added; keep it in
# that form if you edit it by hand.
#
# Usage:
#   ./generate.py              Regenerate site/index.html.
#   ./generate.py --check      Validate the records, check that
#                              site/index.html is up to date and that
#                              site/ holds nothing else, and report
#                              records whose file is not in the cache.
#   ./generate.py --add JSON [--download URL]
#                              Add a record (a JSON object), rewrite
#                              this file and regenerate site/index.html.
#                              Unless the record says "pdf":
#                              "unavailable", first look for its PDF
#                              (see "Finding PDFs" below), trying URL
#                              first if given. If one is found, it goes
#                              in site/cache/ and the record gets a
#                              "file" (named by the convention unless
#                              the record names it); if not, the record
#                              gets "pdf": "wanted". A failed download
#                              never stops the paper being added.
#   ./generate.py --fetch KEY [URL]
#                              Look for the PDF of the record KEY (its
#                              title, file or externalUrl), trying URL
#                              first if given, and attach it if found.
#                              Exits with 1 if none is found.
#   ./generate.py --fetch-wanted
#                              --fetch every wanted PDF.
#   ./generate.py --missing    List the papers whose PDF is wanted,
#                              oldest first, and those whose "file" is
#                              not in site/cache/.
#   ./generate.py --attach KEY PATH
#                              Copy the PDF at PATH into site/cache/ for
#                              the record whose title, file or externalUrl is
#                              KEY, setting its "file" if it has none
#                              and clearing "pdf", and regenerate
#                              site/index.html. Fails unless PATH is a
#                              PDF.
#   ./generate.py --give-up KEY [REASON]
#                              Mark the PDF of the record KEY as
#                              unavailable, so that it is no longer
#                              reported as wanted.
#   ./generate.py --format     Rewrite the records in canonical form.
#
# Fields of a record:
#   year             int, required. Year of publication.
#   authors          list of str, required. Surnames, in order.
#   title            str, required.
#   file             str, optional. Name of the PDF in site/cache/, by the
#                    convention YYYY-venue-author-slug.pdf.
#   externalUrl      str, optional. Where the paper came from: a DOI
#                    link, arXiv, or the publisher's or author's page.
#   presentationUrl  str, optional. Slides.
#   journal          str, optional. Venue, e.g. "SIGMOD", "VLDB".
#   added            str, required. Date added, YYYY-MM-DD.
#   pdf              str, required if and only if there is no "file":
#                      "wanted"       the PDF is still to be found;
#                      "unavailable"  we have given up looking.
#   pdfNote          str, optional, only with "pdf". Why the PDF is
#                    missing, e.g. "ACM only; no open copy".
#
# Finding PDFs: the candidates are, in order, the URL given, the arXiv
# PDF (if externalUrl is on arXiv), the open-access copies that OpenAlex
# and Semantic Scholar know of, and externalUrl itself. Each is
# downloaded in turn; the first that is a PDF and whose first pages
# contain the record's title is taken. Publishers that refuse scripts
# (such as ACM) are simply skipped over; this script identifies itself
# honestly and makes no attempt to get around such blocks.
#
# The PDF lifecycle: a paper is added with a "file" (its PDF is in
# site/cache/), or, if the PDF cannot be got at once, with
# "pdf": "wanted". A wanted PDF is overdue OVERDUE_DAYS after the paper
# was added; --check warns about overdue PDFs, so the pre-commit hook
# reminds you on every commit. --attach resolves it; --give-up retires
# it as "unavailable".
#
# Only site/ is served (on marmite, by Tomcat). It holds index.html,
# which is in git, and cache/, the PDFs, which is not. Nothing else
# may go in site/: --check fails if it does, so that scripts and other
# private files are never served.
#
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request

# BEGIN RECORDS
records = [
    {
        "year": 1959,
        "authors": ["McCarthy"],
        "title": "LISP: A Programming System for Symbolic Manipulations",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/612201.612243",
        "journal": "ACM",
        "added": "2025-07-30",
        "pdf": "wanted"
    },
    {
        "year": 1960,
        "authors": ["McCarthy"],
        "title": "Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/367177.367199",
        "journal": "ACM",
        "added": "2025-07-30",
        "pdf": "wanted"
    },
    {
        "year": 1970,
        "authors": ["Butz"],
        "title": "Alternative Algorithm for Hilbert's Space-Filling Curve",
        "file": "1970-butz-alternative-algorithm-for-hilbert.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/3316416.3316423",
        "added": "2017-07-17"
    },
    {
        "year": 1970,
        "authors": ["Codd, E.F."],
        "title": "A Relational Model of Data for Large Shared Data Banks",
        "file": "1970-codd-relational-model-of-data-for-large-shared-data-banks.pdf",
        "added": "2019-08-03"
    },
    {
        "year": 1974,
        "authors": ["Wagner", "Fischer"],
        "title": "The String-to-String Correction Problem",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/321796.321811",
        "journal": "ACM",
        "added": "2024-12-21",
        "pdf": "wanted"
    },
    {
        "year": 1978,
        "authors": ["Gordon", "Milner", "Morris", "Newey", "Wadsworth"],
        "title": "A Metalanguage for Interactive Proof in LCF",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/512760.512773",
        "journal": "POPL",
        "added": "2025-10-27",
        "pdf": "wanted"
    },
    {
        "year": 1978,
        "authors": ["Milner, R."],
        "title": "A Theory of Type Polymorphism in Programming",
        "file": "1978-milner-a-theory-of-type-polymorphism-in-programming.pdf",
        "added": "2019-01-22"
    },
    {
        "year": 1979,
        "authors": ["Codd, E.F."],
        "title": "Extending the Database Relational Model to Capture More Meaning",
        "file": "1979-codd-extending-relational-model-to-capture-more-meaning.pdf",
        "added": "2019-08-03"
    },
    {
        "year": 1979,
        "authors": ["Maier", "Mendelzon", "Sagiv"],
        "title": "Testing implications of data dependencies",
        "externalUrl": "https://dl.acm.org/doi/10.1145/320107.320115",
        "journal": "TODS",
        "added": "2025-11-27",
        "pdf": "wanted"
    },
    {
        "year": 1979,
        "authors": ["Selinger", "Astrahan", "Chamberlin", "Lorie", "Price"],
        "title": "Access Path Selection in a Relational Database Management System",
        "file": "1979-sigmod-selinger-access-path.pdf",
        "externalUrl": "https://courses.cs.duke.edu/compsci516/cps216/spring03/papers/selinger-etal-1979.pdf",
        "journal": "SIGMOD",
        "added": "2023-09-16"
    },
    {
        "year": 1981,
        "authors": ["Maier", "Warren"],
        "title": "Incorporating computed relations in relational databases",
        "externalUrl": "https://dl.acm.org/doi/10.1145/582318.582345",
        "journal": "SIGMOD",
        "added": "2025-11-27",
        "pdf": "wanted"
    },
    {
        "year": 1982,
        "authors": ["Damas", "Milner"],
        "title": "Principal type-schemes for functional programs",
        "file": "1982-sigplan-damas-milner-type-schemes.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/582153.582176",
        "journal": "SIGPLAN",
        "added": "2025-03-26"
    },
    {
        "year": 1982,
        "authors": ["Klug"],
        "title": "Equivalence of Relational Algebra and Relational Calculus Query Languages Having Aggregate Functions",
        "file": "1982-jacm-klug-relational-algebra-with-aggregate-functions.pdf",
        "journal": "ACM",
        "added": "2019-08-03"
    },
    {
        "year": 1982,
        "authors": ["Turner"],
        "title": "Recursion Equations as a Programming Language",
        "file": "1982-turner-recursion-equations.pdf",
        "externalUrl": "https://www.cs.kent.ac.uk/people/staff/dat/krc/recursion_equations.pdf",
        "added": "2022-03-23"
    },
    {
        "year": 1983,
        "authors": ["Hindley"],
        "title": "The Completeness Theorem for Typing Lambda-Terms",
        "file": "1983-hindley-the-completeness-theorem-for-typing-lambda-terms.pdf",
        "added": "2019-01-22"
    },
    {
        "year": 1985,
        "authors": ["Augstsson"],
        "title": "Compiling Pattern Matching",
        "file": "1985-lncs-augustsson-compiling-pattern-patching.pdf",
        "journal": "LNCS",
        "added": "2022-03-14"
    },
    {
        "year": 1985,
        "authors": ["Turner"],
        "title": "Miranda: A non-strict functional language with polymorphic types",
        "file": "1985-turner-miranda.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/15042.15053",
        "added": "2024-11-16"
    },
    {
        "year": 1986,
        "authors": ["Bancilhon", "Maier", "Sagiv", "Ullman"],
        "title": "Magic sets and other strange ways to implement logic programs",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/6012.15399",
        "journal": "PODS",
        "added": "2025-12-21",
        "pdf": "wanted"
    },
    {
        "year": 1986,
        "authors": ["Bancilhon"],
        "title": "Naive Evaluation of Recursively Defined Relations",
        "externalUrl": "https://doi.org/10.1007/978-1-4612-4980-1_17",
        "journal": "On Knowledge Base Systems",
        "added": "2021-08-07",
        "pdf": "wanted"
    },
    {
        "year": 1986,
        "authors": ["Blakeley", "Larson", "Tompa"],
        "title": "Efficiently Updating Materialized Views",
        "file": "1986-sigmod-blakeley-efficiently-updating-views.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/16894.16861",
        "journal": "SIGMOD",
        "added": "2021-07-23"
    },
    {
        "year": 1986,
        "authors": ["Turner"],
        "title": "An overview of Miranda",
        "file": "1986-turner-miranda-overview.pdf",
        "added": "2024-11-16"
    },
    {
        "year": 1987,
        "authors": ["Agrawal"],
        "title": "Alpha: An Extension to Relational Algebra to Express a Class of Recursive Queries",
        "file": "1987-icde-agrawal-alpha-extension-to-relational-algebra-for-recursive-queries.pdf",
        "journal": "ICDE",
        "added": "2017-12-15"
    },
    {
        "year": 1987,
        "authors": ["Agrawal", "Jagadish"],
        "title": "Direct Algorithms for Computing the Transitive Closure of Database Relations",
        "file": "1987-vldb-agrawal-jagadish-direct-algorithms-for-computing-transitive-closure.pdf",
        "journal": "VLDB",
        "added": "2017-12-14"
    },
    {
        "year": 1987,
        "authors": ["Bird", "Meertens"],
        "title": "Two Exercises Found in a Book on Algorithmics",
        "file": "1987-bird-meertens-two-exercises-found-in-a-book-on-algorithmics.pdf",
        "added": "2012-04-17"
    },
    {
        "year": 1987,
        "authors": ["Dayal"],
        "title": "Of Nests and Trees: A Unified Approach to Processing Queries That Contain Nested Subqueries, Aggregates, and Quantifiers",
        "file": "1987-vldb-dayal-of-nests-and-trees.pdf",
        "journal": "VLDB",
        "added": "2017-06-12"
    },
    {
        "year": 1987,
        "authors": ["Ganski", "Wong"],
        "title": "Optimization  of Nested SQL Queries Revisited",
        "file": "1987-ganski-optimization-of-nested-sql-queries-revisited.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 1987,
        "authors": ["Ozsoyoglu", "Ozsoyoglu", "Matos"],
        "title": "Extending Relational Algebra and Relational Calculus with Set-Valued Attributes and Aggregate Functions",
        "file": "1987-tods-ozsoyoglu-ozsoyoglu-matos-extending-relational-algebra-for-set-valued-attributes.pdf",
        "journal": "TODS",
        "added": "2019-08-03"
    },
    {
        "year": 1987,
        "authors": ["Wand"],
        "title": "A Simple Algorithm and Proof for Type Inference",
        "file": "1987-wand-simple-algorithm-for-type-inference.pdf",
        "added": "2019-01-22"
    },
    {
        "year": 1988,
        "authors": ["Debray", "Warren"],
        "title": "Automatic Mode Inference for Logic Programs",
        "file": "1988-jlp-debray-automatic-mode-inference-logic.pdf",
        "externalUrl": "https://www.sciencedirect.com/science/article/pii/0743106688900106/pdf",
        "journal": "JLP",
        "added": "2025-12-21"
    },
    {
        "year": 1989,
        "authors": ["Ceri", "Gottlob", "Tanca"],
        "title": "What You Always Wanted to Know About Datalog (And Never Dared to Ask)",
        "file": "1989-kde-ceri-datalog.pdf",
        "externalUrl": "https://www2.cs.sfu.ca/CourseCentral/721/jim/DatalogPaper.pdf",
        "journal": "KDE",
        "added": "2022-03-27"
    },
    {
        "year": 1989,
        "authors": ["Wand"],
        "title": "Type inference for record concatenation and multiple inheritance",
        "file": "1989-wand-type-inference-for-record-concatenation.pdf",
        "externalUrl": "https://www.sciencedirect.com/science/article/pii/089054019190050C",
        "journal": "Information and Computation",
        "added": "2021-09-01"
    },
    {
        "year": 1990,
        "authors": ["Ceri", "Widom"],
        "title": "Deriving Production Rules for Constraint Maintenance",
        "file": "1990-vldb-ceri-constraint-maintenance.pdf",
        "externalUrl": "http://ilpubs.stanford.edu:8090/3/1/1990-3.pdf",
        "journal": "VLDB",
        "added": "2021-06-22"
    },
    {
        "year": 1990,
        "authors": ["Cook", "Hill", "Canning"],
        "title": "Inheritance Is Not Subtyping",
        "file": "1990-popl-cook-inheritance-is-not-subtyping.pdf",
        "externalUrl": "https://www.cs.utexas.edu/~wcook/papers/InheritanceSubtyping90/CookPOPL90.pdf",
        "journal": "POPL",
        "added": "2021-10-28"
    },
    {
        "year": 1990,
        "authors": ["Herlihy", "Wing"],
        "title": "Linearizability: A Correctness Condition for Concurrent Objects",
        "file": "1990-herlihy-linearizability.pdf",
        "journal": "POPL",
        "added": "2020-11-20"
    },
    {
        "year": 1991,
        "authors": ["Freeman", "Pfenning"],
        "title": "Refinement Types for ML",
        "file": "1991-pldi-freeman-refinement-types-ml.pdf",
        "externalUrl": "https://www.cs.cmu.edu/~fp/papers/pldi91.pdf",
        "journal": "PLDI",
        "added": "2026-06-30"
    },
    {
        "year": 1991,
        "authors": ["Graefe", "McKenna"],
        "title": "The Volcano Optimizer Generator",
        "file": "1991-graefe-mckenna-volcano-optimizer-generator.pdf",
        "added": "2017-06-06"
    },
    {
        "year": 1991,
        "authors": ["Meijer", "Fokkinga", "Paterson"],
        "title": "Functional Programming with Bananas, Lenses, Envelopes and Barbed Wire",
        "file": "1991-meijer-functional-programming-with-bananas.pdf",
        "added": "2012-04-16"
    },
    {
        "year": 1992,
        "authors": ["Kaes"],
        "title": "Type Inference in the Presence of Overloading, Subtyping and Recursive Types",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/141471.141540",
        "journal": "LISP/FP",
        "added": "2025-03-19",
        "pdf": "wanted"
    },
    {
        "year": 1992,
        "authors": ["Petterson"],
        "title": "A Term Pattern-Match Compiler Inspired by Finite Automata Theory",
        "file": "1992-cc-petterson-term-pattern-match-compiler.pdf",
        "externalUrl": "https://www.classes.cs.uchicago.edu/archive/2011/spring/22620-1/papers/pettersson92.pdf",
        "journal": "CC",
        "added": "2025-08-01"
    },
    {
        "year": 1992,
        "authors": ["Peyton Jones", "Wadler"],
        "title": "Imperative functional programming",
        "file": "1992-sigpopl-peyton-jones-wadler-imperative-functional-programming.pdf",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/1993/01/imperative.pdf",
        "journal": "SIGPOPL",
        "added": "2021-03-21"
    },
    {
        "year": 1992,
        "authors": ["Terry", "Goldberg", "Nichols", "Oki"],
        "title": "Continuous Queries over Append-Only Databases",
        "file": "1992-sigmod-terry-continuous-queries.pdf",
        "journal": "SIGMOD",
        "added": "2020-12-28"
    },
    {
        "year": 1992,
        "authors": ["Wadler"],
        "title": "Comprehending Monads",
        "file": "1992-wadler-comprehending-monads.pdf",
        "added": "2017-03-24"
    },
    {
        "year": 1993,
        "authors": ["Agarwal", "Imielinski", "Swami"],
        "title": "Mining Association Rules between Sets of Items in Large Databases",
        "file": "1993-agarwal-mining-association-rules.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 1993,
        "authors": ["Cattrall", "Runciman"],
        "title": "Widening the Representational Bottleneck: A Functional Implementation of Relational Programming",
        "file": "1993-cattrall-runciman-functional-relational.pdf",
        "added": "2019-08-03"
    },
    {
        "year": 1993,
        "authors": ["Codd", "Codd", "Salley"],
        "title": "Providing OLAP to User-Analysts: An IT Mandate",
        "file": "1993-codd-olap.pdf",
        "externalUrl": "https://www.estgv.ipv.pt/PaginasPessoais/jloureiro/ESI_AID2007_2008/fichas/codd.pdf",
        "added": "2024-04-01"
    },
    {
        "year": 1993,
        "authors": ["Graefe", "McKenna"],
        "title": "Volcano Optimizer Generator: Extensibility and Efficient Search",
        "file": "1993-graefe-mckenna-volcano-optimizer-generator.pdf",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/Papers/Volcano-graefe.pdf",
        "added": "2013-05-16"
    },
    {
        "year": 1993,
        "authors": ["Wright"],
        "title": "Polymorphism for Imperative Languages without Imperative Types",
        "file": "1993-wright-polymorphism-for-imperative-languages.ps.gz",
        "added": "2019-06-25"
    },
    {
        "year": 1994,
        "authors": ["Graefe"],
        "title": "Volcano - An Extensible and Parallel Query Evaluation System",
        "file": "1994-graefe-volcano-query-evaluation-system.pdf",
        "added": "2017-03-24"
    },
    {
        "year": 1994,
        "authors": ["Johnson", "Shasha"],
        "title": "2Q: A Low Overhead High Performance Buffer Management Replacement Algorithm",
        "file": "1994-vldb-johnson-shasha-q2-cache.pdf",
        "journal": "VLDB",
        "added": "2017-06-12"
    },
    {
        "year": 1994,
        "authors": ["Mumick", "Pirahesh"],
        "title": "Implementation of Magic-sets in a Relational Database System",
        "file": "1994-sigmod-mumick-pirahesh-implementation-of-magic-sets-in-rdbms.pdf",
        "journal": "SIGMOD",
        "added": "2017-12-15"
    },
    {
        "year": 1995,
        "authors": ["Chaudhuri", "Krishnamurthy", "Potamianos", "Shim"],
        "title": "Optimizing Queries with Materialized Views",
        "file": "1995-ieee-chaudhuri-optimizing-queries-with-materialized-views.pdf",
        "journal": "IEEE",
        "added": "2013-07-09"
    },
    {
        "year": 1995,
        "authors": ["Graefe"],
        "title": "The Cascades Framework for Query Optimization",
        "file": "1995-ieee-graefe-cascades.pdf",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/Papers/Cascades-graefe.pdf",
        "journal": "IEEE Data Engineering Bulletin",
        "added": "2021-08-15"
    },
    {
        "year": 1995,
        "authors": ["Gupta", "Harinarayan", "Quass"],
        "title": "Aggregate-Query Processing in Data Warehousing Environments",
        "file": "1995-vldb-gupta-harinarayan-quass-aggregate-query-processing.pdf",
        "journal": "VLDB",
        "added": "2018-11-06"
    },
    {
        "year": 1995,
        "authors": ["Hillebrand", "Kanellakis", "Mairson"],
        "title": "Database Query Languages Embedded in the Typed Lambda Calculus",
        "file": "1995-hillebrand-query-languages-in-typed-lambda-calculus.pdf",
        "externalUrl": "https://core.ac.uk/download/pdf/82207453.pdf",
        "added": "2021-06-09"
    },
    {
        "year": 1995,
        "authors": ["Odersky", "Wadler", "Wehr"],
        "title": "A Second Look at Overloading",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/224164.224195",
        "journal": "FPCA",
        "added": "2025-02-02",
        "pdf": "wanted"
    },
    {
        "year": 1995,
        "authors": ["Turner"],
        "title": "Elementary Strong Functional Programming",
        "file": "1995-turner-elementary-strong-functional-programming.pdf",
        "added": "2019-08-03"
    },
    {
        "year": 1995,
        "authors": ["Wilson", "Johnstone", "Neely", "Boles"],
        "title": "Dynamic Storage Allocation: A Survey and Critical Review",
        "file": "1995-iwmm-wilson-dynamic-storage-allocation-survey.pdf",
        "externalUrl": "https://jyywiki.cn/OS/manuals/malloc-survey.pdf",
        "journal": "IWMM",
        "added": "2025-07-16"
    },
    {
        "year": 1995,
        "authors": ["Yan", "Larson"],
        "title": "Eager Aggregation and Lazy Aggregation",
        "file": "1995-vldb-yan-larson-eager-and-lazy-aggregation.pdf",
        "journal": "VLDB",
        "added": "2018-11-06"
    },
    {
        "year": 1996,
        "authors": ["Chatziantoniou", "Ross"],
        "title": "Querying Multiple Features of Groups in Relational Databases",
        "file": "1996-vldb-chatziantoniou-multiple.pdf",
        "externalUrl": "https://www.researchgate.net/publication/2446539_Querying_Multiple_Features_of_Groups_in_Relational_Databases",
        "journal": "VLDB",
        "added": "2025-11-13"
    },
    {
        "year": 1996,
        "authors": ["Chen", "Warren"],
        "title": "Tabled evaluation with delaying for general logic programs",
        "file": "1996-acm-chen-tabled-evaluation.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/227595.227597",
        "journal": "ACM",
        "added": "2022-06-17"
    },
    {
        "year": 1996,
        "authors": ["Colliat"],
        "title": "OLAP, Relational, and Multidimensional Database Systems",
        "file": "1996-colliat-olap.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/234889.234901",
        "added": "2024-04-01"
    },
    {
        "year": 1996,
        "authors": ["Gray", "Bosworth", "Layman", "Pirahesh"],
        "title": "Data Cube: A Relational Aggregation Operator Generalizing Group-By, Cross-Tab, and Sub-Totals",
        "file": "1996-icde-gray-data-cube.pdf",
        "externalUrl": "https://web.stanford.edu/class/cs345d-01/rl/olap.pdf",
        "journal": "ICDE",
        "added": "2021-07-23"
    },
    {
        "year": 1996,
        "authors": ["Grust", "Scholl"],
        "title": "Translating OQL into Monoid Comprehensions: Stuck with Nested Loops?",
        "file": "1996-grust-translating-oql-into-monoid.pdf",
        "externalUrl": "https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=6f0531f251802c5792cd91b129639da9c80ae272",
        "added": "2025-07-18"
    },
    {
        "year": 1996,
        "authors": ["Kamin"],
        "title": "Standard ML as a Meta-Programming Language",
        "file": "1996-kamin-standard-ml-as-meta.pdf",
        "externalUrl": "https://loome.cs.illinois.edu/pubs/ml-meta.pdf",
        "added": "2024-12-07"
    },
    {
        "year": 1996,
        "authors": ["Seshadri", "Hellerstein", "Pirahesh", "Leung", "Ramakrishnan", "Srivastava", "Stuckey", "Sudarshan"],
        "title": "Cost-Based Optimizaton for Magic: Algebra and Implementation",
        "file": "1996-sigmod-seshadri-cost-based-optimizaton-magic-sets.pdf",
        "journal": "SIGMOD",
        "added": "2017-12-15"
    },
    {
        "year": 1996,
        "authors": ["Wong"],
        "title": "The Kleisli/CPL Extensible Query Optimizer",
        "file": "1996-wong-kleisli-cpl-extensible-query-optimizer.pdf",
        "externalUrl": "http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.31.8314&rep=rep1&type=pdf",
        "added": "2017-03-24"
    },
    {
        "year": 1997,
        "authors": ["Agrawal", "Abbadi", "Singh", "Yurek"],
        "title": "Efficient View Maintenance at Data Warehouses",
        "file": "1997-sigmod-agrawal-efficient-view-maintenance.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/253260.253355",
        "journal": "SIGMOD",
        "added": "2021-07-23"
    },
    {
        "year": 1997,
        "authors": ["Agrawal", "Gupta", "Sarawagi"],
        "title": "Modeling multidimensional databases",
        "file": "1997-icde-agrawal-modeling-multidimensional-databases.pdf",
        "externalUrl": "https://infolab.usc.edu/csci599/Fall2002/paper/I3_agrawal95modeling.pdf",
        "journal": "ICDE",
        "added": "2023-02-11"
    },
    {
        "year": 1997,
        "authors": ["Appel", "Jim"],
        "title": "Shrinking Lambda Expressions in Linear Time",
        "file": "1997-jfp-appel-shrinking-lambda-expressions-linear.pdf",
        "externalUrl": "https://www.cs.princeton.edu/~appel/papers/shrink.pdf",
        "journal": "JFP",
        "added": "2024-02-13"
    },
    {
        "year": 1997,
        "authors": ["Gyssens", "Lakshmanan"],
        "title": "A Foundation for Multi-Dimensional Databases",
        "file": "1997-vldb-gyssens-foundation-multi-dimensional-databases.pdf",
        "externalUrl": "https://www.vldb.org/conf/1997/P106.PDF",
        "journal": "VLDB",
        "added": "2024-05-05"
    },
    {
        "year": 1997,
        "authors": ["Hanus"],
        "title": "A Unified Computation Model for Functional and Logic Programming",
        "externalUrl": "https://doi.org/10.1145/263699.263710",
        "journal": "POPL",
        "added": "2025-12-23",
        "pdf": "wanted"
    },
    {
        "year": 1997,
        "authors": ["Milner", "Tofte", "Harper", "MacQueen"],
        "title": "The Definition of Standard ML",
        "file": "1997-milner-the-definition-of-standard-ml.pdf",
        "added": "2019-01-22"
    },
    {
        "year": 1997,
        "authors": ["Waldo", "Wyant", "Wollrath", "Kendall"],
        "title": "A note on Distributed Computing",
        "file": "1997-waldo-a-note-on-distributed-computing.pdf",
        "added": "2013-07-15"
    },
    {
        "year": 1998,
        "authors": ["Appel"],
        "title": "SSA is Functional Programming",
        "file": "1998-sigplan-appel-ssa-is-fun.pdf",
        "journal": "SIGPLAN",
        "added": "2019-08-03"
    },
    {
        "year": 1998,
        "authors": ["Cabibbo", "Torleone"],
        "title": "A Logical Approach to Multidimensional Databases",
        "file": "1998-edbt-cabibbo-logical-approach-multidimensional-databases.pdf",
        "externalUrl": "https://www.inf.ufpr.br/carmem/ci087/a-logical-approach-to-multidimensional-dbs.pdf",
        "journal": "EDBT",
        "added": "2026-06-22"
    },
    {
        "year": 1998,
        "authors": ["Gaede", "Gunther"],
        "title": "Multidimensional Access Methods",
        "file": "1998-gaede-gunther-multidimensional-access-methods.pdf",
        "added": "2017-12-14"
    },
    {
        "year": 1998,
        "authors": ["Huhtala", "Karkkainen", "Porkka", "Toivonen"],
        "title": "Efficient Discovery of Functional and Approximate Dependencies Using Partitions",
        "file": "1998-huhtala-efficient-discovery-of-functional-and-approximate-dependencies-using-partitions.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 1998,
        "authors": ["Wong"],
        "title": "Kleisli, a Functional Query System",
        "file": "1998-jfp-wong-kleisli.pdf",
        "externalUrl": "https://www.comp.nus.edu.sg/~wongls/psZ/wls-jfp98-3.pdf",
        "journal": "JFP",
        "added": "2022-03-23"
    },
    {
        "year": 1999,
        "authors": ["Boncze", "Manegold", "Kersten"],
        "title": "Database architecture optimized for the new bottleneck: Memory access",
        "file": "1999-vldb-boncz-bottleneck.pdf",
        "externalUrl": "https://ir.cwi.nl/pub/11189",
        "journal": "VLDB",
        "added": "2021-06-22"
    },
    {
        "year": 1999,
        "authors": ["Hanson", "Carnes", "Luang", "Konyala", "Noronha", "Parthasarathy", "Park", "Vernon"],
        "title": "Scalable Trigger Processing",
        "file": "1999-icde-hanson-scalable-trigger-processing.pdf",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/2002/Papers/hanson-triggers.pdf",
        "journal": "ICDE",
        "added": "2026-01-14"
    },
    {
        "year": 1999,
        "authors": ["Leijen", "Meijer"],
        "title": "Domain Specific Embedded Compilers",
        "file": "1999-dsl-leijen-domain-specific-embedded-compilers.pdf",
        "externalUrl": "https://www.usenix.org/legacy/publications/library/proceedings/dsl99/full_papers/leijen/leijen.pdf",
        "journal": "DSL",
        "added": "2025-07-18"
    },
    {
        "year": 1999,
        "authors": ["Levy"],
        "title": "Call-by-Push-Value: A Subsuming Paradigm",
        "file": "1999-tlca-levy-call-by-push-value.pdf",
        "externalUrl": "https://link.springer.com/chapter/10.1007/3-540-48959-2_17",
        "presentationUrl": "http://www.ps.uni-saarland.de/~doczkal/Presentation1.pdf",
        "journal": "TLCA",
        "added": "2021-08-07"
    },
    {
        "year": 1999,
        "authors": ["Sulzmann", "Odersky", "Wehr"],
        "title": "Type inference with constrained types",
        "file": "1999-tpos-sulzmann-type-inference-constrained-types.pdf",
        "externalUrl": "https://www.cs.tufts.edu/~nr/drop/tapos-final.pdf",
        "journal": "TPOS",
        "added": "2026-01-09"
    },
    {
        "year": 2000,
        "authors": ["Agarwal", "Chaudhuri", "Narasayya"],
        "title": "Automated Selection of Materialized Views and Indexes for SQL Databases",
        "file": "2000-sigmod-agarwal-automated-selection-of-materialized-views-and-indexes-for-sql-databases.pdf",
        "journal": "SIGMOD",
        "added": "2017-03-18"
    },
    {
        "year": 2000,
        "authors": ["Avnur", "Hellerstein"],
        "title": "Eddies: Continuously Adaptive Query Processing",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/342009.335420",
        "journal": "SIGMOD",
        "added": "2024-05-29",
        "pdf": "wanted"
    },
    {
        "year": 2000,
        "authors": ["Bellamkonda", "Bozkaya", "Ghosh", "Gupta", "Haydu", "Subramanian", "Witkowski"],
        "title": "Analytic Functions in Oracle 8i",
        "file": "2000-oracle-analytic.pdf",
        "externalUrl": "http://infolab.stanford.edu/infoseminar/archive/SpringY2000/speakers/agupta/paper.pdf",
        "added": "2025-11-13"
    },
    {
        "year": 2000,
        "authors": ["Fegaras", "Maier"],
        "title": "Optimizing Object Queries Using an Effective Calculus",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/377674.377676",
        "journal": "TODS",
        "added": "2025-06-22",
        "pdf": "wanted"
    },
    {
        "year": 2000,
        "authors": ["Lewis", "Shields", "Meijer", "Launchbury"],
        "title": "Implicit Parameters: Dynamic Scoping with Static Types",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/325694.325708",
        "journal": "POPL",
        "added": "2026-06-22",
        "pdf": "wanted"
    },
    {
        "year": 2000,
        "authors": ["Roy", "Seshadri", "Sudarshan", "Bhobe"],
        "title": "Efficient and Extensible Algorithms for Multi Query Optimization",
        "file": "2000-sigmod-roy-multi-query-optimization.pdf",
        "externalUrl": "https://arxiv.org/pdf/cs/9910021.pdf",
        "journal": "SIGMOD",
        "added": "2024-01-08"
    },
    {
        "year": 2001,
        "authors": ["Goldstein", "Larson"],
        "title": "Optimizing Queries using Materialized Views: A Practical, Scalable Solution",
        "file": "2001-sigmod-goldstein-larson-materialized-views.pdf",
        "journal": "SIGMOD",
        "added": "2017-04-01"
    },
    {
        "year": 2001,
        "authors": ["Halevy"],
        "title": "Answering queries using views: A survey",
        "file": "2001-vldb-halevy-answering-queries-using-views.pdf",
        "externalUrl": "http://www.cs.columbia.edu/~gravano/Qual/Papers/halevy01.pdf",
        "journal": "VLDB",
        "added": "2013-07-09"
    },
    {
        "year": 2001,
        "authors": ["Madhavan", "Bernstein", "Rahm"],
        "title": "Generic Schema Matching with Cupid",
        "file": "2001-vldb-madhavan-generic-schema-matching-with-cupid.pdf",
        "journal": "VLDB",
        "added": "2017-04-13"
    },
    {
        "year": 2001,
        "authors": ["Novelli"],
        "title": "Functional and Embedded Dependency Inference: A Data Mining Point of View",
        "file": "2001-novelli-functional-and-embedded-dependency-inference.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2002,
        "authors": ["Abramov", "Glück"],
        "title": "The universal resolving algorithm and its correctness: inverse computation in a functional language",
        "externalUrl": "https://doi.org/10.1016/S0167-6423(02)00023-0",
        "added": "2025-12-11",
        "pdf": "wanted"
    },
    {
        "year": 2002,
        "authors": ["Cadoli", "Mancini"],
        "title": "Combining Relational Algebra, SQL, Constraint Modelling, and Local Search",
        "file": "2002-tplp-cadoli-combining-relational-algebra-sql.pdf",
        "externalUrl": "https://arxiv.org/pdf/cs/0601043",
        "journal": "TPLP",
        "added": "2025-12-14"
    },
    {
        "year": 2002,
        "authors": ["Chomicki"],
        "title": "Querying with Intrinsic Preferences",
        "file": "2002-edbt-chomicki-querying-with-intrinsic-preferences.pdf",
        "externalUrl": "https://cse.buffalo.edu/~chomicki/papers-edbt02.pdf",
        "journal": "EDBT",
        "added": "2020-08-03"
    },
    {
        "year": 2002,
        "authors": ["Findler", "Felleisen"],
        "title": "Contracts for Higher-Order Functions",
        "file": "2002-icfp-findler-contracts-higher-order-functions.pdf",
        "externalUrl": "https://www2.ccs.neu.edu/racket/pubs/icfp2002-ff.pdf",
        "journal": "ICFP",
        "added": "2026-08-11"
    },
    {
        "year": 2002,
        "authors": ["Fournet", "Gordon"],
        "title": "Stack Inspection: Theory and Variants",
        "file": "2002-popl-fournet-gordon-stack-inspection.pdf",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/01/MSR-TR-2001-103.pdf",
        "journal": "POPL",
        "added": "2022-04-25"
    },
    {
        "year": 2002,
        "authors": ["Lemire"],
        "title": "Wavelet-Based Relative Prefix Sum Methods for Range Sum Queries in Data Cubes",
        "file": "2002-cascon-lemire-wavelet-compression-cubes.pdf",
        "journal": "Cascon",
        "added": "2012-04-06"
    },
    {
        "year": 2002,
        "authors": ["Madden", "Franklin", "Hellerstein"],
        "title": "TAG: a Tiny AGgregation Service for Ad-Hoc Sensor Networks",
        "file": "2002-osdi-madden-tag-tiny-aggregation-service.pdf",
        "externalUrl": "https://web.stanford.edu/class/cs240e/papers/madden_tag.pdf",
        "journal": "OSDI",
        "added": "2024-05-29"
    },
    {
        "year": 2002,
        "authors": ["Peyton Jones", "Marlow"],
        "title": "Secrets of the Glasgow Haskell Compiler inliner",
        "file": "2002-jfp-peyton-jones-marlow-ghc-inliner.pdf",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/07/inline.pdf",
        "journal": "JFP",
        "added": "2021-05-18"
    },
    {
        "year": 2003,
        "authors": ["Aria", "Carro", "Salazar", "Marple", "Gupta"],
        "title": "Constraint Answer Set Programming without Grounding",
        "file": "2003-tplp-aria-casp-without-grounding.pdf",
        "externalUrl": "https://arxiv.org/pdf/1804.11162.pdf",
        "journal": "TPLP",
        "added": "2022-08-15"
    },
    {
        "year": 2003,
        "authors": ["Chandrasekaran", "Cooper", "Deshpande", "Franklin", "Hellerstein", "Hong", "Krishnamurthy", "Madden", "Raman", "Reiss", "Shah"],
        "title": "TelegraphCQ: Continuous Dataflow Processing for an Uncertain World",
        "file": "2003-cidr-chandrasekaran-telegraphcq-continuous-dataflow-processing.pdf",
        "externalUrl": "https://cs.brown.edu/courses/cs227/archives/2015/papers/ss-telegraphcq.pdf",
        "journal": "CIDR",
        "added": "2024-05-29"
    },
    {
        "year": 2003,
        "authors": ["Danvy"],
        "title": "A new one-pass transformation into monadic normal form",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1765931.1765939",
        "journal": "CC",
        "added": "2025-06-22",
        "pdf": "wanted"
    },
    {
        "year": 2003,
        "authors": ["Fagin", "Lotem", "Naor"],
        "title": "Optimal Aggregation Algorithms for Middleware",
        "file": "2003-fagin-optimal-aggregation-algorithms-for-middleware.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2003,
        "authors": ["Meijer", "Schulte"],
        "title": "Unifying Tables, Objects and Documents",
        "file": "2003-meijer-unifying-tables-objects-documents.pdf",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2003/08/XS.pdf",
        "added": "2025-07-18"
    },
    {
        "year": 2003,
        "authors": ["Wadler"],
        "title": "A Prettier Printer",
        "file": "2003-wadler-prettier-printer.pdf",
        "externalUrl": "https://homepages.inf.ed.ac.uk/wadler/papers/prettier/prettier.pdf",
        "added": "2025-06-01"
    },
    {
        "year": 2003,
        "authors": ["Witkowski", "Bellamkonda", "Bozkaya", "Dorman", "Folkert", "Gupta", "Shen", "Subramian"],
        "title": "Spreadsheets in RDBMS for OLAP",
        "file": "2003-sigmod-witkowski-spreadsheets-for-olap.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/872757.872767",
        "journal": "SIGMOD",
        "added": "2023-02-15"
    },
    {
        "year": 2003,
        "authors": ["Zuzarte", "Pirahesh", "Ma", "Cheng", "Liu", "Wong"],
        "title": "WinMagic: Subquery Elimination Using Window Aggregation",
        "file": "2003-sigmod-zuzarte-winmagic.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/872757.872840",
        "journal": "SIGMOD",
        "added": "2017-04-20"
    },
    {
        "year": 2004,
        "authors": ["Cunningham", "Galindo-Legaria", "Graefe"],
        "title": "PIVOT and UNPIVOT: optimization and execution strategies in an RDBMS",
        "file": "2004-vldb-graefe-pivot-optimization.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1316689.1316775",
        "journal": "VLDB",
        "added": "2023-02-15"
    },
    {
        "year": 2004,
        "authors": ["Ford"],
        "title": "Parsing Expression Grammars: A Recognition-Based Syntactic Foundation",
        "file": "2004-popl-ford-peg.pdf",
        "externalUrl": "https://bford.info/pub/lang/peg.pdf",
        "journal": "POPL",
        "added": "2022-08-29"
    },
    {
        "year": 2004,
        "authors": ["Horner", "Song", "Chen"],
        "title": "An analysis of additivity in OLAP systems",
        "file": "2004-dolap-horner-additivity.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/1031763.1031779",
        "journal": "DOLAP",
        "added": "2024-04-30"
    },
    {
        "year": 2004,
        "authors": ["Rizvi", "Mendelzon", "Sudarshan", "Roy"],
        "title": "Extending Query Rewriting Techniques for Fine-Grained Access Control",
        "file": "2004-sigmod-rizvi-query-access-control.pdf",
        "externalUrl": "http://avid.cs.umass.edu/courses/645/s2006/645-paper5.pdf",
        "journal": "SIGMOD",
        "added": "2021-05-10"
    },
    {
        "year": 2005,
        "authors": ["Bruno", "Chaudhuri"],
        "title": "Automatic Physical Database Tuning: A Relaxation-based Approach",
        "file": "2005-bruno-automatic-physical-database-tuning-a-relaxation-based-approach.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2005,
        "authors": ["Dittrich", "Kossmann", "Kreutz"],
        "title": "Bridging the gap between OLAP and SQL",
        "file": "2005-vldb-dittrich-olap-to-sql.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.5555/1083592.1083711",
        "journal": "VLDB",
        "added": "2023-02-15"
    },
    {
        "year": 2005,
        "authors": ["Maier", "Li", "Tucker", "Tufte", "Papadimos"],
        "title": "Semantics of Data Streams and Operators",
        "file": "2005-maier-semantics-of-data-streams-and-operators.pdf",
        "added": "2018-11-06"
    },
    {
        "year": 2005,
        "authors": ["Neumann"],
        "title": "Efficient Generation and Execution of DAG-Structured Query Graphs",
        "file": "2005-neumann-dag-structured-query-graphs.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2005,
        "authors": ["Pottier"],
        "title": "A modern eye on ML type inference - Old techniques and recent developments",
        "file": "2005-pottier-appsem-a-modern-eye-on-ml-type-inference.pdf",
        "journal": "APPSEM",
        "added": "2019-01-22"
    },
    {
        "year": 2006,
        "authors": ["Arasu", "Babu", "Widom"],
        "title": "The CQL continuous query language: semantic foundations and query execution",
        "file": "2006-vldb-arasu-babu-widom-cql-semantic-foundations.pdf",
        "journal": "VLDB",
        "added": "2020-12-28"
    },
    {
        "year": 2006,
        "authors": ["Cohen"],
        "title": "User-Defined Aggregate Functions: Bridging Theory and Practice",
        "file": "2006-sigmod-cohen-user-defined-aggregate-functions.pdf",
        "journal": "SIGMOD",
        "added": "2018-11-06"
    },
    {
        "year": 2006,
        "authors": ["Srivastava", "Haas", "Markl", "Megiddo", "Kutsch", "Tran"],
        "title": "ISOMER: Consistent Histogram Construction Using Query Feedback",
        "file": "2006-isomer.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2007,
        "authors": ["Coutts", "Leschinskiy", "Stewart"],
        "title": "Stream Fusion: From Lists to Streams to Nothing at All",
        "file": "2007-icfp-coutts-stream-fusion.pdf",
        "externalUrl": "https://www.cs.tufts.edu/~nr/cs257/archive/duncan-coutts/stream-fusion.pdf",
        "journal": "ICFP",
        "added": "2021-09-20"
    },
    {
        "year": 2007,
        "authors": ["Elhemali", "Galindo-Legaria", "Grabs", "Joshi"],
        "title": "Execution Strategies for SQL Subqueries",
        "file": "2007-sigmod-elhemali-execution-strategies-sql-subqueries.pdf",
        "externalUrl": "https://www.cse.iitb.ac.in/infolab/Data/Courses/CS632/2014/2009/Papers/subquery-proc-elhemali-sigmod07.pdf",
        "journal": "SIGMOD",
        "added": "2024-01-31"
    },
    {
        "year": 2007,
        "authors": ["Flajolet", "Fusy", "Gandouet", "Meunier"],
        "title": "HyperLogLog: The analysis of a near-optimal cardinality estimation algorithm",
        "file": "2007-AofA-flajolet-HyperLogLog.pdf",
        "journal": "AofA",
        "added": "2017-03-18"
    },
    {
        "year": 2007,
        "authors": ["Haas"],
        "title": "Beauty and the Beast: The Theory and Practice of Information Integration",
        "file": "2007-icdt-haas-beauty.pdf",
        "externalUrl": "http://www.dit.unitn.it/~p2p/RelatedWork/Matching/ICDT_Haas.pdf",
        "journal": "ICDT",
        "added": "2021-01-19"
    },
    {
        "year": 2007,
        "authors": ["Jacox", "Samet"],
        "title": "Spatial Join Techniques",
        "file": "2007-tods-jacox-samet-spatial-join-review.pdf",
        "journal": "TODS",
        "added": "2017-12-14"
    },
    {
        "year": 2007,
        "authors": ["Mycroft"],
        "title": "Programming Language Design and Analysis motivated by Hardware Evolution",
        "file": "2007-sas-mycroft.pdf",
        "journal": "SAS",
        "added": "2012-04-23"
    },
    {
        "year": 2007,
        "authors": ["Peyton Jones", "Wadler"],
        "title": "Comprehensive comprehensions",
        "file": "2007-haskell-peyton-jones-wadler-comprehensions.pdf",
        "externalUrl": "https://www.microsoft.com/en-us/research/wp-content/uploads/2007/09/list-comp.pdf",
        "journal": "Haskell",
        "added": "2021-02-02"
    },
    {
        "year": 2007,
        "authors": ["Romero", "Abelló"],
        "title": "On the Need of a Reference Algebra for OLAP",
        "file": "2007-dawak-romero-reference-algebra-for-olap.pdf",
        "externalUrl": "https://www.cs.upc.edu/~aabello/publications/07.algebras.pdf",
        "journal": "DaWaK",
        "added": "2020-08-03"
    },
    {
        "year": 2007,
        "authors": ["Stonebraker", "Madden", "Abadi", "Harizopoulos", "Hachem", "Helland"],
        "title": "The End of an Architectural Era (It’s Time for a Complete Rewrite)",
        "file": "2007-vldb-stonebraker-end-architectural-era-time.pdf",
        "externalUrl": "https://www.vldb.org/conf/2007/papers/industrial/p1150-stonebraker.pdf",
        "journal": "VLDB",
        "added": "2024-05-29"
    },
    {
        "year": 2008,
        "authors": ["Fan", "Geerts", "Jia", "Kementsietsidis"],
        "title": "Conditional Functional Dependencies for Capturing Data Inconsistencies",
        "file": "2008-fan-conditional-functional-dependencies-for-capturing-data-inconsistencies.pdf",
        "journal": "TODS",
        "added": "2017-03-18"
    },
    {
        "year": 2008,
        "authors": ["Jain", "Mishra", "Srinivasan", "Gehrke", "Widom", "Balakrishnan", "Cetintemel", "Cherniak", "Tibbetts", "Zdonik"],
        "title": "Towards a Streaming SQL Standard",
        "file": "2008-vldb-towards-a-streaming-sql-standard.pdf",
        "externalUrl": "http://cs.brown.edu/~ugur/streamsql.pdf",
        "journal": "VLDB",
        "added": "2021-07-23"
    },
    {
        "year": 2008,
        "authors": ["Olston", "Reed", "Srivastava", "Kumar", "Tomkins"],
        "title": "Pig Latin: A Not-So-Foreign Language for Data Processing",
        "file": "2008-sigmod-pig-latin.pdf",
        "presentationUrl": "2008-sigmod-pig-latin.ppt",
        "journal": "SIGMOD",
        "added": "2019-08-03"
    },
    {
        "year": 2009,
        "authors": ["Alvaro", "Marczak", "Conway", "Hellerstein", "Maier", "Sears"],
        "title": "Dedalus: Datalog in Time and Space",
        "file": "2009-alvaro-dedalus.pdf",
        "externalUrl": "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2009/EECS-2009-173.pdf",
        "added": "2020-08-04"
    },
    {
        "year": 2009,
        "authors": ["Chaudhuri"],
        "title": "Query Optimizers: Time to Rethink the Contract?",
        "file": "2009-sigmod-chaudhuri-query-optimizers-rethink-the-contract.pdf",
        "journal": "SIGMOD",
        "added": "2020-08-03"
    },
    {
        "year": 2009,
        "authors": ["Cohen", "Dolan", "Dunlap", "Hellerstein", "Welton"],
        "title": "MAD Skills: New Analysis Practices for Big Data",
        "file": "2009-vldb-cohen-hellerstein-mad-skills.pdf",
        "journal": "VLDB",
        "added": "2017-03-18"
    },
    {
        "year": 2009,
        "authors": ["Hoder", "Voronkov"],
        "title": "Comparing Unification Algorithms in First-Order Theorem Proving",
        "file": "2009-hoder-comparing-unification-algorithms.pdf",
        "externalUrl": "http://www.cs.man.ac.uk/~hoderk/ubench/unification_full.pdf",
        "presentationUrl": "http://www.cs.man.ac.uk/~hoderk/ubench/presentation.pdf",
        "journal": "KI",
        "added": "2020-05-08"
    },
    {
        "year": 2009,
        "authors": ["Kim", "al."],
        "title": "Sort vs. Hash Revisited: Fast Join Implementation on Modern Multi-Core CPUs",
        "file": "2009-vldb-kim-sort-vs-hash-fast-join.pdf",
        "journal": "VLDB",
        "added": "2017-03-24"
    },
    {
        "year": 2010,
        "authors": ["Botan", "Derakhshan", "Dindar", "Haas", "Miller", "Tatbul"],
        "title": "SECRET: A Model for Analysis of the Execution Semantics of Stream Processing Systems",
        "file": "2010-vldb-botan-secret-streams.pdf",
        "externalUrl": "https://www.researchgate.net/publication/220538262_SECRET_A_Model_for_Analysis_of_the_Execution_Semantics_of_Stream_Processing_Systems",
        "journal": "VLDB",
        "added": "2021-08-18"
    },
    {
        "year": 2010,
        "authors": ["Garcia", "Izmaylova", "Schupp"],
        "title": "Extending Scala with Database Query Capability",
        "file": "2010-garcia-ScalaQL.pdf",
        "journal": "JOT",
        "added": "2017-03-24"
    },
    {
        "year": 2010,
        "authors": ["Graefe", "Kuno"],
        "title": "Self-selecting, self-tuning, incrementally optimized indexes",
        "file": "2010-graefe-self-selecting-indexes.pdf",
        "added": "2017-03-24"
    },
    {
        "year": 2010,
        "authors": ["Melnik", "Gubarev", "Long", "Romer", "Shivakumar", "Tolton", "Vassilakis"],
        "title": "Dremel: Interactive Analysis of Web-Scale Datasets",
        "file": "2010-vldb-melnik-dremel.pdf",
        "journal": "VLDB",
        "added": "2012-09-18"
    },
    {
        "year": 2010,
        "authors": ["Open Geospatial Consortium", "Herring"],
        "title": "OpenGIS Implementation Standard for Geographic Information - Simple feature access - Part 2: SQL Option",
        "file": "2010-open-gis-sql.pdf",
        "added": "2017-06-27"
    },
    {
        "year": 2010,
        "authors": ["Peng", "Dabek"],
        "title": "Large-scale Incremental Processing Using Distributed Transactions and Notifications",
        "file": "2010-usenix-peng-dabek-percolator.pdf",
        "journal": "USENIX",
        "added": "2017-06-06"
    },
    {
        "year": 2010,
        "authors": ["Ré", "Suciu"],
        "title": "Understanding Cardinality Estimation using Entropy Maximization",
        "file": "2010-suciu-understanding-cardinality-estimation-using-maximum-entropy.pdf",
        "journal": "PODS",
        "added": "2017-03-18"
    },
    {
        "year": 2010,
        "authors": ["Tarkoma", "Rothenberg", "Lagerspetz"],
        "title": "Theory and Practice of Bloom Filters in Distributed Systems",
        "file": "2010-tarkoma-bloom-filter-ieee-survey-preprint.pdf",
        "journal": "CIEEE",
        "added": "2012-07-20"
    },
    {
        "year": 2011,
        "authors": ["Alvaro", "Conway", "Hellerstein", "Marczak"],
        "title": "Consistency Analysis in Bloom: a CALM and Collected Approach",
        "file": "2011-cidr-alvaro-consistency-analysis-in-bloom.pdf",
        "externalUrl": "https://dsf.berkeley.edu/papers/cidr11-bloom.pdf",
        "journal": "CIDR",
        "added": "2020-08-04"
    },
    {
        "year": 2011,
        "authors": ["Graefe"],
        "title": "New algorithms for join and grouping operations",
        "file": "2011-graefe-new-algorithms-for-join-and-grouping.pdf",
        "added": "2017-03-24"
    },
    {
        "year": 2011,
        "authors": ["ISO"],
        "title": "SQL",
        "file": "2011-iso-sql-9075-2-ballot.pdf",
        "externalUrl": "https://drive.google.com/file/d/1DNQdcwgf34_aurM9YhQj-n6X62iWrygw/view",
        "added": "2021-08-20"
    },
    {
        "year": 2011,
        "authors": ["Kulkarni", "Michels"],
        "title": "Temporal features in SQL:2011",
        "file": "2011-sql-kulkarni-michels-temporal-features.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2380776.2380786",
        "journal": "sql",
        "added": "2021-01-21"
    },
    {
        "year": 2011,
        "authors": ["Lee", "Luo", "Huai", "Wang", "He", "Zhang"],
        "title": "YSmart: Yet Another SQL-to-MapReduce Translator",
        "file": "2011-icdcs-zhang-YSmart.pdf",
        "journal": "ICDCS",
        "added": "2017-03-24"
    },
    {
        "year": 2011,
        "authors": ["Meijer", "Bierman"],
        "title": "A co-Relational Model of Data for Large Shared Data Banks",
        "externalUrl": "https://dl.acm.org/doi/10.1145/1952746.1961297",
        "journal": "Queue",
        "added": "2024-05-10",
        "pdf": "wanted"
    },
    {
        "year": 2011,
        "authors": ["Odersky"],
        "title": "Scala by Example",
        "file": "2011-odersky-scala-by-example.pdf",
        "added": "2012-04-22"
    },
    {
        "year": 2011,
        "authors": ["Ohori", "Ueno"],
        "title": "Making standard ML a practical database programming language",
        "file": "2011-icfp-ohori-standard-ml-database.pdf",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2034773.2034815",
        "journal": "ICFP",
        "added": "2021-12-31"
    },
    {
        "year": 2011,
        "authors": ["Shapiro", "Preguiça", "Baquero", "Zawirski"],
        "title": "Conflict-free Replicated Data Types",
        "file": "2011-sss-shapiro-crdt.pdf",
        "externalUrl": "https://hal.inria.fr/hal-00932836/file/CRDTs_SSS-2011.pdf",
        "journal": "SSS",
        "added": "2014-05-13"
    },
    {
        "year": 2012,
        "authors": ["Bailis", "Fekete", "Ghodsi", "Hellerstein", "Stoica"],
        "title": "The Potential Dangers of Causal Consistency and an Explicit Solution",
        "file": "2012-socc-bailis-potential-dangers-of-causal-consistency.pdf",
        "journal": "SOCC",
        "added": "2012-10-12"
    },
    {
        "year": 2012,
        "authors": ["Corbett", "al."],
        "title": "Spanner: Google's Globally-Distributed Database",
        "file": "2012-osdi-spanner.pdf",
        "journal": "OSDI",
        "added": "2012-09-17"
    },
    {
        "year": 2012,
        "authors": ["Diallo", "Novelli", "Petit"],
        "title": "Discovering (frequent) constant conditional functional dependencies",
        "file": "2012-diallo-discovering-frequent-constant-conditional-functional-dependencies.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2012,
        "authors": ["Garnock-Jones"],
        "title": "Type Inference for ML",
        "file": "2012-garnock-jones-type-inference-for-ml.pdf",
        "externalUrl": "https://www.ccs.neu.edu/home/amal/course/7480-s12/inference-notes.pdf",
        "added": "2020-08-23"
    },
    {
        "year": 2012,
        "authors": ["Henglein"],
        "title": "Generic top-down discrimination for sorting and partitioning in linear time",
        "file": "2012-jfp-henglein-generic-top-down-discrimination.pdf",
        "externalUrl": "https://www.cs.ox.ac.uk/projects/utgp/school/henglein2012c.pdf",
        "journal": "JFP",
        "added": "2026-09-06"
    },
    {
        "year": 2012,
        "authors": ["Hueske", "Peters", "Sax", "Rheinländer", "Bergmann", "Krettek", "Tzoumas"],
        "title": "Opening the Black Boxes in Data Flow Optimization",
        "file": "2012-vldb-hueske-opening-the-black-boxes.pdf",
        "journal": "VLDB",
        "added": "2017-03-18"
    },
    {
        "year": 2012,
        "authors": ["Marcel"],
        "title": "Leveraging query logs for user-centric OLAP",
        "file": "2012-marcel-leveraging-query-logs-for-user-centric-olap.pdf",
        "externalUrl": "https://hal.archives-ouvertes.fr/tel-01170937/document",
        "added": "2020-08-03"
    },
    {
        "year": 2012,
        "authors": ["Morton", "Bunker", "Mackinlay", "Morton", "Stolte"],
        "title": "Dynamic Workload Driven Data Integration in Tableau",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2213836.2213961",
        "journal": "SIGMOD",
        "added": "2024-04-01",
        "pdf": "wanted"
    },
    {
        "year": 2012,
        "authors": ["Ngo", "Porat", "Re", "Rudra"],
        "title": "Worst-case Optimal Join Algorithms",
        "file": "2012-pods-ngo-worst-case-optimal-join.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3180143",
        "journal": "PODS",
        "added": "2024-06-15"
    },
    {
        "year": 2013,
        "authors": ["Eriksen"],
        "title": "Your Server as a Function",
        "file": "2013-eriksen-server-as-a-function.pdf",
        "externalUrl": "https://monkey.org/~marius/funsrv.pdf",
        "added": "2022-05-02"
    },
    {
        "year": 2013,
        "authors": ["Martin"],
        "title": "Supporting Efficient Aggregation in a Task-Based STM",
        "file": "2013-martin-supporting-efficient-aggregation-in-a-task-based-stm.pdf",
        "added": "2013-09-12"
    },
    {
        "year": 2013,
        "authors": ["McSherry", "Murray", "Isaacs", "Isard"],
        "title": "Differential dataflow",
        "file": "2013-cidr-mcsherry-differential-dataflow.pdf",
        "externalUrl": "http://research.microsoft.com/pubs/176693/differentialdataflow.pdf",
        "journal": "CIDR",
        "added": "2021-08-07"
    },
    {
        "year": 2013,
        "authors": ["Moerkotte", "Fender", "Eich"],
        "title": "On the Correct and Complete Enumeration of the Core Search Space",
        "file": "2013-sigmod-moerkotte-enumeration-code-search-space.pdf",
        "externalUrl": "https://dl.acm.org/doi/abs/10.1145/2463676.2465314",
        "journal": "SIGMOD",
        "added": "2021-03-17"
    },
    {
        "year": 2013,
        "authors": ["Murray", "McSherry", "Isaacs", "Isard", "Barham", "Abadi"],
        "title": "Naiad: A Timely Dataflow System",
        "file": "2013-sosp-murray-naiad-timely-dataflow.pdf",
        "journal": "SOSP",
        "added": "2019-02-03"
    },
    {
        "year": 2014,
        "authors": ["Armbrust"],
        "title": "Functional Query Optimization with Spark SQL",
        "file": "2014-spark-sql-scala-days.pdf",
        "journal": "ScalaDays",
        "added": "2014-06-19"
    },
    {
        "year": 2014,
        "authors": ["Cai", "Giarusso", "Rendel", "Ostermmann"],
        "title": "A theory of changes for higher-order languages: incrementalizing λ-calculi by static differentiation",
        "file": "2014-pldi-cai-theory-of-changes.pdf",
        "externalUrl": "https://arxiv.org/pdf/1312.0658.pdf",
        "journal": "PLDI",
        "added": "2021-11-14"
    },
    {
        "year": 2014,
        "authors": ["Ileana", "Cautis", "Deutsch", "Katsis"],
        "title": "Complete yet practical search for minimal query reformulations under constraints",
        "file": "2014-sigmod-ileana-complete-yet-practical-search.pdf",
        "externalUrl": "http://cseweb.ucsd.edu/~ikatsis/publications/sigmod14.pdf",
        "journal": "SIGMOD",
        "added": "2021-03-17"
    },
    {
        "year": 2014,
        "authors": ["Rheinländer", "Heise", "Hueske", "Leser", "Naumann"],
        "title": "SOFA: An Extensible Logical Optimizer for UDF-heavy Dataflows",
        "file": "2014-sigmod-rheinlander-sofa-1311.6335v1.pdf",
        "journal": "SIGMOD",
        "added": "2017-03-18"
    },
    {
        "year": 2014,
        "authors": ["Simhadri", "Ramachandra", "Chaitanya", "Guravannavar", "Sudarshan"],
        "title": "Decorrelation of User Defined Function Invocations in Queries",
        "file": "2014-icde-simhadri-decorrelation-user-defined-function.pdf",
        "externalUrl": "https://www.cse.iitb.ac.in/~sudarsha/Pubs-dir/uudf.pdf",
        "journal": "ICDE",
        "added": "2024-01-31"
    },
    {
        "year": 2014,
        "authors": ["Zhang", "Myers"],
        "title": "Toward General Diagnosis of Static Errors",
        "file": "2014-popl-zhang-static-errors.pdf",
        "externalUrl": "https://www.cs.cornell.edu/andru/papers/diagnostic/popl14.pdf",
        "journal": "POPL",
        "added": "2022-07-27"
    },
    {
        "year": 2014,
        "authors": ["Zhang"],
        "title": "Towards a Painless Index for Spatial Objects",
        "file": "2014-tods-zhang-towards-a-painless-index-for-spatial-objects.pdf",
        "journal": "TODS",
        "added": "2017-07-17"
    },
    {
        "year": 2015,
        "authors": ["Akidau", "Bradshaw", "Chambers", "Chernyak", "Fernandez-Moctezuma", "Lax", "McVeety", "Mills", "Perry", "Schmidt", "Whittle"],
        "title": "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing",
        "file": "2015-vldb-akidau-dataflow.pdf",
        "externalUrl": "https://storage.googleapis.com/pub-tools-public-publication-data/pdf/43864.pdf",
        "journal": "VLDB",
        "added": "2021-08-07"
    },
    {
        "year": 2015,
        "authors": ["Al-Helw", "Raghavan", "Soliman", "Caragea", "Gu", "Petropoulos"],
        "title": "Optimization of Common Table Expressions in MPP Database Systems",
        "file": "2015-vldb-el-helw-cte-optimization.pdf",
        "externalUrl": "http://www.vldb.org/pvldb/vol8/p1704-elhelw.pdf",
        "journal": "VLDB",
        "added": "2021-05-18"
    },
    {
        "year": 2015,
        "authors": ["Alexandrov", "Kunft", "Katsifodimos", "Schüler", "Thamsen", "Kao", "Herb", "Markl"],
        "title": "Implicit Parallelism through Deep Language Embedding",
        "file": "2015-sigmod-alexandrov-implicit-parallelism-through-deep-language-embedding.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2723372.2750543",
        "journal": "SIGMOD",
        "added": "2021-08-16"
    },
    {
        "year": 2015,
        "authors": ["Aref", "Cate", "Green", "Kimelfeld", "Olteanu", "Pasalic", "Veldhuizen", "Washburn"],
        "title": "Design and Implementation of the LogicBlox System",
        "file": "2015-sigmod-aref-design-implementation-logicblox-system.pdf",
        "externalUrl": "https://www.cs.ox.ac.uk/dan.olteanu/papers/logicblox-sigmod15.pdf",
        "journal": "SIGMOD",
        "added": "2024-12-01"
    },
    {
        "year": 2015,
        "authors": ["Gomes", "Amann", "Santanche"],
        "title": "Beta Algebra Towards a Relational Algebra for Graph Analysis",
        "file": "2015-edbt-gomes-amann-santanche-beta-algebra-towards-a-relational-algebra-for-graph-analysis.pdf",
        "journal": "EDBT",
        "added": "2017-12-14"
    },
    {
        "year": 2015,
        "authors": ["Green", "Olteanu", "Washburn"],
        "title": "Live Programming in the LogicBlox System: A MetaLogiQL Approach",
        "file": "2015-vldb-green-live-programming-logicblox-system.pdf",
        "externalUrl": "https://vldb.org/pvldb/vol8/p1782-green.pdf",
        "journal": "VLDB",
        "added": "2024-09-10"
    },
    {
        "year": 2015,
        "authors": ["Heise", "Rheinländer", "Leich", "Leser", "Naumann"],
        "title": "Meteor/Sopremo: An Extensible Query Language and Operator Model",
        "file": "2015-heise-meteor-sopremo.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2015,
        "authors": ["Kleppmann", "Kreps"],
        "title": "Kafka, Samza and the UNIX Philosophy of Distributed Data",
        "file": "2015-kleppmann-kreps-kafka-samza-and-the-unix-philosophy-of-distributed-data.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2015,
        "authors": ["Leis", "Boncz", "Gubichev", "Kemper", "Mirchev", "Neumann"],
        "title": "How Good Are Query Optimizers, Really?",
        "file": "2015-vldb-leis-how-good-are-query-optimizers.pdf",
        "externalUrl": "https://15721.courses.cs.cmu.edu/spring2019/papers/24-costmodels/p204-leis.pdf",
        "journal": "VLDB",
        "added": "2020-08-19"
    },
    {
        "year": 2015,
        "authors": ["Nguyen", "Aref", "Bravenboer", "Kollias", "Ngo", "Re", "Rudra"],
        "title": "Join Processing for Graph Patterns: An Old Dog with New Tricks",
        "file": "2015-nguyen-join-processing-graph-patterns.pdf",
        "externalUrl": "https://arxiv.org/pdf/1503.04169",
        "added": "2024-12-01"
    },
    {
        "year": 2015,
        "authors": ["Scheibli", "Dinse", "Boehm"],
        "title": "QE3D: Interactive Visualization and Exploration of Complex, Distributed Query Plans",
        "file": "2015-scheibli-interactive-visualization-of-query-plans.pdf",
        "added": "2017-03-24"
    },
    {
        "year": 2015,
        "authors": ["Xu", "Jin", "Fan", "Zhou", "Pasupathy", "Talwadker"],
        "title": "Hey, you have given me too many knobs!",
        "file": "2015-fse-xu-hey-you-have-given-me-too-many-knobs.pdf",
        "journal": "FSE",
        "added": "2017-03-18"
    },
    {
        "year": 2016,
        "authors": ["Aberger", "Tu", "Olukotun", "Re"],
        "title": "EmptyHeaded: A Relational Engine for Graph Processing",
        "file": "2016-sigmod-aberger-emptyheaded-relational-engine-graph.pdf",
        "externalUrl": "https://arxiv.org/pdf/1503.02368",
        "journal": "SIGMOD",
        "added": "2024-12-01"
    },
    {
        "year": 2016,
        "authors": ["Arntzenius", "Krishnaswami"],
        "title": "Datafun: a functional Datalog",
        "file": "2016-icfp-arntzenius-datafun.pdf",
        "externalUrl": "https://www.cl.cam.ac.uk/~nk480/datafun.pdf",
        "journal": "ICFP",
        "added": "2021-11-28"
    },
    {
        "year": 2016,
        "authors": ["Bakke", "Karger"],
        "title": "Expressive Query Construction through Direct Manipulation of Nested Relational Results",
        "externalUrl": "https://dl.acm.org/doi/10.1145/2882903.2915210",
        "journal": "SIGMOD",
        "added": "2024-06-26",
        "pdf": "wanted"
    },
    {
        "year": 2016,
        "authors": ["Camacho-rodriguez", "Colazzo", "Herschel", "Manolescu", "Chowdury"],
        "title": "PigReuse: A Reuse-based Optimizer for Pig Latin",
        "file": "2016-cikm-camacho-rodriguez-pigreuse-reuse-based-optimizer.pdf",
        "externalUrl": "https://inria.hal.science/hal-01353891/document",
        "journal": "CIKM",
        "added": "2024-01-08"
    },
    {
        "year": 2016,
        "authors": ["Kuijpers", "Vaisman"],
        "title": "A formal algebra for OLAP",
        "file": "2016-kuijpers-vaisman-a-formal-algebra-for-olap.pdf",
        "added": "2020-08-03"
    },
    {
        "year": 2016,
        "authors": ["Madsen", "Yee", "Lhoták"],
        "title": "From Datalog to FLIX: A Declarative Language for Fixed Points on Lattices",
        "file": "2016-pldi-madsen-flix.pdf",
        "externalUrl": "https://flix.dev/paper/pldi2016.pdf",
        "journal": "PLDI",
        "added": "2021-12-17"
    },
    {
        "year": 2016,
        "authors": ["Moustafa", "Papavasileiou", "Yocum", "Deutsch"],
        "title": "Datalography: Scaling Datalog Graph Analytics on Graph Processing Systems",
        "file": "2016-icbd-moustafa-papavasileiou-yocum-deutsch-datalography.pdf",
        "journal": "ICBD",
        "added": "2017-12-14"
    },
    {
        "year": 2016,
        "authors": ["Pathirage", "Plale"],
        "title": "Distributed Streaming SQL",
        "file": "2016-pathirage-plale-distributed-streaming-sql.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2016,
        "authors": ["Shaikhha", "Dashti", "Koch"],
        "title": "Push vs. Pull-Based Loop Fusion in Query Engines",
        "file": "2016-shaikhha-push-vs-pull-based.pdf",
        "externalUrl": "https://arxiv.org/pdf/1610.09166",
        "added": "2026-09-16"
    },
    {
        "year": 2016,
        "authors": ["Trummer", "Koch"],
        "title": "Multi-Objective Parametric Query Optimization",
        "file": "2016-sigmod-trummer-koch-multi-objective-parametric-query-optimization.pdf",
        "journal": "SIGMOD",
        "added": "2020-01-25"
    },
    {
        "year": 2016,
        "authors": ["Wongsuphasawat", "Moritz", "Anand", "Mackinlay", "Howe", "Heer"],
        "title": "Towards A General-Purpose Query Language for Visualization Recommendation",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/2939502.2939506",
        "journal": "HILDA",
        "added": "2024-04-01",
        "pdf": "wanted"
    },
    {
        "year": 2017,
        "authors": ["Akidau"],
        "title": "Foundations of Streaming SQL",
        "file": "2017-qcon-akidau-foundations-of-streaming-sql.pdf",
        "journal": "QConSF",
        "added": "2018-02-18"
    },
    {
        "year": 2017,
        "authors": ["Chu", "Wang", "Weitz", "Cheung"],
        "title": "Cosette: An Automated Prover for SQL",
        "file": "2017-cidr-chu-cosette-sql-prover.pdf",
        "journal": "CIDR",
        "added": "2017-08-28"
    },
    {
        "year": 2017,
        "authors": ["Dhamdhere", "McCurley", "Nahmias", "Sundarajan", "Yan"],
        "title": "Analyza: Exploring Data with Conversation",
        "file": "2017-iui-dhamdhere-analyza.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3025171.3025227",
        "journal": "IUI",
        "added": "2023-01-25"
    },
    {
        "year": 2017,
        "authors": ["Ertl"],
        "title": "New cardinality estimation algorithms for HyperLogLog sketches",
        "file": "2017-ertl-hyperloglog-sketch-estimation-paper.pdf",
        "added": "2017-03-18"
    },
    {
        "year": 2017,
        "authors": ["Hellerstein", "Sreekanti", "Gonzalez", "Dalton", "Dey", "Nag", "Ramachandran", "Arora", "Bhattacharyya", "Das", "Donsky", "Fierro", "She", "Steinbach", "Subramanian", "Sun"],
        "title": "Ground: A Data Context Service",
        "file": "2017-cidr-hellerstein.pdf",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "year": 2017,
        "authors": ["Mavlyutov", "Curino", "Asipov", "Cudre-Mauroux"],
        "title": "Dependency-Driven Analytics: a Compass for Uncharted Data Oceans",
        "file": "2017-cidr-mavlyutov-curino-provenance.pdf",
        "journal": "CIDR",
        "added": "2017-04-01"
    },
    {
        "year": 2017,
        "authors": ["Neumann", "Leis", "Kemper"],
        "title": "The Complete Story of Joins (in HyPer)",
        "file": "2017-neumann-complete-story-joins-hyper.pdf",
        "externalUrl": "http://btw2017.informatik.uni-stuttgart.de/slidesandpapers/F1-10-37/paper_web.pdf",
        "added": "2024-04-15"
    },
    {
        "year": 2017,
        "authors": ["Palkar", "Thomas", "Sanbhag", "Narayanan", "Pirk", "Schwarzkopf", "Amarasinghe", "Zaharia"],
        "title": "Weld: A Common Runtime for High Performance Data Analytics",
        "file": "2017-cidr-zaharia-weld.pdf",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "year": 2017,
        "authors": ["Passing", "Then", "Hubig", "Lang", "Schreier", "Gunnemann", "Kemper", "Neumann"],
        "title": "SQL- and Operator-centric Data Analytics in Relational Main-Memory Databases",
        "file": "2017-edbt-passing-sql-operator-centric-data.pdf",
        "externalUrl": "https://openproceedings.org/2017/conf/edbt/paper-36.pdf",
        "journal": "EDBT",
        "added": "2024-05-03"
    },
    {
        "year": 2017,
        "authors": ["Pavlo", "al."],
        "title": "Self-Driving Database Management Systems",
        "file": "2017-cidr-pavlo.pdf",
        "journal": "CIDR",
        "added": "2017-03-18"
    },
    {
        "year": 2017,
        "authors": ["Ramachandra", "Park", "Emani", "Halverson", "Galindo-Legaria", "Cunningham"],
        "title": "Froid: Optimization of Imperative Programs in a Relational Database",
        "file": "2017-vldb-ramachandra-froid.pdf",
        "externalUrl": "https://www.vldb.org/pvldb/vol11/p432-ramachandra.pdf",
        "journal": "VLDB",
        "added": "2020-10-09"
    },
    {
        "year": 2017,
        "authors": ["Shaikh", "Kitagawa"],
        "title": "StreamingCube: A Unified Framework for Stream Processing and OLAP Analysis",
        "file": "2017-shaikh-kitagawa-streaming-cube-demo.pdf",
        "added": "2018-01-21"
    },
    {
        "year": 2018,
        "authors": ["Aberger", "Lamb", "Olukotun", "Ré"],
        "title": "LevelHeaded: A Unified Engine for Business Intelligence and Linear Algebra Querying",
        "file": "2018-icde-level-headed-engine-for-linear-algebra.pdf",
        "externalUrl": "https://dawn.cs.stanford.edu/pubs/aberger-icde2018.pdf",
        "journal": "ICDE",
        "added": "2020-08-03"
    },
    {
        "year": 2018,
        "authors": ["Begoli", "Camacho", "Hyde", "Mior", "Lemire"],
        "title": "Apache Calcite: A Foundational Framework for Optimized Query Processing Over Heterogeneous Data Sources",
        "file": "2018-sigmod-begoli-camacho-hyde-mior-lemire-apache-calcite.pdf",
        "journal": "SIGMOD",
        "added": "2018-03-01"
    },
    {
        "year": 2018,
        "authors": ["Herbst"],
        "title": "Sequences yet functions: The dual nature of data stream processing",
        "file": "2018-herbst-sequences-yet-functions-the-dual-nature-of-data-stream-processing.pdf",
        "added": "2018-11-06"
    },
    {
        "year": 2018,
        "authors": ["Parreaux"],
        "title": "Comprehending Monoids with Class",
        "file": "2018-parreaux-comprehending-monoids-with-class.html",
        "externalUrl": "https://lptk.github.io/programming/2018/10/04/comprehending-monoids-with-class.html",
        "journal": "ICFP",
        "added": "2021-09-16"
    },
    {
        "year": 2018,
        "authors": ["Sakanashi", "Sakai"],
        "title": "Transformation of Combinatorial Optimization Problems Written in Extended SQL into Constraint Problems",
        "externalUrl": "https://www.trs.css.i.nagoya-u.ac.jp/~sakai/papers/PPDP2018.pdf",
        "journal": "PPDP",
        "added": "2025-12-14",
        "pdf": "wanted"
    },
    {
        "year": 2018,
        "authors": ["Sax", "Wang", "Weidlich", "Freytag"],
        "title": "Streams and Tables: Two Sides of the Same Coin",
        "file": "2018-birte-sax-streams-and-tables.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3242153.3242155",
        "journal": "BIRTE",
        "added": "2021-01-21"
    },
    {
        "year": 2019,
        "authors": ["Alvarez Picallo", "Eyers-Taylor", "Peyton Jones", "Ong"],
        "title": "Fixing incremental computation",
        "file": "2019-esop-alvarez-fixing-incremental-computation.pdf",
        "externalUrl": "https://arxiv.org/pdf/1811.06069.pdf",
        "journal": "ESOP",
        "added": "2021-08-07"
    },
    {
        "year": 2019,
        "authors": ["Begoli", "Akidau", "Hueske", "Hyde", "Knight", "Knowles"],
        "title": "One SQL to Rule Them All - an Efficient and Syntactically Idiomatic Approach to Management of Streams and Tables",
        "file": "2019-sigmod-begoli-one-sql-to-rule-them-all.pdf",
        "presentationUrl": "https://s.apache.org/streaming-sql-apachecon-na-2019",
        "journal": "SIGMOD",
        "added": "2019-07-19"
    },
    {
        "year": 2019,
        "authors": ["Hellerstein", "Faleiro", "Gonzalez", "Schleier-Smith", "Sreekanti", "Tumanov", "Wu"],
        "title": "Serverless Computing: One Step Forward, Two Steps Back",
        "file": "2019-cidr-hellerstein-serverless.pdf",
        "journal": "CIDR",
        "added": "2019-01-22"
    },
    {
        "year": 2019,
        "authors": ["Idreos", "Dayan", "Qin", "Akmanalp", "Hilgard", "Ross", "Lennon", "Jain", "Gupta", "Zhu"],
        "title": "Design Continuums and the Path Toward Self-Designing Key-Value Stores that Know and Learn",
        "file": "2019-cidr-idreos-design-continuums.pdf",
        "externalUrl": "http://cidrdb.org/cidr2019/papers/p143-idreos-cidr19.pdf",
        "journal": "CIDR",
        "added": "2021-05-18"
    },
    {
        "year": 2019,
        "authors": ["Tang"],
        "title": "Intermittent Query Processing",
        "file": "2019-vldb-tang-intermittent-query-processing.pdf",
        "journal": "VLDB",
        "added": "2020-01-25"
    },
    {
        "year": 2020,
        "authors": ["Arntzenius", "Krishnaswami"],
        "title": "Seminaïve Evaluation for a Higher-Order Functional Language",
        "file": "2020-popl-arntzenius-seminaive-datafun.pdf",
        "externalUrl": "https://www.cl.cam.ac.uk/~nk480/seminaive-datafun.pdf",
        "journal": "POPL",
        "added": "2021-08-19"
    },
    {
        "year": 2020,
        "authors": ["Bittmann", "Alvaro", "Mehra", "Long", "Miller"],
        "title": "Twizzler: a Data-Centric OS for Non-Volatile Memory",
        "externalUrl": "https://www.ssrc.ucsc.edu/media/pubs/290fdd42d433318fb376ae0381db4e7bc6ed1ae5.pdf",
        "journal": "USENIX ATC",
        "added": "2023-06-22",
        "pdf": "wanted"
    },
    {
        "year": 2020,
        "authors": ["Do", "Graefe"],
        "title": "Sort-based grouping and aggregation",
        "file": "2020-vldb-do-graefe-sort-based-grouping-and-aggregation.pdf",
        "externalUrl": "https://arxiv.org/pdf/2010.00152.pdf",
        "journal": "VLDB",
        "added": "2021-01-19"
    },
    {
        "year": 2020,
        "authors": ["Duta", "Hirn", "Grust"],
        "title": "Compiling PL/SQL Away",
        "file": "2020-cidr-duta-compiling-pl-sql.pdf",
        "externalUrl": "http://cidrdb.org/cidr2020/papers/p1-duta-cidr20.pdf",
        "journal": "CIDR",
        "added": "2020-10-09"
    },
    {
        "year": 2020,
        "authors": ["Hilprecht", "Molina", "Schmidt", "Kersting", "Kulessa", "Binnig"],
        "title": "DeepDB: Learn from Data, not Queries!",
        "file": "2020-vldb-hilprecht-deepdb.pdf",
        "externalUrl": "http://www.vldb.org/pvldb/vol13/p992-hilprecht.pdf",
        "journal": "VLDB",
        "added": "2021-08-18"
    },
    {
        "year": 2020,
        "authors": ["Rowling, J.K."],
        "title": "The Ickabog",
        "file": "ickabog.html",
        "added": "2020-08-03"
    },
    {
        "year": 2020,
        "authors": ["Valdron", "Pu"],
        "title": "Data Driven Relational Constraint Programming",
        "file": "2020-iri-valdron-data-driven-relational-constraint.pdf",
        "externalUrl": "https://kenpu.ca/static/pdfs/Data_Constraint_Programming.pdf",
        "journal": "IRI",
        "added": "2025-11-27"
    },
    {
        "year": 2020,
        "authors": ["Voropai"],
        "title": "Hybrid Ontology-Oriented Programming for Semi-Structured Data Processing",
        "externalUrl": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3555711",
        "added": "2025-12-23",
        "pdf": "wanted"
    },
    {
        "year": 2021,
        "authors": ["Akidau", "Begoli", "Chernyak", "Hueske", "Knight", "Knowles", "Mills", "Sotolongo"],
        "title": "Watermarks in Stream Processing Systems: Semantics and Comparative Analysis of Apache Flink and Google Cloud Dataflow",
        "file": "2021-vldb-akidau-watermarks.pdf",
        "externalUrl": "https://vldb.org/pvldb/vol14/p3135-begoli.pdf",
        "journal": "VLDB",
        "added": "2019-08-22"
    },
    {
        "year": 2021,
        "authors": ["Grandi", "Mandreoli", "Matoglia", "Penzo"],
        "title": "Unleashing the power of querying streaming data in a temporal database world: A relational algebra approach",
        "file": "2021-grandi-temporal-streaming.pdf",
        "externalUrl": "https://doi.org/10.1016/j.is.2021.101872",
        "journal": "Information Systems",
        "added": "2021-09-21"
    },
    {
        "year": 2021,
        "authors": ["Kohn", "Leis", "Neumann"],
        "title": "Building Advanced SQL Analytics From Low-Level Plan Operators",
        "file": "2021-sigmod-kohn-lolepops.pdf",
        "externalUrl": "http://db.in.tum.de/~kohn/papers/lolepops-sigmod21.pdf",
        "journal": "SIGMOD",
        "added": "2021-08-10"
    },
    {
        "year": 2021,
        "authors": ["Schiavio", "Bonetta", "Binder"],
        "title": "Language-Agnostic Integrated Queries in a Managed Polyglot Runtime",
        "file": "2021-vldb-schiavio-language-agnostic-integrated-queries.pdf",
        "externalUrl": "http://www.vldb.org/pvldb/vol14/p1414-schiavio.pdf",
        "journal": "VLDB",
        "added": "2021-05-18"
    },
    {
        "year": 2021,
        "authors": ["Wang", "Zeng", "Huang", "Chen", "Cui", "Wang", "Liu", "Fan", "Qu", "Hou", "Guan", "Li", "Zhou"],
        "title": "Tempura: A General Cost-Based Optimizer Framework for Incremental Data Processing",
        "file": "2021-vldb-wang-tempura.pdf",
        "externalUrl": "https://kai-zeng.github.io/papers/tempura-vldb2021.pdf",
        "journal": "VLDB",
        "added": "2020-12-28"
    },
    {
        "year": 2022,
        "authors": ["Abo Khamis", "Ngo", "Pichler", "Suciu", "Wang"],
        "title": "Convergence of Datalog over (Pre-) Semirings",
        "file": "2022-pods-abo-khamis-convergence-datalog-over-pre.pdf",
        "externalUrl": "https://arxiv.org/pdf/2105.14435.pdf",
        "journal": "PODS",
        "added": "2023-03-12"
    },
    {
        "year": 2022,
        "authors": ["Budiu", "McSherry", "Ryzhyk", "Tannen"],
        "title": "DBSP: Automatic Incremental View Maintenance for Rich Query Languages",
        "file": "2022-budiu-dbsp-automatic-incremental-view.pdf",
        "externalUrl": "https://arxiv.org/abs/2203.16684",
        "added": "2023-02-07"
    },
    {
        "year": 2022,
        "authors": ["Hanus"],
        "title": "From Logic to Functional Logic Programs",
        "file": "2022-tplp-hanus-from-logic-functional-logic.pdf",
        "externalUrl": "https://arxiv.org/pdf/2205.06841",
        "journal": "TPLP",
        "added": "2025-12-11"
    },
    {
        "year": 2022,
        "authors": ["Kraft", "Kazhamiaka", "Bailis", "Zaharia"],
        "title": "Data-Parallel Actors: A Programming Model for Scalable Query Serving Systems",
        "file": "2022-nsdi-kraft-dpa.pdf",
        "externalUrl": "https://www.usenix.org/system/files/nsdi22-paper-kraft.pdf",
        "journal": "NSDI",
        "added": "2022-09-08"
    },
    {
        "year": 2022,
        "authors": ["Pacak", "Erdweg"],
        "title": "Functional Programming with Datalog",
        "file": "2022-ecoop-pacak-functional-programming-datalog.pdf",
        "externalUrl": "https://drops.dagstuhl.de/storage/00lipics/lipics-vol222-ecoop2022/LIPIcs.ECOOP.2022.7/LIPIcs.ECOOP.2022.7.pdf",
        "journal": "ECOOP",
        "added": "2024-12-01"
    },
    {
        "year": 2022,
        "authors": ["Stanford"],
        "title": "Safe Programming over Distributed Streams",
        "file": "2022-stanford-safe-streams.pdf",
        "externalUrl": "https://www.cis.upenn.edu/~castan/doc/2022/dissertation.pdf",
        "journal": "Dissertation",
        "added": "2022-09-24"
    },
    {
        "year": 2022,
        "authors": ["Zhang", "Wang", "Willsey", "Tatlock"],
        "title": "Relational E-matching",
        "file": "2022-popl-zhang-relational-e-matching.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3498696",
        "journal": "POPL",
        "added": "2024-06-18"
    },
    {
        "year": 2023,
        "authors": ["Akidau", "Barbier", "Cseri", "Hueske", "Jones", "Lionheart", "Mills", "Pauliukevich", "Probst", "Semmler", "Sotolongo", "Zhang"],
        "title": "What’s the Difference? Incremental Processing with Change Queries in Snowflake",
        "file": "2023-sigmod-akidau-snowflake-change.pdf",
        "externalUrl": "https://liuyehcf.github.io/resources/paper/Incremental-Processing-with-Change-Queries-in-Snowflake.pdf",
        "journal": "SIGMOD",
        "added": "2023-08-22"
    },
    {
        "year": 2023,
        "authors": ["Bhanuka", "Parreaux", "Binder", "Brachthäuser"],
        "title": "Getting into the Flow: Towards Better Type Error Messages for Constraint-Based Type Inference",
        "file": "2023-oopsla-bhanuka-getting-into-flow-better.pdf",
        "externalUrl": "https://doi.org/10.1145/3622812",
        "journal": "OOPSLA",
        "added": "2025-07-22"
    },
    {
        "year": 2023,
        "authors": ["Fent", "Moerkotte", "Neumann"],
        "title": "Asymptotically Better Query Optimization Using Indexed Algebra",
        "file": "2023-vldb-fent-indexed-algebra.pdf",
        "externalUrl": "http://131.159.16.103/~fent/papers/p2755-fent.pdf",
        "journal": "VLDB",
        "added": "2023-08-08"
    },
    {
        "year": 2023,
        "authors": ["Hellerstein", "Laddad", "Milano", "Power", "Samuel"],
        "title": "Invited Paper: Initial Steps Toward a Compiler for Distributed Programs",
        "file": "2023-applied-hellerstein-invited-paper-initial-steps.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3584684.3597272",
        "journal": "ApPLIED",
        "added": "2024-09-16"
    },
    {
        "year": 2023,
        "authors": ["Kuschewski", "Alhomssi", "Sauerwein", "Leis"],
        "title": "BtrBlocks: Efficient Columnar Compression for Data Lakes",
        "file": "2023-sigmod-kuschewski-btrblocks-efficient-columnar-compression.pdf",
        "externalUrl": "https://www.cs.cit.tum.de/fileadmin/w00cfj/dis/papers/btrblocks.pdf",
        "journal": "SIGMOD",
        "added": "2024-05-15"
    },
    {
        "year": 2023,
        "authors": ["Libkin", "Peterfreund"],
        "title": "SQL Nulls and Two-Valued Logic",
        "file": "2023-pods-libkin-sql-nulls-two-valued.pdf",
        "externalUrl": "https://www.pure.ed.ac.uk/ws/portalfiles/portal/341639713/SQL_Nulls_LIBKIN_DOA03092022_AFV_CC_BY.pdf",
        "journal": "PODS",
        "added": "2024-04-15"
    },
    {
        "year": 2023,
        "authors": ["Madsen", "van de Pol", "Henriksen"],
        "title": "Fast and Efficient Boolean Unification for Hindley-Milner-Style Type and Effect Systems",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3622816",
        "journal": "OOPSLA2",
        "added": "2025-03-23",
        "pdf": "wanted"
    },
    {
        "year": 2023,
        "authors": ["Sanca", "Ailamaki"],
        "title": "Analytical Engines With Context-Rich Processing: Towards Efficient Next-Generation Analytics",
        "file": "2023-icde-sanca.pdf",
        "externalUrl": "https://arxiv.org/pdf/2212.07517.pdf",
        "journal": "ICDE",
        "added": "2023-07-31"
    },
    {
        "year": 2023,
        "authors": ["Verwiebe", "Grulich", "Traub", "Markl"],
        "title": "Survey of window types for aggregation in stream processing systems",
        "file": "2023-vldb-verwiebe-window-types.pdf",
        "externalUrl": "https://link.springer.com/article/10.1007/s00778-022-00778-6",
        "journal": "VLDB",
        "added": "2023-02-21"
    },
    {
        "year": 2023,
        "authors": ["Zhang", "Wang", "Flatt", "Cao", "Zucker", "Rosenthal", "Tatlock", "Willsey"],
        "title": "Better Together: Unifying Datalog and Equality Saturation",
        "file": "2023-pldi-zhang-better-together-unifying-datalog.pdf",
        "externalUrl": "https://arxiv.org/abs/2304.04332",
        "journal": "PLDI",
        "added": "2024-02-13"
    },
    {
        "year": 2024,
        "authors": ["Huang", "Damalapati", "Wu"],
        "title": "Aggregation Consistency Errors in Semantic Layers and How to Avoid Them",
        "file": "2024-huang-aggregation-consistency-errors-semantic.pdf",
        "externalUrl": "https://arxiv.org/pdf/2307.00417",
        "added": "2024-06-23"
    },
    {
        "year": 2024,
        "authors": ["Huang", "Wu"],
        "title": "Lightweight Materialization for Fast Dashboards Over Joins",
        "file": "2024-sigmod-huang-lightweight-materialization-fast-dashboards.pdf",
        "externalUrl": "https://arxiv.org/pdf/2308.12480",
        "journal": "SIGMOD",
        "added": "2024-06-23"
    },
    {
        "year": 2024,
        "authors": ["Hyde", "Fremlin"],
        "title": "Measures in SQL",
        "file": "2024-sigmod-hyde-measures-sql.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3626246.3653374",
        "journal": "SIGMOD",
        "added": "2024-06-18"
    },
    {
        "year": 2024,
        "authors": ["Kiselyov"],
        "title": "MetaOCaml: Ten Years Later",
        "file": "2024-flops-kiselyov-metaocaml-ten-years-later.pdf",
        "externalUrl": "https://okmij.org/ftp/meta-programming/design-10.pdf",
        "journal": "FLOPS",
        "added": "2025-11-28"
    },
    {
        "year": 2024,
        "authors": ["Laddad", "Cheung", "Hellerstein"],
        "title": "Suki: Choreographed Distributed Dataflow in Rust",
        "file": "2024-laddad-suki-choreographed-distributed-dataflow.pdf",
        "externalUrl": "https://arxiv.org/pdf/2406.14733v1",
        "added": "2024-06-27"
    },
    {
        "year": 2024,
        "authors": ["Liu", "Arulaj", "Orso"],
        "title": "A Framework For Inferring Properties of User-Defined Functions",
        "externalUrl": "https://dl.acm.org/doi/10.1145/3597503.3639147",
        "journal": "ICSE",
        "added": "2024-06-28",
        "pdf": "wanted"
    },
    {
        "year": 2024,
        "authors": ["Neumann", "Leis"],
        "title": "A Critique of Modern SQL And A Proposal Towards A Simple and Expressive Query Language",
        "file": "2024-cidr-neumann-critique-modern-sql-proposal.pdf",
        "externalUrl": "https://www.cidrdb.org/cidr2024/papers/p48-neumann.pdf",
        "journal": "CIDR",
        "added": "2024-04-15"
    },
    {
        "year": 2024,
        "authors": ["Ngom", "Kraska"],
        "title": "Mallet: SQL Dialect Translation with LLM Rule Generation",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3663742.3663973",
        "journal": "SIGMOD",
        "added": "2024-06-17",
        "pdf": "wanted"
    },
    {
        "year": 2024,
        "authors": ["Patel", "Guestrin", "Jha", "Zaharia"],
        "title": "LOTUS: Enabling Semantic Queries with LLMs Over Tables of Unstructured and Structured Data",
        "file": "2024-patel-lotus-enabling-semantic-queries.pdf",
        "externalUrl": "https://arxiv.org/pdf/2407.11418v1",
        "added": "2024-11-04"
    },
    {
        "year": 2024,
        "authors": ["Power", "Achalla", "Cottone", "Macasaet", "Hellerstein"],
        "title": "Wrapping Rings in Lattices: An Algebraic Symbiosis of Incremental View Maintenance and Eventual Consistency",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3642976.3653031",
        "journal": "PaPoC",
        "added": "2024-06-15",
        "pdf": "wanted"
    },
    {
        "year": 2024,
        "authors": ["Rajan", "Rastogi", "Lal"],
        "title": "Welding Natural Language Queries to Analytics IRs with LLMs",
        "file": "2024-cidr-rajan-welding-natural-language-queries.pdf",
        "externalUrl": "https://www.cidrdb.org/cidr2024/papers/p79-rajan.pdf",
        "journal": "CIDR",
        "added": "2024-02-09"
    },
    {
        "year": 2024,
        "authors": ["Segeljakt", "Haridi", "Carbone"],
        "title": "AquaLang: A Dataflow Programming Language",
        "file": "2024-debs-segeljakt-aqualang-dataflow-programming-language.pdf",
        "externalUrl": "https://dl.acm.org/doi/pdf/10.1145/3629104.3666030",
        "journal": "DEBS",
        "added": "2024-09-13"
    },
    {
        "year": 2024,
        "authors": ["Sheard", "Nelson"],
        "title": "Type Safe Abstractions Using Program Generators",
        "externalUrl": "https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=8bf5b2a878b5c7251d08f538cd40595c812a947c",
        "added": "2024-12-07",
        "pdf": "wanted"
    },
    {
        "year": 2024,
        "authors": ["Shute", "Bales", "Brown", "Browne", "Dolphin", "Kudtarkar", "Litvinov", "Ma", "Morcos", "Shen", "Wilhite", "Wu", "Yu"],
        "title": "SQL Has Problems. We Can Fix Them: Pipe Syntax In SQL",
        "file": "2024-vldb-shute-sql-has-problems-we.pdf",
        "externalUrl": "https://www.vldb.org/pvldb/vol17/p4051-shute.pdf",
        "journal": "VLDB",
        "added": "2024-09-16"
    },
    {
        "year": 2024,
        "authors": ["Zeng", "Hui", "Shen", "Pavlo", "McKinney", "Zhang"],
        "title": "An Empirical Evaluation of Columnar Storage Formats",
        "file": "2024-vldb-zeng-empirical-evaluation-columnar-storage.pdf",
        "externalUrl": "https://www.vldb.org/pvldb/vol17/p148-zeng.pdf",
        "journal": "VLDB",
        "added": "2024-05-15"
    },
    {
        "year": 2025,
        "authors": ["He"],
        "title": "Bridging the gap between Incremental View Maintenance and Query Plan",
        "file": "2025-he-bridging-gap-between-incremental.pdf",
        "externalUrl": "https://qiyanghe1998.github.io/static/files/ivm-report.pdf",
        "added": "2025-05-05"
    },
    {
        "year": 2025,
        "authors": ["Power", "Koutris", "Hellerstein"],
        "title": "The Free Termination Property of Queries Over Time",
        "file": "2025-power-free-termination-property-queries.pdf",
        "externalUrl": "https://arxiv.org/pdf/2502.00222",
        "added": "2025-02-06"
    },
    {
        "year": 2025,
        "authors": ["Zhao", "Yu", "Rao", "Frisk", "Fan", "Koutris"],
        "title": "FlowLog: Efficient and Extensible Datalog via Incrementality",
        "file": "2025-zhao-flowlog-efficient-extensible-datalog.pdf",
        "externalUrl": "https://arxiv.org/pdf/2511.00865",
        "added": "2025-11-17"
    },
    {
        "year": 2026,
        "authors": ["Aref", "Guagliardo", "Kastrinis", "Libkin", "Marsault", "Martens", "McGrath", "Murlak", "Nystrom", "Peterfreund", "Rogers", "Sirangelo", "Vrgoč", "Zhao", "Zreika"],
        "title": "Rel: A Programming Language for Relational Data",
        "file": "2026-aref-rel-programming-language-relational.pdf",
        "externalUrl": "https://arxiv.org/pdf/2504.10323v2",
        "added": "2026-09-11"
    },
    {
        "year": 2026,
        "authors": ["Brucato", "Kholodkov", "Little", "Mayer", "Nguyen"],
        "title": "DeQL: A Decision Query Language for Prescriptive Analytics over Relational Data",
        "file": "2026-brucato-deql-decision-query-language.pdf",
        "externalUrl": "https://arxiv.org/pdf/2606.19751",
        "added": "2026-11-12"
    },
    {
        "year": 2026,
        "authors": ["Shute", "Zheng", "Kudtarkar"],
        "title": "Semantic Data Modeling, Graph Query, and SQL, Together at Last?",
        "file": "2026-cidr-shute-semantic-data-modeling-graph.pdf",
        "externalUrl": "https://vldb.org/cidrdb/papers/2026/p11-shute.pdf",
        "journal": "CIDR",
        "added": "2025-12-21"
    },
]
# END RECORDS

DIR = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(DIR, 'site')
CACHE = os.path.join(SITE, 'cache')
INDEX = os.path.join(SITE, 'index.html')
# The only entries allowed in site/.
SITE_ENTRIES = {'index.html', 'cache'}
SELF = os.path.abspath(__file__)

FIELDS = ['year', 'authors', 'title', 'file', 'externalUrl',
          'presentationUrl', 'journal', 'added', 'pdf', 'pdfNote']
PDF_STATES = ['wanted', 'unavailable']
# A wanted PDF is overdue this many days after its paper was added.
OVERDUE_DAYS = 14
REQUIRED = ['year', 'authors', 'title', 'added']


def sort_key(r):
    return (r['year'], r['authors'][0].lower() if r['authors'] else '',
            r['title'].lower())


def normalize_title(t):
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


STOP_WORDS = {'a', 'an', 'the', 'of', 'for', 'in', 'on', 'and', 'to',
              'with', 'using', 'via', 'by', 'is', 'towards', 'toward'}


def ascii_words(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.findall(r'[a-z0-9]+', s.lower())


def default_file(r):
    """Returns a file name by the convention YYYY-venue-author-slug.pdf."""
    words = [w for w in ascii_words(r['title']) if w not in STOP_WORDS]
    parts = ([str(r['year'])]
             + ascii_words(r.get('journal', ''))[:1]
             + ['-'.join(ascii_words(r['authors'][0]))]
             + words[:4])
    return '-'.join(p for p in parts if p) + '.pdf'


def has_pdf(r):
    return bool(r.get('file')) and os.path.exists(
        os.path.join(CACHE, r['file']))


def age_days(r):
    added = datetime.date.fromisoformat(r['added'])
    return (datetime.date.today() - added).days


def wanted(recs):
    """Returns the records whose PDF is wanted, oldest first."""
    return sorted((r for r in recs if r.get('pdf') == 'wanted'),
                  key=lambda r: r['added'])


def find_record(recs, key):
    """Returns the record whose title, file or externalUrl is key."""
    k = normalize_title(key)
    found = [r for r in recs
             if key in (r.get('file'), r.get('externalUrl'))
             or normalize_title(r['title']) == k]
    if len(found) != 1:
        die([f'{len(found)} records match "{key}"; give the exact title, '
             f'file or externalUrl'])
    return found[0]


def validate(recs):
    """Returns a list of error messages."""
    errors = []
    files = {}
    titles = {}
    urls = {}
    for r in recs:
        name = r.get('title', repr(r))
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
        for k in ['title', 'file', 'externalUrl', 'presentationUrl',
                  'journal', 'added', 'pdf', 'pdfNote']:
            if k in r and not (isinstance(r[k], str) and r[k]):
                errors.append(f'{name}: {k} must be a non-empty string '
                              f'(omit it if unknown)')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(r.get('added', ''))):
            errors.append(f'{name}: added must be YYYY-MM-DD')
        if ('file' in r) == ('pdf' in r):
            errors.append(f'{name}: needs either "file" or "pdf" (one of '
                          f'{", ".join(PDF_STATES)}), not both')
        if 'pdf' in r and r['pdf'] not in PDF_STATES:
            errors.append(f'{name}: pdf must be one of '
                          f'{", ".join(PDF_STATES)}')
        if 'pdfNote' in r and 'pdf' not in r:
            errors.append(f'{name}: pdfNote is only allowed with "pdf"')
        f = r.get('file')
        if f:
            if '/' in f or not re.fullmatch(r'[A-Za-z0-9._-]+', f):
                errors.append(f'{name}: bad file name "{f}"')
            if f in files:
                errors.append(f'{name}: file "{f}" is also used by '
                              f'"{files[f]}"')
            files[f] = name
        t = normalize_title(r.get('title', ''))
        if t in titles:
            errors.append(f'{name}: duplicate title (see "{titles[t]}")')
        titles[t] = name
        u = r.get('externalUrl')
        if u:
            if u in urls:
                errors.append(f'{name}: externalUrl is also used by '
                              f'"{urls[u]}"')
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
    with open(SELF, encoding='utf-8') as f:
        src = f.read()
    begin = '# BEGIN RECORDS\n'
    end = '# END RECORDS\n'
    i = src.index(begin) + len(begin)
    j = src.index(end)
    src = src[:i] + format_records(recs) + src[j:]
    with open(SELF, 'w', encoding='utf-8') as f:
        f.write(src)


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
    w('.title { font-style: italic; }\n')
    w('</style>\n')
    w('</head>\n')
    w('<body>\n')
    w('<h1>Libris</h1>\n')
    w('<p>Julian Hyde\'s library of papers: '
      f'{len(recs)} papers. Generated by <code>generate.py</code>; '
      'do not edit.</p>\n')
    year = None
    for r in sorted(recs, key=sort_key, reverse=True):
        if r['year'] != year:
            if year is not None:
                w('</ul>\n')
            year = r['year']
            w(f'<h2 id="y{year}">{year}</h2>\n<ul>\n')
        links = []
        if r.get('file'):
            links.append(f'<a href="cache/{e(r["file"])}">pdf</a>')
        if r.get('externalUrl'):
            links.append(f'<a href="{e(r["externalUrl"])}">ext</a>')
        if r.get('presentationUrl'):
            links.append(f'<a href="{e(r["presentationUrl"])}">slides</a>')
        venue = f'{e(r["journal"])} ' if r.get('journal') else ''
        w(f'<li>{e(", ".join(r["authors"]))}. '
          f'<span class="title">{e(r["title"])}</span> '
          f'({venue}{r["year"]}'
          f'{", " if links else ""}{", ".join(links)})</li>\n')
    if year is not None:
        w('</ul>\n')
    w('</body>\n')
    w('</html>\n')
    return ''.join(out)


def write_index(recs):
    with open(INDEX, 'w', encoding='utf-8') as f:
        f.write(render(recs))


USER_AGENT = 'libris/1.0 (a personal library of papers)'


def http_get(url, accept='*/*', timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT,
                                               'Accept': accept})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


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
    return m.group(1).removesuffix('.pdf') if m else None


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
            urls += [l['pdf_url'] for l in locs if l.get('pdf_url')]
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


def fetch_pdf(r, given=None):
    """Looks for r's PDF; if found, puts it in site/cache/ and sets
    r['file']. Returns (url, size) or (None, list of reasons)."""
    name = r.get('file') or default_file(r)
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
            shutil.move(path, os.path.join(CACHE, name))
            r['file'] = name
            r.pop('pdf', None)
            r.pop('pdfNote', None)
            return url, n
    return None, reasons or ['no candidate URLs']


def die(errors):
    for m in errors:
        print(f'error: {m}', file=sys.stderr)
    sys.exit(1)


def main(args):
    if not args:
        errors = validate(records)
        if errors:
            die(errors)
        write_index(records)
        print(f'Wrote site/index.html ({len(records)} papers)')
    elif args == ['--check']:
        errors = validate(records)
        if records != sorted(records, key=sort_key):
            errors.append('records are not sorted; run ./generate.py '
                          '--format')
        try:
            with open(INDEX, encoding='utf-8') as f:
                current = f.read()
        except FileNotFoundError:
            current = None
        if current != render(records):
            errors.append('site/index.html is out of date; run '
                          './generate.py')
        extra = sorted(set(os.listdir(SITE)) - SITE_ENTRIES)
        if extra:
            errors.append(f'site/ is served, so it may hold only '
                          f'index.html and cache/; remove '
                          f'{", ".join(extra)}')
        if errors:
            die(errors)
        if os.path.isdir(CACHE):
            missing = [r['file'] for r in records
                       if r.get('file')
                       and not os.path.exists(os.path.join(CACHE,
                                                           r['file']))]
            for m in missing[:5]:
                print(f'warning: site/cache/{m} is missing', file=sys.stderr)
            if len(missing) > 5:
                print(f'warning: ... and {len(missing) - 5} more files '
                      f'missing from site/cache/', file=sys.stderr)
        w = wanted(records)
        overdue = [r for r in w if age_days(r) > OVERDUE_DAYS]
        if overdue:
            print(f'reminder: {len(overdue)} of the {len(w)} wanted PDFs '
                  f'are overdue (added more than {OVERDUE_DAYS} days ago). '
                  f'Run /add-paper missing, or ./generate.py --missing. '
                  f'Oldest:', file=sys.stderr)
            for r in overdue[:3]:
                print(f'reminder:   {r["added"]}  {r["title"]}',
                      file=sys.stderr)
        elif w:
            print(f'{len(w)} wanted PDFs, none overdue', file=sys.stderr)
        print(f'OK ({len(records)} papers)')
    elif args == ['--format']:
        write_records(records)
    elif args == ['--missing']:
        w = wanted(records)
        for r in w:
            days = age_days(r)
            flag = ' OVERDUE' if days > OVERDUE_DAYS else ''
            note = f'  ({r["pdfNote"]})' if r.get('pdfNote') else ''
            print(f'{r["added"]} {days:4d}d{flag}  {r["title"]} '
                  f'({r["year"]}){note}')
            print(f'      {r.get("externalUrl", "(no externalUrl)")}')
        lost = [r for r in records if r.get('file') and not has_pdf(r)]
        for r in lost:
            print(f'not in cache: site/cache/{r["file"]}  {r["title"]}')
        given_up = sum(r.get('pdf') == 'unavailable' for r in records)
        overdue = sum(age_days(r) > OVERDUE_DAYS for r in w)
        print(f'{len(w)} wanted ({overdue} overdue), {len(lost)} not in '
              f'cache, {given_up} unavailable, of {len(records)} papers',
              file=sys.stderr)
    elif args and args[0] == '--give-up' and len(args) in (2, 3):
        r = find_record(records, args[1])
        if r.get('file'):
            die([f'"{r["title"]}" already has a PDF, {r["file"]}'])
        r['pdf'] = 'unavailable'
        if len(args) == 3:
            r['pdfNote'] = args[2]
        errors = validate(records)
        if errors:
            die(errors)
        write_records(records)
        write_index(records)
        print(f'Gave up on the PDF of "{r["title"]}"')
    elif args and args[0] == '--attach' and len(args) == 3:
        r = find_record(records, args[1])
        path = os.path.expanduser(args[2])
        with open(path, 'rb') as f:
            data = f.read()
        if not data.startswith(b'%PDF'):
            die([f'{path} is not a PDF'])
        r.setdefault('file', default_file(r))
        r.pop('pdf', None)
        r.pop('pdfNote', None)
        errors = validate(records)
        if errors:
            die(errors)
        os.makedirs(CACHE, exist_ok=True)
        dest = os.path.join(CACHE, r['file'])
        with open(dest + '.part', 'wb') as f:
            f.write(data)
        os.replace(dest + '.part', dest)
        write_records(records)
        write_index(records)
        print(f'Attached site/cache/{r["file"]} ({len(data)} bytes) to '
              f'"{r["title"]}"; wrote site/index.html')
    elif args and args[0] == '--add' and len(args) in (2, 4):
        if len(args) == 4 and args[2] != '--download':
            die(['usage: --add JSON [--download URL]'])
        r = json.loads(args[1])
        r.setdefault('added', datetime.date.today().isoformat())
        given = args[3] if len(args) == 4 else None
        if r.get('file') and os.path.exists(os.path.join(CACHE, r['file'])):
            pass
        elif r.get('pdf') == 'unavailable':
            r.pop('file', None)
        else:
            file = r.pop('file', None)
            r.pop('pdf', None)
            errors = validate(records + [dict(r, pdf='wanted')])
            if errors:
                die(errors)
            if file:
                r['file'] = file
            url, info = fetch_pdf(r, given)
            if url:
                print(f'Downloaded site/cache/{r["file"]} ({info} bytes) '
                      f'from {url}')
            else:
                r.pop('file', None)
                r['pdf'] = 'wanted'
                print('No PDF found; the PDF is wanted. Tried:',
                      file=sys.stderr)
                for m in info:
                    print(f'  {m}', file=sys.stderr)
        recs = records + [r]
        errors = validate(recs)
        if errors:
            if r.get('file'):
                os.remove(os.path.join(CACHE, r['file']))
            die(errors)
        write_records(recs)
        write_index(recs)
        print(f'Added "{r["title"]}"; wrote site/index.html '
              f'({len(recs)} papers)')
    elif args and args[0] == '--fetch' and len(args) in (2, 3):
        r = find_record(records, args[1])
        if has_pdf(r):
            die([f'"{r["title"]}" already has its PDF, {r["file"]}'])
        url, info = fetch_pdf(r, args[2] if len(args) == 3 else None)
        if not url:
            print(f'No PDF found for "{r["title"]}". Tried:',
                  file=sys.stderr)
            for m in info:
                print(f'  {m}', file=sys.stderr)
            sys.exit(1)
        write_records(records)
        write_index(records)
        print(f'Attached site/cache/{r["file"]} ({info} bytes) from {url}')
    elif args == ['--fetch-wanted']:
        w = wanted(records)
        found = 0
        for r in w:
            url, info = fetch_pdf(r)
            if url:
                found += 1
                print(f'found      {r["title"]}\n           {url}')
            else:
                print(f'not found  {r["title"]}')
        write_records(records)
        write_index(records)
        print(f'Found {found} of {len(w)} wanted PDFs', file=sys.stderr)
    else:
        print('usage: ./generate.py [--check | --format | --missing | '
              '--add JSON [--download URL] | --fetch KEY [URL] | '
              '--fetch-wanted | --attach KEY PATH | '
              '--give-up KEY [REASON]]\n'
              'See the comment at the top of generate.py.',
              file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main(sys.argv[1:])

# End generate.py
