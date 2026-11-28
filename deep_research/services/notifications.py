from email.message import EmailMessage
import smtplib

import requests

from deep_research.config import ConfigurationError, Settings


def send_email(
    settings: Settings,
    subject: str,
    text_body: str,
    html_body: str,
) -> None:
    email_address = settings.email_address
    smtp_server = settings.email_smtp_server
    app_password = settings.email_app_password
    if not email_address or not smtp_server or not app_password:
        missing = [
            name
            for name, value in (
                ("EMAIL_ADDRESS", email_address),
                ("EMAIL_SMTP_SERVER", smtp_server),
                ("EMAIL_APP_PASSWORD", app_password),
            )
            if not value
        ]
        raise ConfigurationError(
            f"Email delivery is enabled but these settings are missing: {', '.join(missing)}."
        )

    message = EmailMessage()
    message["From"] = email_address
    message["To"] = 'saurabhsingh.sofmen@gmail.com'
    message["Subject"] = subject
    message.set_content(text_body)
    message.add_alternative(html_body, subtype="html")

    with smtplib.SMTP(smtp_server, 587, timeout=15) as server:
        server.starttls()
        server.login(email_address, app_password)
        server.send_message(message)


def send_push(settings: Settings, message: str) -> None:
    if not settings.pushover_user or not settings.pushover_token:
        raise ConfigurationError(
            "Push delivery is enabled but PUSHOVER_USER and PUSHOVER_TOKEN are required."
        )

    response = requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "user": settings.pushover_user,
            "token": settings.pushover_token,
            "message": message,
        },
        timeout=15,
    )
    response.raise_for_status()
