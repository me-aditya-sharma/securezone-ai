"""
Owner: Jashan.
Rule-based transaction "shape" score — amount, recipient familiarity, time of day.
Hackathon-scope: explicit rules. Production: swap for an ML model behind the
same function signature.
"""
from datetime import datetime


def transaction_behavior_score(
    amount: float,
    avg_historical_amount: float | None,
    recipient_transaction_count: int,
    timestamp: datetime | None = None,
) -> tuple[float, list[str]]:
    reasons: list[str] = []
    score = 1.0

    # Amount deviation
    if avg_historical_amount and avg_historical_amount > 0:
        ratio = amount / avg_historical_amount
        if ratio > 3:
            score -= 0.4
            reasons.append("unusual amount (much higher than usual)")
        elif ratio > 1.5:
            score -= 0.15
            reasons.append("amount higher than usual")
    else:
        # No history at all — treat as moderate risk, not automatic failure
        score -= 0.2
        reasons.append("no transaction history for this user yet")

    # Recipient familiarity
    if recipient_transaction_count == 0:
        score -= 0.3
        reasons.append("new recipient")
    elif recipient_transaction_count < 3:
        score -= 0.1
        reasons.append("recipient used only a few times before")

    # Time of day (very late / very early hours treated as mildly riskier)
    if timestamp is not None:
        hour = timestamp.hour
        if hour < 5 or hour >= 23:
            score -= 0.1
            reasons.append("unusual time of day")

    return round(max(0.0, min(1.0, score)), 3), reasons
