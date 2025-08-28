import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.preprocessing import LabelEncoder
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier

# =======================
# Load dataset
# =======================
print("Loading dataset...")
data = pd.read_csv("cyber_data.csv")  # Ensure this file exists

# Features (X) and labels (y)
X = data.drop("label", axis=1)
y = data["label"]

print(f"Dataset shape: {X.shape}, Labels: {y.value_counts().to_dict()}")

# =======================
# Train/test split with stratification
# =======================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

print(f"Before SMOTE -> Train: {y_train.value_counts().to_dict()}")

# =======================
# Handle class imbalance with SMOTE
# =======================
smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)

print(f"After SMOTE -> Train: {y_train_res.value_counts().to_dict()}")

# =======================
# Encode labels for XGBoost
# =======================
label_encoder = LabelEncoder()
y_train_res_enc = label_encoder.fit_transform(y_train_res)
y_test_enc = label_encoder.transform(y_test)

# =======================
# Train XGBoost model
# =======================
print("Training model...")
model = XGBClassifier(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    use_label_encoder=False,
    eval_metric="mlogloss",
    random_state=42
)

model.fit(X_train_res, y_train_res_enc)

# =======================
# Evaluation
# =======================
y_pred_enc = model.predict(X_test)
y_pred = label_encoder.inverse_transform(y_pred_enc)  # back to string labels
y_test_str = label_encoder.inverse_transform(y_test_enc)

print("\n=== Model Performance ===")
print("Accuracy:", accuracy_score(y_test_str, y_pred))
print("\nClassification Report:\n", classification_report(y_test_str, y_pred))

# =======================
# Save trained model & encoder
# =======================
with open("cyber_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("label_encoder.pkl", "wb") as f:
    pickle.dump(label_encoder, f)

print("\n✅ Model saved as cyber_model.pkl")
print("✅ Label encoder saved as label_encoder.pkl")
