# Fyre App Backend

This is the backend API for Fyre, a sports talent management platform I built. It handles user accounts, career tracking, sport types/positions, and all the data the frontend needs.

## Tech Stack

- Python / Django REST Framework
- PostgreSQL
- Docker + Docker Compose

## Running Locally

```sh
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Set up a `.env` file with your Postgres credentials:

```
POSTGRES_DB=FyreDB
POSTGRES_USER=Postgres
POSTGRES_PASSWORD=Postgres
```

Then run migrations and start the server:

```sh
python manage.py migrate
python manage.py runserver
```

API will be at `http://localhost:8000`.

## Running with Docker

```sh
docker-compose build
docker-compose up
```

That's it. Docker handles the database and everything else.

## Notes

- Custom user model with career/sport profile fields
- Admin panel works at `/admin/`
- You'll need to `createsuperuser` if you want admin access
