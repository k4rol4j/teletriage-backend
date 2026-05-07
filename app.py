from flask import Flask, request, jsonify
from flask_cors import CORS
from triage_engine import (calculate_triage)

app = Flask(__name__)
CORS(app)

# Lista dozwolonych objawów i czynników ryzyka
ALLOWED_SYMPTOMS = [

    "symptom_chest_pain",       # ból w klatce piersiowej
    "symptom_sob",              # duszność / problemy z oddychaniem
    "symptom_unconscious",      # utrata przytomności
    "symptom_fever",            # gorączka
    "symptom_cough",            # kaszel
    "symptom_headache",         # ból głowy
    "symptom_vomiting",         # wymioty
    "symptom_abdominal_pain",   # ból brzucha
    "symptom_dizziness",        # zawroty głowy
    "symptom_seizure",          # drgawki
    "symptom_bleeding",         # krwawienie
    "symptom_confusion",        # zaburzenia świadomości / splątanie
    "symptom_cyanosis",         # sinienie skóry / niedotlenienie
    "symptom_stroke_symptoms",  # objawy udaru
    "symptom_diarrhea",         # biegunka
    "symptom_fatigue",          # zmęczenie / osłabienie
    "symptom_back_pain",        # ból pleców
    "symptom_sore_throat",      # ból gardła
    "symptom_dehydration",      # odwodnienie
    "symptom_palpitations",     # kołatanie serca
    "symptom_high_bp",          # wysokie ciśnienie
    "symptom_low_bp",           # niskie ciśnienie
    "symptom_fainting",         # omdlenie

    "pregnant",                 # ciąża
    "chronic_disease",          # choroba przewlekła
    "diabetes",                 # cukrzyca
    "heart_disease",            # choroba serca
    "immunocompromised"         # obniżona odporność
]


def validate_input(data):
    if "age" not in data:
        return "Brak wymaganego pola: age"

    if not isinstance(data["age"], int) or data["age"] < 0:
        return "Pole age musi być liczbą całkowitą >= 0"

    if "temperature" in data:
        if not isinstance(data["temperature"], (int, float)):
            return "Pole temperature musi być liczbą"
        if data["temperature"] < 30 or data["temperature"] > 45:
            return "Pole temperature musi być w zakresie 30-45"

    allowed_fields = ALLOWED_SYMPTOMS + ["age", "temperature"]

    for field in data:
        if field not in allowed_fields:
            return f"Nieznane pole: {field}"

    for symptom in ALLOWED_SYMPTOMS:
        if symptom in data and data[symptom] not in [0, 1]:
            return f"Pole {symptom} musi mieć wartość 0 albo 1"



    return None


@app.route("/info", methods=["GET"])
def info():
    return jsonify({
        "project": "Teleporada wstępna - triażowanie objawów",
        "scale": "ESI 1-5",
        "method": "rule-based triage engine",
        "input": "JSON with age and binary symptoms 0/1",
        "output": ["esi", "label", "recommendation", "probability", "score"]
    })



@app.route("/symptoms", methods=["GET"])
def symptoms():
    return jsonify({
        "symptoms": ALLOWED_SYMPTOMS
    })

@app.route("/")
def home():
    return jsonify({
        "message": "Teletriage backend is running"
    })


@app.route("/triage", methods=["POST"])
def triage():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Brak danych JSON"
        }), 400

    error = validate_input(data)

    if error:
        return jsonify({
            "error": error
        }), 400

    result = calculate_triage(data)
    return jsonify(result)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok"
    })


if __name__ == "__main__":
    app.run(debug=True)