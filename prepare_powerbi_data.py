"""
Run this in your notebook (or as a script) next to WA_Fn-UseC_-Telco-Customer-Churn.csv.
It trains a churn model and writes 3 CSV files to import into Power BI:
  1. churn_scored.csv      - every customer + churn probability + risk band
  2. model_metrics.csv     - accuracy, precision, recall, F1, AUC
  3. feature_importance.csv - what drives churn up or down
Install once:  pip install pandas scikit-learn
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

# 1. Load and clean (same steps as your notebook)
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce").fillna(0)
df["Churn_Flag"] = (df["Churn"] == "Yes").astype(int)
df["SeniorCitizenLabel"] = df["SeniorCitizen"].map({0: "Non-Senior Citizen", 1: "Senior Citizen"})
df["Tenure_Group"] = pd.cut(df["tenure"], bins=[-1, 12, 24, 36, 48, 60, 72],
                            labels=["0-12", "13-24", "25-36", "37-48", "49-60", "61-72"])
df["Charge_Band"] = pd.cut(df["MonthlyCharges"], bins=[0, 35, 70, 90, 200],
                           labels=["Up to 35", "35-70", "70-90", "Over 90"])

# 2. Features
num_cols = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
cat_cols = ["gender", "Partner", "Dependents", "PhoneService", "MultipleLines", "InternetService",
            "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport", "StreamingTV",
            "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod"]
X, y = df[num_cols + cat_cols], df["Churn_Flag"]

pre = ColumnTransformer([
    ("num", StandardScaler(), num_cols),
    ("cat", OneHotEncoder(drop="first"), cat_cols),
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))])

# 3. Train / test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model.fit(X_train, y_train)
pred = model.predict(X_test)
proba_test = model.predict_proba(X_test)[:, 1]

metrics = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "F1", "AUC"],
    "Value": [accuracy_score(y_test, pred), precision_score(y_test, pred),
              recall_score(y_test, pred), f1_score(y_test, pred), roc_auc_score(y_test, proba_test)],
})
print(metrics)

# 4. Score ALL customers
df["Churn_Probability"] = model.predict_proba(X)[:, 1]
df["Risk_Band"] = pd.cut(df["Churn_Probability"], bins=[-0.01, 0.3, 0.6, 1.0],
                         labels=["Low", "Medium", "High"])
df["Used_In_Test"] = df.index.isin(X_test.index).astype(int)

# 5. Drivers
names = model.named_steps["pre"].get_feature_names_out()
coefs = model.named_steps["clf"].coef_[0]
imp = pd.DataFrame({"Feature": names, "Coefficient": coefs})
imp["Feature"] = imp["Feature"].str.replace("num__", "").str.replace("cat__", "")
imp["Abs"] = imp["Coefficient"].abs()
imp = imp.sort_values("Abs", ascending=False).drop(columns="Abs")

# 6. Export
df.to_csv("churn_scored.csv", index=False)
metrics.to_csv("model_metrics.csv", index=False)
imp.to_csv("feature_importance.csv", index=False)
print("Done. Import churn_scored.csv, model_metrics.csv, feature_importance.csv into Power BI.")
