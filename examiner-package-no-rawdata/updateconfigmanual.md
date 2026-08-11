# Updated Config Manual for Examiner Reproduction

This guide is for an examiner using another Windows device with PowerShell.

It covers only:

- First 1,000-User Experiment with 95% CI
- Second 1,000-User Experiment with 95% CI
- Two 1,000-user pairwise-difference
- Hybrid Weight Ablation of the First 1,000 users experiment
- Explainability Audit Analysis of the second 1,000-user experiment
- Open `/artifact-demo`

## 1. What must already be available

The zip file must already contain:

- the full `backend/` and `frontend/` source code
- the required frozen files under `backend/app/data/processed/`
- the required frozen files under `backend/app/data/processed/explainability/`

The examiner must download the raw H&M dataset separately and place these files in:

- `backend/app/data/raw/transactions_train.csv`
- `backend/app/data/raw/articles.csv`
- `backend/app/data/raw/customers.csv`

## 2. Backend setup

From the repository root, run:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## 3. Frontend setup

From the repository root, run:

```powershell
cd frontend
npm.cmd install
```

## 4. Rebuild the shared processed metadata required by the saved experiments

This step is required before reproducing the reported results.

From the repository root, run:

```powershell
cd backend
@'
from app.config import get_settings
from app.services.data_service import DataService

service = DataService(get_settings())
service.build_processed_interactions_with_articles()
service.build_leave_one_out_evaluation_base()
'@ | .\.venv\Scripts\python.exe -
```

## 5. First 1,000-User Experiment with 95% CI

From the repository root, run:

```powershell
cd backend
@'
from app.config import get_settings
from app.services.evaluation_service import EvaluationService

result = EvaluationService(get_settings()).compute_three_method_top10_metrics_from_saved_artifacts(
    subset_size=1000,
    bootstrap_samples=1000,
    random_seed=42,
    artifact_prefix=None,
    allow_overwrite=True,
)

summary = result["summary"]
ci = result["bootstrap"]["confidence_intervals"]

rows = [
    ("svd", "SVD"),
    ("agentic", "Structured 3-Agent (standalone ablation)"),
    ("hybrid", "Hybrid SVD + Structured 3-Agent Reranker"),
]

print("Table 1: First Experiment Results")
print(f"{'Method':<45} {'HitRate@10':>10} {'NDCG@10':>10} {'ILD@10':>10}")

for method_key, label in rows:
    print(
        f"{label:<45} "
        f"{summary[method_key]['hit_rate_at_10']:>10.6f} "
        f"{summary[method_key]['ndcg_at_10']:>10.6f} "
        f"{summary[method_key]['intra_list_diversity_at_10']:>10.6f}"
    )

print()
print("Table 2: Experiment 1 Metrics With 95% Confidence Intervals")
print(
    f"{'Experiment':<14} {'Method':<45} "
    f"{'HitRate@10 and 95% CI':<32} "
    f"{'NDCG@10 and 95% CI':<32} "
    f"{'ILD@10 and 95% CI':<32}"
)

for method_key, label in rows:
    hr = summary[method_key]["hit_rate_at_10"]
    ndcg = summary[method_key]["ndcg_at_10"]
    ild = summary[method_key]["intra_list_diversity_at_10"]

    hr_ci = ci[f"{method_key}_hit_rate_at_10"]
    ndcg_ci = ci[f"{method_key}_ndcg_at_10"]
    ild_ci = ci[f"{method_key}_ild_at_10"]

    hr_text = f"{hr:.6f} [{hr_ci['ci_95_lower']:.6f}, {hr_ci['ci_95_upper']:.6f}]"
    ndcg_text = f"{ndcg:.6f} [{ndcg_ci['ci_95_lower']:.6f}, {ndcg_ci['ci_95_upper']:.6f}]"
    ild_text = f"{ild:.6f} [{ild_ci['ci_95_lower']:.6f}, {ild_ci['ci_95_upper']:.6f}]"

    print(f"{'Experiment 1':<14} {label:<45} {hr_text:<32} {ndcg_text:<32} {ild_text:<32}")
'@ | .\.venv\Scripts\python.exe -
```

## 6. Second 1,000-User Experiment with 95% CI

From the repository root, run:

