"""Проверки состояния приложения."""
import logging

from django.db import connection
from django.http import JsonResponse
from django.views.decorators.http import require_GET

logger = logging.getLogger(__name__)


@require_GET
def liveness(request):
    # база тут не нужна, проверяем только, что приложение отвечает
    return JsonResponse({"status": "ok", "service": "hospital-monitoring-api"})


@require_GET
def readiness(request):
    # тут уже проверяем, что база отвечает
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:
        logger.warning("Readiness check failed: database is unavailable", exc_info=True)
        return JsonResponse({"status": "error", "database": "unavailable"}, status=503)

    return JsonResponse({"status": "ok", "database": "ok"})
