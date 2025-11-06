from django.contrib import admin
from django.utils import timezone

from .models import Class, Studant, Schedule


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'date_time', 'capacity', 'instructor', 'spots_left')
    list_filter = ('name', 'date_time', 'capacity', 'instructor')
    search_fields = ('name', 'instructor')


@admin.register(Studant)
class StudantAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_filter = ('name',)


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('class_ref', 'studant', 'date_time_scheduled', 'status', 'attended')
    list_filter = ('status', 'attended', 'date_time_scheduled')
    search_fields = ('class_ref__name', 'studant__name')
    raw_id_fields = ('class_ref', 'studant')
    date_hierarchy = 'date_time_scheduled'
    ordering = ('-date_time_scheduled',)
    readonly_fields = ('cancellation_reason', 'cancellation_date')
    fieldsets = (
        (None, {
            'fields': ('class_ref', 'studant', 'status', 'attended')
        }),
        ('Cancellation Info', {
            'fields': ('cancellation_reason', 'cancellation_date'),
            'classes': ('collapse',),
            'description': 'This section is for cancellation information.'
        }),
    )
    
    def cancel_schedule(self, request, queryset):
        for schedule in queryset:
            schedule.status = 'canceled'
            schedule.cancellation_date = timezone.now()
            schedule.cancellation_reason = 'Canceled via admin action'
            schedule.save()
