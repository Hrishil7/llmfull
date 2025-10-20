import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from app.core.config import settings

def send_draft_email(to_email: str, subject: str, content: str):
    message = Mail(
        from_email=settings.SENDER_EMAIL,
        to_emails=to_email,
        subject=subject,
        html_content=content)
    try:
        sendgrid_client = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sendgrid_client.send(message)
        return response
    except Exception as e:
        print(e)
        return None
