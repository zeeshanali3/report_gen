def classify(msg):
    msg = msg.lower()
    if msg.startswith("feat"):
        return "Feature"
    if msg.startswith("fix"):
        return "Bug"
    if msg.startswith(("infra", "ci", "docker")):
        return "Infrastructure"
    return "Administrative"
