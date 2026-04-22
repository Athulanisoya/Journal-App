from collections import Counter
from utils.helper import clean_text

# -------------------------------
# Mood Count Analysis
# -------------------------------
def mood_count(entries):
    """
    Count how many times each mood appears
    """
    moods = [entry.mood for entry in entries if entry.mood]
    return Counter(moods)


# -------------------------------
# Keyword Frequency Analysis
# -------------------------------
def keyword_analysis(entries, top_n=10):
    """
    Find most common words across all entries
    """
    words = []

    for entry in entries:
        cleaned = clean_text(entry.content)
        words.extend(cleaned.split())

    # Remove very common words (basic stopwords)
    stopwords = {
        "the", "is", "and", "to", "i", "a", "it", "of",
        "in", "that", "was", "for", "on", "with", "as",
        "my", "this", "at", "be"
    }

    filtered_words = [word for word in words if word not in stopwords]

    return Counter(filtered_words).most_common(top_n)


# -------------------------------
# Mood Trend Over Time (simple)
# -------------------------------
def mood_trend(entries):
    """
    Returns mood counts per day (basic trend)
    """
    trend = {}

    for entry in entries:
        date = str(entry.created_at).split(" ")[0]  # YYYY-MM-DD

        if date not in trend:
            trend[date] = []

        trend[date].append(entry.mood)

    # Convert to counts per day
    trend_summary = {}

    for date, moods in trend.items():
        trend_summary[date] = dict(Counter(moods))

    return trend_summary