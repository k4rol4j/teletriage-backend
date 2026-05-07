from triage_engine import calculate_triage


def test_critical_symptom():
    data = {
        "age": 50,
        "symptom_chest_pain": 1
    }

    result = calculate_triage(data)

    assert result["esi"] == 2
    assert result["recommendation"] == "SOR"


def test_low_priority():
    data = {
        "age": 25
    }

    result = calculate_triage(data)

    assert result["esi"] == 5