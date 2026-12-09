# AMJ-11: что нужно сделать Владиславу

Привет! Евгений собрал техническую часть: Docker Compose, приложение, PostgreSQL,
health-check и инструкцию. В архиве лежит готовый каркас репозитория. От тебя —
репозиторий, правило веток и проверка, что стенд поднимается не только у автора.

Дедлайн задачи: **21 декабря 2026**. Предлагаю ориентиры: до 8 декабря —
репозиторий и доступы, до 12 декабря — правило веток и проверка стенда, до
15 декабря — сдача карточки.

## 1. Создать репозиторий на GitHub

> Если университет требует GitLab, шаги те же; раздел защиты веток называется
> `Settings` → `Repository` → `Protected branches`.

1. GitHub → **New repository**.
2. Имя: `hospital-monitoring` (можно другое, но тогда поправь ссылки в
   документации).
3. Видимость: как требует преподаватель (если не сказано — private).
4. **Не** добавляй README, `.gitignore` и лицензию: они уже есть в папке.
   Иначе при первом пуше будет конфликт.
5. Создай пустой репозиторий.
6. `Settings` → `Collaborators` → добавь Евгения с ролью **Write** (или
   пригласи в организацию, если репозиторий в ней).

## 2. Получить каркас в репозитории

Рекомендуемый порядок:

1. Ты создаёшь пустой репозиторий и выдаёшь Евгению доступ **Write**.
2. Евгений пушит готовый каркас в `main` (архив с файлами он тебе передаст).
3. Ты проверяешь, что в репозитории **нет** файла `.env` (там могут быть пароли)
   и нет папок `.venv`, `__pycache__`, `staticfiles`. Они уже перечислены в
   `.gitignore`.

Если договоришься, что первый пуш делаешь ты, выполни из папки
`hospital-monitoring` (там, где лежит `compose.yaml`):

```bash
git init -b main
git add .
git commit -m "chore: initial project scaffold with docker compose"
git remote add origin git@github.com:<твой-логин>/hospital-monitoring.git
git push -u origin main
```

Если SSH не настроен, используй HTTPS-ссылку из GitHub. При первом пуше GitHub
попросит токен — это нормально.

## 3. Принять правило веток

В репозитории лежит готовый документ [`branching.md`](branching.md). Прочитай
его, при необходимости поправь под нашу договорённость и закоммить правки.
Затем настрой защиту `main`:

`Settings` → `Branches` → `Add branch protection rule`:

- Branch name pattern: `main`;
- Require a pull request before merging — включить;
- Require approvals: `1`;
- Dismiss stale approvals — включить;
- Require conversation resolution — включить;
- Restrict force pushes и Restrict deletions — включить.

Если GitHub на бесплатном приватном репозитории не даёт включить защиту —
зафиксируй в README, что правило действует по договорённости, и проверяй его на
ревью вручную. Это не блокирует задачу.

## 4. Проверить стенд «с нуля»

Это главное: инструкция должна работать на чужой машине, а не только у автора.

1. Установи Docker Desktop (Windows/macOS) или Docker Engine + Compose plugin
   (Linux). На Linux не забудь добавить себя в группу `docker` и перезайти:
   `sudo usermod -aG docker "$USER"`.
2. Клонируй репозиторий в новую папку:
   `git clone https://github.com/vladislav278/hospital-monitoring.git && cd hospital-monitoring`.
3. Выполни **ровно одну команду** из README:
   `docker compose up --build`.
4. Дождись строки `Starting gunicorn` (первый запуск 1–3 минуты).
5. В другом терминале:

   ```bash
   curl -fsS http://localhost:8000/healthz
   ```

   Ожидаемый ответ:

   ```json
   {"status": "ok", "service": "hospital-monitoring-api"}
   ```

6. Проверь базу:

   ```bash
   curl -fsS http://localhost:8000/readyz
   docker compose ps
   ```

   `/readyz` должен вернуть `{"status": "ok", "database": "ok"}`, а оба
   контейнера — статус `healthy`.

7. Сохрани вывод команд (скриншот или текст) — он нужен для сдачи.
8. Останови стенд: `docker compose down`.

Если что-то не работает — пришли Евгению вывод `docker compose logs api` и
`docker compose ps`, разберёмся. Не меняй compose-файл в одиночку: это часть
зоны Евгения.

## 5. Проверить ветки на практике

Создай ветку для правки документации и проведи её через PR — так мы сразу
проверим, что правило работает:

```bash
git switch -c docs/AMJ-11-readme-check
# например, добавь пару слов в README
git add README.md
git commit -m "docs: clarify stand startup"
git push -u origin docs/AMJ-11-readme-check
```

Открой PR в `main`, попроси Евгения аппрувнуть, выполни **Squash and merge**,
удали ветку. Прямой пуш в `main` после этого должен быть запрещён — проверь, что
GitHub его отклоняет.

## 6. Передать Евгению для сдачи

Пришли:

- ссылку на репозиторий;
- подтверждение, что доступы выданы;
- вывод `/healthz` и `/readyz` с твоей машины;
- ссылку на PR, который прошёл через ревью (подтверждение правила веток).

Евгений вставит ссылку и инструкцию в карточку AMJ-11. Готовый текст для карточки
лежит в [`submission.md`](submission.md).

## Чек-лист приёмки

- [ ] Репозиторий создан, Евгений добавлен с доступом Write.
- [ ] Каркас запушен в `main`, секретов и мусора в репозитории нет.
- [ ] `docs/branching.md` принят и лежит в репозитории.
- [ ] Защита `main` настроена (или зафиксировано ограничение тарифа).
- [ ] На чистой машине `docker compose up --build` поднимает стенд.
- [ ] `/healthz` возвращает `{"status": "ok", ...}`.
- [ ] `/readyz` возвращает `{"status": "ok", "database": "ok"}`.
- [ ] Оба контейнера в статусе `healthy`.
- [ ] Один PR прошёл через ревью и squash-merge.
