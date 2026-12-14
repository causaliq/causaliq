---
paths:
  - "mkdocs.yml"
  - "docs/**"
  - "hooks/**"
---
# Rules for the Umbrella Website

## Purpose

The site is the public face of CausalIQ, with three jobs:

- **Learn** - explain causal discovery and inference, from foundations to
  current practice, to a reader who may not know the field.
- **Software** - explain the CausalIQ packages and how they fit together, as
  the entry point for people who want to use them.
- **Research** - record published papers and, in time, how to reproduce
  their results.

The paper library under `library/` supports Learn: it holds annotated entries
for the foundational and current papers that Learn pages cite.

## Scope

This policy governs the public website that MkDocs builds from this umbrella
repository: `mkdocs.yml`, everything under `docs/`, and the validation hook in
`hooks/` that enforces the library contract. It applies to no other
repository. Package documentation follows [Documentation](04-docs.md) for prose
and the repository layout in [Plan Phase](00-plan.md); this file governs what
the umbrella site publishes and how it is arranged.

## What is published

Every file under `docs/` is built and served unless it is excluded. Put each
page into exactly one of three states, and record the choice in `mkdocs.yml`:

| State | Mechanism | Effect |
| ----- | --------- | ------ |
| Listed | an entry in `nav` | linked from the tabs and menus, and indexed |
| Published, not listed | a pattern in `not_in_nav` | reachable by URL and indexed, absent from menus |
| Not published | a pattern in `exclude_docs` | never built, so its URL returns 404 |

- `not_in_nav` and `exclude_docs` are **top-level** keys, siblings of `nav`,
  `theme` and `plugins`. They are never items inside `nav`: a `- not_in_nav:`
  line under `nav` creates a navigation section of that name, and MkDocs then
  warns that its path does not exist.
- Both take gitignore-style patterns relative to `docs_dir`, written as a
  **multi-line string**, one pattern per line. A YAML list is rejected with
  `Expected a multiline string`. They have existed since MkDocs 1.5, and this
  site builds with 1.6.1.
- `not_in_nav` hides nothing. It only suppresses the "pages exist ... but are
  not included in the nav" message, so a pattern there means "this page is
  meant to be unlisted", not "this page is private".
- The engineering policies (`development_policy/**`), the paper library
  (`library/**`) and the internal working documents (`current_task.md`,
  `roadmap.md`) are published but not listed. Policies are linked from the
  home, about and projects pages, and finished library entries are linked
  from Learn pages, so each is discoverable; none belongs in the public menus.
- A page excluded with `exclude_docs` must not be linked from a published
  page. MkDocs leaves the link in place and the site ships a broken link, so
  remove or retarget the reference in the same change.

## Navigation structure

- The top level is the public face: one tab per audience-facing area, in
  reader order - Home, Learn, Software, Research, About. Do not add a tab for
  an internal document.
- A section directory carries its own `index.md`, and the section entry links
  to it. Nest only to express a real hierarchy, and keep labels in Title Case
  ("Research Overview", "Ecosystem Roadmap").
- A page that is neither in `nav` nor matched by `not_in_nav` is a mistake:
  it is published and crawlable but unreachable from the menus.

## Information architecture

The top-level directories map onto the purpose above:

| Directory | Nav label | Holds |
| --------- | --------- | ----- |
| `learn/` | Learn | Explanations of concepts, methods and evaluation |
| `projects/` | Software | The CausalIQ packages and how they fit together |
| `papers/` | Research | Published papers and collaborations |
| `library/` | none | Annotated entries for papers cited by Learn pages |
| `about/` | About | Author, methodology and branding |
| `development_policy/` | none | Engineering standards for contributors |

Rules:

- Explain a concept once, in `learn/`. A library entry summarises a paper; it
  does not re-teach the concept, and a Learn page links to the entry instead
  of repeating its metadata.
- A page belongs to the directory of its primary audience. Cross-cutting
  material is linked from the other sections rather than duplicated.
- `library/` is a reference layer, not a destination. It has no navigation
  entry; each entry is reached from the Learn pages that cite it. The
  convention is a `## Key papers` section with one line of commentary per
  link, and the hook checks that some Learn page links to the entry.

## Vocabulary

`docs/library/taxonomy.yml` is the single source of truth for the controlled
vocabulary: `tiers` (`foundation`, `method`, `frontier`, `survey`), `topics`,
`paper_types` and `review_status`.

- Terms are lowercase kebab-case. `topics` is multi-valued; `tier`, `type` and
  `review_status` are single-valued.
- Extend the vocabulary by adding a term to `taxonomy.yml` in the same change
  that first uses it. Do not rename a term: deprecate it instead, so existing
  entries and links keep working.
- `tier` is a curated judgement about a paper's role, not a fact. `year` and
  `venue` record the facts.
- A `topic` should correspond to a Learn page, or to one that is planned, so
  that the library and the learning path cannot drift apart.
- `hooks/library.py` validates every entry against the taxonomy on each
  build. An unknown term or a missing field is a warning, and `--strict`
  makes it a failed build.

