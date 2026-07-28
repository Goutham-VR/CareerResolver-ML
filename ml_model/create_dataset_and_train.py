import numpy as np
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# -------------------------------
# 1. Generate Synthetic Dataset
# -------------------------------

np.random.seed(42)

samples = 3000

data = {
    "tech": np.random.randint(1, 11, samples),
    "bio": np.random.randint(1, 11, samples),
    "math": np.random.randint(1, 11, samples),
    "creative": np.random.randint(1, 11, samples),
    "leadership": np.random.randint(1, 11, samples),
    "communication": np.random.randint(1, 11, samples),
    "problem": np.random.randint(1, 11, samples),
    "marks": np.random.randint(40, 100, samples),
    "risk": np.random.randint(1, 11, samples),
}

df = pd.DataFrame(data)

# --------------------------------
# 2. Career Label Logic (Synthetic AI Brain)
# --------------------------------

def assign_career(row):

    if row.tech > 7 and row.math > 7:
        return 0  # Software Engineer

    elif row.tech > 6 and row.problem > 7:
        return 1  # Data Scientist

    elif row.bio > 7 and row.marks > 75:
        return 2  # Doctor

    elif row.math > 6 and row.leadership > 6:
        return 3  # Civil Engineer

    elif row.communication > 7 and row.marks > 70:
        return 4  # Chartered Accountant

    elif row.creative > 7:
        return 5  # Graphic Designer

    else:
        return 6  # Government Officer


df["career"] = df.apply(assign_career, axis=1)

# --------------------------------
# 3. Split Data
# --------------------------------

X = df.drop("career", axis=1)
y = df["career"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------
# 4. Scaling
# --------------------------------

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# --------------------------------
# 5. Train Model
# --------------------------------

model = RandomForestClassifier(
    n_estimators=150,
    random_state=42
)

model.fit(X_train_scaled, y_train)

# --------------------------------
# 6. Accuracy
# --------------------------------

pred = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, pred)

print("Model Accuracy:", accuracy)

# --------------------------------
# 7. Save Model & Scaler
# --------------------------------

joblib.dump(model, "ml_model/career_model.pkl")
joblib.dump(scaler, "ml_model/scaler.pkl")

print("✅ Model & Scaler Saved Successfully!")