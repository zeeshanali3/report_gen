import subprocess
from datetime import datetime

def get_commits(repo_path, start, end):
    cmd = [
        "git", "log",
        f"--since={start}",
        f"--until={end}",
        "--pretty=format:%H|%an|%ae|%ad|%s",
        "--date=iso"
    ]
    output = subprocess.check_output(cmd, cwd=repo_path).decode()
    commits = []

    for line in output.splitlines():
        h, author, email, date, msg = line.split("|", 4)
        commits.append({
            "hash": h,
            "author": author,
            "email": email,
            "date": date,
            "message": msg
        })
    return commits
