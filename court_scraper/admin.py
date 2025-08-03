from django.contrib import admin

# Register your models here.
from .models import ScrapLog

@admin.register(ScrapLog)
class ScrapLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'added_count', 'skipped_count', 'notes')
    ordering = ('-timestamp',)
