import os
import typer
from datetime import datetime, timedelta

from collectors.git_collector import get_commits
from analyzers.classifier import classify
from analyzers.message_score import score_message
from metrics.overview import build_overview
from metrics.developer import per_developer
from reports.markdown_builder import build_markdown
from reports.pdf_generator import markdown_to_pdf
from emailer.send_email import send_report

app = typer.Typer()

@app.command()
def generate():
    # -------- ENV INPUTS --------
    days = int(os.getenv("DAYS", "7"))
    repo_paths = os.getenv("REPOS")

    if not repo_paths:
        raise Exception("❌ REPOS env variable is required")

    repos = repo_paths.split(",")

    # -------- DATE RANGE --------
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    start = start_date.strftime("%Y-%m-%d")
    end = end_date.strftime("%Y-%m-%d")

    all_commits = []

    # -------- COLLECT COMMITS --------
    for repo in repos:
        commits = get_commits(repo, start, end)
        for c in commits:
            c["repo"] = os.path.basename(repo)
            c["type"] = classify(c["message"])
            c["msg_score"] = score_message(c["message"])
        all_commits.extend(commits)

    # -------- METRICS --------
    overview = build_overview(all_commits)
    developers = per_developer(all_commits)

    # -------- REPORT --------
    md_path, html_path, pdf_path = build_markdown(
        start, end, overview, developers
    )

    markdown_to_pdf(html_path, pdf_path)

    # -------- EMAIL --------
    send_report(pdf_path)

    print("✅ Report generated and emailed successfully")

if __name__ == "__main__":
    app()
