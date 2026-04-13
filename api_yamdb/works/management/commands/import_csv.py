import csv
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_datetime

from reviews.models import Comment, Review
from users.models import Account
from works.models import Category, Genre, Title

DATA_DIR = Path(settings.BASE_DIR) / 'static' / 'data'


class Command(BaseCommand):
    """Импортирует данные из CSV-файлов в базу данных."""

    help = 'Импорт данных из CSV-файлов в базу данных.'

    def handle(self, *args, **options):
        import_map = {
            'category.csv': self.import_categories,
            'genre.csv': self.import_genres,
            'users.csv': self.import_users,
            'titles.csv': self.import_titles,
            'genre_title.csv': self.import_genre_title,
            'review.csv': self.import_reviews,
            'comments.csv': self.import_comments,
        }

        for filename, import_func in import_map.items():
            import_func(DATA_DIR / filename)

        self.stdout.write(self.style.SUCCESS('Импорт данных завершён.'))

    def import_categories(self, file_path: Path):
        """Импортирует категории."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                Category.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'name': row['name'],
                        'slug': row['slug'],
                    },
                )
        self.stdout.write(self.style.SUCCESS('Категории импортированы.'))

    def import_genres(self, file_path: Path):
        """Импортирует жанры."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                Genre.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'name': row['name'],
                        'slug': row['slug'],
                    },
                )
        self.stdout.write(self.style.SUCCESS('Жанры импортированы.'))

    def import_users(self, file_path: Path):
        """Импортирует пользователей."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                user, _ = Account.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'username': row['username'],
                        'email': row['email'],
                        'role': row['role'],
                        'bio': row['bio'],
                        'first_name': row['first_name'],
                        'last_name': row['last_name'],
                    },
                )
                if not user.has_usable_password():
                    user.set_unusable_password()
                    user.save(update_fields=['password'])
        self.stdout.write(self.style.SUCCESS('Пользователи импортированы.'))

    def import_titles(self, file_path: Path):
        """Импортирует произведения."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                category = Category.objects.get(id=int(row['category']))
                Title.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'name': row['name'],
                        'year': int(row['year']),
                        'category': category,
                    },
                )
        self.stdout.write(self.style.SUCCESS('Произведения импортированы.'))

    def import_genre_title(self, file_path: Path):
        """Импортирует связи произведений и жанров."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                title = Title.objects.get(id=int(row['title_id']))
                genre = Genre.objects.get(id=int(row['genre_id']))
                title.genre.add(genre)
        self.stdout.write(
            self.style.SUCCESS('Связи произведений и жанров импортированы.')
        )

    def import_reviews(self, file_path: Path):
        """Импортирует отзывы."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                title = Title.objects.get(id=int(row['title_id']))
                author = Account.objects.get(id=int(row['author']))
                review, _ = Review.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'title': title,
                        'text': row['text'],
                        'author': author,
                        'score': int(row['score']),
                    },
                )
                pub_date = parse_datetime(row['pub_date'])
                if pub_date:
                    Review.objects.filter(
                        id=review.id
                    ).update(
                        pub_date=pub_date
                    )
        self.stdout.write(self.style.SUCCESS('Отзывы импортированы.'))

    def import_comments(self, file_path: Path):
        """Импортирует комментарии."""
        with file_path.open(encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                review = Review.objects.get(id=int(row['review_id']))
                author = Account.objects.get(id=int(row['author']))
                comment, _ = Comment.objects.update_or_create(
                    id=int(row['id']),
                    defaults={
                        'review': review,
                        'text': row['text'],
                        'author': author,
                    },
                )
                pub_date = parse_datetime(row['pub_date'])
                if pub_date:
                    Comment.objects.filter(
                        id=comment.id
                    ).update(
                        pub_date=pub_date
                    )
        self.stdout.write(self.style.SUCCESS('Комментарии импортированы.'))