```powershell
cd backend
@'
from app.config import get_settings
from app.services.evaluation_service import EvaluationService

result = EvaluationService(get_settings()).compute_three_method_top10_metrics_from_saved_artifacts(
    subset_size=1000,
    bootstrap_samples=1000,
    random_seed=99,
    artifact_prefix="seed99_robustness",
    allow_overwrite=True,
)

summary = result["summary"]
ci = result["bootstrap"]["confidence_intervals"]

rows = [
    ("svd", "SVD"),
    ("agentic", "Structured 3-Agent (standalone ablation)"),
    ("hybrid", "Hybrid SVD + Structured 3-Agent Reranker"),
]

print("Table 3: Second Experiment Results")
print(f"{'Method':<45} {'HitRate@10':>10} {'NDCG@10':>10} {'ILD@10':>10}")

for method_key, label in rows:
    print(
        f"{label:<45} "
        f"{summary[method_key]['hit_rate_at_10']:>10.6f} "
        f"{summary[method_key]['ndcg_at_10']:>10.6f} "
        f"{summary[method_key]['intra_list_diversity_at_10']:>10.6f}"
    )

print()
print("Table 4: Experiment 2 Metrics With 95% Confidence Intervals")
print(
    f"{'Experiment':<14} {'Method':<45} "
    f"{'HitRate@10 and 95% CI':<32} "
    f"{'NDCG@10 and 95% CI':<32} "
    f"{'ILD@10 and 95% CI':<32}"
)

for method_key, label in rows:
    hr = summary[method_key]["hit_rate_at_10"]
    ndcg = summary[method_key]["ndcg_at_10"]
    ild = summary[method_key]["intra_list_diversity_at_10"]

    hr_ci = ci[f"{method_key}_hit_rate_at_10"]
    ndcg_ci = ci[f"{method_key}_ndcg_at_10"]
    ild_ci = ci[f"{method_key}_ild_at_10"]

    hr_text = f"{hr:.6f} [{hr_ci['ci_95_lower']:.6f}, {hr_ci['ci_95_upper']:.6f}]"
    ndcg_text = f"{ndcg:.6f} [{ndcg_ci['ci_95_lower']:.6f}, {ndcg_ci['ci_95_upper']:.6f}]"
    ild_text = f"{ild:.6f} [{ild_ci['ci_95_lower']:.6f}, {ild_ci['ci_95_upper']:.6f}]"

    print(f"{'Experiment 2':<14} {label:<45} {hr_text:<32} {ndcg_text:<32} {ild_text:<32}")
'@ | .\.venv\Scripts\python.exe -
```

## 7. Two 1,000-user pairwise-difference

From the repository root, run:

```powershell
cd backend
@'
from app.config import get_settings
from app.services.evaluation_service import EvaluationService

service = EvaluationService(get_settings())

experiment_results = {
    "Experiment 1": service.compute_three_method_top10_metrics_from_saved_artifacts(
        subset_size=1000,
        bootstrap_samples=1000,
        random_seed=42,
        artifact_prefix=None,
        allow_overwrite=True,
    ),
    "Experiment 2": service.compute_three_method_top10_metrics_from_saved_artifacts(
        subset_size=1000,
        bootstrap_samples=1000,
        random_seed=99,
        artifact_prefix="seed99_robustness",
        allow_overwrite=True,
    ),
}

row_order = [
    ("Hybrid - SVD", "HitRate@10", "hit_rate_at_10", "svd", "difference_hybrid_minus_svd_hit_rate_at_10"),
    ("Hybrid - SVD", "NDCG@10", "ndcg_at_10", "svd", "difference_hybrid_minus_svd_ndcg_at_10"),
    ("Hybrid - SVD", "ILD@10", "intra_list_diversity_at_10", "svd", "difference_hybrid_minus_svd_ild_at_10"),
    ("Hybrid - 3-Agent", "HitRate@10", "hit_rate_at_10", "agentic", "difference_hybrid_minus_agentic_hit_rate_at_10"),
    ("Hybrid - 3-Agent", "NDCG@10", "ndcg_at_10", "agentic", "difference_hybrid_minus_agentic_ndcg_at_10"),
    ("Hybrid - 3-Agent", "ILD@10", "intra_list_diversity_at_10", "agentic", "difference_hybrid_minus_agentic_ild_at_10"),
]

print(
    f"{'Comparison':<20} "
    f"{'Metric':<12} "
    f"{'Experiment':<14} "
    f"{'Observed difference':>20} "
    f"{'95% CI':>28}"
)

for comparison_label, metric_label, summary_key, other_method, ci_key in row_order:
    for experiment_label in ["Experiment 1", "Experiment 2"]:
        result = experiment_results[experiment_label]
        summary = result["summary"]
        ci = result["bootstrap"]["confidence_intervals"]

        observed_difference = summary["hybrid"][summary_key] - summary[other_method][summary_key]
        ci_row = ci[ci_key]
        ci_text = f"[{ci_row['ci_95_lower']:.6f}, {ci_row['ci_95_upper']:.6f}]"

        print(
            f"{comparison_label:<20} "
            f"{metric_label:<12} "
            f"{experiment_label:<14} "
            f"{observed_difference:>20.6f} "
            f"{ci_text:>28}"
        )
'@ | .\.venv\Scripts\python.exe -
```

