import random
from sklearn.linear_model import LogisticRegression
import numpy as np

def generate_synthetic_data(n=500):
    X, y = [], []
    for _ in range(n):
        gc = random.uniform(30, 80)
        rep = random.choice([0, 1])
        seed_gc = random.uniform(0.3, 0.9)

        score = 0
        if gc > 65: score += 2
        if rep: score += 2
        if seed_gc > 0.6: score += 1

        label = 2 if score >= 4 else 1 if score >= 2 else 0
        X.append([gc, rep, seed_gc])
        y.append(label)

    return np.array(X), np.array(y)

X, y = generate_synthetic_data()
model = LogisticRegression()
model.fit(X, y)

def predict_ml_risk(features):
    gc = features["gc_content"]
    rep = int(features["repetitive_motif"])
    seed_gc = (features["seed_region"].count("G") + features["seed_region"].count("C")) / len(features["seed_region"])

    pred = model.predict([[gc, rep, seed_gc]])[0]
    prob = max(model.predict_proba([[gc, rep, seed_gc]])[0])

    label = ["LOW", "MEDIUM", "HIGH"][pred]
    return label, round(prob, 2)
