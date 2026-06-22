import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


data = pd.read_csv("disease_symptom_dataset.csv")


X = data.drop("disease", axis=1)
y = data["disease"]

encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)


model = RandomForestClassifier(n_estimators=200)
model.fit(X, y_encoded)


def predict_disease(symptoms):

    prediction = model.predict([symptoms])
    probability = model.predict_proba([symptoms])

    disease = encoder.inverse_transform(prediction)[0]
    confidence = max(probability[0]) * 100

    return disease, confidence