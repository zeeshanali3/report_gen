from jinja2 import Environment, FileSystemLoader
import markdown
import os

def build_markdown(start, end, overview, developers):
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("report.md.j2")

    md_content = template.render(
        start=start,
        end=end,
        overview=overview,
        developers=developers
    )

    os.makedirs("output/reports", exist_ok=True)

    md_path = f"output/reports/report-{start}-to-{end}.md"
    html_path = md_path.replace(".md", ".html")
    pdf_path = md_path.replace(".md", ".pdf")

    with open(md_path, "w") as f:
        f.write(md_content)

    with open(html_path, "w") as f:
        f.write(markdown.markdown(md_content))

    return md_path, html_path, pdf_path
