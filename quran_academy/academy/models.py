from django.conf import settings
from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    teacher = models.CharField(max_length=120, default="Quran Academy Teacher")
    level = models.CharField(max_length=60, default="Beginner")
    duration = models.CharField(max_length=60, default="8 weeks")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments"
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")
        ordering = ["-enrolled_at"]

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"


class MemorizationProgress(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="memorization_records"
    )
    surah = models.CharField(max_length=100)
    from_ayah = models.PositiveIntegerField()
    to_ayah = models.PositiveIntegerField()
    notes = models.TextField(blank=True)
    completed_on = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["-completed_on"]

    def __str__(self):
        return f"{self.student.username}: {self.surah}"


class Attendance(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="attendance_records"
    )
    lesson_date = models.DateField()
    attended = models.BooleanField(default=True)
    note = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["-lesson_date"]

    def __str__(self):
        return f"{self.student.username} - {self.lesson_date}"
