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

[![verify](https://github.com/julianhyde/libris/actions/workflows/verify.yml/badge.svg)](https://github.com/julianhyde/libris/actions/workflows/verify.yml)

Julian Hyde's personal library of papers: relational theory, query
optimization, incremental and stream processing, and functional
programming and type theory.

Served at <https://www.hydromatic.net/libris/>.

The catalog lives in `generate.py`, which also generates the page,
`site/index.html`. Each paper has a short id such as
`codd1970relational`, and its PDF is `site/cache/<id>.pdf`. The PDFs
are not in git.

## Getting started

```
git clone <repo> libris
cd libris
git config core.hooksPath hooks
```

To add a paper, start Claude Code in the sandbox and run:

```
/add-paper https://arxiv.org/abs/2203.16684
```

It adds the paper, downloads its PDF if it can, regenerates the page
and commits the change (but does not push).

Before you push, run `./verify`. CI runs it on every push and pull
request.

See [HOWTO.md](HOWTO.md) for how it all works: ids, adding papers with
Claude or by hand, the PDF lifecycle, the commands, and serving the site.

## License

The code and the catalog (the records in `generate.py`, and the
generated page) are licensed under the [Apache License, Version
2.0](LICENSE). See [NOTICE](NOTICE).

The papers themselves are not part of this repository and are not
covered by that license. Each remains the property of its authors or
publisher. The same goes for the sources in `src/`: they are in the
repository, but they are not covered by the license.
