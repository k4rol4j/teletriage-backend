# 🩺 Teletriage Project

A small Flask API prototype that estimates patient triage priority (ESI — Emergency Severity Index) based on age and reported symptoms.

> ⚠️ **Disclaimer:** This is an educational/prototype project only. It is **not** a certified medical device and must not be used for real medical decision-making.

## ✨ How It Works

Given a patient's age and a set of reported symptoms, the engine:

1. Immediately flags **critical symptoms** (chest pain, shortness of breath, unconsciousness) as high priority (ESI 2).
2. Otherwise, computes a weighted score from age and symptoms (fever, cough, headache, vomiting, abdominal pain, dizziness).
3. Maps the score to an ESI level (3–5), a priority label, and a recommendation.

## 🛠️ Technologies

* Python
* Flask
* Flask-CORS

## 🚀 How to Run Locally

```bash
git clone https://github.com/k4rol4j/teletriage-project.git
cd teletriage-project
pip install -r requirements.txt
python app.py
```

The API will be available at `http://127.0.0.1:5000`.

## 📡 API Endpoints

### Health check

```
GET /
```

Returns a simple status message confirming the backend is running.

### Triage calculation

```
POST /triage
Content-Type: application/json
```

**Request body example:**

```json
{
  "age": 67,
  "symptom_fever": 1,
  "symptom_cough": 1
}
```

**Response example:**

```json
{
  "esi": 3,
  "label": "średni",
  "recommendation": "konsultacja lekarska pilna",
  "probability": 85,
  "score": 6
}
```

## 📂 Project Structure

```text
teletriage-project/
├── app.py             # Flask app and API routes
├── triage_engine.py   # Triage scoring logic
└── requirements.txt
```

## 👥 Team Project

This project was developed as part of a team project.

## 👩‍💻 Repository Maintainer

**Karolina Jędryczka**

GitHub: [@k4rol4j](https://github.com/k4rol4j)
