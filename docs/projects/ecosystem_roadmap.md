# CausalIQ Ecosystem - Development Roadmap

*At-a-glance view of development releases across the CausalIQ ecosystem*

Last updated: December 4, 2026


**Milestones:**

- end-May 2026: workflows and assets for draft CausalIQ LLM-assisted model-averaging paper
- end-July 2026: workflows and assets for camera-ready CausalIQ LLM-assisted model-averaging paper
- end-January 2027: Support replication of pdg-merge and var-ordering papers
- end-March 2027: Experiments and results for another pdg-merge paper involving noise
- end-June 2027: Full reproducibility of key published papers with assets on Zenodo
## 🌟 Current Ecosystem Status

| Project | Current Release | Project capabilities | Detailed Roadmap |
|---------|-----------------|----------------------|------------------|
| **causaliq** (umbrella)        | 0.1.0 | Ecosystem architecture and development standards defined | n/a |
| **causaliq-core** | 0.8.0 | Utility functions, graph classes (SDG, PDAG, DAG, PDG), optimal DAG, Bayesian Networks, cache infrastructure, randomised filters and R/Java support | [here](https://causaliq.github.io/causaliq-core/roadmap/) |
| **causaliq-workflow**      | 0.6.0 | Workflow patterns, multi-step workflows, caches, conservative execution and sub-workflows | [here](https://causaliq.github.io/causaliq-workflow/roadmap/) |
| **causaliq-data** | 0.4.0.dev1 | Data handling, score functions and independence tests | [here](https://causaliq.github.io/causaliq-data/roadmap/) |
| **causaliq-knowledge** | 0.7.0.dev1 | PDG generation by LLMs | [here](https://causaliq.github.io/causaliq-knowledge/roadmap/) |
| **causaliq-analysis** | 0.5.0  | Structural graph merging, metric evaluation and summarisation, legacy learning traces and production-ready tables and charts | [here](https://causaliq.github.io/causaliq-analysis/roadmap/) |
| **causaliq-discovery** | 0.1.0.dev1  | Tabu/HC stable, bnlearn constraint, score and hybrid, and Tetrad FGES | [here](https://causaliq.github.io/causaliq-discovery/roadmap/) |
| **causaliq-whatif** | n/a  | Placeholder at the moment | tbd |
| **zenodo-sync**            | 0.1.0.dev1 | Upload and download of deposits to Zenodo | tbd | 
| **causaliq-repo-template** | n/a | Repo template for new CausalIQ projects | n/a |



## 📊 Ecosystem Development Timeline

### December 2027 - Reproduce var-ordering paper

| Project | Release | Status | Key Deliverables |
|---------|---------|--------|------------------|
| **causaliq-workflow** | 0.7.0.dev1 | 🚧 Underway | Parallel Execution |
| **causaliq-analysis** | 0.8.0      | 📊 Planned  | Structure learning analysis, new charts etc. for var-ordering |


### February 2027 - PDG and Noise

| Project | Release | Status | Key Deliverables |
|---------|---------|--------|------------------|
| **causaliq-knowledge** | 0.7.0 | 📊 Planned | Causal leakage |
| **causaliq-data** | 0.4.0 | ✨ Envisaged | Missing data and error values |
| **causaliq-core** | 0.9.0 | ✨ Envisaged | YAML PGM definitions including non-linear relationships |
| **causaliq-core** | 0.10.0 | ✨ Envisaged | PDGs support bidirected edges |
| **causaliq-core** | 0.11.0 | ✨ Envisaged | Graph obfuscation & confounder generation |

### April 2027 - Further Reproducibility

| Project | Release | Status | Key Deliverables |
|---------|---------|--------|------------------|
| **causaliq-workflow** | 0.8.0 | ✨ Envisaged  | Comparison Mode including partial workflows |
| **causaliq-knowledge** | 0.8.0 | ✨ Envisaged | Support for reference-driven knowledge |
| **zenodo-sync** | 0.1.0 | ✨ Envisaged | MVP for dataset/cache/asset storage on Zenodo |

### H2 2027+ - Futures

| Project | Release | Status | Key Deliverables |
|---------|---------|--------|------------------|
| **causaliq-whatif** | 0.1.0 | 🚀 Speculative | Basic PyAgrum Inference |


---

*This roadmap is updated weekly and reflects current development priorities. For detailed project-specific roadmaps, see individual project documentation.*