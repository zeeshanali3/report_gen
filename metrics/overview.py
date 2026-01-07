def build_overview(commits):
    return {
        "total_commits": len(commits),
        "features": sum(c["type"] == "Feature" for c in commits),
        "bugs": sum(c["type"] == "Bug" for c in commits),
        "infra": sum(c["type"] == "Infrastructure" for c in commits),
        "admin": sum(c["type"] == "Administrative" for c in commits)
    }
