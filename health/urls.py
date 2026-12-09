from django.urls import path

from . import views

app_name = "health"

urlpatterns = [
    path("health", views.liveness, name="liveness"),
    path("healthz", views.liveness, name="liveness-z"),
    path("readyz", views.readiness, name="readiness"),
]
