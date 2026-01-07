from collections import defaultdict

def per_developer(commits):
    devs = defaultdict(list)
    for c in commits:
        devs[c["author"]].append(c)

    report = {}
    for dev, items in devs.items():
        report[dev] = {
            "commits": len(items),
            "avg_msg_score": sum(i["msg_score"] for i in items) // len(items),
            "features": sum(i["type"] == "Feature" for i in items),
            "repos": list(set(i["repo"] for i in items))
        }
    return report
