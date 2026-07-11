def detect_topic(text):
    text = text.lower()

    if "ai" in text or "technology" in text or "software" in text:
        return "Technology"
    elif "election" in text or "government" in text or "minister" in text:
        return "Politics"
    elif "match" in text or "player" in text or "team" in text:
        return "Sports"
    elif "market" in text or "company" in text or "business" in text:
        return "Business"
    elif "research" in text or "space" in text or "science" in text:
        return "Science"
    else:
        return "General"