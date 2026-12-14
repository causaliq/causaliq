# Evaluating LLMs on Causal Discovery: Benchmark Leakage

A large language model can appear to discover causal structure without using
the data at all: it may simply recall the graph from the paper that introduced
the benchmark. This page explains that failure mode, how to detect it, and how
to design an evaluation that separates reasoning from recall.

## Why evaluation is the hard part

Causal discovery is usually evaluated on a small set of named graphs - Asia,
ALARM, Insurance, Child, Hailfinder and the Sachs protein-signalling network.
Those graphs are genuinely useful: they are small, interpretable, have known
ground truth and appear in every textbook and tool repository. The
[bnlearn repository](https://www.bnlearn.com/bnrepository/), for example,
publishes their structures, parameters and sample datasets.

That visibility is also the problem. A model trained on the literature has
seen these graphs, their variable names and often the exact evaluation
protocols used to score them. When the evaluation prompt contains variable
names such as `smoking`, `lung_cancer` and `pollution`, a model that remembers
the Asia graph can emit the correct edges without extracting anything from the
sample. Accuracy then measures recall of the benchmark, not discovery from
data.

The same asymmetry appears in the other direction. Jin et al. (2024) show that
language models perform close to chance on a pure correlation-to-causation
task, and that fine-tuned models generalise poorly when variable names and
phrasings are perturbed. Kıcıman et al. (2023) argue the opposite conclusion
for some tasks, and specifically address the memorisation objection by
testing datasets created after the training cut-off. The disagreement is
itself instructive: the answer depends on whether the evaluation can separate
knowledge from recall.

## What causal leakage is

Causal leakage is any influence of memorised benchmark knowledge on a model's
answer, in place of reasoning about the data or the semantics presented. It is
not dishonesty by the model and not necessarily a flaw in the benchmark; it is
a confound in the evaluation design.

Three properties make the classic benchmarks especially leaky:

- **Their ground truth is published.** The DAG for Asia or ALARM is a
  canonical figure, reproduced in papers, lecture notes and documentation.
- **Their variable names are a fingerprint.** A set of names identifies the
  graph long before any data are examined.
- **Their datasets are published too.** Sample data and parameters are
  distributed with the tools, so a model can memorise statistics as well as
  structure.

## Four leakage channels

1. **Structural recall from names.** The model reconstructs the graph from the
   variable names or the dataset identity, without using the sample.
2. **Parametric recall.** The model remembers correlations, parameters or
   marginal distributions for a named benchmark.
3. **Protocol recall.** Prompts, answer keys, few-shot examples or leaderboard
   results are present in the training data, so the expected output is part of
   the input distribution.
4. **Researcher-side leakage.** The pipeline is selected, prompted or tuned on
   the same benchmark used to report performance, so the reported score is
   optimistic even without memorisation.

Channel 4 is the one you control completely: it is a protocol discipline
problem, not a property of the model.

## Detecting leakage

No single check proves contamination. The evidence is cumulative, and the
strongest evaluations report several of these together.

| Check | What it reveals | Limit |
| ----- | --------------- | ----- |
| Neutral variable names | Whether accuracy depends on recognising the benchmark | Removes the legitimate semantic signal as well |
| Synonyms or translations | Separates identity recall from semantic knowledge | Translation quality becomes a confound |
| Variable-order permutation | Order-sensitive memorisation | Weak if the model is order-invariant |
| Structure-preserving new graphs | Reasoning on novel instances of the same family | Generating them well is work |
| Data-free probe | Whether the data contribute anything at all | A high score still needs interpreting |
| Cross-model and version comparison | Whether performance tracks training data | Confounded by capability differences |
| Perplexity and n-gram probes | Direct evidence that benchmark text was seen | Requires model access and care with baselines |
| Temporal controls | Models released before the benchmark cannot have memorised it | Pretraining cut-offs are often undocumented |

A useful default is the **name ablation**: run the identical pipeline with the
real variable names and with neutral labels, and treat the difference as the
size of the benchmark-recognition effect.

## Preventing leakage by design

- **Generate benchmarks you control.** Sample directed graphs from a stated
  family, simulate data with known mechanisms, and keep the ground truth
  unpublished. Memorisation cannot help on instances that did not exist when
  the model was trained.
- **Obfuscate by default.** Run the main evaluation with neutral variable
  names and report the named variant as an ablation that measures the
  domain-knowledge benefit.
- **Report both scores together.** A single number hides the gap; a pair
  makes the interpretation explicit and lets readers see how much of the
  performance is recall.
- **Separate selection from reporting.** Use a held-out or private benchmark
  to choose prompts, models and pipelines, then report on a benchmark that
  the selection never touched.
- **Pre-register the protocol.** Fix the prompts, metrics, preprocessing and
  the set of comparisons before looking at results; exploratory passes are
  allowed, but they are not the reported experiment.
- **Publish the checks.** Release prompts, scripts and a short transparency
  note recording which benchmarks were used and how leakage was tested, in
  the spirit of the transparency card proposed by Xu et al. (2024).

## The confound you cannot remove

Anonymising the variables removes the model's legitimate advantage. Domain
knowledge read from semantics is exactly what an LLM is supposed to
contribute, and a neutral label such as `X7` carries none of it.

The honest framing separates two hypotheses:

- **H1, domain knowledge:** the semantics of variable names help the model
  propose plausible structure.
- **H2, memorisation:** the identity of the benchmark lets the model reproduce
  a published graph.

A named evaluation cannot distinguish them, because it activates both. An
anonymous evaluation estimates reasoning under weak semantics; the difference
between the two estimates the recall component. Claiming (or denying) causal
reasoning from a single named score is therefore unsupported, in either
direction.

## A leakage-aware evaluation checklist

1. Can the benchmark be identified from the prompt (names, order, file names)?
1. Can the ground truth be reached from the names alone, without the data?
1. Is accuracy reported for at least one anonymised variant?
1. Is there a generated or held-out benchmark for model selection?
1. Was the protocol fixed before the reported results were produced?
1. Are prompts, scripts and answer keys released?
1. Are results stable to paraphrasing and to variable-order permutation?
1. Does the paper state which claim (H1 or H2) each experiment supports?

## Limits and open questions

- **Anonymisation changes the task.** Lower accuracy under neutral names is
  not proof of leakage; it may simply show that semantics were doing the work.
- **There is no definitive contamination test.** Perplexity probes,
  memorisation probes and ablations provide evidence, never certainty.
- **The classic benchmarks remain useful.** The problem is the interpretation
  of a score on them, not the validity of their graphs; comparability with
  earlier work still has value.
- **Benchmarks age.** Today's generated benchmark becomes tomorrow's published
  ground truth, so a leakage check is a permanent part of the protocol rather
  than a one-off correction.
- **contamination detection for causal discovery** may require graph-aware tests rather than conventional text-based memorisation metrics.

## Key papers

- **[Xu et al. (2024)](../../../library/2024/2024-xu-benchmark-leakage.md)**
  — detects benchmark leakage from answer perplexity and 5-gram accuracy on
  paraphrased reference versions, across 31 open-source LLMs; the gap between
  a named benchmark and its rewritten versions is the measurement this page
  recommends.

## Further reading

- Srivastava, Ashutosh, Lokesh Nagalapatti, Gautam Jajoo, Aniket Vashishtha, Parameswari Krishnamurthy, and Amit Sharma. "Realizing LLMs' Causal Potential Requires Science-Grounded, Novel Benchmarks." [arXiv:2510.16530](https://arxiv.org/abs/2510.16530) (2025)
- Babakov, Nikolay, Ehud Reiter, and Alberto Bugarín. "CausalGraphBench: a benchmark for evaluating language models capabilities of causal graph discovery." In [Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 4: Student Research Workshop)](https://aclanthology.org/2025.acl-srw.16.pdf), pp. 240-258. 2025.
- Li, Zihao, and Fabrizio Russo. "Leveraging Large Language Models for Causal Discovery: a Constraint-based, Argumentation-driven Approach." [arXiv:2602.16481](https://arxiv.org/abs/2602.16481) (2026).
- Sheth, I., Fatemi, B., & Fritz, M. (2025, April). Causalgraph2llm: Evaluating llms for causal queries. In [Findings of the Association for Computational Linguistics: NAACL 2025](https://aclanthology.org/2025.findings-naacl.110.pdf) (pp. 2076-2098).
- Batool, A., Qiu, Z., Carty, C. P., Schwartz, M., & Liew, A. W. C. (2026). Schema-Guided LLM Verification and Conflict Resolution between LLM-Based and Data-Driven Causal Discovery. [arXiv:2611.37328](https://arxiv.org/abs/2611.37328).
- Dong, Y., Jiang, X., Liu, H., Jin, Z., Gu, B., Yang, M., & Li, G. (2024, August). Generalization or memorization: Data contamination and trustworthy evaluation for large language models. In [Findings of the Association for Computational Linguistics: ACL 2024](https://aclanthology.org/2024.findings-acl.716.pdf) (pp. 12039-12050).
- Nourbakhsh, E., Sirjani, M. S., Mousavi, A., Nguyen, K., Quarles, J., Xie, M., & Slavin, R. (2026, July). Are LLM Benchmarks Already Contaminated? A Systematic Review of Contamination Detection Methods. In [Proceedings of the Fifth Workshop on Generation, Evaluation and Metrics (GEM)](https://aclanthology.org/2026.gem-main.50.pdf) (pp. 518-539).
- Kıcıman, Ness, Sharma and Tan (2023), *Causal Reasoning and Large Language
  Models: Opening a New Frontier for Causality*, TMLR -
  [arXiv:2305.00050](https://arxiv.org/abs/2305.00050)
- Zečević, Willig, Dhami and Kersting (2023), *Causal Parrots: Large Language
  Models May Talk Causality But Are Not Causal*, TMLR -
  [arXiv:2308.13067](https://arxiv.org/abs/2308.13067)
- Jin et al. (2024), *Can Large Language Models Infer Causation from
  Correlation?*, ICLR 2024 - [arXiv:2306.05836](https://arxiv.org/abs/2306.05836)
- The [bnlearn Bayesian Network Repository](https://www.bnlearn.com/bnrepository/),
  which distributes the classic benchmarks and their data

Further papers are added to the paper library as they are read. To place this
page in context, start from
[LLM integration in causal discovery](index.md) and
[what causal discovery is](../index.md).

