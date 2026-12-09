# Система централизованного мониторинга пациентов стационара

Учебный проект по задаче AMJ-11. На этом этапе здесь пустое Django-приложение
и PostgreSQL, которые поднимаются через Docker Compose. Приложение отвечает
на проверку живости.

## Что поднимается

- `api` — Django под gunicorn, порт `8000`;
- `db` — PostgreSQL 16, порт `5432`;
- данные базы хранятся в volume `pgdata`.

`api` стартует только после того, как `db` пройдёт healthcheck, и сам применяет
миграции Django. Весь стенд поднимается одной командой.

## Требования

- Docker Engine 24+ с Compose v2 или Docker Desktop.
- Свободные порты `8000` и `5432`.
- На Linux после установки Docker нужно добавить пользователя в группу:

```bash
sudo usermod -aG docker "$USER"
```

После этого перезайти в систему, иначе будет `permission denied` при обращении
к Docker.

## Запуск

```bash
git clone https://github.com/vladislav278/hospital-monitoring.git
cd hospital-monitoring
docker compose up --build
```

Первый запуск занимает 1–3 минуты: скачивается PostgreSQL, собирается образ
приложения и ставятся Python-зависимости. Когда в логах появится
`Starting gunicorn`, можно проверять.

Если нужен запуск в фоне:

```bash
docker compose up --build -d
```

## Проверка живости

```bash
curl -fsS http://localhost:8000/healthz
```

Ожидаемый ответ:

```json
{"status": "ok", "service": "hospital-monitoring-api"}
```

Проверка готовности вместе с базой:

```bash
curl -fsS http://localhost:8000/readyz
```

Ожидаемый ответ:

```json
{"status": "ok", "database": "ok"}
```

Статус контейнеров:

```bash
docker compose ps
```

Оба контейнера должны быть в статусе `healthy`.

Если `curl` в Windows PowerShell ведёт себя странно, используйте `curl.exe` или
`Invoke-RestMethod http://localhost:8000/healthz`.

## Остановка

```bash
docker compose down       # остановить, данные БД останутся
docker compose down -v    # остановить и удалить базу
docker compose logs -f    # смотреть логи
```

## Настройки

По умолчанию ничего создавать не нужно. Если нужно поменять порты или пароли:

```bash
cp .env.example .env
```

Основные переменные: `API_HOST_PORT`, `POSTGRES_HOST_PORT`, `POSTGRES_DB`,
`POSTGRES_USER`, `POSTGRES_PASSWORD`, `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`,
`DJANGO_ALLOWED_HOSTS`. Файл `.env` в git не попадает. Значения по умолчанию
подходят только для локального стенда.

## Структура

```text
compose.yaml          # api + db
Dockerfile            # образ приложения
docker/entrypoint.sh  # миграции перед стартом
config/               # настройки Django
health/               # /healthz, /health, /readyz
docs/                 # правила веток и текст для сдачи
```

## Если что-то не работает

- `Cannot connect to the Docker daemon` — Docker не запущен.
- `permission denied ... docker.sock` — пользователь не в группе `docker`.
- `port is already allocated` — порты заняты, поменяйте их в `.env`.
- Контейнер `api` падает — посмотрите `docker compose logs api`.

## Ветки

Правило веток лежит в [`docs/branching.md`](docs/branching.md). Коротко:
`main` защищена, работа идёт через ветки `feat/AMJ-...`, слияние — через
Pull Request.
