from app.rules import extract_risk_flags, forced_urgent


def test_forced_urgent_keywords_trigger():
    assert forced_urgent("There is a gas leak in the kitchen")
    assert forced_urgent("The unit is on fire")
    assert forced_urgent("Bathroom flood is getting worse")


def test_extract_risk_flags_detects_and_deduplicates():
    flags = extract_risk_flags("Flood with smoke and possible mold, lots of water")
    assert flags == ["fire_hazard", "health_hazard", "water_damage"]
