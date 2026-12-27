# Breast Cancer Classification

A supervised-learning example using scikit-learn's built-in Wisconsin Diagnostic Breast Cancer dataset. The pipeline uses a stratified train/test split, feature standardization and logistic regression, then reports held-out metrics and a confusion matrix.

## Run

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python train.py
```

The dataset is bundled with scikit-learn, so no separate download is required.

## Evaluation

The script reports accuracy, precision, recall, F1, ROC-AUC and a confusion matrix on a held-out test set. Metrics are illustrative educational results, not a clinical diagnostic tool.

## Skills

Binary classification, train/test split, preprocessing pipeline, data leakage prevention, reproducibility, evaluation metrics and model persistence.
