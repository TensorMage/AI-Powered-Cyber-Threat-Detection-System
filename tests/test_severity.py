
from src.severity import calculate_severity

test_cases = [
    ("BENIGN", 0.98),
    ("PortScan", 0.95),
    ("BruteForce", 0.85),
    ("DoS", 0.90),
    ("DDoS", 0.95),
    ("Infiltration", 0.90),
    ("Bot", 0.34)
]

for attack, confidence in test_cases:
    result = calculate_severity(attack, confidence)

    print(f"\nAttack: {result['attack_type']}")
    print(f"Impact Score: {result['impact_score']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Severity Score: {result['severity_score']}")
    print(f"Severity Level: {result['severity']}")
