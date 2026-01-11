import re
from dataclasses import asdict

from celery import group, shared_task
from django.conf import settings
from django.core.mail import send_mail

from movies.infrastructure.email import get_email_builder
from movies.infrastructure.queries import get_users_daily_stats


def _html_to_plain_text(html: str) -> str:
    text = re.sub(r'<style[^>]*>.*?</style>', '', html, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


@shared_task
def send_email(builder_name: str, **kwargs) -> str:
    builder = get_email_builder(builder_name)
    email = builder.build(**kwargs)

    plain_text = _html_to_plain_text(email.body) if email.is_html else email.body

    send_mail(
        subject=email.subject,
        message=plain_text,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email.recipient],
        html_message=email.body if email.is_html else None,
        fail_silently=False,
    )

    return f"Email '{builder_name}' sent to {email.recipient}"


@shared_task
def send_daily_stats_to_all_users() -> int:
    users_stats = get_users_daily_stats()

    if users_stats:
        job = group(send_email.s("daily_stats", **asdict(stats)) for stats in users_stats)
        job.apply_async()

    return len(users_stats)
