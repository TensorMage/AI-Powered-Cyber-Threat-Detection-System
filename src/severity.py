IMPACT_SCORES={
    'PortScan':4,
    "BruteForce":6,
    "Bot":7,
    "DoS":8,
    "WebAttack":8,
    "DDoS":9,
    "OtherRare":9,
    "Infiltration":10
}

def get_severity_level(score):
    if score<4:
        return "low"
    elif score<7:
        return "Medium"
    else:
        return "High"
def calculate_severity(attack_type,confidence):
    if not isinstance(attack_type,str):
        raise TypeError("Attack type must be a string")
    if not isinstance(confidence, (int, float)):
        raise TypeError("Confidence must be a number.")

    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")

    if attack_type == "BENIGN":
        return {
            "attack_type": "BENIGN",
            "impact_score": 0,
            "confidence": confidence,
            "severity_score": 0,
            "severity": "No Threat"
        }
    if attack_type not in IMPACT_SCORES:
        raise ValueError(f"Unknown attack type: {attack_type}")
    impact_score = IMPACT_SCORES[attack_type]
    severity_score = impact_score * confidence
    severity = get_severity_level(severity_score)
    return {
        "attack_type": attack_type,
        "impact_score": impact_score,
        "confidence": confidence,
        "severity_score": round(severity_score, 2),
        "severity": severity
    }