# Open LLM Leaderboard Snapshot — Standard Template

```markdown
# Open LLM Leaderboard Snapshot

**Source:** [open-llm-leaderboard/contents](https://huggingface.co/datasets/open-llm-leaderboard/contents)
**Snapshot Date:** <current-date>
**Dataset Last Updated:** 2025-03-20
**Total Models:** <count>

---

## Top N Models by Average Score

| # | Model | Avg | IFEval | BBH | MATH Lvl 5 | GPQA | MUSR | MMLU-PRO | Params | Type | Likes |
|---|-------|:---:|:------:|:---:|:----------:|:----:|:----:|:--------:|:------:|:----:|:-----:|
| 1 | <model> | <avg> | <ifeval> | <bbh> | <math> | <gpqa> | <musr> | <mmlu> | <params>B | <type> | <likes> |

---

## Best in Individual Benchmarks

| Benchmark | Top Model | Score |
|-----------|-----------|:-----:|
| IFEval | <model> | <score> |
| BBH | <model> | <score> |
| MATH Lvl 5 | <model> | <score> |
| GPQA | <model> | <score> |
| MUSR | <model> | <score> |
| MMLU-PRO | <model> | <score> |

---

## Architecture Breakdown

| Architecture | Count | % |
|-------------|:-----:|:--:|
| <arch> | <count> | <%> |

---

## Model Type Distribution

| Type | Count | % |
|------|:-----:|:--:|
| <type> | <count> | <%> |

---

## Leaderboard Overview

- **Total models evaluated:** <count>
- **Parameter range:** <min>B – <max>B
- **Average score range:** <min> – <max>
- **Benchmarks:** IFEval (instruction following), BBH (reasoning), MATH Lvl 5 (math), GPQA (graduate QA), MUSR (multi-step reasoning), MMLU-PRO (knowledge)
- **Average score formula:** (IFEval + BBH + MATH Lvl 5 + GPQA + MUSR + MMLU-PRO) / 6
```
