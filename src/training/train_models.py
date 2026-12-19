import time
from pathlib import Path

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier


dataset_path = "data/landmarks.csv"
output_dir = Path("portfolio_outputs/training_demo")

df = pd.read_csv(dataset_path)

label_column = "label" if "label" in df.columns else "Label"

feature_columns = [
    col for col in df.columns
    if col.startswith(("landmark", "img1_landmark",
                       "img2_landmark", "feature_"))
]

X = df[feature_columns]
y = df[label_column]

if X.shape[1] not in (132, 264):
    raise ValueError("Expected 132 or 264 features")


# Internal row-level evaluation
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)


scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


models = {
    "DT": DecisionTreeClassifier()
}

for n in [50, 100, 200, 300, 500]:

    models[f"RF_{n}"] = RandomForestClassifier(
        n_estimators=n
    )


for c in [0.1, 1, 10, 100]:

    model_name = "SVM_C01" if c == 0.1 else f"SVM_C{c}"

    models[model_name] = SVC(
        kernel="rbf",
        C=c,
        gamma="scale",
        probability=True
    )


for layers in range(1, 4):

    models[f"ANN_{layers}Layer"] = MLPClassifier(
        hidden_layer_sizes=(16,) * layers,
        max_iter=1000
    )


output_dir.mkdir(parents=True, exist_ok=False)

results = []


for name, model in models.items():

    print("\nTraining:", name)

    start_time = time.time()

    if name.startswith(("SVM", "ANN")):

        model.fit(X_train_scaled, y_train)
        prediction = model.predict(X_test_scaled)

    else:

        model.fit(X_train, y_train)
        prediction = model.predict(X_test)

    elapsed_time = time.time() - start_time

    accuracy = accuracy_score(y_test, prediction)

    report = classification_report(
        y_test,
        prediction,
        output_dict=True,
        zero_division=0
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": report["weighted avg"]["precision"],
        "Recall": report["weighted avg"]["recall"],
        "F1": report["weighted avg"]["f1-score"],
        "Macro_F1": report["macro avg"]["f1-score"],
        "Fit_Predict_Time": elapsed_time
    })

    joblib.dump(model, output_dir / f"{name}.pkl")

    print("Accuracy:", accuracy)


joblib.dump(scaler, output_dir / "scaler.pkl")

result_df = pd.DataFrame(results)

result_df = result_df.sort_values(
    by="Accuracy",
    ascending=False
)

result_df.to_csv(
    output_dir / "model_comparison.csv",
    index=False
)

print(result_df)
