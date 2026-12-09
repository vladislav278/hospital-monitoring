# короткие команды, можно не использовать

.PHONY: up down logs ps health ready test

up:            ## собрать и поднять стенд в фоне
	docker compose up --build -d

down:          ## остановить и удалить контейнеры (данные БД сохраняются)
	docker compose down

logs:          ## смотреть логи всех сервисов
	docker compose logs -f

ps:            ## статус контейнеров и health-check
	docker compose ps

health:        ## проверка живости приложения
	curl -fsS http://localhost:8000/healthz

ready:         ## проверка готовности приложения и БД
	curl -fsS http://localhost:8000/readyz

test:          ## прогнать тесты внутри контейнера
	docker compose run --rm api python manage.py test
