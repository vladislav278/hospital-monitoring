# AMJ-11 — текст для сдачи

Ссылка на репозиторий: `https://github.com/vladislav278/hospital-monitoring`

## Инструкция запуска

```bash
git clone https://github.com/vladislav278/hospital-monitoring.git
cd hospital-monitoring
docker compose up --build
```

Стенд поднимается одной командой. Приложение доступно на
`http://localhost:8000`, PostgreSQL — на `localhost:5432`.

## Ответ проверки живости

```console
$ curl -fsS http://localhost:8000/healthz
{"status": "ok", "service": "hospital-monitoring-api"}
```

Проверка готовности вместе с базой:

```console
$ curl -fsS http://localhost:8000/readyz
{"status": "ok", "database": "ok"}
```

Статус контейнеров:

```console
$ docker compose ps
NAME                        SERVICE   STATUS
hospital-monitoring-api-1   api       Up (healthy)
hospital-monitoring-db-1    db        Up (healthy)
```

## Состав работы

- Владислав Пачи — репозиторий, правило веток и защита `main`.
- Евгений Кононов — Docker Compose, Dockerfile, PostgreSQL, health-check,
  инструкция запуска.
