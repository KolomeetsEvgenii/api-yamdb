# API-YAMDB — API сервиса обзоров (YAMDB)

API-YAMDB — REST API для проекта, который хранит произведения (titles), жанры и категории, а также позволяет пользователям оставлять рецензии и комментарии. Реализовано на Django + Django REST Framework. Этот репозиторий содержит backend-часть (приложения: `api`, `users`, `works`, `reviews`).

## Основные модули

- `users` — кастомная модель пользователя, регистрация/аутентификация (через код подтверждения и JWT), управление пользователями.
- `works` — модели `Title`, `Category`, `Genre` и связанные эндпоинты для просмотра и управления произведениями.
- `reviews` — рецензии (`Review`) и комментарии (`Comment`) к произведениям; ограничения — один отзыв от пользователя на произведение и валидация оценки.
- `api` — сериализаторы, вьюсеты, маршрутизация и общая логика API (версия `v1`).

# API-YAMDB — API сервиса обзоров (YAMDB)

API-YAMDB — REST API для проекта, который хранит произведения (titles), жанры и категории, а также позволяет пользователям оставлять рецензии и комментарии. Реализовано на Django + Django REST Framework. Этот репозиторий содержит backend-часть (приложения: `api`, `users`, `works`, `reviews`).

## Основные модули

- `users` — кастомная модель пользователя, регистрация/аутентификация (через код подтверждения и JWT), управление пользователями.
- `works` — модели `Title`, `Category`, `Genre` и связанные эндпоинты для просмотра и управления произведениями.
- `reviews` — рецензии (`Review`) и комментарии (`Comment`) к произведениям; ограничения — один отзыв от пользователя на произведение и валидация оценки.
- `api` — сериализаторы, вьюсеты, маршрутизация и общая логика API (версия `v1`).

---------------

## Стек технологий

- Backend: Python, Django, Django REST Framework
- БД: SQLite (по умолчанию), Django ORM
- Аутентификация: JWT (djangorestframework-simplejwt), подтверждение по email (код)
- Документация: Redoc (есть `redoc.yaml` и шаблон `templates/redoc.html`)
- Тестирование: pytest

---------------

## Быстрый старт (Windows + bash)

1. Клонируйте репозиторий и перейдите в него:

```bash
git clone https://github.com/s3r442/api-yamdb.git
cd api-yamdb
```

2. Создайте и активируйте виртуальное окружение (bash на Windows):

```bash
python -m venv venv
source venv/Scripts/activate
```

3. Установите зависимости:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Выполните миграции и (опционально) импорт тестовых данных из `static/data`:

```bash
python manage.py migrate
python manage.py import_csv
```

5. Запустите локально сервер разработки:

```bash
python manage.py runserver
```

6. Документация OpenAPI доступна по шаблону Redoc: откройте `http://127.0.0.1:8000/redoc/`.

---------------

## Краткие примеры использования API (v1)

Эндпоинты находятся под префиксом `/api/v1/`.

### Регистрация и получение кода подтверждения

`POST /api/v1/auth/signup/`  — отправляет confirmation code на email (создаёт пользователя при необходимости).

Тело запроса (пример):

```json
{ "username": "alice", "email": "alice@example.com" }
```

Успешный ответ (HTTP 200):

```json
{
	"username": "alice",
	"email": "alice@example.com",
	"message": "Код отправлен на указанный адрес."
}
```

Ошибка: если email уже зарегистрирован за другим username — HTTP 400, пример:

```json
{
	"email": ["Пользователь с таким email уже существует."]
}
```

### Получение JWT

`POST /api/v1/auth/token/`  — обмен confirmation_code на JWT access token.

Тело запроса (пример):

```json
{ "username": "alice", "confirmation_code": "123456" }
```

Успешный ответ (HTTP 200):

```json
{
	"token": "<jwt-access-token-string>"
}
```

Ошибка (неверный код) — HTTP 400, пример:

```json
{
	"non_field_errors": ["Вы ввели неверный код."]
}
```

> Токен нужно передавать в заголовке Authorization: `Bearer <token>` для авторизованных запросов.

### Работа с пользователями

- `GET /api/v1/users/` — список пользователей (только для администраторов).

Пример успешного ответа (HTTP 200):

```json
[
	{
		"username": "admin",
		"email": "admin@example.com",
		"first_name": "Admin",
		"last_name": "User",
		"bio": "",
		"role": "admin"
	},
	{
		"username": "alice",
		"email": "alice@example.com",
		"first_name": "",
		"last_name": "",
		"bio": "",
		"role": "user"
	}
]
```

