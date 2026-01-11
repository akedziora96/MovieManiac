import random
from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction

from users.models import CustomUser
from movies.models import MovieDB, ReviewDB
from movies.factories import get_import_movies_by_director_use_case


class Command(BaseCommand):
    help = "Seed database with test users, movies, likes, and comments"

    TEST_USERS = [
        {"email": "alice@example.com", "password": "Test1234!", "first_name": "Alice", "last_name": "Johnson"},
        {"email": "bob@example.com", "password": "Test1234!", "first_name": "Bob", "last_name": "Smith"},
        {"email": "charlie@example.com", "password": "Test1234!", "first_name": "Charlie", "last_name": "Brown"},
        {"email": "diana@example.com", "password": "Test1234!", "first_name": "Diana", "last_name": "Wilson"},
        {"email": "emma@example.com", "password": "Test1234!", "first_name": "Emma", "last_name": "Davis"},
        {"email": "frank@example.com", "password": "Test1234!", "first_name": "Frank", "last_name": "Miller"},
        {"email": "grace@example.com", "password": "Test1234!", "first_name": "Grace", "last_name": "Taylor"},
        {"email": "henry@example.com", "password": "Test1234!", "first_name": "Henry", "last_name": "Anderson"},
        {"email": "ivy@example.com", "password": "Test1234!", "first_name": "Ivy", "last_name": "Thomas"},
        {"email": "jack@example.com", "password": "Test1234!", "first_name": "Jack", "last_name": "Jackson"},
        {"email": "kate@example.com", "password": "Test1234!", "first_name": "Kate", "last_name": "White"},
        {"email": "leo@example.com", "password": "Test1234!", "first_name": "Leo", "last_name": "Harris"},
    ]

    TEST_CELERY_USER = {"email": "tester@example.com", "password": "Test1234!", "first_name": "Tester", "last_name": "Celery"}

    DIRECTORS = [
        "Christopher Nolan",
        "Denis Villeneuve",
        "Quentin Tarantino",
        "Steven Spielberg",
        "Martin Scorsese",
    ]

    SAMPLE_REVIEWS = [
        "Świetny film! Polecam każdemu.",
        "Nie mogłem się oderwać od ekranu.",
        "Klasyka, która nigdy się nie nudzi.",
        "Bardzo ciekawy świat przedstawiony.",
        "Oglądałem już trzeci raz i nadal zachwycający.",
        "Świetny film na wieczór.",
        "Klimat niesamowity, polecam!",
        "Wciągająca fabuła od pierwszej sceny.",
        "To jeden z moich ulubionych filmów.",
        "Rewelacyjna produkcja, godna uwagi.",
    ]

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear database before seeding",
        )

    def handle(self, *args, **options):
        clear_db = options.get("clear", False)

        if clear_db:
            self.stdout.write(self.style.WARNING("Clearing database..."))
            self._clear_database()

        self.stdout.write(self.style.SUCCESS("Starting database seeding..."))

        with transaction.atomic():
            users, celery_user = self._create_users()

            all_movies = self._import_movies_for_users(users)
            self._import_movies_for_users([celery_user])
            self._add_random_likes(users, all_movies)
            self._add_random_reviews(users, all_movies)

        self._print_summary(users, celery_user, all_movies)

    def _clear_database(self):
        ReviewDB.objects.all().delete()
        MovieDB.objects.all().delete()
        CustomUser.objects.all().delete()
        self.stdout.write(self.style.SUCCESS("Database cleared"))

    def _create_users(self):
        self.stdout.write("\nCreating users...")
        users = []

        for user_data in self.TEST_USERS:
            user = CustomUser.objects.create_user(
                email=user_data["email"],
                password=user_data["password"],
                first_name=user_data["first_name"],
                last_name=user_data["last_name"],
            )
            users.append(user)
            self.stdout.write(f"Created user: {user.email}")

        celery_user = CustomUser.objects.create_user(
            email=self.TEST_CELERY_USER["email"],
            password=self.TEST_CELERY_USER["password"],
            first_name=self.TEST_CELERY_USER["first_name"],
            last_name=self.TEST_CELERY_USER["last_name"],
        )
        self.stdout.write(f"Created Celery test user: {celery_user.email} (0 reviews)")

        return users, celery_user

    def _import_movies_for_users(self, users):
        self.stdout.write("\nImporting movies...")
        use_case = get_import_movies_by_director_use_case()
        all_movies = set()

        for user in users:
            num_directors = random.randint(1, 2)
            directors = random.sample(self.DIRECTORS, num_directors)

            for director in directors:
                try:
                    result = use_case.execute(director_name=director, user_id=user.id)
                    self.stdout.write(
                        f"{user.first_name}: imported {result.total_imported} movies by '{director}'"
                    )

                    user_movies = MovieDB.objects.filter(users=user)
                    all_movies.update(user_movies)

                except Exception as e:
                    self.stdout.write(
                        self.style.WARNING(f"Failed to import '{director}' for {user.email}: {e}")
                    )

        return list(all_movies)

    def _add_random_likes(self, users, movies):
        self.stdout.write("\nAdding random likes...")
        total_likes = 0

        for movie in movies:
            num_likes = random.randint(0, min(3, len(users)))
            likers = random.sample(users, num_likes)

            for user in likers:
                movie.liked_by.add(user)
                total_likes += 1

        self.stdout.write(f"Added {total_likes} likes")

    def _add_random_reviews(self, users, movies):
        self.stdout.write("\nAdding random reviews...")
        reviews_created = 0

        for user in users:
            num_reviews = random.randint(5, 15)
            movies_to_review = random.sample(movies, min(num_reviews, len(movies)))

            for movie in movies_to_review:
                if ReviewDB.objects.filter(movie=movie, user=user).exists():
                    continue

                text = random.choice(self.SAMPLE_REVIEWS) if random.random() > 0.3 else ""
                rating = random.randint(5, 10)

                ReviewDB.objects.create(
                    movie=movie,
                    user=user,
                    rating=rating,
                    text=text,
                )
                reviews_created += 1

        self.stdout.write(f"Added {reviews_created} reviews")

    def _print_summary(self, users, celery_user, movies):
        total_likes = sum(movie.liked_by.count() for movie in movies)
        total_reviews = ReviewDB.objects.count()

        self.stdout.write("\n" + "="*50)
        self.stdout.write(self.style.SUCCESS("Database seeding completed!"))
        self.stdout.write("="*50)
        self.stdout.write(f"Users created: {len(users) + 1}")
        self.stdout.write(f"Movies imported: {len(movies)}")
        self.stdout.write(f"Total likes: {total_likes}")
        self.stdout.write(f"Total reviews: {total_reviews}")
        self.stdout.write("\nTest accounts:")
        for user_data in self.TEST_USERS:
            self.stdout.write(f"   {user_data['email']} / {user_data['password']}")
        self.stdout.write("")
        self.stdout.write(self.style.WARNING("Celery test account (0 reviews):"))
        self.stdout.write(f"   {self.TEST_CELERY_USER['email']} / {self.TEST_CELERY_USER['password']}")
        self.stdout.write("   -> Add 3 reviews to trigger thank you email!")
        self.stdout.write("")
