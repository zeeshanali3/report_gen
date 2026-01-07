import os
import typer
from datetime import datetime, timedelta
from rich import print

from collectors.git_collector import get_commits
from collectors.repo_manager import ensure_repo

from analyzers.classifier import classify
from analyzers.message_score import score_message

from metrics.overview import build_overview
from metrics.developer import per_developer

from reports.markdown_builder import build_markdown
from reports.pdf_generator import markdown_to_pdf

from emailer.send_email import send_report


app = typer.Typer(add_completion=False)


@app.callback(invoke_without_command=True)
def main():
    """
    Engineering Activity Report Generator
    ------------------------------------
    Inputs:
      - DAYS   : number of days to analyze (default: 7)
      - REPOS  : comma-separated GitHub URLs or local repo paths
    """

    # ------------------------------------------------------------------
    # 1. READ ENV VARIABLES
    # ------------------------------------------------------------------
    days = int(os.getenv("DAYS", "7"))
    repos_env = os.getenv("REPOS")

    if not repos_env:
        print("[red]❌ REPOS environment variable is required[/red]")
        raise typer.Exit(code=1)

    repo_inputs = [r.strip() for r in repos_env.split(",") if r.strip()]

    # ------------------------------------------------------------------
    # 2. CALCULATE DATE RANGE
    # ------------------------------------------------------------------
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    start = start_date.strftime("%Y-%m-%d")
    end = end_date.strftime("%Y-%m-%d")

    print(f"📅 Reporting period: [bold]{start} → {end}[/bold]")
    print(f"📦 Repositories: {len(repo_inputs)}")

    # ------------------------------------------------------------------
    # 3. COLLECT COMMITS (AUTO CLONE / PULL)
    # ------------------------------------------------------------------
    all_commits = []

    for repo_input in repo_inputs:
        print(f"\n🔍 Processing repo: [cyan]{repo_input}[/cyan]")

        try:
            local_repo = ensure_repo(repo_input)
        except Exception as e:
            print(f"[red]❌ Failed to prepare repo: {e}[/red]")
            continue

        repo_name = os.path.basename(local_repo)

        try:
            commits = get_commits(local_repo, start, end)
        except Exception as e:
            print(f"[red]❌ Git log failed for {repo_name}: {e}[/red]")
            continue

        print(f"   ↳ {len(commits)} commits found")

        for c in commits:
            c["repo"] = repo_name
            c["type"] = classify(c["message"])
            c["msg_score"] = score_message(c["message"])

        all_commits.extend(commits)

    if not all_commits:
        print("[yellow]⚠️ No commits found for given period[/yellow]")
        raise typer.Exit(code=0)

    # ------------------------------------------------------------------
    # 4. METRICS & AGGREGATION
    # ------------------------------------------------------------------
    overview = build_overview(all_commits)
    developers = per_developer(all_commits)

    print("\n📊 Overview")
    print(f"   Total commits: {overview['total_commits']}")
    print(f"   Features: {overview['features']} | "
          f"Bugs: {overview['bugs']} | "
          f"Infra: {overview['infra']} | "
          f"Admin: {overview['admin']}")

    # ------------------------------------------------------------------
    # 5. BUILD REPORT
    # ------------------------------------------------------------------
    print("\n📝 Generating report...")

    md_path, html_path, pdf_path = build_markdown(
        start=start,
        end=end,
        overview=overview,
        developers=developers
    )

    markdown_to_pdf(html_path, pdf_path)

    print(f"📄 PDF created: [green]{pdf_path}[/green]")

    # ------------------------------------------------------------------
    # 6. EMAIL REPORT
    # ------------------------------------------------------------------
    try:
        send_report(pdf_path)
        print("📧 Report emailed successfully")
    except Exception as e:
        print(f"[yellow]⚠️ Email failed: {e}[/yellow]")

    print("\n✅ Report generation completed successfully")


if __name__ == "__main__":
    app()
