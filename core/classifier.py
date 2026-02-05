def classify_contract(text):
    text = text.lower()

    if "employment" in text or "employee" in text:
        return "Employment Agreement"
    if "vendor" in text or "supplier" in text:
        return "Vendor Contract"
    if "lease" in text or "rent" in text:
        return "Lease Agreement"
    if "partnership" in text:
        return "Partnership Deed"
    return "Service Contract"
