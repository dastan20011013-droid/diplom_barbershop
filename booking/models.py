from django.db import models


class Master(models.Model):
    full_name = models.CharField("ФИО мастера", max_length=120)
    phone = models.CharField("Телефон", max_length=30, blank=True)
    is_active = models.BooleanField("Активен", default=True)

    def __str__(self):
        return self.full_name


class Service(models.Model):
    name = models.CharField("Услуга", max_length=120)
    duration_minutes = models.PositiveIntegerField("Длительность (мин)", default=60)
    price = models.PositiveIntegerField("Цена (сом)", default=0)
    is_active = models.BooleanField("Активна", default=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новая"
        CONFIRMED = "confirmed", "Подтверждена"
        CANCELED = "canceled", "Отменена"
        DONE = "done", "Завершена"

    client_name = models.CharField("Имя клиента", max_length=120)
    client_phone = models.CharField("Телефон клиента", max_length=30)

    master = models.ForeignKey(Master, on_delete=models.PROTECT, verbose_name="Мастер")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, verbose_name="Услуга")

    start_at = models.DateTimeField("Начало")
    end_at = models.DateTimeField("Конец")

    status = models.CharField("Статус", max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        ordering = ["-start_at"]
        indexes = [
        models.Index(fields=["master", "start_at"]),
    ]

    def __str__(self):
        return f"{self.client_name} — {self.service} — {self.start_at:%Y-%m-%d %H:%M}"