- `GET /api/v1/users/me/` — получить собственный профиль (требуется Authorization).

Успешный ответ (HTTP 200):

```json
{
	"username": "alice",
	"email": "alice@example.com",
	"first_name": "",
	"last_name": "",
	"bio": "",
	"role": "user"
}
```

- `PATCH /api/v1/users/me/` — обновить собственный профиль (частичное обновление).

Запрос (пример):

```json
{ "first_name": "Alice", "bio": "Люблю книги" }
```

Успешный ответ (HTTP 200):

```json
{
	"username": "alice",
	"email": "alice@example.com",
	"first_name": "Alice",
	"last_name": "",
	"bio": "Люблю книги",
	"role": "user"
}
```

Примечание: поле `role` не может быть изменено через `/users/me/` обычным пользователем; попытка изменить `role` при PATCH `/users/me/` игнорируется или возвращает 200 без изменения роли.

### Категории и жанры

- `GET /api/v1/categories/` — список категорий (read-only для всех);

Пример ответа (HTTP 200):

```json
[
	{ "name": "Роман", "slug": "roman" },
	{ "name": "Фантастика", "slug": "fantastika" }
]
```

- `POST /api/v1/categories/` (админ) — пример запроса и ответа:

Запрос:
```json
{ "name": "Детектив", "slug": "detective" }
```

Ответ (HTTP 201):

```json
{ "name": "Детектив", "slug": "detective" }
```

### Произведения (titles)

- `GET /api/v1/titles/` — список произведений с пагинацией и рейтингом.

Пример ответа (HTTP 200):

```json
[
	{
		"id": 1,
		"name": "Война и мир",
		"year": 1869,
		"rating": 9,
		"description": "Классика",
		"genre": ["roman"],
		"category": "roman"
	}
]
```

- `POST /api/v1/titles/` (админ) — пример запроса и ответа:

Запрос:
```json
{
	"name": "Новая книга",
	"year": 2025,
	"description": "Описание",
	"genre": ["fantastika"],
	"category": "fantastika"
}
```

Ответ (HTTP 201):

```json
{
	"id": 10,
	"name": "Новая книга",
	"year": 2025,
	"rating": null,
	"description": "Описание",
	"genre": ["fantastika"],
	"category": "fantastika"
}
```

### Рецензии и комментарии

- `POST /api/v1/titles/{title_id}/reviews/` — добавить отзыв (доступно авторизованным).

Запрос (пример):
```json
{ "text": "Отличная книга", "score": 9 }
```

Успешный ответ (HTTP 201):

```json
{
	"id": 1,
	"text": "Отличная книга",
	"author": "alice",
	"score": 9,
	"pub_date": "2026-04-12T12:00:00Z"
}
```

Ошибка при повторном создании отзыва тем же пользователем — HTTP 400:

```json
{ "non_field_errors": ["Вы уже оставляли отзыв для этого произведения."] }
```

- `POST /api/v1/titles/{title_id}/reviews/{review_id}/comments/` — добавить комментарий.

Запрос:
```json
{ "text": "Согласен" }
```

Ответ (HTTP 201):

```json
{
	"id": 1,
	"text": "Согласен",
	"author": "bob",
	"pub_date": "2026-04-12T12:30:00Z"
}
```

---------------

## Полезные команды управления

- Создать суперпользователя:

```bash
python manage.py createsuperuser
```
- Просмотреть применённые миграции:

```bash
python manage.py showmigrations
```

---------------

## Примечания по структуре кода

- Файлы сериализаторов и вьюсетов находятся в `api/serializers.py` и `api/views.py`.
- Для загрузки тестовых CSV-файлов используется management command `import_csv` в `works`.
- Документация OpenAPI описана в `static/redoc.yaml`.

---------------

## Авторы


[Сергей Романов](https://github.com/s3r442)

+ система регистрации и аутентификации;
+ права доступа;
+ работа с токеном;
+ система подтверждения через e-mail.

Email: s3rzhik23@yandex.ru

[Евгений Коломеец](https://github.com/KolomeetsEvgenii)

+ модели: Category, Genre, Title;
+ представления и сериализаторы для моделей;
+ импорт данных из scv.

Email: kolomeetsevgenii@yandex.ru

[Сергей Сакович](https://github.com/smouk5)

+ модели: Review, Comment;
+ представления и сериализаторы для моделей;
+ рейтинг произведений.

Email: smouksssssss@yandex.by
