# Recommended Run Order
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


It covers:
- First 1,000-User Experiment with 95% CI
- Second 1,000-User Experiment with 95% CI
- Two 1,000-user pairwise-difference
- Hybrid Weight Ablation of the First 1,000 users experiment
- Explainability Audit Analysis of the second 1,000-user experiment
- Open `/artifact-demo`

## Data Preparation 

The zip file contains:
- the full `backend/` and `frontend/` source code
- the required frozen files under `backend/app/data/processed/`
- the required frozen files under `backend/app/data/processed/explainability/`

Download the raw H&M dataset: https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations

And place in: 
- `backend/app/data/raw/transactions_train.csv`
- `backend/app/data/raw/articles.csv`
- `backend/app/data/raw/customers.csv`



## 1. Backend setup
From the repository root, run each command line by line:

cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt


Estimated time: 2 to 4 minutes


## 2. Frontend setup
From the repository root, run each command line by line:

cd frontend
npm.cmd install


Estimated time: 2 to 4 minutes



## 3. Rebuild the shared processed metadata required by the saved experiments
Run these two commands separately from the repository root.

### Command 1. Build the shared processed interactions files
Run cd backend first.

cd backend

@'
from app.config import get_settings
from app.services.data_service import DataService

service = DataService(get_settings())
service.build_processed_interactions_with_articles()
'@ | .\.venv\Scripts\python.exe -


Estimated time: 15 to 20 minutes. 

This command builds:

- `processed_interactions_with_articles.csv`
- `processed_interactions_with_articles.json`
- `processed_data_validation_report.json`

### Command 2. Build the leave-one-out evaluation base
Run cd backend first.

cd backend

@'
from app.config import get_settings
from app.services.data_service import DataService

service = DataService(get_settings())
service.build_leave_one_out_evaluation_base()
'@ | .\.venv\Scripts\python.exe -



Estimated time: About 40 to 50 minutes.

This command builds:

- `evaluation_base_table_svd_top10_all_valid.csv`
- `evaluation_base_table_svd_top10_all_valid.json`
- `evaluation_base_validation_report_svd_top10_all_valid.json`

## 4. First 1,000-User Experiment with 95% CI
Run cd backend first.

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


Estimated time: About 5 to 10 minutes.



## 5. Second 1,000-User Experiment with 95% CI
Run cd backend first.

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



Estimated time: About 5 to 10 minutes.

## 6. Two 1,000-user pairwise-difference
Run cd backend first.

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



Estimated time: About 8 to 10 minutes.

## 7. Hybrid Weight Ablation of the First 1,000 users experiment
Run cd backend first.

cd backend

.\.venv\Scripts\python.exe .\run_hybrid_weight_ablation_v2.py


Estimated time: About 40 minutes.



## 8. Explainability Audit Analysis of the second 1,000-user experiment

From the repository root, run:

python -m backend.scripts.run_explainability_audit --artifact-prefix seed99_robustness --sample-size 1000 --output-prefix seed99_full_retry; if ($LASTEXITCODE -eq 0) { @'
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
'@ | python - }



Estimated time:About 15 to 20 minutes.



## 9. Open `/artifact-demo`
Open the backend and then check. Must leave the backend terminal open.

.\start-backend.cmd

Then open:
- Backend health route: `http://127.0.0.1:8009/health`



Open a second terminal and start the frontend:

.\start-frontend.cmd

Then open:
- Frontend artefact route: `http://127.0.0.1:3009/artifact-demo`


