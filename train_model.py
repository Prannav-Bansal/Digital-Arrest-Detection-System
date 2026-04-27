from pathlib import Path

import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import ComplementNB
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

from src.text_features import ScamFeatureExtractor, clean_text


DATASET = Path("data/custom_scam_dataset.csv")
LEGACY_DATASET = Path("custom_scam_dataset_1000.csv")
MODEL_PATH = Path("models/scam_detector.joblib")
REPORT_PATH = Path("models/evaluation_report.txt")
COMPARISON_PATH = Path("models/model_comparison.csv")


def load_dataset():
    if DATASET.exists():
        df = pd.read_csv(DATASET)
    elif LEGACY_DATASET.exists():
        df = pd.read_csv(LEGACY_DATASET)
        df = df.rename(columns={"message": "text"})
    else:
        raise FileNotFoundError("No dataset found. Run: python generate_dataset.py")

    df = df[["text", "label"]].dropna()
    df["text"] = df["text"].astype(str)
    df["label"] = df["label"].astype(int)
    return df


def build_features(scale_custom=True):
    custom_steps = [("extract", ScamFeatureExtractor())]
    if scale_custom:
        custom_steps.append(("scale", StandardScaler()))

    return FeatureUnion(
        [
            (
                "tfidf_words",
                TfidfVectorizer(
                    preprocessor=clean_text,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_features=8000,
                ),
            ),
            (
                "tfidf_chars",
                TfidfVectorizer(
                    preprocessor=clean_text,
                    analyzer="char_wb",
                    ngram_range=(3, 5),
                    min_df=2,
                    max_features=5000,
                ),
            ),
            ("scam_features", Pipeline(custom_steps)),
        ]
    )


def build_pipeline(model, scale_custom=True):
    return Pipeline([("features", build_features(scale_custom)), ("model", model)])


def candidate_models():
    return {
        "Logistic Regression": build_pipeline(
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced",
                random_state=42,
            )
        ),
        "Complement Naive Bayes": build_pipeline(
            ComplementNB(alpha=0.2),
            scale_custom=False,
        ),
        "Random Forest": build_pipeline(
            RandomForestClassifier(
                n_estimators=350,
                class_weight="balanced",
                random_state=42,
                n_jobs=1,
            )
        ),
        "Calibrated Linear SVM": build_pipeline(
            CalibratedClassifierCV(
                estimator=LinearSVC(class_weight="balanced", random_state=42),
                method="sigmoid",
                cv=3,
                n_jobs=1,
            )
        ),
    }


def legacy_build_pipeline():
    features = FeatureUnion(
        [
            (
                "tfidf_words",
                TfidfVectorizer(
                    preprocessor=clean_text,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_features=8000,
                ),
            ),
            (
                "tfidf_chars",
                TfidfVectorizer(
                    preprocessor=clean_text,
                    analyzer="char_wb",
                    ngram_range=(3, 5),
                    min_df=2,
                    max_features=5000,
                ),
            ),
            (
                "scam_features",
                Pipeline(
                    [
                        ("extract", ScamFeatureExtractor()),
                        ("scale", StandardScaler()),
                    ]
                ),
            ),
        ]
    )
    return Pipeline(
        [
            ("features", features),
            (
                "model",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=42,
                ),
            ),
        ]
    )


def main():
    df = load_dataset()
    x_train, x_test, y_train, y_test = train_test_split(
        df["text"],
        df["label"],
        test_size=0.2,
        random_state=42,
        stratify=df["label"],
    )

    results = []
    best_name = None
    best_pipeline = None
    best_score = -1.0

    for name, pipeline in candidate_models().items():
        print(f"Training {name}...")
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_test)
        macro_f1 = f1_score(y_test, predictions, average="macro")
        scam_f1 = f1_score(y_test, predictions, labels=[2], average="macro")
        accuracy = accuracy_score(y_test, predictions)
        selection_score = (macro_f1 * 0.7) + (scam_f1 * 0.3)
        results.append(
            {
                "model": name,
                "accuracy": accuracy,
                "macro_f1": macro_f1,
                "scam_f1": scam_f1,
                "selection_score": selection_score,
            }
        )
        if selection_score > best_score:
            best_name = name
            best_pipeline = pipeline
            best_score = selection_score

    predictions = best_pipeline.predict(x_test)

    labels = ["Safe", "Suspicious", "Scam"]
    report = classification_report(y_test, predictions, target_names=labels)
    matrix = confusion_matrix(y_test, predictions)

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(
        {
            "pipeline": best_pipeline,
            "labels": {0: "Safe", 1: "Suspicious", 2: "Scam"},
            "model_name": best_name,
            "selection_score": best_score,
        },
        MODEL_PATH,
    )
    pd.DataFrame(results).sort_values(
        ["selection_score", "macro_f1", "accuracy"], ascending=False
    ).to_csv(COMPARISON_PATH, index=False)
    REPORT_PATH.write_text(
        "Evaluation Report\n"
        "=================\n\n"
        f"Best model: {best_name}\n"
        f"Selection score: {best_score:.4f}\n"
        f"Dataset rows: {len(df)}\n\n"
        "Model Comparison\n"
        f"{pd.DataFrame(results).sort_values(['selection_score', 'macro_f1', 'accuracy'], ascending=False).to_string(index=False)}\n\n"
        f"{report}\n"
        "Confusion Matrix\n"
        f"{matrix}\n",
        encoding="utf-8",
    )

    print(f"Model saved to {MODEL_PATH}")
    print(f"Best model: {best_name}")
    print(f"Report saved to {REPORT_PATH}")
    print(f"Comparison saved to {COMPARISON_PATH}")
    print(report)


if __name__ == "__main__":
    main()
