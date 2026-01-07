import smtplib
from email.message import EmailMessage

def send_report(config, pdf_path):
    msg = EmailMessage()
    msg["Subject"] = "Weekly Engineering Report"
    msg["From"] = config["sender"]
    msg["To"] = ", ".join(config["recipients"])

    with open(pdf_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename="engineering-report.pdf"
        )

    with smtplib.SMTP(config["smtp_server"], config["smtp_port"]) as s:
        s.starttls()
        s.login(config["sender"], config["password"])
        s.send_message(msg)
