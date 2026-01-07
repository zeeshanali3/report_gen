def detect_complexity(msg, files_changed):
    if files_changed > 15 or "release" in msg.lower():
        return "High"
    if files_changed > 5:
        return "Medium"
    return "Low"
