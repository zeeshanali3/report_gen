def score_message(msg):
    score = 0
    if ":" in msg:
        score += 3
    if len(msg.split()) >= 6:
        score += 3
    if msg.lower().startswith(("feat", "fix", "docs", "infra")):
        score += 2
    if "update" not in msg.lower():
        score += 2
    return min(score, 10)
