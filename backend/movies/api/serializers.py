from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers
from movies.models import MovieDB, ReviewDB


class ReviewSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = ReviewDB
        fields = ['id', 'user_id', 'user_email', 'rating', 'text', 'created_at']
        read_only_fields = fields


class CreateReviewSerializer(serializers.Serializer):
    rating = serializers.IntegerField(required=True, min_value=1, max_value=10)
    text = serializers.CharField(required=False, allow_blank=True, max_length=5000, default="")


class MovieListSerializer(serializers.ModelSerializer):
    likes_count = serializers.SerializerMethodField()
    is_liked_by_current_user = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = MovieDB
        fields = [
            'id',
            'slug',
            'tmdb_id',
            'title',
            'year',
            'overview',
            'director',
            'poster_url',
            'vote_average',
            'likes_count',
            'is_liked_by_current_user',
            'average_rating',
            'runtime',
            'genres',
            'tagline',
            'release_date',
            'original_language',
            'cast',
            'budget',
            'revenue',
        ]
        read_only_fields = [
            'id', 'slug', 'likes_count', 'is_liked_by_current_user', 'average_rating'
        ]

    @extend_schema_field(serializers.IntegerField())
    def get_likes_count(self, obj):
        return obj.liked_by.count()

    @extend_schema_field(serializers.BooleanField())
    def get_is_liked_by_current_user(self, obj):
        return obj.is_liked_by_current_user

    @extend_schema_field(serializers.FloatField(allow_null=True))
    def get_average_rating(self, obj):
        return round(obj.average_rating, 1) if obj.average_rating else None


class MovieDetailSerializer(MovieListSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    user_has_reviewed = serializers.SerializerMethodField()

    class Meta(MovieListSerializer.Meta):
        fields = MovieListSerializer.Meta.fields + ['reviews', 'user_has_reviewed']
        read_only_fields = MovieListSerializer.Meta.read_only_fields + ['reviews', 'user_has_reviewed']

    @extend_schema_field(serializers.BooleanField())
    def get_user_has_reviewed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.reviews.filter(user_id=request.user.id).exists()
        return False


class ImportByDirectorRequestSerializer(serializers.Serializer):
    director = serializers.CharField(max_length=255, required=True)


class ImportMoviesResponseSerializer(serializers.Serializer):
    status = serializers.CharField()
    message = serializers.CharField()
    data = serializers.DictField(child=serializers.IntegerField())