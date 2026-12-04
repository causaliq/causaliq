# 🔍 CausalIQ Discovery

CausalIQ Discovery provides advanced algorithms for learning causal structures from data, optionally integrating human & LLM-derived knowledge.

**Current Version**: v0.1.0.dev1 - Foundation Algorithms

Last updated: 03 December 2026

**Quick Links:**

 - [📖 Full Documentation](https://causaliq.github.io/causaliq-discovery/)
 - [💻 Repository](https://github.com/causaliq/causaliq-discovery)
 - 🚀 Quick Start - coming soon

## Key Features

### 🎯 Score-based algorithms
- `hc-stable` and `tabu-stable`
- `hc` and `tabu` from `bnlearn`
- `fges` from `tetrad`

### ✂️ Constraint-based algorithms
- `gs`, `iiamb` and `pc-stable` from `bnlearn`

### 🧬 Hybrid algorithms
- `h2pc` and `mmhc` from `bnlearn`



## Upcoming Features

- Support for mixed **discrete and continuous** data types
- **Stability enhancements** so that results not dependent on arbitrary artifacts of the data (e.g. variable order)
- **Active learning** whereby algorithm can dynamically request knowledge in areas of uncertainty.

## Integration with Ecosystem

- 🎯 **CausalIQ Data** is used by this package to determine the score of graphs.
- 🧠 **CausalIQ Knowledge** is used by this package to supply human and LLM-derived knowledge.
- 🤖 **CausalIQ Workflow** uses this package in structure learning workflows.

## Standalone Use

Users may use this package standalone in one-off structure learning experiments, as part of their own workflows, or
as steps within [CausalIQ Workflows](workflow.md)

<br/>

---
*CausalIQ Discovery provides the statistical foundation for the entire ecosystem, implementing proven algorithms with modern software engineering practices to support reliable causal discoverye research.*