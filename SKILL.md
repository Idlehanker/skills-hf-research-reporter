---
name: hf-research-reporter
description: This skill should be used when the user wants to "search hugging face papers", "find trending papers on huggingface", "get the top papers", "snapshot the llm leaderboard", "get leaderboard data", "save huggingface data as markdown report", "create a research report from huggingface", "fetch latest papers from huggingface", or any request involving fetching and formatting data from Hugging Face Hub papers or leaderboards into structured reports. Also triggers on "hf papers", "hf leaderboard", "huggingface papers", "huggingface leaderboard" mentions.
---

# HF Research Reporter

A skill for fetching data from Hugging Face Hub (papers search and Open LLM Leaderboard) and saving it as structured markdown reports to a local directory.

## Workflow

### 1. Determine what the user wants

Ask briefly to clarify:
- **Papers report:** Search for papers by topic/keyword, or fetch trending/notable papers
- **Leaderboard snapshot:** Fetch the Open LLM Leaderboard data
- **Both:** Do both and optionally combine into a single report

Confirm the output directory (default: `reports/` in the project root) and filename.

### 2. Fetching HF Papers

Use the `mcp__hugging-face__paper_search` tool to find papers:

```
mcp__hugging-face__paper_search(query="<search terms>", results_limit=20)
```

**Search strategy — try multiple queries** to get broad coverage:

| Goal | Query Strategy |
|------|---------------|
| Topic-specific | Search with domain keywords + "2026" if current year |
| Broad coverage | Try 2-3 different semantic queries on the same topic |
| Trending | Search for "trending", "latest", "2026" variants |
| Most engaged | Look at `upvoted` count in results — prioritize papers with community discussion |

**Paper to include in reports — select with these criteria:**
- Prefer papers from the past 12 months when user asks for "latest" or "recent"
- Prioritize papers with higher upvote counts and community discussion
- Include the title, authors, date, upvotes, a 1-2 sentence summary of the abstract, and the link
- If limited by API constraints (e.g., no weekly trending sort), note the limitation transparently in the report

### 3. Fetching Open LLM Leaderboard Data

Use the `open-llm-leaderboard/contents` dataset which stores aggregated results as a Parquet file:

```
Dataset: open-llm-leaderboard/contents
Parquet URL: https://huggingface.co/datasets/open-llm-leaderboard/contents/resolve/refs%2Fconvert%2Fparquet/default/train/0000.parquet
```

**Processing pipeline:**

```bash
python3 -c "
import pandas as pd, re

df = pd.read_parquet('<parquet_url>')

def clean(s):
    s = re.sub(r'<[^>]+>', '', str(s))
    s = s.replace('📑', '').replace('🔶', '').replace('💬', '')
    return s.strip()

df['Model'] = df['Model'].apply(clean)
df['Type'] = df['Type'].apply(clean)
df_sorted = df.sort_values('Average ⬆️', ascending=False)
```

**Data columns available:**
- `Model` — model name (clean HTML tags)
- `Average ⬆️` — average score across all benchmarks
- `IFEval` — instruction following (0-100)
- `BBH` — Big Bench Hard reasoning (0-100)
- `MATH Lvl 5` — math competition level 5 (0-100)
- `GPQA` — graduate-level QA (0-100)
- `MUSR` — multi-step soft reasoning (0-100)
- `MMLU-PRO` — knowledge benchmark (0-100)
- `#Params (B)` — parameter count in billions
- `Type` — model type category
- `Architecture` — model architecture (e.g., LlamaForCausalLM, Qwen2ForCausalLM)
- `Hub ❤️` — likes on the Hub

**Benchmarks average formula:** (IFEval + BBH + MATH Lvl 5 + GPQA + MUSR + MMLU-PRO) / 6

**Additional statistics to compute:**
- Total models count
- Parameter range
- Average score range
- Architecture distribution (top 10)
- Model type distribution
- Best model per individual benchmark

### 4. Save as Markdown Report

Generate a clean markdown file and save it:

1. **Build the markdown content** with:
   - Title, source attribution, and snapshot date
   - Summary statistics
   - Top N table with clean formatting
   - Per-category best models
   - Architecture and type distribution breakdowns
   - Any caveats or limitations

2. **Write the file** to the user-specified directory (default: `reports/`):

```
reports/<filename>.md
```

## Report Templates

### Papers Report

```markdown
# HF Papers Report — <Topic> (as of <date>)

*Note: <any limitations about the data source>*

### 1. <Paper Title>
**Upvotes:** N | **Date:** <date>
<1-2 sentence summary>
— [Paper](<url>)
```

### Leaderboard Snapshot

Use tabular format for leaderboard data. See `references/leaderboard-template.md` for the standard template.

## Important Notes

- The HF paper search does not have a "weekly trending" sort — note this in reports
- The open-llm-leaderboard Space has been sunset; the `contents` dataset was last updated 2025-03-20
- For real-time trending papers, recommend the Paper Espresso Space: https://huggingface.co/spaces/Elfsong/Paper_Espresso
- Always clean HTML tags and emoji artifacts from model names and types
- Always include links back to the original source (HF paper pages, dataset)
