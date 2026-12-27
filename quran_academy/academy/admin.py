from django.contrib import admin
from .models import Attendance, Course, Enrollment, MemorizationProgress

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "teacher", "level", "duration", "is_active")
    list_filter = ("is_active", "level")
    search_fields = ("title", "teacher")

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrolled_at")
    search_fields = ("student__username", "course__title")

@admin.register(MemorizationProgress)
class MemorizationProgressAdmin(admin.ModelAdmin):
    list_display = ("student", "surah", "from_ayah", "to_ayah", "completed_on")
    search_fields = ("student__username", "surah")

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("student", "lesson_date", "attended")
    list_filter = ("attended", "lesson_date")
    search_fields = ("student__username",)
