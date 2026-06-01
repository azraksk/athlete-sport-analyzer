# Athlete Sport Analyzer

A Flask web app that recommends sports based on height, weight, age, sex, and season preference. It uses a **hierarchical** machine learning pipeline: a group classifier routes each profile to specialized sport models.

## Features

- Fast analysis through a web UI
- Suggests a sport **group** first, then the top **5 sports**
- Confidence / probability percentage for each recommendation
- Dark theme, mobile-friendly interface

## Requirements

- Python 3.10+
- `sport_model.pkl` (~2.2 GB) — **not included** in the repo (GitHub file size limits)

## Downloads

The trained model and Jupyter training notebook are hosted on Google Drive:

**[Download model & training notebook (Google Drive)](https://drive.google.com/drive/folders/1LZZkc3EMFA6QlXv6B9QUwCjjYfnVIFlO)**

| File | Description |
|------|-------------|
| `sport_model.pkl` | Trained model — place in `model/sport_model.pkl` |
| Notebook (`.ipynb`) | Model training code used to build the classifier |

Make sure the Drive folder is shared as **Anyone with the link** so others can download without signing in.

## Setup

```bash
git clone https://github.com/azraksk/athlete-sport-analyzer.git
cd athlete-sport-analyzer

python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Download `sport_model.pkl` from the [Drive folder](https://drive.google.com/drive/folders/1LZZkc3EMFA6QlXv6B9QUwCjjYfnVIFlO) and place it at:

```
model/sport_model.pkl
```

## Run

```bash
source venv/bin/activate
python app.py
```

Open in your browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Usage

1. Enter height (cm), weight (kg), and age.
2. Select sex and season preference.
3. Click **Analyze** to see results.

## Dataset

Training data comes from **`athlete_events.csv`** (Olympic athlete records):

| | |
|---|---|
| Rows | 271,116 |
| Columns | 15 |

| Column | Description |
|--------|-------------|
| ID, Name | Athlete identifiers |
| Sex, Age, Height, Weight | Physical attributes used for modeling |
| Team, NOC, City | Team / country context |
| Games, Year, Season | Olympic edition metadata |
| Sport, Event, Medal | Sport and competition outcomes |

The notebook on [Google Drive](https://drive.google.com/drive/folders/1LZZkc3EMFA6QlXv6B9QUwCjjYfnVIFlO) covers cleaning, feature engineering, training, and evaluation. Include `athlete_events.csv` in the same folder if you retrain from scratch.

## Model

### Architecture

1. **Group classifier** — assigns one of 8 sport groups (e.g. `Endurance_Water`, `Team_Sports`).
2. **Per-group sport classifiers** — `RandomForestClassifier` models trained inside each group.
3. **Inference** (see `app.py`) — takes the top 3 groups by probability, runs the matching sport models, and merges scores into a final top-5 sport list.

**Input features (web app):** height, weight, age, sex, season → plus derived features (BMI, age group, power index, etc.).

### Sport groups

| Group | Example sports |
|-------|----------------|
| Aesthetic | Gymnastics, Diving |
| Endurance_Water | Swimming, Athletics, Rowing, Canoeing, Cycling |
| Power_Sports | Boxing, Judo, Wrestling, Weightlifting |
| Precision | Archery, Fencing, Shooting |
| Team_Sports | Football, Basketball, Hockey, Handball, … |
| Technical | Tennis, Sailing, Equestrianism |
| Winter | Alpine Skiing, Biathlon, Speed Skating, … |
| Other | Badminton, Table Tennis, Figure Skating, … |

### Performance (hold-out evaluation)

| Metric | Value |
|--------|-------|
| **Top-3 accuracy** | **90.2%** — correct sport appears in the top 3 predictions |

Per-group sport classifier accuracy (within-group test set):

| Group | Accuracy |
|-------|----------|
| Aesthetic | 91.4% |
| Precision | 74.1% |
| Technical | 70.9% |
| Other | 70.8% |
| Winter | 69.4% |
| Power_Sports | 64.0% |
| Endurance_Water | 56.0% |
| Team_Sports | 49.2% |

Harder groups (many similar sports, e.g. team ball games) score lower at the fine-grained level; the hierarchical design and top-3 metric reflect that trade-off. Full precision/recall/F1 tables are in the training notebook.

## How predictions work (app)

```
User input → group probabilities → top 3 groups
           → sport probabilities per group (weighted merge)
           → final top 5 sports + recommended group + confidence %
```

## Project structure

```
athlete-sport-analyzer/
├── app.py              # Flask app and prediction logic
├── model/
│   └── sport_model.pkl # Trained model (you provide this)
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── requirements.txt
```

## Tech stack

- **Backend:** Flask, pandas, NumPy, scikit-learn, LightGBM (training)
- **Model artifact:** `sport_model.pkl` (group model, per-group models, label encoders)

## Model note

The model may have been saved with `scikit-learn 1.6.1`. You might see version warnings on load. If predictions look wrong:

```bash
pip install scikit-learn==1.6.1
```

## License

For educational / personal use. You are responsible for model and dataset rights before redistribution.
