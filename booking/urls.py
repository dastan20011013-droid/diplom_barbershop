from django.urls import path
from .views import home, book, my, report

urlpatterns = [
    path("", home, name="home"),
    path("book/", book, name="book"),
    path("my/", my, name="my"),
    path("report/", report, name="report"),
]