## 8. Hybrid Weight Ablation of the First 1,000 users experiment

From the repository root, run:

```powershell
cd backend
.\.venv\Scripts\python.exe .\run_hybrid_weight_ablation_v2.py
```

Then print the summary table:

```powershell
cd ..
@'
import json

label_map = {
    "w1_svd090_agent005_div005": "0.90 / 0.05 / 0.05",
    "w2_svd080_agent015_div005": "0.80 / 0.15 / 0.05",
    "w3_svd070_agent025_div005": "0.70 / 0.25 / 0.05",
    "w4_svd060_agent035_div005": "0.60 / 0.35 / 0.05",
    "w5_svd050_agent045_div005": "0.50 / 0.45 / 0.05",
}

with open(r'backend/app/data/processed/hybrid_weight_ablation_first1000_v2_metric_summary.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

print(f"{'Weights (SVD / Agentic / Diversity)':<36} {'HR@10':>8} {'NDCG@10':>10}")
for m in d['metrics']:
    label = label_map[m['configuration']]
    print(f"{label:<36} {m['hit_rate_at_10']:>8.3f} {m['ndcg_at_10']:>10.6f}")
'@ | python -
```

Note:

- The original saved ablation outputs are under the `hybrid_weight_ablation_first1000_v1_*` prefix.
- The rerun command above writes a new reproducibility set under `hybrid_weight_ablation_first1000_v2_*`.

## 9. Explainability Audit Analysis of the second 1,000-user experiment

From the repository root, run:

```powershell
cd backend
.\.venv\Scripts\python.exe -m scripts.run_explainability_audit --artifact-prefix seed99_robustness --sample-size 1000 --output-prefix seed99_full_retry --quiet-warnings
```

Then print the explainability summary table:

```powershell
cd ..
@'
import json

with open(r'backend/app/data/processed/explainability/seed99_full_retry_explainability_summary.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

rc = d['run_context']
m = d['summary_metrics']

rows = [
    ('Number of explanations', f"{rc['recommendations_explained']:,}", '1,000 users x Top-10 explanations'),
    ('Evidence coverage rate', f"{m['evidence_coverage_rate']:.0f}", 'Explanations have available evidence fields'),
    ('Preference trace rate', f"{m['preference_trace_rate']:.6f}", 'Most explanations can be traced to user preference evidence'),
    ('Score component coverage rate', f"{m['score_component_coverage_rate']:.0f}", 'Score components are available'),
    ('Groundedness rate', f"{m['groundedness_rate']:.0f}", 'Explanations are grounded under audit rules'),
    ('Rank-shift coverage rate', f"{m['rank_shift_coverage_rate']:.6f}", 'Rank-shift evidence is available for a substantial share'),
    ('Ungrounded claim count', f"{m['ungrounded_claim_count']:.0f}", 'No ungrounded claims identified by the audit'),
]

print(f"{'Explainability audit field':<34} {'Latest value / status':<22} Interpretation")
for field, value, interp in rows:
    print(f"{field:<34} {value:<22} {interp}")

print()
print('Table 6: Explainability Audit Results for the second experiment Hybrid Top-10 Outputs')
'@ | python -
```

## 10. Open `/artifact-demo`

From the repository root, start the backend in one terminal:

```powershell
.\start-backend.cmd
```

Open a second terminal and start the frontend:

```powershell
.\start-frontend.cmd
```

Then open:

- Backend health route: `http://127.0.0.1:8009/health`
- Frontend artefact route: `http://127.0.0.1:3009/artifact-demo`

## 11. Expected order

Use this order on the examiner machine:

1. Backend setup
2. Frontend setup
3. Put the raw H&M CSV files into `backend/app/data/raw/`
4. Rebuild the shared processed metadata
5. Run the first 1,000-user reproduction
6. Run the second 1,000-user reproduction
7. Run the pairwise-difference comparison
8. Run the hybrid weight ablation
9. Run the explainability audit analysis
10. Start backend and frontend
11. Open `/artifact-demo`
