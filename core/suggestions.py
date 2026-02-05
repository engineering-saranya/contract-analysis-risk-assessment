def suggest_alternative(clause):
    if "penalty" in clause.lower():
        return "Consider capping penalties to a reasonable monetary limit."
    if "unilateral termination" in clause.lower():
        return "Request mutual termination rights with notice."
    return "No major renegotiation required."
