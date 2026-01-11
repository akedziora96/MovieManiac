from django.db import models
from django.db.models import Avg, Exists, OuterRef


class MovieQuerySet(models.QuerySet):

    def by_user_id(self, user_id):
        return self.filter(users__id=user_id)

    def with_is_liked_by_current_user(self, user_id):
        liked_movies = self.model.objects.filter(
            pk=OuterRef('pk'),
            liked_by__id=user_id
        )
        return self.annotate(
            is_liked_by_current_user=Exists(liked_movies)
        )

    def with_average_rating(self):
        return self.annotate(average_rating=Avg('reviews__rating'))