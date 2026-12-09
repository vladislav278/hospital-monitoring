# Правило веток

Документ описывает, как команда работает с git в проекте. Его нужно принять до
начала активной разработки и настроить защиту ветки `main` в GitHub.

## Главные принципы

1. `main` — всегда рабочая ветка. В ней лежит код, который поднимается командой
   `docker compose up --build`.
2. Прямые пуши в `main` запрещены. Любое изменение попадает туда только через
   Pull Request (PR).
3. Ветка живёт недолго: одна задача — одна ветка. Если задача большая, её лучше
   разбить на несколько PR.
4. В `main` не попадают секреты (`.env`, пароли, токены) и мусор (`.venv`,
   `__pycache__`, `staticfiles`).

## Именование веток

Отводим ветку от актуальной `main`:

```bash
git switch main
git pull
git switch -c feat/AMJ-12-health-endpoint
```

| Префикс | Когда использовать | Пример |
|---|---|---|
| `feat/` | новая функциональность | `feat/AMJ-12-device-api` |
| `fix/` | исправление ошибки | `fix/AMJ-15-db-connection` |
| `docs/` | только документация | `docs/AMJ-11-readme` |
| `chore/` | инфраструктура, зависимости, конфиги | `chore/AMJ-11-ci` |
| `refactor/` | переработка без изменения поведения | `refactor/AMJ-18-settings` |

Формат: `<префикс>/AMJ-<номер-задачи>-<короткое-имя-латиницей>`. Номер задачи
берётся из трекера, чтобы PR и задача были связаны.

## Коммиты

Используем [Conventional Commits](https://www.conventionalcommits.org/ru/):
`<тип>: <краткое описание>`.

```text
feat: add device measurements endpoint
fix: wait for postgres before migrations
docs: describe one-command stand startup
chore: pin python dependencies
```

Правила:

- сообщение на английском, в повелительном наклонении (`add`, а не `added`);
- заголовок до ~72 символов, без точки в конце;
- один коммит — одно логическое изменение;
- если нужно, добавьте тело коммита и ссылку на задачу:
  `Refs: AMJ-11`.

## Pull Request

1. Автор открывает PR из своей ветки в `main`.
2. В описании заполняет шаблон: что сделано, как проверить, чек-лист.
3. PR должен быть небольшим (ориентир — до ~400 изменённых строк).
4. Минимум один участник команды проверяет PR и ставит approve. Свои PR
   самостоятельно не аппрувятся.
5. Автор сам нажимает **Squash and merge** после approve и зелёных проверок,
   затем удаляет ветку.
6. Если во время ревью изменилась `main`, автор обновляет ветку:
   `git switch main && git pull && git switch <ветка> && git rebase main`.

## Настройка защиты `main` в GitHub

`Settings` → `Branches` → `Add branch protection rule` (или
`Rules` → `Rulesets`):

- Branch name pattern: `main`.
- [x] Require a pull request before merging.
- [x] Require approvals: `1`.
- [x] Dismiss stale pull request approvals when new commits are pushed.
- [x] Require conversation resolution before merging.
- [ ] Require status checks to pass — включить, когда появится CI.
- [x] Do not allow bypassing the above settings.
- [x] Restrict force pushes.
- [x] Restrict deletions.

Для приватного репозитория на бесплатном тарифе защита веток может быть
недоступна. В этом случае правило остаётся обязательным по договорённости, а
владелец репозитория проверяет его на ревью.

## Релизы и теги

Пока не нужны. Когда появится первая рабочая версия, договоримся о тегах вида
`v0.1.0` (Semantic Versioning) и отдельной ветке `release/*`.

## Полезные команды

```bash
git status                      # что изменено
git switch -c feat/AMJ-12-api   # новая ветка от текущей
git add -A && git commit -m "feat: ..."
git push -u origin feat/AMJ-12-api
git fetch --prune               # обновить список веток
git branch -d <ветка>           # удалить локальную ветку после merge
```
