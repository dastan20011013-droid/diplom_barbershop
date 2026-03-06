from django.contrib import admin
from .models import Master, Service, Appointment


@admin.register(Master)
class MasterAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "is_active")
    list_filter = ("is_active",)
    search_fields = ("full_name", "phone")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "duration_minutes", "price", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)


@admin.action(description="Отменить выбранные записи (статус = Отменена)")
def cancel_appointments(modeladmin, request, queryset):
    queryset.filter(
        status__in=[Appointment.Status.NEW, Appointment.Status.CONFIRMED]
    ).update(status=Appointment.Status.CANCELED)


@admin.action(description="Отметить выбранные записи как Завершена")
def done_appointments(modeladmin, request, queryset):
    queryset.filter(
        status__in=[Appointment.Status.NEW, Appointment.Status.CONFIRMED]
    ).update(status=Appointment.Status.DONE)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("start_at", "end_at", "client_name", "client_phone", "master", "service", "status")
    list_filter = ("status", "master", "service")
    search_fields = ("client_name", "client_phone")
    date_hierarchy = "start_at"
    actions = [cancel_appointments, done_appointments]

    # убираем "Удалить выбранные" из списка действий
    def get_actions(self, request):
        actions = super().get_actions(request)
        if "delete_selected" in actions:
            del actions["delete_selected"]
        return actions