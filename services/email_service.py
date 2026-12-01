"""Deliver password reset links through an authenticated TLS SMTP server."""

import os
import smtplib
import ssl
from email.message import EmailMessage
from urllib.parse import urlencode, urlsplit


def reset_email_configured():
    required = ("APP_URL", "SMTP_HOST", "SMTP_USERNAME", "SMTP_PASSWORD", "SMTP_FROM")
    if not all(os.getenv(name) for name in required):
        return False

    try:
        base_url = urlsplit(os.environ["APP_URL"])
        port = int(os.getenv("SMTP_PORT", "587"))
        return (
            bool(base_url.hostname)
            and not (base_url.username or base_url.password or base_url.query or base_url.fragment)
            and (base_url.scheme == "https" or (
                base_url.scheme == "http"
                and base_url.hostname in {"localhost", "127.0.0.1", "::1"}
            ))
            and 1 <= port <= 65535
        )
    except ValueError:
        return False


def send_reset_link_email(email, token):
    query = urlencode({"token": token, "email": email})
    reset_url = f"{os.environ['APP_URL'].rstrip('/')}/reset-password?{query}"

    message = EmailMessage()
    message["From"] = os.environ["SMTP_FROM"]
    message["To"] = email
    message["Subject"] = "InterviewBuddy password reset"
    message.set_content(
        f"Use this link to reset your InterviewBuddy password:\n\n{reset_url}\n\n"
        "The link expires in 10 minutes. If you did not request a reset, ignore this email."
    )

    with smtplib.SMTP(
        os.environ["SMTP_HOST"], int(os.getenv("SMTP_PORT", "587")), timeout=10
    ) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(os.environ["SMTP_USERNAME"], os.environ["SMTP_PASSWORD"])
        smtp.send_message(message)
