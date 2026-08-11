# 1 Introduction
This project develops an offline recommendation artefact using the H&M Personalised Fashion Recommendations dataset. It compares three methods: SVD Matrix Factorisation, a deterministic Structured 3-Agent workflow, and a Hybrid SVD + Structured 3-Agent reranker, generating Top-10 recommendations.
The formal SVD, Structured 3-Agent, Hybrid and explainability pipelines do not require or call the OpenAI API. The project is designed for offline evaluation and reproducibility rather than real-time recommendation.


## 2 Purpose

This configuration manual provides the technical information required to configure the project, reproduce the formal experiments and validation outputs, and run the read-only recommendation artefact.

## 3 Zip Delivery Assumption

This manual assumes the project is shared as a zip file:
with the raw H&M CSV files already included under backend/app/data/raw/
with the generated artefacts under
backend/app/data/processed/, including the saved evaluation inputs used for the two formal experiments.
backend/app/data/processed/explainability/, including the saved outputs used to reproduce the explainability audit and artefact demonstration.

The backend and frontend dependencies must be installed locally. And rerun the documented evaluation, bootstrap, pairwise-comparison, ablation and explainability commands to verify the reported results. The /artifact-demo route reads the included saved artefacts and presents them through the read-only demonstration interface.



# 4 System Requirements

### Hardware Specifications: This project was developed and tested on the following hardware

| **Component**     | Specification                                   |
| ----------------- | ----------------------------------------------- |
| **Processor**     | Intel® Core™ i7-10700KF CPU @ 3.80 GHz          |
| ---               | ---                                             |
| **Installed RAM** | 64.0 GB (63.9 GB usable)                        |
| ---               | ---                                             |
| **Storage**       | SSD 850 EVO 500 GB, 1.82 TB HDD SAMSUNG HD204UI |
| ---               | ---                                             |
| **Graphics Card** | NVIDIA GeForce RTX 3060 (12 GB)                 |
| ---               | ---                                             |
| **System Type**   | 64-bit operating system, x64-based processor    |
| ---               | ---                                             |

### Software Specifications: The following tools and libraries were used in this project

- Programming Language: Python 3.13.2
- Development Environments: Visual Studio Code (VSC)
- Version Control: GitHub

### Libraries and Frameworks

| **fastapi** | **uvicorn**  | **pandas**            | **numpy** |
| ----------- | ------------ | --------------------- | --------- |
| **pytest**  | **pydantic** | **pydantic-settings** | **httpx** |
| ---         | ---          | ---                   | ---       |
| **openai**  | **scipy**    | **scikit-learn**      |           |
| ---         | ---          | ---                   | ---       |


## Project Layout

The repository is split into two top-level directories:

- backend/ - FastAPI API, experiment pipeline, tests, and local data folders
- frontend/ - Next.js dashboard including the /artifact-demo dissertation artefact page

## Technology Stack

- Backend: FastAPI + pandas
- Frontend: Next.js App Router + TypeScript
- Storage: local CSV / JSON artefacts



## Runtime Versions

| **Runtime / Package**   | Version  |
| ----------------------- | -------- |
| **Python**              | 3.13.2   |
| ---                     | ---      |
| **Node.js**             | 24.14.1  |
| ---                     | ---      |
| **npm**                 | 11.11.0  |
| ---                     | ---      |
| **Next.js**             | 15.5.18  |
| ---                     | ---      |
| **React**               | 19.0.0   |
| ---                     | ---      |
| **React DOM**           | 19.0.0   |
| ---                     | ---      |
| **TypeScript**          | 5.8.3    |
| ---                     | ---      |
| **fastapi**             | 0.115.12 |
| ---                     | ---      |
| **uvicorn\[standard\]** | 0.34.2   |
| ---                     | ---      |
| **pandas**              | 2.2.3    |
| ---                     | ---      |
| **numpy**               | 2.2.5    |
| ---                     | ---      |
| **openai**              | 1.78.1   |
| ---                     | ---      |
| **pytest**              | 8.3.5    |
| ---                     | ---      |
| **scipy**               | 1.17.1   |
| ---                     | ---      |
| **scikit-learn**        | 1.9.0    |
| ---                     | ---      |

## Dataset Source
The project is based on the H&M Personalized Fashion Recommendations dataset. The expected download source is the Kaggle H&M competition page:
<https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations>


## Raw Files
backend/app/data/raw/transactions_train.csv
backend/app/data/raw/articles.csv
backend/app/data/raw/customers.csv

## Process Data
backend/app/data/processed/, including the frozen evaluation input files for the two formal experiments
backend/app/data/processed/explainability/, including the saved outputs used to reproduce the explainability audit and artefact demonstration.



# 5 Run the Project

## Recommended Run Order

The full reproducibility run order is:

1\. Install backend dependencies.
2\. Install frontend dependencies.
3\. Confirm the raw H&M CSV files are present in the backend/app/data/raw/.
4\. Reproduce the original first 1000-user formal experiment.
5\. Reproduce the Seed99 formal experiment and bootstrap outputs.
6\. Reproduce the Seed99 explainability replay.
7\. Reproduce the Hybrid weight ablation.
8\. Start the backend and frontend. 
9\. Open your browser and check the backend.
10\. Open /artifact-demo.

## Backend Setup

From the repository root: Run each line at a time

cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt


## Frontend Setup

From the repository root:

cd frontend
npm.cmd install

### Frontend Scripts Available in the Repository

The frontend scripts currently defined by the repository are:

- npm.cmd run dev
- npm.cmd run build
- npm.cmd run start
- npm.cmd run lint



# First 1,000-User Experiment with 95%CI  
Run the cd backend command first and then run the other command.

- first run this:
cd backend


- second run this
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







# Second 1,000-User Experiment with 95%CI
Run the cd backend command first and then run the other command.

- first run this
cd backend


- second run this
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






# Two 1,000-user pairwise-difference
Run the cd backend command first and then run the other command.

- first run this
cd backend



- second run this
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







# Hybrid Weight Ablation of first 1,000 users experiment

python .\\backend\\run_hybrid_weight_ablation_v2.py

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

Note on hybrid weight ablation provenance:
The original saved ablation outputs are preserved under the `hybrid_weight_ablation_first1000_v1_*` prefix and were not overwritten. A separate rerun entrypoint, `backend/run_hybrid_weight_ablation_v2.py`, was created on Wednesday, July 22, 2026 so the ablation could be rerun safely with a new output prefix, `hybrid_weight_ablation_first1000_v2_*`.







# Explainability Audit Analysis of the second 1,000 users experiment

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





## 6 Open  /artifact-demo

### Recommended helper scripts

From the repository root: must keep the backend terminal open and then run the frontend command. 

.\\start-backend.cmd  
.\\start-frontend.cmd


### Health and route checks 

- Backend health route: <http://127.0.0.1:8009/health>
- Frontend route: <http://127.0.0.1:3009/artifact-demo>

