def calculate_triage(data):
    age = data.get("age", 0)
    temperature = data.get("temperature", None)

    # Objawy ekstremalnie krytyczne
    extremely_critical_symptoms = [
        "symptom_unconscious",
        "symptom_cyanosis",
        "symptom_seizure"
    ]

    if any(data.get(symptom, 0) == 1 for symptom in extremely_critical_symptoms):
        return {
            "esi": 1,
            "label": "krytyczny",
            "recommendation": "Natychmiastowy SOR / resuscytacja",
            "probability": 99,
            "score": 15,
            "disclaimer": "System ma charakter wspomagajacy i nie zastepuje konsultacji medycznej."
        }


    # Objawy krytyczne
    critical_symptoms = [
        "symptom_chest_pain",
        "symptom_sob",
        "symptom_bleeding",
        "symptom_confusion",
        "symptom_stroke_symptoms",
        "symptom_fainting"
    ]

    # Jeśli występuje objaw krytyczny, pacjent trafia do wysokiego priorytetu
    if any(data.get(symptom, 0) == 1 for symptom in critical_symptoms):
        return {
            "esi": 2,
            "label": "wysoki",
            "recommendation": "SOR",
            "probability": 95,
            "score": 10,
            "disclaimer": "System ma charakter wspomagajacy i nie zastepuje konsultacji medycznej."
        }

    score = 0

    # Punkty za wiek
    if age >= 65:
        score += 2
    elif age >= 50:
        score += 1

    # Punkty za wysoką temperaturę
    if temperature is not None:
        if temperature >= 39:
            score += 2
        elif temperature >= 38:
            score += 1

    # Czynniki zwiększające ryzyko zdrowotne
    if data.get("pregnant", 0) == 1:
        score += 2

    if data.get("chronic_disease", 0) == 1:
        score += 1

    if data.get("diabetes", 0) == 1:
        score += 1

    if data.get("heart_disease", 0) == 1:
        score += 2

    if data.get("immunocompromised", 0) == 1:
        score += 2

    # Punktacja za objawy niekrytyczne
    symptom_weights = {
        "symptom_fever": 2,
        "symptom_cough": 1,
        "symptom_headache": 1,
        "symptom_vomiting": 2,
        "symptom_abdominal_pain": 2,
        "symptom_dizziness": 1,
        "symptom_diarrhea": 1,
        "symptom_fatigue": 1,
        "symptom_back_pain": 1,
        "symptom_sore_throat": 1,
        "symptom_dehydration": 2,
        "symptom_palpitations": 2,
        "symptom_high_bp": 2,
        "symptom_low_bp": 2
    }

    for symptom, weight in symptom_weights.items():
        if data.get(symptom, 0) == 1:
            score += weight

    # Klasyfikacja końcowa ESI na podstawie liczby punktów
    if score >= 6:
        esi = 3
        label = "sredni"
        recommendation = "konsultacja lekarska pilna"
        probability = 85
    elif score >= 3:
        esi = 4
        label = "sredni"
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
        "score": score,
        "disclaimer": "System ma charakter wspomagajacy i nie zastepuje konsultacji medycznej."
    }