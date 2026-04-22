from datetime import datetime
import re

# -------------------------------
# Format Date
# -------------------------------
def format_date(timestamp):
    """
    Convert DB timestamp → readable format
    Example: 2026-03-25 14:30:00 → Mar 25, 2026
    """
    if not timestamp:
        return ""

    try:
        dt = datetime.strptime(str(timestamp), "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%b %d, %Y")
    except Exception:
        return str(timestamp)


# -------------------------------
# Clean Text
# -------------------------------
def clean_text(text):
    """
    Basic text cleaning:
    - lowercase
    - remove special characters
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    return text.strip()


# -------------------------------
# Truncate Text (for previews)
# -------------------------------
def truncate_text(text, length=100):
    """
    Shorten long text for display
    """
    if not text:
        return ""

    if len(text) <= length:
        return text

    return text[:length] + "..."


# -------------------------------
# Extract Date Only
# -------------------------------
def extract_date(timestamp):
    """
    Get only YYYY-MM-DD from timestamp
    """
    if not timestamp:
        return ""

    return str(timestamp).split(" ")[0]