## Library entries

One page per paper at `docs/library/<year>/<citekey>.md`, grouped in a folder
named for the publication year, following
[paper_template.md](../library/paper_template.md). The filename keeps the full
citekey, so the folder and the key always agree. The required YAML front
matter is:

| Key | Type | Meaning |
| --- | ---- | ------- |
| `citekey` | string | Filename stem, `YYYY-<first-author>-<slug>` |
| `paper_title` | string | Full published title |
| `authors` | list | Display names, in published order |
| `year` | integer | Publication year, matching the citekey prefix |
| `short_cite` | string | Link text on Learn pages, e.g. `Xu et al. (2025)` |
| `venue` | string | Journal, conference or repository |
| `type` | term | From `paper_types` |
| `tier` | term | From `tiers` |
| `topics` | list | From `topics`, at least one |
| `links` | map | At least one resolvable URL (DOI, arXiv, code) |

- Use relative links to `.md` files, never `[[wiki]]` links: MkDocs does not
  resolve them, and the hook rejects them.
- Only `library/paper_template.md` is exempt from validation, and only by its
  path. A copy of it is a real entry and is checked from the first build.
- A `stub` may stay unlinked while it is a draft. Once `review_status` is
  `annotated` or `reviewed`, a Learn page must link to the entry under
  `## Key papers`; otherwise it is published but reachable only by search.

## Citations and anchors

Link to a library entry with the author-year citation as the anchor text,
never the paper title and never "paper" or "here". `short_cite` is the
canonical form, and a Learn page copies it verbatim so the two cannot drift.

- One author: `Pearl (2009)`. Two authors: `Spirtes and Zhang (2016)`. Three
  or more: `Xu et al. (2025)`. "et al." is not italicised.
- Write `authors` as `Given Family`, one name per line in published order, so
  the first author's family name is unambiguous.
- Two works by the same author in one year take a suffix: `Xu et al. (2024a)`,
  and the suffix is part of the citekey as well.
- The entry's H1 repeats the citation and the short title, so the link text
  and the destination agree: `# Xu et al. (2025) - Benchmarking benchmark
  leakage in large language models`.
- A `## Key papers` section lists the citation in bold, followed by one
  sentence of commentary and nothing else.

## Research and replication (future)

The `papers/` directory will eventually carry, for each publication, a frozen
replication bundle: the workflow exported from the private `causaliq-research`
repository at the paper's tag, its pinned environment, the data provenance and
the expected outputs, all linked to a DOI.

This is deliberately out of scope until `zenodo-sync` and `causaliq-workflow`
are stable enough to produce and verify such bundles; the contract will be
written here at that point. Until then, a paper page lists the publication and
any public code, and nothing more.

## Content and links

- British English and the formatting rules in [Documentation](04-docs.md)
  apply to every page.
- Link with a relative path to the `.md` file
  (`../development_policy/index.md`), never an absolute site path and never a
  full URL to this site. MkDocs rewrites the link when it builds, so a full
  URL silently escapes the build-time check.
- Do not commit built pages: `site/` is generated output and is ignored by
  git.
- Do not restate policy text on the website. Link to the policy page, which
  remains the single source of truth.

## Visual and assets

- Styles and scripts live in `docs/css/` and `docs/javascripts/`, referenced
  through `extra_css` and `extra_javascript`. Pin and vendor a third-party
  library rather than loading it from an unpinned URL, and record why it is
  needed.
- Every page must stay readable with JavaScript disabled; an interactive
  element needs a static fallback.
- The hero-and-cards refresh and any Observable-style explorables are planned
  work, tracked in the internal roadmap. They are not required by this policy
  until they exist.

## Build check

The site must build without warnings before a change is committed:

```powershell
& ..\causaliq\venv\py312\Scripts\python.exe -m mkdocs build --strict
```

`--strict` turns the navigation and link warnings above into a failed build,
which is what catches an unused `nav` entry or a link to a page that no longer
exists. It also promotes the `hooks/library.py` warnings, so a library entry
cannot be committed with an unknown topic, a missing field or no inbound link
from a Learn page. The shared environment and the long-running command
protocol are in [Development Scripts](05-scripts.md).

Reorganising the navigation is a structural change, so plan it as standalone
refactor work (Hat 2), not as part of a content fix.

## Deployment

The site is published to GitHub Pages from the `gh-pages` branch and served at
`https://causaliq.org/`, so `site_url` must name that domain: canonical links
and `sitemap.xml` are built from it.

`.github/workflows/docs.yml` builds with `--strict` on every pull request and
on `main`, then deploys `main` with `python -m mkdocs gh-deploy --strict`.
That pushes the built site to `gh-pages` and preserves the `CNAME` file that
configures the domain. A manual deployment uses the same command from a clean
checkout; never deploy a build that reports warnings.

The build toolchain is the `docs` extra in `pyproject.toml`. The workflow
installs it, so `pip install -e ".[docs]"` reproduces CI locally.
