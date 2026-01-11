from typing import Type

from movies.infrastructure.email.builders import (
    ActivityThankYouEmailBuilder,
    DailyStatsEmailBuilder,
    EmailBuilder,
)

EMAIL_BUILDERS: dict[str, Type[EmailBuilder]] = {
    "activity_thank_you": ActivityThankYouEmailBuilder,
    "daily_stats": DailyStatsEmailBuilder,
}


def get_email_builder(name: str) -> EmailBuilder:
    builder_class = EMAIL_BUILDERS.get(name)
    if not builder_class:
        raise ValueError(f"Unknown email builder: {name}")
    return builder_class()
