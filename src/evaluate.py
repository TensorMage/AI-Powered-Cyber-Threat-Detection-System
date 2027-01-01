
import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)


def evaluate_models(X_test, y_test, label_encoder):

    print("\n========== MODEL EVALUATION ==========")

    lr_model = joblib.load("models/logistic_regression.pkl")
    scaler = joblib.load("models/scaler.pkl")
    xgb_model = joblib.load("models/xgboost.pkl")

    os.makedirs("results", exist_ok=True)

    class_names = label_encoder.classes_

    print("\nEvaluating Logistic Regression...")

    X_test_scaled = scaler.transform(X_test)
    lr_predictions = lr_model.predict(X_test_scaled)

    print("\nLOGISTIC REGRESSION REPORT")
    print(classification_report(
        y_test,
        lr_predictions,
        target_names=class_names,
        zero_division=0
    ))

    print("\nEvaluating XGBoost...")

    xgb_predictions = xgb_model.predict(X_test)

    print("\nXGBOOST REPORT")
    print(classification_report(
        y_test,
        xgb_predictions,
        target_names=class_names,
        zero_division=0
    ))

    models = {
        "Logistic Regression": lr_predictions,
        "XGBoost": xgb_predictions
    }

    comparison = []

    for name, predictions in models.items():

        accuracy = accuracy_score(y_test, predictions)

        precision = precision_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )

        recall = recall_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )

        f1 = f1_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )

        weighted_f1 = f1_score(
            y_test, predictions,
            average="weighted",
            zero_division=0
        )

        comparison.append({
            "Model": name,
            "Accuracy": accuracy,
            "Macro Precision": precision,
            "Macro Recall": recall,
            "Macro F1": f1,
            "Weighted F1": weighted_f1
        })

    comparison_df = pd.DataFrame(comparison)

    print("\nMODEL COMPARISON")
    print(comparison_df.to_string(index=False))

    comparison_df.to_csv(
        "results/model_comparison.csv",
        index=False
    )

    for name, predictions in models.items():

        cm = confusion_matrix(
            y_test,
            predictions,
            labels=np.arange(len(class_names))
        )

        plt.figure(figsize=(11, 8))

        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=class_names,
            yticklabels=class_names
        )

        plt.title(f"{name} Confusion Matrix")
        plt.xlabel("Predicted Label")
        plt.ylabel("Actual Label")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        filename = name.lower().replace(" ", "_")

        plt.savefig(
            f"results/{filename}_confusion_matrix.png",
            dpi=150
        )

        plt.close()

    print("\nGenerating XGBoost Feature Importance...")

    importance = xgb_model.feature_importances_

    feature_importance = pd.DataFrame({
        "Feature": X_test.columns,
        "Importance": importance
    })

    feature_importance = feature_importance.sort_values(
        by="Importance",
        ascending=False
    )

    print("\nTop 15 Important Features:")
    print(feature_importance.head(15).to_string(index=False))

    feature_importance.to_csv(
        "results/feature_importance.csv",
        index=False
    )

    top_features = feature_importance.head(15)

    plt.figure(figsize=(12, 8))

    sns.barplot(
        data=top_features,
        x="Importance",
        y="Feature"
    )

    plt.title("Top 15 XGBoost Feature Importances")
    plt.tight_layout()

    plt.savefig(
        "results/xgboost_feature_importance.png",
        dpi=150
    )

    plt.close()

    print("\nEvaluation completed successfully!")
    print("Results saved in the results/ directory.")

    return comparison_df


if __name__ == "__main__":

    from src.train import prepare_data

    print("Preparing test dataset...")

    X_train, X_test, y_train, y_test, label_encoder = (
        prepare_data("data/grouped_dataset.csv")
    )

    evaluate_models(
        X_test,
        y_test,
        label_encoder
    )
