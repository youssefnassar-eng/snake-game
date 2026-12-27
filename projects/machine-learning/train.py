"""Train and evaluate a reproducible breast-cancer classification baseline."""
from pathlib import Path
import json
import joblib
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report,
)

ROOT = Path(__file__).parent
RANDOM_STATE = 42

def main() -> None:
    data = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2,
        random_state=RANDOM_STATE, stratify=data.target
    )
    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(max_iter=2000, random_state=RANDOM_STATE)),
    ])
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions),
        "recall": recall_score(y_test, predictions),
        "f1": f1_score(y_test, predictions),
        "roc_auc": roc_auc_score(y_test, probabilities),
        "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
    }
    print("Classes:", dict(enumerate(data.target_names)))
    print(classification_report(y_test, predictions, target_names=data.target_names))
    print("Metrics:", json.dumps(metrics, indent=2))
    joblib.dump({"model": model, "feature_names": data.feature_names.tolist(),
                 "target_names": data.target_names.tolist()}, ROOT / "model.joblib")
    (ROOT / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print("Saved model.joblib and metrics.json")

if __name__ == "__main__":
    main()
