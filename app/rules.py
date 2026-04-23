from typing import List


URGENT_KEYWORDS = ("gas leak", "fire", "flood")


def extract_risk_flags(message: str) -> List[str]:
    text = message.lower()
    flags: List[str] = []

    if "gas leak" in text:
        flags.append("gas_leak")
    if "flood" in text or "water" in text:
        flags.append("water_damage")
    if "fire" in text or "smoke" in text:
        flags.append("fire_hazard")
    if "mold" in text:
        flags.append("health_hazard")

    return sorted(set(flags))


def forced_urgent(message: str) -> bool:
    text = message.lower()
    return any(keyword in text for keyword in URGENT_KEYWORDS)
