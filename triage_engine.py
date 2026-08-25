def calculate_triage(data):
    age = data.get("age", 0)

    # Objawy krytyczne
    critical_symptoms = [
        "symptom_chest_pain",
        "symptom_sob",
        "symptom_unconscious"
    ]

    # Jeśli występuje objaw krytyczny, pacjent trafia do wysokiego priorytetu
    if any(data.get(symptom, 0) == 1 for symptom in critical_symptoms):
        return {
            "esi": 2,
            "label": "wysoki",
            "recommendation": "SOR",
            "probability": 95,
            "score": 10
        }

    score = 0

    # Punkty za wiek
    if age >= 65:
        score += 2
    elif age >= 50:
        score += 1

    # Punkty za objawy
    symptom_weights = {
        "symptom_fever": 2,
        "symptom_cough": 1,
        "symptom_headache": 1,
        "symptom_vomiting": 2,
        "symptom_abdominal_pain": 2,
        "symptom_dizziness": 1
    }

    for symptom, weight in symptom_weights.items():
        if data.get(symptom, 0) == 1:
            score += weight

    # Klasyfikacja ESI na podstawie punktów
    if score >= 6:
        esi = 3
        label = "średni"
        recommendation = "konsultacja lekarska pilna"
        probability = 85
    elif score >= 3:
        esi = 4
        label = "średni"
        recommendation = "konsultacja lekarska"
        probability = 75
    else:
        esi = 5
        label = "niski"
        recommendation = "opieka domowa"
        probability = 65

    return {
        "esi": esi,
        "label": label,
        "recommendation": recommendation,
        "probability": probability,
        "score": score
    }
