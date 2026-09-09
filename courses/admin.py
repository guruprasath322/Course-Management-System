from django.contrib import admin

from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'category', 'duration_weeks', 'price', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'instructor')
    list_filter = ('category', 'is_active', 'created_at')
