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

## Что нужно в любом случае

- Git;
- свободные порты `8000` и `5432`;
- 1–3 минуты на первый запуск: Docker скачает PostgreSQL и соберёт образ.

Дальше выбери свою платформу.

## Windows

1. Установи [Docker Desktop](https://docs.docker.com/desktop/) и [Git для Windows](https://git-scm.com/download/win).
2. Запусти Docker Desktop и дождись статуса **Running**. Docker должен работать в фоне.
3. Открой PowerShell и проверь, что команды доступны:

```powershell
docker --version
docker compose version
```

4. Клонируй репозиторий и подними стенд:

```powershell
git clone https://github.com/vladislav278/hospital-monitoring.git
cd hospital-monitoring
docker compose up --build
```

Первый запуск занимает 1–3 минуты. Когда в логах появится `Starting gunicorn`,
стенд готов.

5. В другом окне PowerShell проверь приложение:

```powershell
curl.exe -fsS http://localhost:8000/healthz
```

Если `curl.exe` не работает, используй:

```powershell
Invoke-RestMethod http://localhost:8000/healthz
```

Ожидаемый ответ:

```json
{"status": "ok", "service": "hospital-monitoring-api"}
```

## Linux

1. Установи Docker Engine и Compose plugin: [инструкция Docker](https://docs.docker.com/engine/install/).
   Для Arch/CachyOS:

```bash
sudo pacman -S --needed docker docker-compose docker-buildx
sudo systemctl enable --now docker
```

2. Добавь пользователя в группу `docker` и перезайди в систему:

```bash
sudo usermod -aG docker "$USER"
```

Можно не перезаходить, а выполнить `newgrp docker` в текущем терминале.

3. Проверь Docker:

```bash
docker --version
docker compose version
docker info
```

4. Клонируй репозиторий и подними стенд:

```bash
git clone https://github.com/vladislav278/hospital-monitoring.git
cd hospital-monitoring
docker compose up --build
```

5. В другом терминале проверь приложение:

```bash
curl -fsS http://localhost:8000/healthz
```

Ожидаемый ответ:

```json
{"status": "ok", "service": "hospital-monitoring-api"}
```

## Проверка готовности

Когда приложение уже запущено, проверь связку с базой.

Windows PowerShell:

```powershell
curl.exe -fsS http://localhost:8000/readyz
```

Linux:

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

## Остановка

```bash
docker compose down       # остановить, данные БД останутся
docker compose down -v    # остановить и удалить базу
docker compose logs -f    # смотреть логи
```

Если нужен запуск в фоне:

```bash
docker compose up --build -d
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

- `docker: command not found` на Windows — Docker Desktop не установлен или не запущен.
- `permission denied ... docker.sock` на Linux — пользователь не в группе `docker`.
- `port is already allocated` — порты заняты, поменяйте их в `.env`.
- Контейнер `api` падает — посмотрите `docker compose logs api`.
- Docker Desktop долго запускается — дождитесь статуса Running и попробуйте снова.

## Ветки

Правило веток лежит в [`docs/branching.md`](docs/branching.md). Коротко:
`main` защищена, работа идёт через ветки `feat/AMJ-...`, слияние — через
Pull Request.
