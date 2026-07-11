def detect_topic(text):
    text = text.lower()

    if "ai" in text or "technology" in text:
        return "Technology"
    elif "match" in text or "player" in text:
        return "Sports"
    elif "market" in text or "business" in text:
        return "Business"
    elif "government" in text or "election" in text:
        return "Politics"
    elif "research" in text or "science" in text:
        return "Science"
    else:
        return "General"