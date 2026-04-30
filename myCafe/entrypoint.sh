#!/bin/sh
sleep 10 #depend on 했는데도 DB 컨테이너보다 먼저 생성되길래
python manage.py makemigrations
python manage.py migrate
python manage.py collectstatic --noinput
gunicorn --bind 0.0.0.0:8000 cafe_project.wsgi:application

