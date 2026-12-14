---
citekey: 2025-firstauthor-short-title
paper_title: "Full title of the paper"
authors:
  - First Author
  - Second Author
  - Third Author
year: 2025
short_cite: "First Author et al. (2025)"
venue: "Journal or conference"
type: conference-paper
tier: frontier
topics:
  - evaluation
  - llm-priors
links:
  paper: "https://doi.org/10.0000/example"
  code: "https://github.com/causaliq/example"
review_status: stub
---
# First Author et al. (2025) – Short title

## Key contribution

Two or three sentences describing the paper's core innovation and the problem
it solves.

## Why it matters for CausalIQ

How the idea connects to the Learn page that cites it, and which part of the
ecosystem it informs. Keep this to the specific relevance; the fuller
explanation belongs on the Learn page.

## Methodology

- **Approach:** the algorithm, framework or study design, step by step.
- **Assumptions:** faithfulness, causal sufficiency, stationarity, model class.
- **Model type:** constraint-based, score-based, functional, neural, LLM prior.

## Empirical evaluation

- **Benchmarks:** synthetic graphs (Asia, ALARM, ...), simulations, real data.
- **Metrics:** SHD, F1, calibration error, runtime.
- **Key findings:** the quantitative result that matters, not a list of tables.

## Strengths and limitations

- **Strengths:** guarantees, efficiency, generality, reproducibility.
- **Limitations and gaps:** assumptions, scaling, sensitivity, untested settings.

## Related work

- The Learn page this entry supports: `../../learn/discovery/llms/index.md`
- A sibling entry in the same year: `./2025-other-author-topic.md`
- The method family: `../../learn/discovery/index.md`

The paths assume the entry sits in `library/<year>/`. Use relative links to
the `.md` file, as above. Do not use `[[wiki]]` links: MkDocs leaves them as
plain text, and `hooks/library.py` rejects them.

`short_cite` is the author-year text used as the anchor on Learn pages. It
must contain the year in parentheses, start with the first author's name
(write `authors` as `Given Family`), and use `et al.` only when there are
three or more authors. The H1 repeats it so that the link text and the page
title agree.

When `review_status` is `annotated` or `reviewed`, a Learn page must link to
the entry from a `## Key papers` section; a `stub` may stay unlinked while it
is a draft.

