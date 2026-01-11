# MovieManiac

Aplikacja webowa do importowania i zarządzania filmami z TMDB API.

---

## Funkcje

* Import filmów po reżyserze (TMDB API)
* Prywatny rejestr filmów użytkownika
* Widok szczegółowy filmu (obsada, gatunek, budżet)
* Polubienia i recenzje
* Logowanie (JWT, użytkownicy tworzeni przez admina)
* Emaile z podziękowaniem za aktywność

---

## Uruchomienie (Docker Compose)

```bash
docker-compose -f docker-compose.dev.yml up
```

| Serwis | URL |
|--------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| MailHog (testowe maile) | http://localhost:8025 |
| RabbitMQ Management | http://localhost:15672 |

---

## Uruchomienie (lokalne)

### Backend (Django API)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data --clear
python manage.py runserver
```

### Frontend (Next.js)

```bash
cd frontend
npm install
npm run dev
```

---

## Dane testowe

Po `seed_data --clear` dostępne są konta:

* alice@example.com / Test1234!
* bob@example.com / Test1234!

**Testowanie Celery:** Konto `tester@example.com / Test1234!` ma 0 recenzji. Po dodaniu 3 recenzji automatycznie wysyłany jest email z podziękowaniem za aktywność (widoczny w MailHog).

---

## Stack

**Backend:** Django 5, DRF, SimpleJWT, Celery
**Frontend:** Next.js 14, React 18, TypeScript, Tailwind, TanStack Query

---

## API

* `POST /api/auth/login/`
* `GET /api/movies/`
* `POST /api/movies/import-by-director/`
* `PUT /api/movies/{slug}/like/`
* `POST /api/movies/{slug}/reviews/`

Swagger: http://localhost:8000/api/docs/

---

## Autor

Aleksander Kędziora
