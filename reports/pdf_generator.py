from weasyprint import HTML

def markdown_to_pdf(html_path, pdf_path):
    HTML(html_path).write_pdf(pdf_path)
