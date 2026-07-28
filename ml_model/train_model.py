import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("career_dataset.csv")

X = data.drop("career_label", axis=1)
y = data["career_label"]

model = RandomForestClassifier(n_estimators=200)
model.fit(X, y)

joblib.dump(model, "career_model.pkl")