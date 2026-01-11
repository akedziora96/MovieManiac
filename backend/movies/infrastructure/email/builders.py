from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

from django.conf import settings


TEMPLATES_DIR = Path(__file__).parent / "templates"


@dataclass
class Email:
    subject: str
    body: str
    recipient: str
    is_html: bool = False


class EmailBuilder(ABC):
    @abstractmethod
    def build(self, **kwargs) -> Email: ...


class ActivityThankYouEmailBuilder(EmailBuilder):
    def build(self, user_email: str, user_name: str, **kwargs) -> Email:
        template = (TEMPLATES_DIR / "activity_thank_you.html").read_text()
        site_url = getattr(settings, "SITE_URL", "http://localhost:3000")
        body = template.replace("{{user_name}}", user_name).replace("{{site_url}}", site_url)
        return Email(
            subject="Dziękujemy za aktywność w MovieManiac!",
            body=body,
            recipient=user_email,
            is_html=True,
        )


class DailyStatsEmailBuilder(EmailBuilder):
    ADDED_TODAY_HTML = '<div style="font-size: 12px; color: #10B981; margin-top: 8px;">+{count} dzisiaj</div>'

    def build(
        self,
        user_email: str,
        user_name: str,
        total_movies: int,
        movies_added_today: int,
        total_reviews: int,
        reviews_added_today: int,
        liked_movies: int,
        average_rating: float | None,
        **kwargs,
    ) -> Email:
        template = (TEMPLATES_DIR / "daily_stats.html").read_text()

        movies_section = self.ADDED_TODAY_HTML.format(count=movies_added_today) if movies_added_today else ""
        reviews_section = self.ADDED_TODAY_HTML.format(count=reviews_added_today) if reviews_added_today else ""

        body = (
            template
            .replace("{{user_name}}", user_name)
            .replace("{{total_movies}}", str(total_movies))
            .replace("{{movies_added_today_section}}", movies_section)
            .replace("{{total_reviews}}", str(total_reviews))
            .replace("{{reviews_added_today_section}}", reviews_section)
            .replace("{{liked_movies}}", str(liked_movies))
            .replace("{{average_rating}}", str(average_rating) if average_rating else "-")
        )
        return Email(
            subject="Twoje dzienne podsumowanie - MovieManiac",
            body=body,
            recipient=user_email,
            is_html=True,
        )
