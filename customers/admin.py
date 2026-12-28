from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "course", "age", "email", "user")
    list_filter = ("course",)
    search_fields = ("name", "course", "email")
    ordering = ("name",)
    list_per_page = 50
    autocomplete_fields = ("user",)
