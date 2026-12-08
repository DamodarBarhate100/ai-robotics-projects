import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, accuracy_score

def plot_confusion_heatmap(true_csv_path, pred_csv_path):
    df_true = pd.read_csv(true_csv_path,encoding="cp1252")
    df_pred = pd.read_csv(pred_csv_path,encoding="cp1252")

    y_true = df_true["Label"]
    y_pred = df_pred["Predicted_Label"]

    print("True label counts:\n", y_true.value_counts(), "\n")
    print("Predicted label counts:\n", y_pred.value_counts(), "\n")

    class_names = ["Grass", "Gravel", "Rough", "Smooth"]

    if pd.api.types.is_numeric_dtype(y_true):
        cm_labels = list(range(len(class_names)))
    else:
        y_true = y_true.astype(str).str.strip()
        y_pred = y_pred.astype(str).str.strip()

        unexpected = (set(y_true) | set(y_pred)) - set(class_names)
        if unexpected:
            raise ValueError(
                f"Label mismatch found in CSV: {unexpected}. "
                f"Update `class_names` or clean the CSV labels to match."
            )
        cm_labels = class_names

    cm = confusion_matrix(y_true, y_pred, labels=cm_labels)
    acc = accuracy_score(y_true, y_pred) * 100

    plt.figure(figsize=(8, 6.5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        square=True,
        linewidths=0.5,
        linecolor="#d9d9d9",
        xticklabels=class_names,
        yticklabels=class_names,
        annot_kws={"size": 13, "weight": "bold"},
        cbar_kws={"shrink": 0.85}
    )

    plt.title(
        f"TerraNode V1 — Terrain Classification Confusion Matrix\n"
        f"(Accuracy: {acc:.1f}%, n = {len(y_true)})",
        fontsize=13,
        fontweight="bold",
        pad=14
    )
    plt.ylabel("Actual Terrain", fontsize=12, fontweight="bold")
    plt.xlabel("Predicted Terrain", fontsize=12, fontweight="bold")
    plt.xticks(rotation=20, ha="right", fontsize=10)
    plt.yticks(rotation=0, fontsize=10)

    plt.tight_layout()
    output_path = "Images/visualizations/05_Confusion_Matrix.png"
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"Confusion Matrix saved to '{output_path}'")
    plt.show()

plot_confusion_heatmap("Predictions/True.csv", "Predictions/predictions.csv")