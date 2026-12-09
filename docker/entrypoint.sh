#!/usr/bin/env sh
set -eu

# миграции при каждом старте, чтобы схема была актуальной
python manage.py migrate --noinput

exec "$@"
