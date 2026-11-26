
from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'student',
        'counselor',
        'date',
        'time',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'date',
    )

    search_fields = (
        'student__username',
        'counselor__username',
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at',)
