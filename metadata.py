def get_word_count(text):
    return len(text.split())

def get_reading_time(text):
    words = len(text.split())
    return max(1, round(words / 200))