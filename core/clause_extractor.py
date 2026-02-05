import re

def extract_clauses(text):
    clauses = re.split(r'\n\d+\.|\n[A-Z][A-Z ]+:', text)
    return [c.strip() for c in clauses if len(c.strip()) > 40]
