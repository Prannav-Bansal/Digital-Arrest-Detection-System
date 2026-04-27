# Digital Arrest Scam Detector

AI/ML project that classifies messages as Safe, Suspicious, or Scam, then returns a 0-100 risk score and warning message.

## Features

- Synthetic digital arrest scam dataset
- Text cleaning and TF-IDF features
- Custom scam features for urgency, threats, authority impersonation, money pressure, links, and phone numbers
- Logistic Regression classifier
- FastAPI backend
- Simple web interface

## Run

```bash
python generate_dataset.py
python train_model.py
python -m uvicorn app:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

## Training Output

`python train_model.py` compares:

- Logistic Regression
- Complement Naive Bayes
- Random Forest
- Calibrated Linear SVM

The best model is saved to `models/scam_detector.joblib`.

Reports are saved here:

- `models/evaluation_report.txt`
- `models/model_comparison.csv`

## API

```http
POST /predict
Content-Type: application/json

{
  "text": "You are under digital arrest by CBI. Transfer INR 50000 immediately."
}
```

Response includes:

- label
- risk level
- risk score
- alert message
- class probabilities
- highlighted risky terms
