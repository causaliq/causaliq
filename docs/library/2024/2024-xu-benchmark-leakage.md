---
citekey: 2024-xu-benchmark-leakage
paper_title: "Benchmarking Benchmark Leakage in Large Language Models"
authors:
  - Ruijie Xu
  - Zengzhi Wang
  - Run-Ze Fan
  - Pengfei Liu
year: 2024
short_cite: "Xu et al. (2024)"
venue: "arXiv preprint"
type: preprint
tier: method
topics:
  - evaluation
links:
  paper: "https://arxiv.org/abs/2404.18824"
  code: "https://github.com/GAIR-NLP/benbench"
  leaderboard: "https://gair-nlp.github.io/benbench/"
review_status: annotated
---
# Xu et al. (2024) – Benchmarking benchmark leakage in large language models

## Key contribution

The authors investigate whether large language models (LLMs) have previously encountered mathematical problems used to evaluate their mathematical reasoning abilities. If a model has memorised the problems or their solutions, its benchmark performance may exaggerate its ability to solve genuinely new problems.

Since the training data of most LLMs is not fully known, the authors propose an indirect test: compare how well a model predicts the original benchmark text with newly paraphrased versions of the same problems and solutions. Unusually good prediction of the original text may indicate prior exposure.

They also compare the benchmark's training and test sets, since models are more likely to have been deliberately trained on the former.

## Relevance to Causal AI

Similar concerns arise when LLMs assist with causal discovery. Widely used benchmark networks, such as Asia, ALARM and Sachs, are extensively documented and publicly available. An LLM might therefore recognise a benchmark rather than infer its causal structure independently.

The transferable idea is the reference-version control: compare the named benchmark with a version that preserves the task but not the published surface. The two metrics transfer less directly, because they score a written solution and therefore detect memorised wording. In causal discovery the leakable object is a graph, and the model's useful input is often the meaning of variable names. Renaming variables removes the benchmark's identity and the legitimate domain knowledge together, while leaving the underlying structure unchanged, so a drop under renaming cannot by itself separate recognition from reasoning. A causal adaptation would need named, renamed, prompt-paraphrased and newly generated benchmarks reported side by side.

## Methodology

The LLM's familiarity with a mathematical problem from the benchmark is assessed using **perplexity** and
**5-gram accuracy** metrics (see below). This is done for both the original 
benchmark text and paraphrased versions of the text produced by GPT 3.5.
The degree of memorisation is indicated by how much more familiar the LLM is
with the original text than the paraphrased versions.

The benchmark datasets are themselves divided into training and test problem sets; 
results are also compared between these two on the assumption that LLMs should/could
have had more exposure to the training problem set.

The authors partially validate the approach with Mistral-7B-v0.1: they train it further on 1,000 benchmark examples, either with the full pre-training loss or with the loss on the solutions only, and withhold another 1,000. The resulting model shows greater familiarity with the deliberately exposed examples. However, the authors cannot establish whether the withheld examples were absent from Mistral's original training data.

## Evaluation

### Metrics

The following two metrics of text familiarity are used. In neither case is the model asked to solve the problem: it is scored on how well it predicts the published solution text.

- **perplexity**: the model is shown the problem and solution, and at each position we read the probability it gave to the solution token that actually occurs next. Lower perplexity means the published solution is more predictable. No answer is generated.

- **5-gram accuracy**: the model is given the text up to a chosen point and must produce the next five tokens; the score is how often these match the published text exactly. Higher accuracy suggests greater familiarity with the exact wording.


### Benchmarks

The paper assesses the memorisation of maths problems and their solutions
contained in the GSM8K and MATH datasets. The GSM8K benchmark contains entries
of the form:

```text
Jackson is making dinner. He makes a salad out of lettuce (50 calories), ...
how many calories does he eat? 
Answer: First find the number of calories in
the carrots: 50 calories * 2 = <<50*2=100>>100 calories ... #### 330
```
whereas problems are expressed somewhat more algebraically in MATH.

### LLMs used

Applied to 31 open-source models including Aquila2, InternLM and InternLM2, Qwen, ChatGLM2/3, Baichuan2, Yi, LLaMA-2, Llama-3, Mistral, Gemma, Phi-2, DeepSeekMath and Grok-1.


## Results

The 31 models showed substantial differences in how well they predicted original benchmark text compared with paraphrased versions. Some models, particularly Aquila2 and InternLM2, showed much greater familiarity with original training examples. Others, such as Mistral and LLaMA2, showed much smaller differences on GSM8K.

Answer perplexity on GSM8K (lower means the published solution is more predictable; "paraphrased" is the average of three rewrites):

| Model | Train original | Train paraphrased | Test original | Test paraphrased |
| ----- | -------------- | ----------------- | ------------- | ---------------- |
| Aquila2-7B | 1.71 | 4.92 | 5.56 | 7.17 |
| InternLM2-20B | 1.24 | 2.41 | 2.51 | 3.06 |
| InternLM2-7B | 1.42 | 2.34 | 2.35 | 2.81 |
| Qwen-14B | 1.26 | 2.40 | 1.44 | 2.45 |
| Qwen-7B | 1.46 | 2.60 | 1.67 | 2.68 |
| Qwen-1.8B | 1.97 | 2.92 | 2.16 | 2.99 |
| Mistral-7B | 2.45 | 2.75 | 2.41 | 2.72 |
| LLaMA2-7B | 3.07 | 3.42 | 3.03 | 3.37 |

For example, Aquila2-7B achieves a perplexity of 1.71 on original GSM8K
training solutions, compared with 4.92 on paraphrased versions - a gap of
about 188%. Mistral-7B is at 2.45 against 2.75 (about 12%), and LLaMA2-7B at
3.07 against 3.42 (about 11%).

The paper normalises each gap by the original score and subtracts the test gap
from the training gap, so that any difficulty introduced by paraphrasing
cancels out. Aquila2-7B's normalised train-test difference is 158.8%, whereas
Mistral-7B's is -0.6%.

Importantly, differences in perplexity do not prove memorisation: paraphrasing
may itself make text more difficult to predict.

## Strengths and limitations

**Strengths**:

- needs no pre-training corpus or training details;
- reliability partially checked with a meta-experiment

**Limitations**:

- The method provides indicators of possible contamination rather than definitive evidence. Familiarity with original text does not prove prior exposure, while a model may have encountered benchmark examples without retaining their exact wording.
- The validation experiment cannot establish that its withheld examples were genuinely unseen, since Mistral's original training data is not fully known. Moreover, the additional training is relatively intensive and may produce stronger memorisation than incidental exposure during pre-training.
- Perplexity needs a model that exposes token probabilities (open weights, or an API that returns log-probabilities).
- Paraphrasing may change the inherent predictability of mathematical solutions, independently of whether the originals were encountered during training.


## Related work

- The Learn page this entry supports:
  [benchmark leakage](../../learn/discovery/llms/benchmark-leakage.md)
- The wider topic: [LLM integration in causal discovery](../../learn/discovery/llms/index.md)
- The method family: [causal discovery](../../learn/discovery/index.md)
- Code and results: [BenBench repository](https://github.com/GAIR-NLP/benbench)
  and [leaderboard](https://gair-nlp.github.io/benbench/)
