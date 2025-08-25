PROJECT_NAME=notes_project
APP_NAME=app

run:
    python manage.py runserver

migrate:
    python manage.py makemigrations $(APP_NAME)
    python manage.py migrate

superuser:
    python manage.py shell < scripts/CreateSuperuser.py

clean:
    rm -rf $(APP_NAME)/__pycache__ $(PROJECT_NAME)/__pycache__ *.pyc *.sqlite3

docker-up:
    docker-compose up --build

docker-down:
    docker-compose down

test:
    python manage.py test $(APP_NAME).tests
