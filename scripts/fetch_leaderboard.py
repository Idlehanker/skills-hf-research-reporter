#!/usr/bin/env python3
"""Fetch Open LLM Leaderboard data and output as JSON for downstream formatting."""
import json
import sys
import pandas as pd
import re

PARQUET_URL = (
    "https://huggingface.co/datasets/open-llm-leaderboard/contents/resolve/"
    "refs%2Fconvert%2Fparquet/default/train/0000.parquet"
)


def clean(s):
    s = re.sub(r'<[^>]+>', '', str(s))
    s = s.replace('\U0001f4d1', '').replace('\U0001f536', '').replace('\U0001f4ac', '')
    return s.strip()


def main():
    df = pd.read_parquet(PARQUET_URL)
    df['Model'] = df['Model'].apply(clean)
    df['Type'] = df['Type'].apply(clean)
    df_sorted = df.sort_values('Average ⬆️', ascending=False)

    top_n = int(sys.argv[1]) if len(sys.argv) > 1 else 10

    result = {
        "total_models": len(df),
        "snapshot_date": pd.Timestamp.now().strftime("%Y-%m-%d"),
        "dataset_last_updated": "2025-03-20",
        "param_range": [float(df['#Params (B)'].min()), float(df['#Params (B)'].max())],
        "avg_score_range": [float(df_sorted['Average ⬆️'].min()), float(df_sorted['Average ⬆️'].max())],
        "top_models": [],
        "benchmark_leaders": {},
        "architecture_distribution": {},
        "type_distribution": {},
    }

    for _, row in df_sorted.head(top_n).iterrows():
        result["top_models"].append({
            "model": row["Model"],
            "average": round(row["Average ⬆️"], 1),
            "ifeval": round(row["IFEval"], 1),
            "bbh": round(row["BBH"], 1),
            "math": round(row["MATH Lvl 5"], 1),
            "gpqa": round(row["GPQA"], 1),
            "musr": round(row["MUSR"], 1),
            "mmlu_pro": round(row["MMLU-PRO"], 1),
            "params": row["#Params (B)"],
            "type": row["Type"],
            "architecture": row["Architecture"],
            "likes": row["Hub ❤️"],
        })

    for cat in ['IFEval', 'BBH', 'MATH Lvl 5', 'GPQA', 'MUSR', 'MMLU-PRO']:
        best = df_sorted.loc[df_sorted[cat].idxmax()]
        result["benchmark_leaders"][cat] = {
            "model": clean(best["Model"]),
            "score": round(best[cat], 1),
        }

    for col, key in [('Architecture', 'architecture_distribution'),
                     ('Type', 'type_distribution')]:
        counts = df[col].value_counts().head(10)
        result[key] = {clean(k): int(v) for k, v in counts.items()}

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
