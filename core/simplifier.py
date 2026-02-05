def simplify_clause(clause):
    return (
        "This clause means that: "
        + clause.replace("shall", "must")
        .replace("hereby", "")
        .strip()
    )
