RISK_KEYWORDS = {
    "High": ["penalty", "indemnify", "unilateral", "non-compete"],
    "Medium": ["termination", "arbitration", "lock-in"],
}

def assess_clause_risk(clause):
    clause_lower = clause.lower()
    for level, keywords in RISK_KEYWORDS.items():
        if any(k in clause_lower for k in keywords):
            return level
    return "Low"

def overall_risk(clauses):
    scores = [assess_clause_risk(c) for c in clauses]
    if "High" in scores:
        return "High"
    if "Medium" in scores:
        return "Medium"
    return "Low"


# Numeric document risk scoring
SCORE_MAP = {"High": 3, "Medium": 2, "Low": 1}

def document_risk_score(clauses):
    """Return document risk score as integer percent 0-100.

    Mapping: Low=0%, Medium=50%, High=100% based on average clause score.
    """
    if not clauses:
        return 0
    numeric_scores = [SCORE_MAP.get(assess_clause_risk(c), 1) for c in clauses]
    avg = sum(numeric_scores) / len(numeric_scores)
    # normalize: 1->0, 2->50, 3->100
    percent = int(round(((avg - 1) / 2) * 100))
    return percent
