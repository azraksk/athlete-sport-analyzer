# Athlete Sport Analyzer

A Flask web app that recommends sports based on height, weight, age, sex, and season preference. It uses a hierarchical machine learning pipeline (sport group + per-group sport classifiers).

## Features

- Fast analysis through a web UI
- Suggests a sport **group** first, then the top **5 sports**
- Confidence / probability percentage for each recommendation
- Dark theme, mobile-friendly interface

## Requirements

- Python 3.10+
- `sport_model.pkl` (~2.2 GB) — **not included** in the repo (GitHub file size limits). Place your trained model file in the `model/` folder.

## Setup

```bash
git clone https://github.com/azraksk/athlete-sport-analyzer.git
cd athlete-sport-analyzer

python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Download or copy the model file to:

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

## Model note

The model may have been saved with `scikit-learn 1.6.1`. You might see version warnings on load. If predictions look wrong:

```bash
pip install scikit-learn==1.6.1
```

## License

For educational / personal use. You are responsible for model and dataset rights before redistribution.
