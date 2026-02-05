def detect_obligation_type(clause):
    clause = clause.lower()

    if "shall" in clause or "must" in clause:
        return "Obligation"
    if "may" in clause:
        return "Right"
    if "shall not" in clause or "prohibited" in clause:
        return "Prohibition"
    return "Neutral"
