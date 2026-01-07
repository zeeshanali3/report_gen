import os
import subprocess
from urllib.parse import urlparse

BASE_DIR = "/var/lib/git-report/repos"

def repo_name_from_url(url: str) -> str:
    name = os.path.basename(urlparse(url).path)
    return name.replace(".git", "")

def ensure_repo(repo_input: str) -> str:
    """
    Accepts:
      - GitHub URL
      - Local path

    Returns:
      - Local repo path (always)
    """
    # ---- LOCAL PATH ----
    if os.path.exists(repo_input):
        _git_pull(repo_input)
        return repo_input

    # ---- GIT URL ----
    if repo_input.startswith(("http://", "https://", "git@")):
        repo_name = repo_name_from_url(repo_input)
        local_path = os.path.join(BASE_DIR, repo_name)

        if not os.path.exists(local_path):
            print(f"📥 Cloning {repo_input}")
            subprocess.run(
                ["git", "clone", repo_input, local_path],
                check=True
            )
        else:
            print(f"🔄 Pulling latest for {repo_name}")
            _git_pull(local_path)

        return local_path

    raise ValueError(f"Invalid repo input: {repo_input}")

def _git_pull(path: str):
    subprocess.run(
        ["git", "pull", "--quiet"],
        cwd=path,
        check=True
    )
