from langdetect import detect

def detect_language(text):
    try:
        return detect(text)
    except:
        return "en"

def normalize_text(text, lang):
    if lang == "hi":
        # placeholder: Hindi→English normalization
        return text
    return text
