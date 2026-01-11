from django.conf import settings
from django.db import models

from movies.queryset import MovieQuerySet
from shared.utils import generate_uuid7


class MovieDB(models.Model):
    id = models.UUIDField(primary_key=True, default=generate_uuid7, editable=False)
    slug = models.SlugField(max_length=80, unique=True, allow_unicode=True)
    tmdb_id = models.IntegerField(unique=True, db_index=True)
    title = models.CharField(max_length=255)
    year = models.CharField(max_length=10, blank=True, default="")
    overview = models.TextField(blank=True, default="")
    director = models.CharField(max_length=255, blank=True, null=True, default=None)
    poster_url = models.URLField(max_length=500, null=True, default=None)
    vote_average = models.FloatField(null=True, default=None)
    runtime = models.IntegerField(null=True, default=None)
    genres = models.JSONField(default=list, blank=True)
    tagline = models.CharField(max_length=500, blank=True, default="")
    release_date = models.DateField(null=True, default=None)
    original_language = models.CharField(max_length=10, blank=True, default="")
    cast = models.JSONField(default=list, blank=True)
    budget = models.BigIntegerField(null=True, default=None)
    revenue = models.BigIntegerField(null=True, default=None)

    users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='movies',
    )
    liked_by = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_movies')

    created_at = models.DateTimeField(auto_now_add=True)

    objects = MovieQuerySet.as_manager()

    def __str__(self):
        return self.title


class ReviewDB(models.Model):
    id = models.UUIDField(primary_key=True, default=generate_uuid7, editable=False)
    movie = models.ForeignKey('MovieDB', on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField()
    text = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['movie', 'user']