from flask import Flask, request, render_template
import pandas as pd
import numpy as np
import pickle

app = Flask(__name__)

# =========================
# MODEL LOAD
# =========================
with open("model/sport_model.pkl", "rb") as f:
    data = pickle.load(f)

group_model    = data['group_model']
group_models   = data['group_models']
le_group       = data['le_group']
global_classes = data['global_classes']


# =========================
# HELPERS
# =========================
def align_probs(probs, encoder_classes):
    aligned = np.zeros(len(global_classes))
    for i, cls in enumerate(encoder_classes):
        idx = np.where(global_classes == cls)[0]
        if len(idx) > 0:
            aligned[idx[0]] = probs[i]
    return aligned


def predict_sport(height, weight, age, sex, season):

    bmi = weight / ((height / 100) ** 2)

    age_group = int(pd.cut(
        [age],
        bins=[0, 18, 22, 25, 30, 35, 50, 100],
        labels=False
    )[0])

    sample = pd.DataFrame([{
        'Height': height,
        'Weight': weight,
        'Age': age,
        'Sex_enc': 1 if sex == 'Erkek' else 0,
        'BMI': bmi,
        'Season_enc': 1 if season == 'Yaz' else 0,
        'Weight_to_Height': weight / height,
        'Power_Index': weight / (height / 100),
        'Age_group': age_group
    }])

    group_probs = group_model.predict_proba(sample)[0]
    top_groups = np.argsort(group_probs)[-3:]

    final_probs = np.zeros(len(global_classes))
    total_w = 0

    for group_idx in top_groups:

        group_name = le_group.inverse_transform([group_idx])[0]
        conf = group_probs[group_idx]

        if group_name not in group_models:
            continue

        if group_models[group_name].get('single_sport'):
            sport_name = group_models[group_name]['single_sport']
            sport_idx = np.where(global_classes == sport_name)[0]

            if len(sport_idx) > 0:
                final_probs[sport_idx[0]] += conf ** 1.5
                total_w += conf ** 1.5

            continue

        model = group_models[group_name]['model']
        encoder = group_models[group_name]['encoder']

        sport_probs = model.predict_proba(sample)[0]
        aligned = align_probs(sport_probs, encoder.classes_)

        w = conf ** 1.5
        final_probs += aligned * w
        total_w += w

    final_probs /= (total_w + 1e-9)

    top5_idx = np.argsort(final_probs)[-5:][::-1]

    results = [
        {
            "sport": global_classes[i],
            "prob": round(final_probs[i] * 100, 1)
        }
        for i in top5_idx
    ]

    best_group_idx = np.argmax(group_probs)
    best_group = le_group.inverse_transform([best_group_idx])[0]
    best_group_conf = round(group_probs[best_group_idx] * 100, 1)

    return results, best_group, best_group_conf


# =========================
# ROUTES
# =========================
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        age    = float(request.form["age"])
        sex    = request.form["sex"]
        season = request.form["season"]

        results, best_group, best_group_conf = predict_sport(
            height, weight, age, sex, season
        )

        return render_template(
            "index.html",
            results=results,
            best_group=best_group,
            best_group_conf=best_group_conf
        )

    except Exception as e:
        return f"Error: {str(e)}"


# =========================
# RUN
# =========================
if __name__ == "__main__":
    app.run(debug=True)